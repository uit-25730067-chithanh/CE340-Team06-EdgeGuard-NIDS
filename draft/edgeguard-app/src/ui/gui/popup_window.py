"""Cloudflare WARP-style Popup Window for EdgeGuard NIDS.

Features a clean minimalist hero layout with large tactile toggle switch,
top-right gear dropdown menu, and subtle ambient telemetry.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import time
from typing import Callable, Optional
from PySide6.QtCore import QRect, Qt, QUrl
from PySide6.QtGui import QColor, QDesktopServices, QIcon, QPainter, QPainterPath
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget
)
from .about_window import AboutWindow
from .i18n import get_language, tr
from .popup_menu import show_gear_menu
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from .toggle_switch import ToggleSwitch
from .window_animator import run_blossom_hide, run_blossom_show
from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from ...config import get_resource_path

REPO_ISSUES = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"


class DummyRadar:
    def __init__(self):
        self.is_active, self._timer_active = True, True
        self.timer = type("T", (), {"isActive": lambda _s: self._timer_active})()
    def set_active(self, v): self.is_active = self._timer_active = v
    def set_security_state(self, s): pass


class PopupWindow(QWidget):
    """Minimalist utility popup window inspired by Cloudflare WARP macOS app."""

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
        self.radar, self.about_win = DummyRadar(), None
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
    def btn_settings(self): return self.btn_gear

    def paintEvent(self, event) -> None:
        painter = QPainter(self); painter.setRenderHint(QPainter.Antialiasing, True)
        colors, path = get_colors(self.is_dark), QPainterPath()
        path.addRoundedRect(0, 0, self.width(), self.height(), 16, 16)
        painter.fillPath(path, QColor(colors.bg)); painter.setPen(QColor(colors.border)); painter.drawPath(path)

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(0)

        # Header
        header = QHBoxLayout()
        brand_box = QVBoxLayout(); brand_box.setSpacing(1)
        self.lbl_brand = QLabel("EDGEGUARD", self)
        self.lbl_brand.setStyleSheet("font-size: 15px; font-weight: 800; letter-spacing: -0.3px;")
        self.lbl_by = QLabel("by UIT CE340", self)
        self.lbl_by.setObjectName("subtitleLabel")
        brand_box.addWidget(self.lbl_brand); brand_box.addWidget(self.lbl_by)
        header.addLayout(brand_box); header.addStretch()

        self.btn_bug = QPushButton(self)
        self.btn_bug.setObjectName("iconBtn"); self.btn_bug.setToolTip("Gửi Góp Ý / Báo Lỗi")
        self.btn_bug.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_ISSUES)))

        self.btn_gear = QPushButton(self)
        self.btn_gear.setObjectName("iconBtn"); self.btn_gear.setToolTip("Cài Đặt Hệ Thống")
        self.btn_gear.clicked.connect(self._open_gear_menu)

        header.addWidget(self.btn_bug); header.addWidget(self.btn_gear)
        layout.addLayout(header); layout.addSpacing(28)

        # Center Hero Section (WARP Style)
        hero_box = QVBoxLayout(); hero_box.setAlignment(Qt.AlignCenter); hero_box.setSpacing(14)
        self.lbl_wordmark = QLabel("EDGEGUARD", self)
        self.lbl_wordmark.setAlignment(Qt.AlignCenter)
        self.lbl_wordmark.setStyleSheet("font-size: 34px; font-weight: 900; letter-spacing: -0.5px; color: #F38020;")
        hero_box.addWidget(self.lbl_wordmark)

        self.switch = ToggleSwitch(self, active_color="#F38020", inactive_color="#E5E7EB")
        self.switch.toggled_state.connect(self._on_switch_toggled)
        hero_box.addWidget(self.switch, alignment=Qt.AlignCenter)

        self.lbl_status = QLabel("Connected", self)
        self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_status.setStyleSheet("font-size: 19px; font-weight: 700; color: #111827;")
        hero_box.addWidget(self.lbl_status)
        layout.addLayout(hero_box); layout.addStretch()

        # Threat Alert Banner
        self.threat_box = self.threat_card = QFrame(self); self.threat_box.setObjectName("telemetryCard")
        tb = QHBoxLayout(self.threat_box); tb.setContentsMargins(10, 8, 10, 8)
        self.lbl_threat_info = QLabel("PortScan detected", self.threat_box)
        self.lbl_threat_info.setStyleSheet("color: #EF4444; font-size: 11px; font-weight: 600;")
        self.btn_block = QPushButton("Chặn IP Ngay", self.threat_box)
        self.btn_block.setObjectName("dangerButton"); self.btn_block.clicked.connect(self._on_block_clicked)
        tb.addWidget(self.lbl_threat_info, stretch=1); tb.addWidget(self.btn_block)
        self.threat_box.setVisible(False); layout.addWidget(self.threat_box)

        # Bottom Section
        self.lbl_tagline = QLabel(self); self.lbl_tagline.setAlignment(Qt.AlignCenter)
        self.lbl_tagline.setStyleSheet("font-size: 13px; font-weight: 500; color: #111827;")
        layout.addWidget(self.lbl_tagline); layout.addSpacing(6)
        self.lbl_telemetry = QLabel("en0 • 0 pkts/s • 0 flows • 7.8 MB RAM", self)
        self.lbl_telemetry.setAlignment(Qt.AlignCenter); self.lbl_telemetry.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_telemetry)

        # Test compatibility aliases
        self.btn_guard = self.switch
        self.lbl_pkts, self.lbl_flows, self.lbl_ram, self.lbl_uptime = QLabel(self), QLabel(self), QLabel(self), QLabel(self)
        self._update_status_ui()

    def _open_gear_menu(self) -> None:
        show_gear_menu(self, self.btn_gear, on_preferences=self.on_open_settings,
                       on_about=self._open_about_dialog, on_forensics=self.on_open_forensics)

    def _open_about_dialog(self) -> None:
        if not self.about_win: self.about_win = AboutWindow(self, is_dark=self.is_dark)
        self.about_win.show(); self.about_win.raise_(); self.about_win.activateWindow()

    def _on_switch_toggled(self, checked: bool) -> None:
        self._guard_active = checked; self.radar.set_active(checked); self._update_status_ui()
        if self.on_toggle_guard: self.on_toggle_guard(self._guard_active)

    def toggle_guard(self) -> None: self.switch.nextCheckState()

    def _update_status_ui(self) -> None:
        is_vi = get_language() == "vi"
        if self._guard_active:
            if self._security_state == SecurityState.ALERT:
                st, c, tag = ("CẢNH BÁO XÂM NHẬP!" if is_vi else "Intrusion Alert!"), "#EF4444", ("Phát hiện quét cổng!" if is_vi else "PortScan detected!")
            elif self._security_state == SecurityState.MONITORING:
                st, c, tag = ("ĐANG GIÁM SÁT LUỒNG" if is_vi else "Monitoring Flows"), "#3B82F6", ("Đang phân tích luồng..." if is_vi else "Analyzing flows...")
            else:
                st, c, tag = ("MẠNG AN TOÀN" if is_vi else "Connected"), "#111827", ("Lá chắn Wi-Fi đang hoạt động." if is_vi else "Your Wi-Fi is <b style='color:#F38020;'>secure</b>.")
            self.lbl_status.setText(st); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 700; color: {c};")
            self.lbl_tagline.setText(tag); self.btn_guard.setText("Tạm Dừng Bảo Vệ" if is_vi else "Pause Protection")
        else:
            self.lbl_status.setText("ĐÃ TẠM DỪNG BẢO VỆ" if is_vi else "Disconnected")
            self.lbl_status.setStyleSheet("font-size: 19px; font-weight: 700; color: #6B7280;")
            self.lbl_tagline.setText("Lá chắn Wi-Fi đã tạm dừng." if is_vi else "Protection is <b style='color:#6B7280;'>paused</b>.")
            self.btn_guard.setText("Bật Bảo Vệ Ngay" if is_vi else "Resume Protection")
            self.lbl_uptime.setText("Thời gian bảo vệ: Đã tạm dừng" if is_vi else "Active protection: Paused")

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        s = "_dark" if self.is_dark else ""
        self.btn_gear.setIcon(QIcon(str(self.assets_dir / f"icon_settings{s}.svg")))
        self.btn_bug.setIcon(QIcon(str(self.assets_dir / f"icon_bug{s}.svg")))

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, **kwargs) -> None:
        ram = kwargs.get("ram_mb", ram_total_mb)
        self.lbl_telemetry.setText(f"en0 • {int(pps)} pkts/s • {flows} flows • {ram:.1f} MB RAM")
        self.lbl_pkts.setText(f"{int(pps)} gói/s"); self.lbl_flows.setText(f"{flows} luồng"); self.lbl_ram.setText(f"{ram:.1f} MB RAM")

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        self._security_state = state
        if state == SecurityState.ALERT:
            self.threat_box.setVisible(True)
            if event: self.current_threat_ip = event.src_ip; self.lbl_threat_info.setText(f"PortScan from {event.src_ip}")
        else: self.threat_box.setVisible(False)
        self._update_status_ui()

    def _on_block_clicked(self) -> None:
        if self.current_threat_ip:
            self.firewall.block_ip(self.current_threat_ip); self.btn_block.setText("Đã Cô Lập IP (Chặn)"); self.btn_block.setEnabled(False)

    def blossom_show(self, anchor_rect: Optional[QRect] = None) -> None: self._anim_group = run_blossom_show(self, 340, 460, anchor_rect)
    def blossom_hide(self) -> None:
        if self.isVisible(): self._anim_group = run_blossom_hide(self)
    def toggle_blossom(self, anchor_rect: Optional[QRect] = None) -> None:
        if self.isVisible() and self.windowOpacity() > 0.5: self.blossom_hide()
        else: self.blossom_show(anchor_rect)
    def update_language(self) -> None: self._update_status_ui()
