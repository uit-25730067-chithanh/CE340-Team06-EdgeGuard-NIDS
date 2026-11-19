"""Modern Pop-up Utility Window for EdgeGuard NIDS.

Provides frameless 340x460px pop-up dialog with radar status hero,
live telemetry metrics, and one-click firewall isolation card.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import time
from pathlib import Path
from typing import Callable, Optional
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget
)

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from .radar_widget import RadarWidget
from .theme import get_colors, get_stylesheet, is_system_dark_mode


class PopupWindow(QWidget):
    """Frameless 340x460 pop-up utility anchored to system tray."""

    def __init__(self, firewall: Optional[FirewallBlocker] = None, on_open_forensics: Optional[Callable[[], None]] = None, is_dark: Optional[bool] = None):
        super().__init__()
        self.firewall = firewall or FirewallBlocker(dry_run=True)
        self.on_open_forensics = on_open_forensics
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.current_threat_ip, self.start_time = None, time.time()
        self.assets_dir = Path(__file__).resolve().parents[3] / "assets"
        self.setFixedSize(340, 460)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self._build_ui()
        self._apply_theme()

    @property
    def is_dark(self) -> bool: return self._is_dark

    @is_dark.setter
    def is_dark(self, val: bool) -> None:
        self._is_dark, self._theme_locked = val, True

    def showEvent(self, event) -> None:
        """Auto-sync theme with OS mode upon display."""
        super().showEvent(event)
        if not getattr(self, "_theme_locked", False): self._is_dark = is_system_dark_mode()
        self._apply_theme()

    def _set_status_dot(self, icon_name: str) -> None:
        """Render status indicator dot SVG into 16x16 pixmap."""
        self.lbl_status_icon.setPixmap(QPixmap(str(self.assets_dir / icon_name)).scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def _build_ui(self) -> None:
        """Construct widget hierarchy and layouts in Vietnamese."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(4, 4, 4, 4)

        self.frame = QFrame(self)
        self.frame.setObjectName("popupFrame")
        frame_layout = QVBoxLayout(self.frame)
        frame_layout.setContentsMargins(14, 14, 14, 14)
        frame_layout.setSpacing(10)

        # 1. Header Bar
        header, title_box = QHBoxLayout(), QVBoxLayout()
        self.lbl_title, self.lbl_sub = QLabel("EdgeGuard NIDS", self.frame), QLabel("Lá Chắn Wi-Fi Công Cộng (CE340)", self.frame)
        self.lbl_title.setObjectName("titleLabel"); self.lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(self.lbl_title); title_box.addWidget(self.lbl_sub)
        header.addLayout(title_box); header.addStretch()

        self.btn_forensics, self.btn_close = QPushButton(self.frame), QPushButton(self.frame)
        self.btn_forensics.setIconSize(QSize(16, 16)); self.btn_close.setIconSize(QSize(14, 14))
        for btn, tip in ((self.btn_forensics, "Mở Nhật Ký Điều Tra (Forensics)"), (self.btn_close, "Đóng")):
            btn.setObjectName("iconBtn"); btn.setToolTip(tip); btn.setFixedSize(28, 28); header.addWidget(btn)
        if self.on_open_forensics: self.btn_forensics.clicked.connect(self.on_open_forensics)
        self.btn_close.clicked.connect(self.hide)
        frame_layout.addLayout(header)

        # 2. Radar Hero
        radar_box, status_box = QVBoxLayout(), QHBoxLayout()
        radar_box.setAlignment(Qt.AlignCenter); status_box.setAlignment(Qt.AlignCenter); status_box.setSpacing(6)
        self.radar = RadarWidget(self.frame)
        self.lbl_status_icon = QLabel(self.frame); self.lbl_status_icon.setFixedSize(16, 16)
        self.lbl_status = QLabel("MẠNG AN TOÀN", self.frame)
        self.lbl_status.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        self.lbl_status.setStyleSheet("font-weight: 700; font-size: 13px; color: #10B981;")
        self._set_status_dot("icon_dot_secure.svg")
        status_box.addWidget(self.lbl_status_icon); status_box.addWidget(self.lbl_status)
        radar_box.addWidget(self.radar, alignment=Qt.AlignCenter); radar_box.addLayout(status_box)
        frame_layout.addLayout(radar_box)

        # 3. Telemetry Mini-bar
        self.telemetry_card = QFrame(self.frame)
        self.telemetry_card.setObjectName("telemetryCard")
        t_layout = QHBoxLayout(self.telemetry_card)
        t_layout.setContentsMargins(8, 8, 8, 8)
        self.lbl_pkts, self.lbl_flows, self.lbl_ram = QLabel("0 gói/s\nTốc Độ", self.telemetry_card), QLabel("0\nLuồng", self.telemetry_card), QLabel("+0.0 MB\nΔRAM", self.telemetry_card)
        for lbl in (self.lbl_pkts, self.lbl_flows, self.lbl_ram): lbl.setAlignment(Qt.AlignCenter); t_layout.addWidget(lbl)
        frame_layout.addWidget(self.telemetry_card)

        # 4. Live Threat Card
        self.threat_card = QFrame(self.frame)
        self.threat_card.setObjectName("threatCard")
        threat_layout = QVBoxLayout(self.threat_card)
        threat_layout.setContentsMargins(8, 8, 8, 8)
        self.lbl_threat_info = QLabel("Không phát hiện nguy cơ xâm nhập.", self.threat_card)
        self.lbl_threat_info.setWordWrap(True)
        self.btn_block = QPushButton("Chặn IP Ngay", self.threat_card)
        self.btn_block.setObjectName("dangerButton"); self.btn_block.setVisible(False)
        self.btn_block.clicked.connect(self._on_block_clicked)
        threat_layout.addWidget(self.lbl_threat_info); threat_layout.addWidget(self.btn_block)
        frame_layout.addWidget(self.threat_card)

        # 5. Footer
        footer = QHBoxLayout()
        self.lbl_uptime = QLabel("Thời gian chạy: 00:00:00", self.frame)
        self.lbl_guard_mode = QLabel("Đang Bảo Vệ", self.frame)
        for lbl in (self.lbl_uptime, self.lbl_guard_mode): lbl.setObjectName("subtitleLabel")
        footer.addWidget(self.lbl_uptime); footer.addStretch(); footer.addWidget(self.lbl_guard_mode)
        frame_layout.addLayout(footer)
        main_layout.addWidget(self.frame)

    def _apply_theme(self) -> None:
        """Apply active stylesheet tokens."""
        self.setStyleSheet(get_stylesheet(self.is_dark))
        if hasattr(self, "btn_forensics") and hasattr(self, "btn_close"):
            suffix = "_dark" if self.is_dark else ""
            self.btn_forensics.setIcon(QIcon(str(self.assets_dir / f"icon_forensics{suffix}.svg")))
            self.btn_close.setIcon(QIcon(str(self.assets_dir / f"icon_close{suffix}.svg")))
        for w in [self] + self.findChildren(QWidget):
            self.style().unpolish(w); self.style().polish(w)

    def toggle_theme(self) -> None:
        """Switch between Light and Dark mode for testing/override."""
        self.is_dark = not self.is_dark
        self._apply_theme()

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, **kwargs) -> None:
        """Refresh hardware and network telemetry numbers with SLA metrics."""
        elapsed = int(time.time() - getattr(self, "start_time", time.time()))
        self.lbl_uptime.setText(f"Thời gian chạy: {elapsed // 3600:02d}:{(elapsed % 3600) // 60:02d}:{elapsed % 60:02d}")
        self.lbl_pkts.setText(f"{int(pps)} gói/s\nTốc Độ")
        self.lbl_flows.setText(f"{flows}\nLuồng")
        if "ram_mb" in kwargs:
            self.lbl_ram.setText(f"{kwargs['ram_mb']:.1f} MB\nRAM")
            return
        self.lbl_ram.setText(f"+{ram_delta_mb:.1f} MB\nΔRAM")
        sla_tag = "ĐẠT" if ram_delta_mb <= 10.0 else "VƯỢT MỨC"
        self.lbl_ram.setToolTip(f"Delta RAM NIDS: {ram_delta_mb:.2f} MB (SLA ≤ 10.0 MB: {sla_tag})\nTổng RSS: {ram_total_mb:.1f} MB")

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        """Update status hero and threat card based on security state."""
        self.radar.set_security_state(state)
        colors = get_colors(self.is_dark)

        if state == SecurityState.SECURE:
            self.lbl_status.setText("MẠNG AN TOÀN")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.secure};")
            self._set_status_dot("icon_dot_secure.svg")
            self.lbl_threat_info.setText("Không phát hiện nguy cơ xâm nhập.")
            self.btn_block.setVisible(False)
            self.current_threat_ip = None
        elif state == SecurityState.MONITORING:
            self.lbl_status.setText("ĐANG GIÁM SÁT LUỒNG")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.monitoring};")
            self._set_status_dot("icon_dot_monitoring.svg")
            self.lbl_threat_info.setText("Đang phân tích lưu lượng và rà quét cổng...")
            self.btn_block.setVisible(False)
        elif state == SecurityState.ALERT:
            self.lbl_status.setText("CẢNH BÁO XÂM NHẬP!")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.alert};")
            self._set_status_dot("icon_dot_alert.svg")
            if event:
                self.current_threat_ip = event.src_ip
                self.lbl_threat_info.setText(f"Phát hiện quét cổng từ IP: {event.src_ip}")
                is_blocked = self.firewall.is_blocked(event.src_ip)
                self.btn_block.setVisible(True)
                self.btn_block.setEnabled(not is_blocked)
                self.btn_block.setText("Đã Cô Lập IP (Chặn)" if is_blocked else "Chặn IP Ngay")

    def _on_block_clicked(self) -> None:
        """Execute firewall isolation for current detected attacker IP."""
        if self.current_threat_ip and self.firewall.block_ip(self.current_threat_ip):
            self.btn_block.setText("Đã Cô Lập IP (Chặn)")
            self.btn_block.setEnabled(False)
