"""EdgeGuard NIDS - Desktop System Tray Guard & Pipeline Coordinator.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import collections
import os
import threading
import time
from typing import Any, Callable, Deque, Dict, List, Optional, Tuple

import psutil

from src.capture.sniffer import PacketSniffer
from src.engine.inference_engine import InferenceEngine
from src.features.flow_extractor import FlowExtractor
from .notification import dispatch_desktop_notification
from .state import AlertEvent, SecurityState


class TrayApp:
    """Orchestrates packet sniffing, flow extraction, ONNX inference and security state transitions."""

    def __init__(
        self,
        interface: str = "en0",
        mode: str = "int8",
        simulate: bool = False,
        threshold: int = 3,
        window_sec: float = 3.0,
        model_path: Optional[str] = None,
        on_alert: Optional[Callable[[AlertEvent], None]] = None,
        on_state_change: Optional[Callable[[SecurityState, SecurityState], None]] = None,
    ) -> None:
        self.interface, self.mode, self.simulate = interface, mode, simulate
        self.threshold = max(2, int(threshold))
        self.window_sec = float(window_sec)
        self.on_alert = on_alert
        self.on_state_change = on_state_change

        self._process = psutil.Process(os.getpid())
        self._baseline_rss = self._process.memory_info().rss

        self.state: SecurityState = SecurityState.SECURE
        self.sniffer = PacketSniffer(interface=interface, simulate=simulate)
        self.extractor = FlowExtractor(timeout_sec=self.window_sec)
        self.engine = InferenceEngine(model_path=model_path, mode=mode)

        self._running: bool = False
        self._stop_event = threading.Event()
        self._worker_thread: Optional[threading.Thread] = None

        self._threat_window: Dict[str, Deque[Tuple[float, int, float]]] = collections.defaultdict(collections.deque)
        self._flow_pushed_len: Dict[Tuple[str, int, str, int, str], int] = {}
        self._ip_last_alert: Dict[str, float] = {}
        self._last_alert_time: float = 0.0
        self._alert_cooldown_sec: float = 3.0
        self._stats = {"packets": 0, "flows": 0, "alerts": 0, "inferences": 0, "max_latency_ms": 0.0}

    def set_state(self, new_state: SecurityState) -> None:
        if new_state != self.state:
            prev = self.state
            self.state = new_state
            if self.on_state_change:
                self.on_state_change(prev, new_state)

    def process_pending_packets(self) -> int:
        """Drain buffered packets and update flow statistics."""
        count = 0
        while True:
            pkt = self.sniffer.buffer.pop(block=False)
            if pkt is None:
                break
            count += 1
            self._stats["packets"] += 1
            self.extractor.add_packet(pkt)
        if count > 0 and self.state == SecurityState.SECURE:
            self.set_state(SecurityState.MONITORING)
        return count

    def evaluate_flows(self, current_time: Optional[float] = None) -> List[AlertEvent]:
        """Classify finished flows and trigger debounced alerts."""
        now = current_time or time.time()
        emitted_alerts: List[AlertEvent] = []

        # Prune threat sliding window
        for ip, dq in list(self._threat_window.items()):
            while dq and (now - dq[0][0] > self.window_sec):
                dq.popleft()
            if not dq:
                del self._threat_window[ip]

        # Evaluate candidate flows
        for key, flow in list(self.extractor.flows.items()):
            tot_pkts = flow.tot_fwd_pkts + flow.tot_bwd_pkts
            if tot_pkts < 2 or tot_pkts == self._flow_pushed_len.get(key, 0):
                continue

            raw_vec = self.extractor.extract_raw_features(key)
            label, prob, latency_ms = self.engine.predict_flow(raw_vec)
            self._flow_pushed_len[key] = tot_pkts
            self._stats["inferences"] += 1
            self._stats["max_latency_ms"] = max(self._stats["max_latency_ms"], latency_ms)

            if label == 1:  # PortScan detected
                t_detect = time.perf_counter()
                self._threat_window[flow.src_ip].append((now, flow.dst_port, prob))
                dq = self._threat_window[flow.src_ip]
                last_alert = self._ip_last_alert.get(flow.src_ip, 0.0)

                if len(dq) >= self.threshold and (now - last_alert >= self._alert_cooldown_sec):
                    ports = [p for _, p, _ in dq]
                    avg_conf = sum(c for _, _, c in dq) / len(dq)
                    response_ms = (time.perf_counter() - t_detect) * 1000.0 + latency_ms

                    event = AlertEvent(
                        timestamp=now, src_ip=flow.src_ip, dst_ip=flow.dst_ip,
                        ports=ports, flow_count=len(dq), confidence=avg_conf,
                        latency_ms=response_ms,
                    )
                    emitted_alerts.append(event)
                    self._stats["alerts"] += 1
                    self._last_alert_time = now
                    self._ip_last_alert[flow.src_ip] = now
                    self.set_state(SecurityState.ALERT)
                    if self.on_alert:
                        self.on_alert(event)
                    dispatch_desktop_notification(event)
                    dq.clear()

        # Auto-decay from ALERT to MONITORING/SECURE
        if self.state == SecurityState.ALERT and (now - self._last_alert_time > self._alert_cooldown_sec):
            self.set_state(SecurityState.MONITORING if self.extractor.active_flow_count > 0 else SecurityState.SECURE)
        elif self.state == SecurityState.MONITORING and self.extractor.active_flow_count == 0:
            self.set_state(SecurityState.SECURE)

        self.extractor.cleanup_expired_flows(current_time=now)
        self._stats["flows"] = self.extractor.active_flow_count
        return emitted_alerts

    def get_telemetry(self) -> Dict[str, Any]:
        """Query current RAM footprint, CPU usage, and traffic stats."""
        try:
            curr_rss = self._process.memory_info().rss
            ram_mb = curr_rss / (1024 * 1024)
            ram_delta_mb = max(0.0, (curr_rss - self._baseline_rss) / (1024 * 1024))
            cpu_pct = self._process.cpu_percent(interval=None)
        except Exception:
            ram_mb, ram_delta_mb, cpu_pct = 0.0, 0.0, 0.0
        return {
            "state": self.state,
            "packets": self._stats["packets"],
            "flows": self._stats["flows"],
            "alerts": self._stats["alerts"],
            "inferences": self._stats["inferences"],
            "ram_mb": round(ram_mb, 2),
            "ram_delta_mb": round(ram_delta_mb, 2),
            "cpu_pct": round(cpu_pct, 1),
            "max_latency_ms": round(self._stats["max_latency_ms"], 3),
        }

    def _run_loop(self) -> None:
        while not self._stop_event.is_set():
            self.process_pending_packets()
            self.evaluate_flows()
            self._stop_event.wait(0.05)

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._stop_event.clear()
        self.sniffer.start()
        self._worker_thread = threading.Thread(target=self._run_loop, daemon=True)
        self._worker_thread.start()

    def stop(self) -> None:
        self._running = False
        self._stop_event.set()
        self.sniffer.stop()
        if self._worker_thread:
            if self._worker_thread.is_alive():
                self._worker_thread.join(timeout=2.0)
            self._worker_thread = None

    @property
    def is_running(self) -> bool:
        return self._running
