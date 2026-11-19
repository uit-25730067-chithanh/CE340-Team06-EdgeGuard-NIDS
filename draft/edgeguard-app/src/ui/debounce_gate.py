"""EdgeGuard NIDS - Debounce Gate & Threat Tracking Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import collections
import time
from typing import Deque, Dict, List, NamedTuple, Optional, Set, Tuple

from .state import AlertEvent


class ThreatRecord(NamedTuple):
    timestamp: float
    dst_ip: str
    dst_port: int
    confidence: float


class DebounceGate:
    """Manages threat sliding windows, port deduplication, flow freezing, and cache lifecycle."""

    def __init__(
        self,
        threshold: int = 3,
        window_sec: float = 3.0,
        stealth_window_sec: float = 60.0,
        stealth_threshold: int = 5,
        cooldown_sec: float = 3.0,
    ) -> None:
        self.threshold = max(2, int(threshold))
        self.window_sec = float(window_sec)
        self.stealth_window_sec = max(self.window_sec, float(stealth_window_sec))
        self.stealth_threshold = max(self.threshold, int(stealth_threshold))
        self.cooldown_sec = float(cooldown_sec)

        self._threat_window: Dict[str, Deque[ThreatRecord]] = collections.defaultdict(
            lambda: collections.deque(maxlen=50)
        )
        self._flow_pushed_len: Dict[Tuple[str, int, str, int, str], int] = {}
        self._benign_frozen_flows: Set[Tuple[str, int, str, int, str]] = set()
        self._ip_last_alert: Dict[str, float] = {}

    def should_infer_flow(self, key: Tuple[str, int, str, int, str], tot_pkts: int) -> bool:
        """Return True if flow needs evaluation (skips frozen benign flows and unchanged packet counts)."""
        if tot_pkts < 2 or key in self._benign_frozen_flows:
            return False
        return tot_pkts != self._flow_pushed_len.get(key, 0)

    def mark_inferred(self, key: Tuple[str, int, str, int, str], tot_pkts: int, is_attack: bool) -> None:
        """Record inference packet length and freeze stable benign flows (>= 10 packets)."""
        self._flow_pushed_len[key] = tot_pkts
        if not is_attack and tot_pkts >= 10:
            self._benign_frozen_flows.add(key)

    def record_threat(
        self,
        src_ip: str,
        dst_ip: str,
        dst_port: int,
        prob: float,
        latency_ms: float,
        now: Optional[float] = None,
    ) -> Optional[AlertEvent]:
        """Record a port scan flow, apply dual-window debouncing and port deduplication."""
        t_now = now or time.time()
        record = ThreatRecord(timestamp=t_now, dst_ip=dst_ip, dst_port=dst_port, confidence=prob)
        dq = self._threat_window[src_ip]
        dq.append(record)

        # Prune records older than stealth window
        while dq and (t_now - dq[0].timestamp > self.stealth_window_sec):
            dq.popleft()

        # Cooldown check
        last_alert = self._ip_last_alert.get(src_ip, 0.0)
        if t_now - last_alert < self.cooldown_sec:
            return None

        # Burst window records (within self.window_sec)
        burst_records = [r for r in dq if (t_now - r.timestamp <= self.window_sec)]
        burst_ports = {r.dst_port for r in burst_records}
        burst_targets = {r.dst_ip for r in burst_records}

        # Anti-FP rule: Must scan at least 2 distinct ports (or 2 targets in subnet sweep)
        burst_triggered = (
            len(burst_records) >= self.threshold
            and (len(burst_ports) >= max(2, self.threshold - 1) or len(burst_targets) >= 2)
        )

        # Stealth window trigger (>= stealth_threshold distinct ports within stealth window)
        stealth_ports = {r.dst_port for r in dq}
        stealth_triggered = len(stealth_ports) >= self.stealth_threshold

        if burst_triggered or stealth_triggered:
            active_records = burst_records if burst_triggered else list(dq)
            ports = [r.dst_port for r in active_records]
            all_targets = sorted(list({r.dst_ip for r in active_records}))
            avg_conf = sum(r.confidence for r in active_records) / len(active_records)

            self._ip_last_alert[src_ip] = t_now
            dq.clear()

            return AlertEvent(
                timestamp=t_now,
                src_ip=src_ip,
                dst_ip=all_targets[0] if all_targets else dst_ip,
                ports=ports,
                flow_count=len(active_records),
                confidence=avg_conf,
                latency_ms=latency_ms,
                target_ips=all_targets,
            )
        return None

    def cleanup(self, active_flow_keys: Set[Tuple[str, int, str, int, str]], now: Optional[float] = None) -> None:
        """Purge tracking data for expired flows and bound IP cache to prevent memory leaks."""
        t_now = now or time.time()

        # Remove dead keys from pushed len and benign frozen set
        for k in list(self._flow_pushed_len.keys()):
            if k not in active_flow_keys:
                del self._flow_pushed_len[k]
        self._benign_frozen_flows.intersection_update(active_flow_keys)

        # Prune empty or expired threat windows
        for ip, dq in list(self._threat_window.items()):
            while dq and (t_now - dq[0].timestamp > self.stealth_window_sec):
                dq.popleft()
            if not dq:
                del self._threat_window[ip]

        # Bound alert history to 500 IPs
        if len(self._ip_last_alert) > 500:
            cutoff = t_now - 3600.0
            for ip, t in list(self._ip_last_alert.items()):
                if t < cutoff:
                    del self._ip_last_alert[ip]
