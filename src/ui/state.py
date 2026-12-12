"""EdgeGuard NIDS - Security State Machine & Alert Event Model.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List


class SecurityState(str, Enum):
    """Tri-state security state machine for on-device intrusion detection."""

    SECURE = "SECURE"
    MONITORING = "MONITORING"
    ALERT = "ALERT"

    @property
    def icon(self) -> str:
        icons = {
            SecurityState.SECURE: "🟢",
            SecurityState.MONITORING: "🟡",
            SecurityState.ALERT: "🔴",
        }
        return icons.get(self, "⚪")

    @property
    def banner_color(self) -> str:
        colors = {
            SecurityState.SECURE: "\033[92m",      # Green
            SecurityState.MONITORING: "\033[93m",  # Yellow
            SecurityState.ALERT: "\033[91m",       # Red
        }
        return colors.get(self, "\033[0m")

    @property
    def description(self) -> str:
        descs = {
            SecurityState.SECURE: "Hệ thống an toàn. Lưu lượng mạng bình thường.",
            SecurityState.MONITORING: "Đang thu thập và phân tích luồng gói tin...",
            SecurityState.ALERT: "CẢNH BÁO: Phát hiện hành vi quét cổng/xâm nhập mạng!",
        }
        return descs.get(self, "Không xác định")


@dataclass
class AlertEvent:
    """Security alert payload emitted when threshold violations occur."""

    timestamp: float
    src_ip: str
    dst_ip: str
    ports: List[int] = field(default_factory=list)
    flow_count: int = 0
    confidence: float = 0.0
    latency_ms: float = 0.0
    protocol: str = "TCP"
    target_ips: List[str] = field(default_factory=list)

    def summary(self) -> str:
        ports_str = ", ".join(str(p) for p in sorted(set(self.ports))[:8])
        if len(self.ports) > 8:
            ports_str += f", ... (+{len(self.ports) - 8} ports)"
        target_str = self.dst_ip
        if len(self.target_ips) > 1:
            target_str = f"{self.dst_ip} (+{len(self.target_ips) - 1} targets)"
        return (
            f"[ALERT] Attacker: {self.src_ip} -> Target: {target_str} | "
            f"Flows: {self.flow_count} | Ports: [{ports_str}] | "
            f"Confidence: {self.confidence * 100:.1f}% | Latency: {self.latency_ms:.3f} ms"
        )
