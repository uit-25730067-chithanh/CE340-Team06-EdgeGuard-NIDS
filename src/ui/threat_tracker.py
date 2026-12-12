"""EdgeGuard NIDS - Threat Tracker & Flow Debounce State Engine.
CE340: Đặng Chí Thanh (25730067) - Phase 06
"""

from collections import defaultdict, deque
from typing import Any, Deque, Dict, List, Optional, Set, Tuple

FlowKey = Tuple[str, int, str, int, str]


class AlertResult(tuple):
    targets: List[str]

    def __new__(cls, triggered: bool, ports: List[int], confidence: float, targets: Optional[List[str]] = None):
        obj = super().__new__(cls, (triggered, ports, confidence))
        obj.targets = targets or []
        return obj

    @property
    def triggered(self) -> bool:
        return bool(self[0])

    @property
    def ports(self) -> List[int]:
        return self[1]

    @property
    def confidence(self) -> float:
        return float(self[2])

    @property
    def is_portscan(self) -> bool:
        return len(set(self.ports)) >= 2

    @property
    def is_targeted(self) -> bool:
        return len(set(self.ports)) == 1


class ThreatTracker:
    """Manages threat sliding windows, port deduplication, and multi-pattern threat tracking."""

    def __init__(
        self,
        window_sec: float = 3.0,
        syn_alert_threshold: int = 3,
        window_timeout_sec: Optional[float] = None,
    ) -> None:
        self.window_sec = float(window_timeout_sec if window_timeout_sec is not None else window_sec)
        self.threshold = int(syn_alert_threshold)
        self._threat_window: Dict[str, Deque[Tuple[float, int, float, str, Any]]] = defaultdict(
            lambda: deque(maxlen=50)
        )
        self._flow_pushed_len: Dict[FlowKey, int] = {}
        self._ip_last_alert: Dict[str, float] = {}
        self._total_threats_count: int = 0

    @property
    def total_threats(self) -> int:
        """Return cumulative count of detected threats."""
        return self._total_threats_count

    @property
    def active_threats(self) -> List[Tuple[str, int]]:
        """Return list of active (src_ip, dst_port) entries in current sliding window."""
        res = []
        for ip, dq in self._threat_window.items():
            for entry in dq:
                res.append((ip, entry[1]))
        return res

    def record_threat(
        self, now: float, src_ip: str, dst_port: int, prob: float, dst_ip: str = "", flow_id: Any = None
    ) -> None:
        """Append detected attack flow to the threat sliding window of source IP."""
        dq = self._threat_window[src_ip]
        fid = flow_id if flow_id is not None else (dst_port, dst_ip)
        dq.append((now, dst_port, prob, dst_ip, fid))
        self._total_threats_count += 1
        while dq and (now - dq[0][0] > self.window_sec):
            dq.popleft()

    def check_alert_condition(
        self, src_ip: str, threshold: int, cooldown_sec: float, now: float
    ) -> AlertResult:
        """Verify alert trigger for PortScan, Subnet Sweep, and Targeted Floods/Brute-force."""
        dq = self._threat_window[src_ip]
        while dq and (now - dq[0][0] > self.window_sec):
            dq.popleft()

        last_alert = self._ip_last_alert.get(src_ip, 0.0)
        if now - last_alert < cooldown_sec:
            return AlertResult(False, [], 0.0)

        effective_threshold = max(2, threshold)
        distinct_flows = {entry[4] for entry in dq}
        distinct_ports = {entry[1] for entry in dq}
        distinct_targets = {entry[3] for entry in dq if entry[3]}
        total_hits = len(dq)

        is_portscan = len(distinct_ports) >= 2 and len(distinct_flows) >= effective_threshold
        is_subnet_sweep = len(distinct_targets) >= 2 and len(distinct_flows) >= effective_threshold
        is_targeted_flood = len(distinct_ports) == 1 and (len(distinct_flows) >= effective_threshold or total_hits >= 15)

        if is_portscan or is_subnet_sweep or is_targeted_flood:
            ports = sorted(list(distinct_ports))
            targets = [entry[3] for entry in dq if entry[3]]
            avg_conf = sum(entry[2] for entry in dq) / len(dq)
            self._ip_last_alert[src_ip] = now
            res_targets = sorted(list(set(targets))) if targets else []
            dq.clear()
            return AlertResult(True, ports, avg_conf, targets=res_targets)
        return AlertResult(False, [], 0.0)

    def evaluate_state(self, now: Optional[float] = None) -> str:
        """Evaluate coarse security status from threat window (SECURE, MONITORING, ALERT)."""
        import time
        from .state import SecurityState
        t = now or time.time()
        for ip, dq in list(self._threat_window.items()):
            while dq and (t - dq[0][0] > self.window_sec):
                dq.popleft()
            if len(dq) >= self.threshold:
                return SecurityState.ALERT
            if len(dq) > 0:
                return SecurityState.MONITORING
        return SecurityState.SECURE

    def cleanup_expired(self, active_keys: Set[FlowKey], now: float, max_age_sec: float = 60.0) -> None:
        """Purge tracking data for terminated flows and stale alert records."""
        for k in list(self._flow_pushed_len.keys()):
            if k not in active_keys:
                del self._flow_pushed_len[k]

        for ip in list(self._ip_last_alert.keys()):
            if now - self._ip_last_alert[ip] > max_age_sec:
                del self._ip_last_alert[ip]

        for ip, dq in list(self._threat_window.items()):
            while dq and (now - dq[0][0] > self.window_sec):
                dq.popleft()
            if not dq:
                del self._threat_window[ip]

    def reset_ip(self, src_ip: str) -> None:
        """Reset threat records and alert cooldown for a specific IP."""
        self._threat_window.pop(src_ip, None)
        self._ip_last_alert.pop(src_ip, None)

    def clear(self) -> None:
        """Clear all active threat windows, tracked lengths, and alert history."""
        self._threat_window.clear()
        self._flow_pushed_len.clear()
        self._ip_last_alert.clear()
        self._total_threats_count = 0
