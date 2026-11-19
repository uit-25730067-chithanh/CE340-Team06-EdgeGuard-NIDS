"""EdgeGuard NIDS - Threat Tracker & Flow Debounce State Engine.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 06
"""

from collections import defaultdict, deque
from typing import Deque, Dict, List, Optional, Set, Tuple

FlowKey = Tuple[str, int, str, int, str]


class AlertResult(tuple):
    targets: List[str]

    def __new__(cls, triggered: bool, ports: List[int], confidence: float, targets: Optional[List[str]] = None):
        obj = super().__new__(cls, (triggered, ports, confidence))
        obj.targets = targets or []
        return obj


class ThreatTracker:
    """Manages threat sliding windows, port deduplication, and benign flow freezing."""

    def __init__(self, window_sec: float = 3.0) -> None:
        self.window_sec = float(window_sec)
        self._threat_window: Dict[str, Deque[Tuple[float, int, float, str]]] = defaultdict(
            lambda: deque(maxlen=50)
        )
        self._flow_pushed_len: Dict[FlowKey, int] = {}
        self._benign_frozen: Set[FlowKey] = set()
        self._ip_last_alert: Dict[str, float] = {}

    def is_benign_frozen(self, key: FlowKey, tot_pkts: int) -> bool:
        """Check if a benign flow is frozen to prevent redundant inference CPU burn."""
        return key in self._benign_frozen

    def mark_benign(self, key: FlowKey, tot_pkts: int) -> None:
        """Freeze benign flow once it reaches 10 packets to save inference resources."""
        if tot_pkts >= 10:
            self._benign_frozen.add(key)

    def record_threat(self, now: float, src_ip: str, dst_port: int, prob: float, dst_ip: str = "") -> None:
        """Append detected attack flow to the threat sliding window of source IP."""
        dq = self._threat_window[src_ip]
        dq.append((now, dst_port, prob, dst_ip))
        while dq and (now - dq[0][0] > self.window_sec):
            dq.popleft()

    def check_alert_condition(
        self, src_ip: str, threshold: int, cooldown_sec: float, now: float
    ) -> AlertResult:
        """Verify alert trigger: count >= threshold, distinct ports/targets >= 2, outside cooldown."""
        dq = self._threat_window[src_ip]
        while dq and (now - dq[0][0] > self.window_sec):
            dq.popleft()

        last_alert = self._ip_last_alert.get(src_ip, 0.0)
        if now - last_alert < cooldown_sec:
            return AlertResult(False, [], 0.0)

        ports = [p for _, p, _, _ in dq]
        targets = [dst for _, _, _, dst in dq if dst]
        if len(dq) >= threshold and (len(set(ports)) >= 2 or len(set(targets)) >= 2):
            avg_conf = sum(c for _, _, c, _ in dq) / len(dq)
            self._ip_last_alert[src_ip] = now
            res_targets = sorted(list(set(targets))) if targets else []
            dq.clear()
            return AlertResult(True, ports, avg_conf, targets=res_targets)
        return AlertResult(False, [], 0.0)

    def cleanup_expired(self, active_keys: Set[FlowKey], now: float, max_age_sec: float = 60.0) -> None:
        """Purge tracking data for terminated flows and stale alert records."""
        for k in list(self._flow_pushed_len.keys()):
            if k not in active_keys:
                del self._flow_pushed_len[k]
        self._benign_frozen.intersection_update(active_keys)

        for ip in list(self._ip_last_alert.keys()):
            if now - self._ip_last_alert[ip] > max_age_sec:
                del self._ip_last_alert[ip]

        for ip, dq in list(self._threat_window.items()):
            while dq and (now - dq[0][0] > self.window_sec):
                dq.popleft()
            if not dq:
                del self._threat_window[ip]
