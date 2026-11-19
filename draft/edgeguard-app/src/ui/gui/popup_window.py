"""Modern Pop-up Utility Window for EdgeGuard NIDS.

Provides frameless 340x460px pop-up dialog with radar status hero,
live telemetry metrics, and one-click firewall isolation card.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import time
from typing import Callable, Optional
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget
)

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from .radar_widget import RadarWidget
from .theme import get_colors, get_stylesheet, is_system_dark_mode


class PopupWindow(QWidget):
    """Frameless 340x460 pop-up utility anchored to system tray."""

    def __init__(self, firewall: Optional[FirewallBlocker] = None, on_open_forensics: Optional[Callable[[], None]] = None):
        super().__init__()
        self.firewall = firewall or FirewallBlocker(dry_run=True)
        self.on_open_forensics = on_open_forensics
        self.is_dark = is_system_dark_mode()
        self.current_threat_ip: Optional[str] = None
        self.start_time = time.time()

        self.setFixedSize(340, 460)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self._build_ui()
        self._apply_theme()

    def showEvent(self, event) -> None:
        """Auto-sync theme with OS mode upon display."""
        super().showEvent(event)
        self.is_dark = is_system_dark_mode()
        self._apply_theme()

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
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        self.lbl_title = QLabel("EdgeGuard NIDS", self.frame)
        self.lbl_title.setObjectName("titleLabel")
        self.lbl_sub = QLabel("Lá Chắn Wi-Fi Công Cộng (CE340)", self.frame)
        self.lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(self.lbl_title)
        title_box.addWidget(self.lbl_sub)
        header.addLayout(title_box)
        header.addStretch()

        self.btn_forensics = QPushButton("📊", self.frame)
        self.btn_close = QPushButton("✕", self.frame)
        for btn, tip in ((self.btn_forensics, "Mở Nhật Ký Điều Tra (Forensics)"), (self.btn_close, "Đóng")):
            btn.setObjectName("iconBtn")
            btn.setToolTip(tip)
            btn.setFixedSize(28, 28)
            header.addWidget(btn)
        if self.on_open_forensics:
            self.btn_forensics.clicked.connect(self.on_open_forensics)
        self.btn_close.clicked.connect(self.hide)
        frame_layout.addLayout(header)

        # 2. Radar Hero
        radar_box = QVBoxLayout()
        radar_box.setAlignment(Qt.AlignCenter)
        self.radar = RadarWidget(self.frame)
        self.lbl_status = QLabel("🟢 MẠNG AN TOÀN", self.frame)
        self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_status.setStyleSheet("font-weight: 700; font-size: 13px; color: #10B981;")
        radar_box.addWidget(self.radar, alignment=Qt.AlignCenter)
        radar_box.addWidget(self.lbl_status)
        frame_layout.addLayout(radar_box)

        # 3. Telemetry Mini-bar
        self.telemetry_card = QFrame(self.frame)
        self.telemetry_card.setObjectName("telemetryCard")
        t_layout = QHBoxLayout(self.telemetry_card)
        t_layout.setContentsMargins(8, 8, 8, 8)
        self.lbl_pkts = QLabel("0 gói/s\nTốc Độ", self.telemetry_card)
        self.lbl_flows = QLabel("0\nLuồng", self.telemetry_card)
        self.lbl_ram = QLabel("+0.0 MB\nΔRAM", self.telemetry_card)
        for lbl in (self.lbl_pkts, self.lbl_flows, self.lbl_ram):
            lbl.setAlignment(Qt.AlignCenter)
            t_layout.addWidget(lbl)
        frame_layout.addWidget(self.telemetry_card)

        # 4. Live Threat Card
        self.threat_card = QFrame(self.frame)
        self.threat_card.setObjectName("threatCard")
        threat_layout = QVBoxLayout(self.threat_card)
        threat_layout.setContentsMargins(8, 8, 8, 8)
        self.lbl_threat_info = QLabel("Không phát hiện nguy cơ xâm nhập.", self.threat_card)
        self.lbl_threat_info.setWordWrap(True)
        self.btn_block = QPushButton("Chặn IP Ngay", self.threat_card)
        self.btn_block.setObjectName("dangerButton")
        self.btn_block.setVisible(False)
        self.btn_block.clicked.connect(self._on_block_clicked)
        threat_layout.addWidget(self.lbl_threat_info)
        threat_layout.addWidget(self.btn_block)
        frame_layout.addWidget(self.threat_card)

        # 5. Footer
        footer = QHBoxLayout()
        self.lbl_uptime = QLabel("Thời gian chạy: 00:00:00", self.frame)
        self.lbl_guard_mode = QLabel("Đang Bảo Vệ", self.frame)
        for lbl in (self.lbl_uptime, self.lbl_guard_mode):
            lbl.setObjectName("subtitleLabel")
        footer.addWidget(self.lbl_uptime)
        footer.addStretch()
        footer.addWidget(self.lbl_guard_mode)
        frame_layout.addLayout(footer)
        main_layout.addWidget(self.frame)

    def _apply_theme(self) -> None:
        """Apply active stylesheet tokens."""
        self.setStyleSheet(get_stylesheet(self.is_dark))
        for w in [self] + self.findChildren(QWidget):
            self.style().unpolish(w)
            self.style().polish(w)

    def toggle_theme(self) -> None:
        """Switch between Light and Dark mode for testing/override."""
        self.is_dark = not self.is_dark
        self._apply_theme()

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, **kwargs) -> None:
        """Refresh hardware and network telemetry numbers with SLA metrics."""
        elapsed = int(time.time() - getattr(self, "start_time", time.time()))
        h, m, s = elapsed // 3600, (elapsed % 3600) // 60, elapsed % 60
        self.lbl_uptime.setText(f"Thời gian chạy: {h:02d}:{m:02d}:{s:02d}")

        if "ram_mb" in kwargs:
            ram_val = kwargs["ram_mb"]
            self.lbl_pkts.setText(f"{int(pps)} gói/s\nTốc Độ")
            self.lbl_flows.setText(f"{flows}\nLuồng")
            self.lbl_ram.setText(f"{ram_val:.1f} MB\nRAM")
            return

        self.lbl_pkts.setText(f"{int(pps)} gói/s\nTốc Độ")
        self.lbl_flows.setText(f"{flows}\nLuồng")
        self.lbl_ram.setText(f"+{ram_delta_mb:.1f} MB\nΔRAM")
        sla_tag = "ĐẠT" if ram_delta_mb <= 10.0 else "VƯỢT MỨC"
        self.lbl_ram.setToolTip(
            f"Delta RAM NIDS: {ram_delta_mb:.2f} MB (SLA ≤ 10.0 MB: {sla_tag})\n"
            f"Tổng RSS tiến trình (Python + Qt): {ram_total_mb:.1f} MB"
        )

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        """Update status hero and threat card based on security state."""
        self.radar.set_security_state(state)
        colors = get_colors(self.is_dark)

        if state == SecurityState.SECURE:
            self.lbl_status.setText("🟢 MẠNG AN TOÀN")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.secure};")
            self.lbl_threat_info.setText("Không phát hiện nguy cơ xâm nhập.")
            self.btn_block.setVisible(False)
            self.current_threat_ip = None
        elif state == SecurityState.MONITORING:
            self.lbl_status.setText("🟡 ĐANG GIÁM SÁT LUỒNG")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.monitoring};")
            self.lbl_threat_info.setText("Đang phân tích lưu lượng và rà quét cổng...")
            self.btn_block.setVisible(False)
        elif state == SecurityState.ALERT and event:
            self.lbl_status.setText("🔴 CẢNH BÁO XÂM NHẬP!")
            self.lbl_status.setStyleSheet(f"font-weight: 700; font-size: 13px; color: {colors.alert};")
            self.current_threat_ip = event.src_ip
            self.lbl_threat_info.setText(f"Phát hiện quét cổng từ IP: {event.src_ip}")
            is_blocked = self.firewall.is_blocked(event.src_ip)
            self.btn_block.setVisible(True)
            self.btn_block.setEnabled(not is_blocked)
            self.btn_block.setText("Đã Cô Lập IP (Chặn)" if is_blocked else "Chặn IP Ngay")

    def _on_block_clicked(self) -> None:
        """Execute firewall isolation for current detected attacker IP."""
        if self.current_threat_ip:
            success = self.firewall.block_ip(self.current_threat_ip)
            if success:
                self.btn_block.setText("Đã Cô Lập IP (Chặn)")
                self.btn_block.setEnabled(False)
