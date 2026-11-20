"""Modern Pop-up Utility Window with Radar Animation for EdgeGuard NIDS.

Frameless 340x460px dialog with notch arrow, Mac-native blossom zoom animation,
pulsing concentric radar ripples, and multi-language (i18n) support.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import threading, time
from typing import Callable, Optional
from PySide6.QtCore import QRect, QSize, Qt, QTimer
from PySide6.QtGui import QBrush, QColor, QIcon, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from ...config import get_resource_path
from .i18n import tr
from .radar_widget import RadarWidget
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from .window_animator import run_blossom_hide, run_blossom_show


class PopupWindow(QWidget):
    """340x460 pop-up utility with notch arrow and blossom zoom animation."""

    def __init__(self, parent=None, firewall: Optional[FirewallBlocker] = None,
                 on_open_forensics=None, on_open_settings=None, on_toggle_guard=None, is_dark=None):
        super().__init__()
        self.firewall = firewall or FirewallBlocker(dry_run=True)
        self.on_open_forensics, self.on_open_settings, self.on_toggle_guard = on_open_forensics, on_open_settings, on_toggle_guard
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self._security_state, self._guard_active = SecurityState.SECURE, True
        self.current_threat_ip, self._last_alert_event, self.start_time = None, None, time.time()
        self.assets_dir, self._anim_group = get_resource_path("assets"), None
        self.setFixedSize(340, 460)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True); self._build_ui(); self._apply_theme()

    @property
    def is_dark(self) -> bool: return self._is_dark
    @is_dark.setter
    def is_dark(self, val: bool) -> None:
        self._is_dark, self._theme_locked = val, True; self._apply_theme()
    def toggle_theme(self) -> None: self.is_dark = not self.is_dark
    @property
    def btn_gear(self): return self.btn_settings

    def paintEvent(self, event) -> None:
        painter = QPainter(self); painter.setRenderHint(QPainter.Antialiasing, True)
        colors, w, h, arrow_w, arrow_h = get_colors(self.is_dark), self.width(), self.height(), 18, 9
        path, arrow = QPainterPath(), QPainterPath()
        path.addRoundedRect(1, arrow_h, w - 2, h - arrow_h - 1, 16, 16)
        arrow.moveTo((w - arrow_w) / 2, arrow_h); arrow.lineTo(w / 2, 1); arrow.lineTo((w + arrow_w) / 2, arrow_h); arrow.closeSubpath()
        bubble = path.united(arrow)
        painter.fillPath(bubble, QBrush(QColor(colors.bg))); painter.strokePath(bubble, QPen(QColor(colors.border), 1))

    def _build_ui(self) -> None:
        main_layout = QVBoxLayout(self); main_layout.setContentsMargins(0, 0, 0, 0); main_layout.setSpacing(0)
        self.frame = QFrame(self); self.frame.setObjectName("popupFrame")
        layout = QVBoxLayout(self.frame); layout.setContentsMargins(18, 20, 18, 16); layout.setSpacing(10)

        # Header
        header = QHBoxLayout(); title_box = QVBoxLayout(); title_box.setSpacing(1)
        self.lbl_title = QLabel(tr("app_title"), self.frame); self.lbl_title.setObjectName("titleLabel")
        self.lbl_sub = QLabel(tr("app_subtitle"), self.frame); self.lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(self.lbl_title); title_box.addWidget(self.lbl_sub); header.addLayout(title_box); header.addStretch()

        self.btn_settings = QPushButton(self.frame)
        self.btn_settings.setObjectName("iconBtn"); self.btn_settings.setToolTip("Cài Đặt Hệ Thống")
        self.btn_settings.setFixedSize(28, 28); self.btn_settings.setIconSize(QSize(16, 16))
        self.btn_settings.clicked.connect(self.open_settings)
        header.addWidget(self.btn_settings); layout.addLayout(header)

        # Center Radar Hero
        hero_box = QVBoxLayout(); hero_box.setAlignment(Qt.AlignCenter); hero_box.setSpacing(8)
        self.radar = RadarWidget(self.frame, size=130)
        self.lbl_status = QLabel(tr("state_secure"), self.frame); self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_status.setStyleSheet("font-size: 19px; font-weight: 800; color: #10B981;")
        self.lbl_tagline = QLabel(tr("tagline_secure"), self.frame); self.lbl_tagline.setAlignment(Qt.AlignCenter)
        self.lbl_tagline.setStyleSheet("font-size: 12px; font-weight: 500; color: #64748B;")

        self.btn_guard = QPushButton(tr("pause_guard"), self.frame)
        self.btn_guard.setObjectName("guardActiveBtn"); self.btn_guard.setCursor(Qt.PointingHandCursor)
        self.btn_guard.clicked.connect(self.toggle_guard)

        hero_box.addWidget(self.radar, alignment=Qt.AlignCenter)
        hero_box.addWidget(self.lbl_status); hero_box.addWidget(self.lbl_tagline)
        hero_box.addWidget(self.btn_guard, alignment=Qt.AlignCenter)
        layout.addLayout(hero_box); layout.addStretch()

        # Threat Alert Banner
        self.threat_card = QFrame(self.frame); self.threat_card.setObjectName("threatCard")
        tb = QHBoxLayout(self.threat_card); tb.setContentsMargins(10, 8, 10, 8)
        self.lbl_threat_info = QLabel("PortScan detected", self.threat_card)
        self.lbl_threat_info.setStyleSheet("color: #EF4444; font-size: 11px; font-weight: 600;")
        self.btn_block = QPushButton(tr("block_now"), self.threat_card); self.btn_block.setObjectName("dangerButton")
        self.btn_block.clicked.connect(self._on_block_clicked)
        tb.addWidget(self.lbl_threat_info, stretch=1); tb.addWidget(self.btn_block)
        self.threat_card.setVisible(False); layout.addWidget(self.threat_card)

        # Telemetry Card
        self.telemetry_card = QFrame(self.frame); self.telemetry_card.setObjectName("telemetryCard")
        t_box = QHBoxLayout(self.telemetry_card); t_box.setContentsMargins(12, 10, 12, 10)
        self.lbl_pkts = QLabel(f"0 {tr('pkts_per_sec')}", self.telemetry_card)
        self.lbl_flows = QLabel(f"0 {tr('flows_unit')}", self.telemetry_card)
        self.lbl_ram = QLabel("+0.0 MB ΔRAM", self.telemetry_card)
        for lbl in (self.lbl_pkts, self.lbl_flows, self.lbl_ram):
            lbl.setAlignment(Qt.AlignCenter); lbl.setStyleSheet("font-size: 12px; font-weight: 600;"); t_box.addWidget(lbl)
        layout.addWidget(self.telemetry_card)

        # Uptime
        self.lbl_uptime = QLabel(self._format_uptime(), self.frame)
        self.lbl_uptime.setAlignment(Qt.AlignCenter); self.lbl_uptime.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_uptime); main_layout.addWidget(self.frame)

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        s = "_dark" if self.is_dark else ""
        p = self.assets_dir / f"icon_settings{s}.svg"
        p = p if p.exists() else self.assets_dir / "icon_settings.svg"
        if p.exists(): self.btn_settings.setIcon(QIcon(str(p)))
        self._update_guard_ui()

    def open_settings(self) -> None: (self.on_open_settings and self.on_open_settings())

    def _update_guard_ui(self) -> None:
        s = "_dark" if self.is_dark else ""
        icon = f"icon_pause{s}.svg" if self._guard_active else "icon_shield.svg"
        text = tr("pause_guard") if self._guard_active else tr("resume_guard")
        obj = "guardActiveBtn" if self._guard_active else "guardPausedBtn"
        self.btn_guard.setObjectName(obj); self.btn_guard.setText(text)
        p = self.assets_dir / icon
        if p.exists(): self.btn_guard.setIcon(QIcon(str(p))); self.btn_guard.setIconSize(QSize(14, 14))
        self.btn_guard.style().unpolish(self.btn_guard); self.btn_guard.style().polish(self.btn_guard)

    def _format_uptime(self) -> str:
        if not self._guard_active: return tr("uptime_paused")
        e = int(time.time() - getattr(self, "start_time", time.time()))
        return f"{tr('uptime_prefix')}{e // 3600:02d}:{(e % 3600) // 60:02d}:{e % 60:02d}"

    def toggle_guard(self) -> None:
        self._guard_active = not self._guard_active; self.radar.set_active(self._guard_active)
        colors = get_colors(self.is_dark)
        if not self._guard_active:
            self.lbl_status.setText(tr("state_paused"))
            self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.text_secondary};")
            self.lbl_tagline.setText(tr("tagline_paused"))
        else: self.update_security_state(self._security_state, self._last_alert_event)
        self.lbl_uptime.setText(self._format_uptime()); self._update_guard_ui()
        if self.on_toggle_guard: self.on_toggle_guard(self._guard_active)

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, **kwargs) -> None:
        self.lbl_uptime.setText(self._format_uptime())
        self.lbl_pkts.setText(f"{int(pps)} {tr('pkts_per_sec')}"); self.lbl_flows.setText(f"{flows} {tr('flows_unit')}")
        ram = kwargs.get("ram_mb", ram_total_mb)
        self.lbl_ram.setText(f"{ram:.1f} MB RAM" if "ram_mb" in kwargs else f"+{ram_delta_mb:.1f} MB ΔRAM")

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        self._security_state, colors = state, get_colors(self.is_dark)
        if not self._guard_active: return
        self.radar.set_security_state(state)
        if state == SecurityState.SECURE:
            self.lbl_status.setText(tr("state_secure")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.secure};")
            self.lbl_tagline.setText(tr("tagline_secure")); self.lbl_threat_info.setText(tr("no_threat"))
            self.threat_card.setVisible(False); self.btn_block.setVisible(False); self.current_threat_ip, self._last_alert_event = None, None
        elif state == SecurityState.MONITORING:
            self.lbl_status.setText(tr("state_monitoring")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.monitoring};")
            self.lbl_tagline.setText(tr("tagline_monitoring")); self.threat_card.setVisible(False); self.btn_block.setVisible(False)
        elif state == SecurityState.ALERT:
            if event: self._last_alert_event = event
            ev = event or self._last_alert_event
            self.lbl_status.setText(tr("state_alert")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.alert};")
            self.lbl_tagline.setText(tr("tagline_alert")); self.threat_card.setVisible(True); self.btn_block.setVisible(True)
            if ev:
                self.current_threat_ip = ev.src_ip; self.lbl_threat_info.setText(tr("threat_detected", ip=ev.src_ip))
                b = self.firewall.is_blocked(ev.src_ip); self.btn_block.setText(tr("blocked") if b else tr("block_now")); self.btn_block.setEnabled(not b)

    def _on_block_clicked(self) -> None:
        if not self.current_threat_ip: return
        ip = self.current_threat_ip
        if self.firewall.dry_run:
            if self.firewall.block_ip(ip): self.btn_block.setText(tr("blocked")); self.btn_block.setEnabled(False)
        else:
            self.btn_block.setEnabled(False); self.btn_block.setText(tr("blocking"))
            threading.Thread(target=lambda: self.firewall.block_ip(ip) and QTimer.singleShot(0, lambda: (self.btn_block.setText(tr("blocked")), self.btn_block.setEnabled(False))), daemon=True).start()

    def update_language(self) -> None:
        self.lbl_title.setText(tr("app_title")); self.lbl_sub.setText(tr("app_subtitle"))
        self.btn_settings.setToolTip(tr("settings_tip")); self._update_guard_ui(); self.lbl_uptime.setText(self._format_uptime())
        self.update_security_state(self._security_state, self._last_alert_event)

    def blossom_show(self, r: Optional[QRect] = None) -> None: self._anim_group = run_blossom_show(self, 340, 460, r)
    def blossom_hide(self) -> None:
        if self.isVisible(): self._anim_group = run_blossom_hide(self)
    def toggle_blossom(self, r: Optional[QRect] = None) -> None:
        if self.isVisible() and self.windowOpacity() > 0.5: self.blossom_hide()
        else: self.blossom_show(r)
