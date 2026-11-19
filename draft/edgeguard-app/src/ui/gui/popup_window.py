"""Modern Pop-up Utility Window for EdgeGuard NIDS (CE340 - UIT Team 06).
Frameless 340x460px dialog with notch arrow anchored to macOS tray and radar centerpiece.
"""

import threading, time
from pathlib import Path
from typing import Callable, Optional
from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtGui import QBrush, QColor, QIcon, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from .radar_widget import RadarWidget
from .theme import get_colors, get_stylesheet, is_system_dark_mode


class PopupWindow(QWidget):
    """EdgeGuard NIDS 340x460 pop-up utility with notch arrow anchored to macOS tray."""

    def __init__(self, firewall: Optional[FirewallBlocker] = None,
                 on_open_forensics: Optional[Callable[[], None]] = None,
                 on_open_settings: Optional[Callable[[], None]] = None,
                 is_dark: Optional[bool] = None, on_toggle_guard: Optional[Callable[[bool], None]] = None):
        super().__init__()
        self.firewall = firewall or FirewallBlocker(dry_run=True)
        self.on_open_forensics, self.on_open_settings, self.on_toggle_guard = on_open_forensics, on_open_settings, on_toggle_guard
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self._security_state, self._guard_active = SecurityState.SECURE, True
        self.current_threat_ip, self._last_alert_event, self.start_time = None, None, time.time()
        self.assets_dir, self._settings_win = Path(__file__).resolve().parents[3] / "assets", None
        self.setFixedSize(340, 460)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self._build_ui(); self._apply_theme()

    @property
    def is_dark(self) -> bool: return self._is_dark

    @is_dark.setter
    def is_dark(self, val: bool) -> None:
        self._is_dark, self._theme_locked = val, True; self._apply_theme()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if not getattr(self, "_theme_locked", False): self._is_dark = is_system_dark_mode()
        self._apply_theme()

    def paintEvent(self, event) -> None:
        """Render upward notch arrow and rounded body anchored to macOS Menu Bar."""
        painter = QPainter(self); painter.setRenderHint(QPainter.Antialiasing, True)
        colors = get_colors(self.is_dark)
        w, h, arrow_w, arrow_h = self.width(), self.height(), 18, 9
        arrow_x = (w - arrow_w) / 2
        path, arrow = QPainterPath(), QPainterPath()
        path.addRoundedRect(1, arrow_h, w - 2, h - arrow_h - 1, 16, 16)
        arrow.moveTo(arrow_x, arrow_h); arrow.lineTo(w / 2, 1); arrow.lineTo(arrow_x + arrow_w, arrow_h); arrow.closeSubpath()
        bubble = path.united(arrow)
        painter.fillPath(bubble, QBrush(QColor(colors.bg))); painter.strokePath(bubble, QPen(QColor(colors.border), 1))

    def _build_ui(self) -> None:
        main_layout = QVBoxLayout(self); main_layout.setContentsMargins(0, 0, 0, 0); main_layout.setSpacing(0)
        self.frame = QFrame(self); self.frame.setObjectName("popupFrame")
        frame_layout = QVBoxLayout(self.frame); frame_layout.setContentsMargins(18, 18, 18, 14); frame_layout.setSpacing(8)

        # 1. Header Bar: Logo + Forensics/Settings/Close buttons
        header, title_box = QHBoxLayout(), QVBoxLayout(); title_box.setSpacing(1)
        self.lbl_title = QLabel("EdgeGuard NIDS", self.frame); self.lbl_title.setObjectName("titleLabel"); self.lbl_title.setStyleSheet("font-size: 16px; font-weight: 700;")
        self.lbl_sub = QLabel("Lá Chắn Wi-Fi Công Cộng", self.frame); self.lbl_sub.setObjectName("subtitleLabel"); self.lbl_sub.setStyleSheet("font-size: 11px;")
        title_box.addWidget(self.lbl_title); title_box.addWidget(self.lbl_sub); header.addLayout(title_box); header.addStretch()

        self.btn_forensics, self.btn_settings, self.btn_close = QPushButton(self.frame), QPushButton(self.frame), QPushButton(self.frame)
        for btn, tip in ((self.btn_forensics, "Mở Nhật Ký Điều Tra (Forensics)"), (self.btn_settings, "Cài Đặt Hệ Thống"), (self.btn_close, "Đóng")):
            btn.setObjectName("iconBtn"); btn.setToolTip(tip); btn.setFixedSize(28, 28); btn.setIconSize(QSize(16, 16)); header.addWidget(btn)
        if self.on_open_forensics: self.btn_forensics.clicked.connect(self.on_open_forensics)
        self.btn_settings.clicked.connect(self.open_settings); self.btn_close.clicked.connect(self.hide); frame_layout.addLayout(header)

        # 2. Hero Centerpiece: Radar + Status + Tagline + Guard Button
        hero_box = QVBoxLayout(); hero_box.setAlignment(Qt.AlignCenter); hero_box.setSpacing(6)
        self.radar = RadarWidget(self.frame, size=130)
        self.lbl_status = QLabel("MẠNG AN TOÀN", self.frame); self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_tagline = QLabel("Lá chắn Wi-Fi công cộng đang hoạt động.", self.frame); self.lbl_tagline.setAlignment(Qt.AlignCenter); self.lbl_tagline.setObjectName("subtitleLabel")
        self.btn_guard = QPushButton("Tạm Dừng Bảo Vệ", self.frame); self.btn_guard.setFixedHeight(32); self.btn_guard.clicked.connect(self.toggle_guard)
        for w in (self.radar, self.lbl_status, self.lbl_tagline, self.btn_guard): hero_box.addWidget(w, alignment=Qt.AlignCenter)
        frame_layout.addLayout(hero_box)

        # 3. Threat Card (Alert only)
        self.threat_card = QFrame(self.frame); self.threat_card.setObjectName("threatCard")
        t_layout = QVBoxLayout(self.threat_card); t_layout.setContentsMargins(10, 8, 10, 8); t_layout.setSpacing(6)
        self.lbl_threat_info = QLabel("Không phát hiện nguy cơ xâm nhập.", self.threat_card); self.lbl_threat_info.setWordWrap(True); self.lbl_threat_info.setAlignment(Qt.AlignCenter)
        self.btn_block = QPushButton("Chặn IP Ngay", self.threat_card); self.btn_block.setObjectName("dangerButton"); self.btn_block.setVisible(False); self.btn_block.clicked.connect(self._on_block_clicked)
        t_layout.addWidget(self.lbl_threat_info); t_layout.addWidget(self.btn_block); self.threat_card.setVisible(False)
        frame_layout.addWidget(self.threat_card); frame_layout.addStretch()

        # 4. Minimalist Telemetry Row
        self.telemetry_card = QFrame(self.frame); self.telemetry_card.setObjectName("telemetryCard")
        row_layout = QHBoxLayout(self.telemetry_card); row_layout.setContentsMargins(12, 8, 12, 8); row_layout.setSpacing(8)
        self.lbl_pkts, self.lbl_flows, self.lbl_ram = QLabel("0 gói/s", self.telemetry_card), QLabel("0 luồng", self.telemetry_card), QLabel("+0.0 MB ΔRAM", self.telemetry_card)
        sep1, sep2 = QLabel("•", self.telemetry_card), QLabel("•", self.telemetry_card)
        for w in (self.lbl_pkts, self.lbl_flows, self.lbl_ram): w.setAlignment(Qt.AlignCenter); w.setStyleSheet("font-weight: 600; font-size: 12px;")
        for s in (sep1, sep2): s.setAlignment(Qt.AlignCenter); s.setObjectName("subtitleLabel"); s.setStyleSheet("font-weight: 700; font-size: 12px;")
        for item in (self.lbl_pkts, sep1, self.lbl_flows, sep2, self.lbl_ram): row_layout.addWidget(item)
        frame_layout.addWidget(self.telemetry_card)

        # 5. Footer
        self.lbl_uptime = QLabel("Thời gian bảo vệ: 00:00:00", self.frame); self.lbl_uptime.setObjectName("subtitleLabel"); self.lbl_uptime.setAlignment(Qt.AlignCenter)
        frame_layout.addWidget(self.lbl_uptime); main_layout.addWidget(self.frame)

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        suffix = "_dark" if self.is_dark else ""
        self.btn_forensics.setIcon(QIcon(str(self.assets_dir / f"icon_forensics{suffix}.svg")))
        self.btn_settings.setIcon(QIcon(str(self.assets_dir / f"icon_settings{suffix}.svg")))
        self.btn_close.setIcon(QIcon(str(self.assets_dir / f"icon_close{suffix}.svg")))
        self._update_guard_ui()
        if self._guard_active: self.update_security_state(self._security_state, self._last_alert_event)

    def toggle_theme(self) -> None: self.is_dark = not self.is_dark

    def open_settings(self) -> None:
        if self.on_open_settings: self.on_open_settings()
        else:
            from .settings_window import SettingsWindow
            if not self._settings_win: self._settings_win = SettingsWindow(self, is_dark=self.is_dark)
            self._settings_win.show(); self._settings_win.raise_(); self._settings_win.activateWindow()

    def _update_guard_ui(self) -> None:
        suffix = "_dark" if self.is_dark else ""
        icon = f"icon_pause{suffix}.svg" if self._guard_active else "icon_shield.svg"
        text = "Tạm Dừng Bảo Vệ" if self._guard_active else "Bật Bảo Vệ Ngay"
        obj = "guardActiveBtn" if self._guard_active else "guardPausedBtn"
        self.btn_guard.setObjectName(obj); self.btn_guard.setText(text)
        self.btn_guard.setIcon(QIcon(str(self.assets_dir / icon)))
        self.btn_guard.setIconSize(QSize(14, 14))
        self.btn_guard.style().unpolish(self.btn_guard); self.btn_guard.style().polish(self.btn_guard)

    def _format_uptime(self) -> str:
        if not self._guard_active: return "Thời gian bảo vệ: Đã tạm dừng"
        e = int(time.time() - getattr(self, "start_time", time.time()))
        return f"Thời gian bảo vệ: {e // 3600:02d}:{(e % 3600) // 60:02d}:{e % 60:02d}"

    def toggle_guard(self) -> None:
        self._guard_active = not self._guard_active
        self.radar.set_active(self._guard_active)
        colors = get_colors(self.is_dark)
        if not self._guard_active:
            self.lbl_status.setText("ĐÃ TẠM DỪNG BẢO VỆ")
            self.lbl_status.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {colors.text_secondary};")
            self.lbl_tagline.setText("Lá chắn Wi-Fi công cộng đã tạm dừng.")
        else:
            self.update_security_state(self._security_state, self._last_alert_event)
        self.lbl_uptime.setText(self._format_uptime()); self._update_guard_ui()
        if self.on_toggle_guard: self.on_toggle_guard(self._guard_active)

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, **kwargs) -> None:
        self.lbl_uptime.setText(self._format_uptime())
        self.lbl_pkts.setText(f"{int(pps)} gói/s"); self.lbl_flows.setText(f"{flows} luồng")
        if "ram_mb" in kwargs:
            self.lbl_ram.setText(f"{kwargs['ram_mb']:.1f} MB RAM"); return
        self.lbl_ram.setText(f"+{ram_delta_mb:.1f} MB ΔRAM")
        sla_tag = "ĐẠT" if ram_delta_mb <= 10.0 else "VƯỢT MỨC"
        self.lbl_ram.setToolTip(f"Delta RAM NIDS: {ram_delta_mb:.2f} MB (SLA ≤ 10.0 MB: {sla_tag})\nTổng RSS: {ram_total_mb:.1f} MB")

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        self._security_state, colors = state, get_colors(self.is_dark)
        if not self._guard_active: return
        self.radar.set_security_state(state)
        if state == SecurityState.SECURE:
            self.lbl_status.setText("MẠNG AN TOÀN")
            self.lbl_status.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {colors.secure};")
            self.lbl_tagline.setText("Lá chắn Wi-Fi công cộng đang hoạt động."); self.lbl_threat_info.setText("Không phát hiện nguy cơ xâm nhập.")
            self.threat_card.setVisible(False); self.btn_block.setVisible(False); self.current_threat_ip, self._last_alert_event = None, None
        elif state == SecurityState.MONITORING:
            self.lbl_status.setText("ĐANG GIÁM SÁT LUỒNG")
            self.lbl_status.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {colors.monitoring};")
            self.lbl_tagline.setText("Đang phân tích lưu lượng và rà quét..."); self.lbl_threat_info.setText("Đang phân tích lưu lượng và rà quét...")
            self.threat_card.setVisible(False); self.btn_block.setVisible(False); self._last_alert_event = None
        elif state == SecurityState.ALERT:
            if event is not None: self._last_alert_event = event
            ev = event or self._last_alert_event
            self.lbl_status.setText("CẢNH BÁO XÂM NHẬP!")
            self.lbl_status.setStyleSheet(f"font-size: 20px; font-weight: 800; color: {colors.alert};")
            self.lbl_tagline.setText("Phát hiện hành vi quét cổng nguy hiểm!"); self.threat_card.setVisible(True); self.btn_block.setVisible(True)
            if ev:
                self.current_threat_ip = ev.src_ip; self.lbl_threat_info.setText(f"Phát hiện quét cổng từ IP: {ev.src_ip}")
                blocked = self.firewall.is_blocked(ev.src_ip)
                self.btn_block.setText("Đã Cô Lập IP (Chặn)" if blocked else "Chặn IP Ngay"); self.btn_block.setEnabled(not blocked)

    def _on_block_clicked(self) -> None:
        if not self.current_threat_ip: return
        ip = self.current_threat_ip
        if self.firewall.dry_run:
            if self.firewall.block_ip(ip): self.btn_block.setText("Đã Cô Lập IP (Chặn)"); self.btn_block.setEnabled(False)
            return
        self.btn_block.setEnabled(False); self.btn_block.setText("Đang Chặn...")
        def _worker():
            if self.firewall.block_ip(ip): QTimer.singleShot(0, lambda: (self.btn_block.setText("Đã Cô Lập IP (Chặn)"), self.btn_block.setEnabled(False)))
        threading.Thread(target=_worker, daemon=True).start()
