"""EdgeGuard NIDS - Desktop System Tray Guard & Pipeline Coordinator.
CE340: Đặng Chí Thanh (25730067) - Phase 06
"""

import os
import threading
import time
from typing import Any, Callable, Dict, Iterable, List, Optional
import psutil

from src.capture.packet_utils import SIMULATED_HOST_IP, local_ip_addresses
from src.capture.sniffer import PacketSniffer
from src.engine.inference_engine import InferenceEngine
from src.features.flow_extractor import FlowExtractor
from .notification import dispatch_desktop_notification
from .state import AlertEvent, SecurityState
from .threat_tracker import ThreatTracker


class TrayApp:
    """Orchestrates packet sniffing, flow extraction, ONNX inference and security state transitions."""

    def __init__(
        self, interface: str = "en0", mode: str = "int8", simulate: bool = False,
        threshold: int = 3, window_sec: float = 3.0, model_path: Optional[str] = None,
        on_alert: Optional[Callable[[AlertEvent], None]] = None,
        on_state_change: Optional[Callable[[SecurityState, SecurityState], None]] = None,
        on_flow: Optional[Callable[[Dict[str, Any]], None]] = None,
        enable_os_notification: bool = False, protected_ips: Optional[Iterable[str]] = None,
        is_ip_blocked: Optional[Callable[[str], bool]] = None,
    ) -> None:
        self.interface, self.mode, self.simulate = interface, mode, simulate
        self.threshold, self.window_sec = max(2, int(threshold)), float(window_sec)
        # Chỉ luồng do máy khác khởi tạo tới máy này mới là mối đe dọa (reports/flow_classification_e2e.json)
        self.protected_ips = set(protected_ips) if protected_ips is not None else (
            local_ip_addresses() | ({SIMULATED_HOST_IP} if simulate else set()))
        self.on_alert, self.on_state_change, self.on_flow = on_alert, on_state_change, on_flow
        self.enable_os_notification, self._is_paused = enable_os_notification, False
        self.is_ip_blocked = is_ip_blocked
        self._last_flow_sample_time, self._flow_sample_interval_sec = 0.0, 0.25
        self._process = psutil.Process(os.getpid())
        self._baseline_rss = self._process.memory_info().rss
        self._lock = threading.RLock()
        self.state = SecurityState.SECURE
        self.sniffer = PacketSniffer(interface=interface, simulate=simulate)
        self.extractor = FlowExtractor(timeout_sec=self.window_sec)
        self.engine = InferenceEngine(model_path=model_path, mode=mode)
        self.tracker = ThreatTracker(window_sec=self.window_sec, syn_alert_threshold=self.threshold)
        self.debounce_gate = self.tracker
        self._flow_pushed_len = self.tracker._flow_pushed_len
        self._running, self._stop_event = False, threading.Event()
        self._worker_thread: Optional[threading.Thread] = None
        self._last_alert_time, self._alert_cooldown_sec = 0.0, 15.0
        self._stats = {"packets": 0, "flows": 0, "alerts": 0, "inferences": 0, "max_latency_ms": 0.0, "bytes": 0}

    @property
    def is_paused(self) -> bool:
        with self._lock: return self._is_paused
    def pause(self) -> None:
        with self._lock: self._is_paused = True
    def resume(self) -> None:
        with self._lock: self._is_paused = False

    def set_state(self, new_state: SecurityState) -> None:
        cb, prev = None, None
        with self._lock:
            if new_state != self.state:
                prev, self.state = self.state, new_state
                cb = self.on_state_change
        if cb and prev is not None:
            cb(prev, new_state)

    def process_pending_packets(self) -> int:
        with self._lock:
            if self._is_paused: return 0
        count = 0
        while True:
            pkt = self.sniffer.buffer.pop(block=False)
            if pkt is None:
                break
            if self.is_ip_blocked and (
                self.is_ip_blocked(str(pkt.get("src_ip") or pkt.get("src") or ""))
                or self.is_ip_blocked(str(pkt.get("dst_ip") or pkt.get("dst") or ""))
            ):
                continue
            count += 1
            with self._lock:
                self._stats["packets"] += 1
                self._stats["bytes"] = self._stats.get("bytes", 0) + pkt.get("length", 64)
            self.extractor.add_packet(pkt)
        return count

    def evaluate_flows(self, current_time: Optional[float] = None) -> List[AlertEvent]:
        now = current_time or time.time()
        emitted_alerts: List[AlertEvent] = []
        with self._lock:
            if self._is_paused: return emitted_alerts
        for key, flow in list(self.extractor.flows.items()):
            tot_pkts = flow.tot_fwd_pkts + flow.tot_bwd_pkts
            is_expiring = (now - flow.last_time) >= self.extractor.timeout_sec
            if tot_pkts < 2 and not (is_expiring and flow.syn_flag_cnt > 0):
                continue
            # Phân loại khi luồng kết thúc (FIN/RST) hoặc hết hạn, như kế hoạch. Đánh giá giữa chừng gắn nhầm PortScan
            # cho kết nối mới bắt tay xong (giống nmap -sT): reports/flow_classification_e2e.json.
            last_evaluated = self.tracker._flow_pushed_len.get(key, 0)
            should_eval = (flow.closed and last_evaluated == 0) or (is_expiring and tot_pkts > last_evaluated)
            if not should_eval:
                continue

            t_detect = time.perf_counter()
            raw_vec = self.extractor.extract_raw_features(key)
            label, prob, latency_ms = self.engine.predict_flow(raw_vec)
            # Mid-stream TCP teardowns/RSTs/keepalives (no SYN observed) after idle timeout or app startup
            # look identical to 0-byte PortScan flows in the 13-D feature space; never treat them as PortScan.
            if label == 1 and flow.proto == "TCP" and flow.syn_flag_cnt == 0:
                label = 0
            self.tracker._flow_pushed_len[key] = tot_pkts

            with self._lock:
                self._stats["inferences"] += 1
                self._stats["max_latency_ms"] = max(self._stats["max_latency_ms"], latency_ms)

            outbound = flow.src_ip in self.protected_ips
            is_blocked_src = bool(self.is_ip_blocked and self.is_ip_blocked(flow.src_ip))
            if is_blocked_src:
                self.tracker.reset_ip(flow.src_ip)
                continue
            is_inbound_threat = (label == 1 and not outbound)
            if is_inbound_threat:
                self.tracker.record_threat(now, flow.src_ip, flow.dst_port, prob, flow.dst_ip, flow_id=key)
                res = self.tracker.check_alert_condition(flow.src_ip, self.threshold, self._alert_cooldown_sec, now)
                if res.triggered:
                    targets = getattr(res, "targets", []) or [flow.dst_ip]
                    resp_ms = (time.perf_counter() - t_detect) * 1000.0 + latency_ms
                    ev = AlertEvent(now, flow.src_ip, targets[0], res.ports, len(res.ports), res.confidence, resp_ms, target_ips=targets)
                    emitted_alerts.append(ev)
                    with self._lock: self._stats["alerts"] += 1
                    self._last_alert_time = now; self.set_state(SecurityState.ALERT)
                    if self.on_alert: self.on_alert(ev)
                    if self.enable_os_notification: dispatch_desktop_notification(ev)
                else:
                    with self._lock:
                        if self.state == SecurityState.SECURE:
                            self.set_state(SecurityState.MONITORING)

            if self.on_flow and (is_inbound_threat or (now - self._last_flow_sample_time >= self._flow_sample_interval_sec)):
                if not is_inbound_threat:
                    self._last_flow_sample_time = now
                dur = max(0.0001, flow.last_time - flow.start_time)
                tot_bytes = flow.totlen_fwd_pkts + flow.totlen_bwd_pkts
                self.on_flow({
                    "timestamp": now, "src_ip": flow.src_ip, "src_port": flow.src_port,
                    "dst_ip": flow.dst_ip, "dst_port": flow.dst_port, "proto": flow.proto,
                    "verdict": "PORTSCAN" if label == 1 else "BENIGN",
                    "confidence": float(prob if label == 1 else 1.0 - prob),
                    "flow_byts_s": round(tot_bytes / dur, 1), "syn_count": flow.syn_flag_cnt, "outbound": outbound,
                })

        with self._lock: cur_st = self.state
        has_threats = len(self.tracker._threat_window) > 0
        if cur_st == SecurityState.ALERT and (now - self._last_alert_time > self._alert_cooldown_sec):
            self.set_state(SecurityState.MONITORING if has_threats else SecurityState.SECURE)
        elif cur_st == SecurityState.MONITORING and not has_threats:
            self.set_state(SecurityState.SECURE)

        self.extractor.cleanup_expired_flows(current_time=now)
        self.tracker.cleanup_expired(set(self.extractor.flows.keys()), now=now)
        with self._lock: self._stats["flows"] = self.extractor.active_flow_count
        return emitted_alerts

    def get_telemetry(self) -> Dict[str, Any]:
        try:
            curr_rss = self._process.memory_info().rss
            ram_mb, ram_delta_mb = curr_rss / 1048576, max(0.0, (curr_rss - self._baseline_rss) / 1048576)
            cpu_pct = self._process.cpu_percent(interval=None)
        except Exception:
            ram_mb, ram_delta_mb, cpu_pct = 0.0, 0.0, 0.0
        with self._lock:
            return {
                "state": self.state, "packets": self._stats["packets"], "flows": self._stats["flows"],
                "bytes": self._stats.get("bytes", 0),
                "alerts": self._stats["alerts"], "inferences": self._stats["inferences"],
                "ram_mb": round(ram_mb, 2), "ram_delta_mb": round(ram_delta_mb, 2),
                "cpu_pct": round(cpu_pct, 1), "max_latency_ms": round(self._stats["max_latency_ms"], 3),
            }

    def _run_loop(self) -> None:
        while not self._stop_event.is_set():
            if not self.is_paused:
                self.process_pending_packets()
                self.evaluate_flows()
            self._stop_event.wait(0.05)

    def start(self) -> None:
        if not self._running:
            self._running = True; self._stop_event.clear(); self.sniffer.start()
            self._worker_thread = threading.Thread(target=self._run_loop, daemon=True)
            self._worker_thread.start()

    def stop(self) -> None:
        self._running = False; self._stop_event.set(); self.sniffer.stop()
        if self._worker_thread:
            self._worker_thread.join(timeout=2.0); self._worker_thread = None

    def set_interface(self, new_iface: str) -> None:
        if new_iface == self.interface: return
        running = self._running
        if running: self.sniffer.stop()
        self.interface = new_iface
        self.sniffer = PacketSniffer(interface=new_iface, simulate=self.simulate)
        if running: self.sniffer.start()

    @property
    def is_running(self) -> bool: return self._running
