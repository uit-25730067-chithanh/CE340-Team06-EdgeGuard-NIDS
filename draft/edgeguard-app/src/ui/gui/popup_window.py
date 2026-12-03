"""Modern Pop-up Utility Window with Radar Animation for EdgeGuard NIDS.
Frameless 340x460px dialog with notch arrow, true radial blossom zoom animation,
pulsing concentric radar ripples, and multi-language (i18n) support.
"""

import threading, time
from typing import Callable, Optional
from PySide6.QtCore import Property, QEvent, QRect, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QBrush, QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from ...config import get_resource_path
from .i18n import tr
from .popup_cards import TelemetryCard, ThreatBanner
from .radar_widget import RadarWidget
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from .window_animator import run_blossom_hide, run_blossom_show


class PopupWindow(QWidget):
    """340x460 pop-up utility with notch arrow and blossom zoom animation."""

    sig_block_finished = Signal(str, bool)

    def __init__(self, parent=None, firewall: Optional[FirewallBlocker] = None,
                 on_open_forensics=None, on_open_settings=None, on_toggle_guard=None, is_dark=None):
        super().__init__(); self.firewall = firewall or FirewallBlocker(dry_run=True)
        self.sig_block_finished.connect(self._on_block_finished)
        self.on_open_forensics, self.on_open_settings, self.on_toggle_guard = on_open_forensics, on_open_settings, on_toggle_guard
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self._security_state, self._guard_active = SecurityState.SECURE, True
        self.current_threat_ip, self._last_alert_event, self._last_alert_ts, self.start_time = None, None, 0.0, time.time()
        self.assets_dir, self._anim_group = get_resource_path("assets"), None
        self._scale, self._is_blossoming, self._snapshot_pixmap = 1.0, False, None
        self.arrow_x, self._last_hide_time, self._pinned_for_alert = 170, 0.0, False
        self._alert_expire_timer = QTimer(self)
        self._alert_expire_timer.setSingleShot(True)
        self._alert_expire_timer.timeout.connect(self._expire_threat_banner)
        self.setFixedSize(340, 460); self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground, True); self._build_ui(); self._apply_theme()

    @property
    def is_dark(self) -> bool: return self._is_dark
    @is_dark.setter
    def is_dark(self, val: bool) -> None: self._is_dark, self._theme_locked = val, True; self._apply_theme()
    def toggle_theme(self) -> None: self.is_dark = not self.is_dark
    btn_gear = property(lambda self: self.btn_settings)
    lbl_threat_info, btn_block = property(lambda self: self.threat_card.lbl_info), property(lambda self: self.threat_card.btn_block)
    lbl_pkts, lbl_flows, lbl_ram = property(lambda self: self.telemetry_card.lbl_pkts), property(lambda self: self.telemetry_card.lbl_flows), property(lambda self: self.telemetry_card.lbl_ram)
    @Property(float)
    def blossom_scale(self) -> float: return self._scale
    @blossom_scale.setter
    def blossom_scale(self, val: float) -> None: self._scale = val; self.update()

    def changeEvent(self, event) -> None:
        if event.type() == QEvent.ActivationChange and not self.isActiveWindow() and self.isVisible() and not self._is_blossoming:
            if not getattr(self, "_pinned_for_alert", False): self.blossom_hide()
        super().changeEvent(event)

    def _prepare_blossom_show(self) -> None:
        self.frame.setVisible(True); pix = QPixmap(self.size()); pix.fill(Qt.transparent); self.render(pix); self._snapshot_pixmap, self._is_blossoming, self._scale = pix, True, 0.2; self.frame.setVisible(False)
    def _finish_blossom_show(self) -> None: self._is_blossoming, self._snapshot_pixmap, self._scale = False, None, 1.0; self.frame.setVisible(True); self.update()
    def _prepare_blossom_hide(self) -> None:
        self.frame.setVisible(True); pix = QPixmap(self.size()); pix.fill(Qt.transparent); self.render(pix); self._snapshot_pixmap, self._is_blossoming, self._scale = pix, True, 1.0; self.frame.setVisible(False)
    def _finish_blossom_hide(self) -> None: self._is_blossoming, self._snapshot_pixmap, self._scale = False, None, 1.0; self.frame.setVisible(True)

    def paintEvent(self, event) -> None:
        painter = QPainter(self); painter.setRenderHint(QPainter.Antialiasing, True)
        ax = getattr(self, "arrow_x", self.width() // 2)
        if self._is_blossoming and self._snapshot_pixmap:
            painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
            painter.translate(ax, 0); painter.scale(self._scale, self._scale); painter.translate(-ax, 0)
            painter.drawPixmap(0, 0, self._snapshot_pixmap); return
        colors, w, h, arrow_w, arrow_h = get_colors(self.is_dark), self.width(), self.height(), 18, 9
        path, arrow = QPainterPath(), QPainterPath()
        path.addRoundedRect(1, arrow_h, w - 2, h - arrow_h - 1, 16, 16)
        arrow.moveTo(ax - arrow_w / 2, arrow_h); arrow.lineTo(ax, 1); arrow.lineTo(ax + arrow_w / 2, arrow_h); arrow.closeSubpath()
        bubble = path.united(arrow)
        painter.fillPath(bubble, QBrush(QColor(colors.bg))); painter.strokePath(bubble, QPen(QColor(colors.border), 1))

    def _build_ui(self) -> None:
        main_layout = QVBoxLayout(self); main_layout.setContentsMargins(0, 0, 0, 0); main_layout.setSpacing(0)
        self.frame = QFrame(self); self.frame.setObjectName("popupFrame")
        layout = QVBoxLayout(self.frame); layout.setContentsMargins(18, 20, 18, 16); layout.setSpacing(10)

        header = QHBoxLayout(); title_box = QVBoxLayout(); title_box.setSpacing(1)
        self.lbl_title = QLabel(tr("app_title"), self.frame); self.lbl_title.setObjectName("titleLabel")
        self.lbl_sub = QLabel(tr("app_subtitle"), self.frame); self.lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(self.lbl_title); title_box.addWidget(self.lbl_sub); header.addLayout(title_box); header.addStretch()
        self.btn_forensics, self.btn_settings = QPushButton(self.frame), QPushButton(self.frame)
        for btn, tip, slot in ((self.btn_forensics, "forensics_tip", self.open_forensics),
                               (self.btn_settings, "settings_tip", self.open_settings)):
            btn.setObjectName("iconBtn"); btn.setFixedSize(28, 28); btn.setIconSize(QSize(16, 16)); btn.setToolTip(tr(tip)); btn.clicked.connect(slot); header.addWidget(btn)
        layout.addLayout(header)

        hero_box = QVBoxLayout(); hero_box.setAlignment(Qt.AlignCenter); hero_box.setSpacing(8)
        self.radar = RadarWidget(self.frame, size=130)
        self.lbl_status = QLabel(tr("state_secure"), self.frame); self.lbl_status.setAlignment(Qt.AlignCenter)
        self.lbl_status.setStyleSheet("font-size: 19px; font-weight: 800; color: #10B981;")
        self.lbl_tagline = QLabel(tr("tagline_secure"), self.frame); self.lbl_tagline.setAlignment(Qt.AlignCenter)
        self.lbl_tagline.setStyleSheet("font-size: 12px; font-weight: 500; color: #64748B;")
        self.btn_guard = QPushButton(tr("pause_guard"), self.frame); self.btn_guard.setObjectName("guardActiveBtn")
        self.btn_guard.setCursor(Qt.PointingHandCursor); self.btn_guard.clicked.connect(self.toggle_guard); self.btn_guard.setFixedSize(176, 32)
        for w in (self.radar, self.lbl_status, self.lbl_tagline, self.btn_guard): hero_box.addWidget(w, alignment=Qt.AlignCenter)
        layout.addLayout(hero_box); layout.addStretch()

        self.threat_card = ThreatBanner(self.frame, on_block=self._on_block_clicked); layout.addWidget(self.threat_card)
        self.telemetry_card = TelemetryCard(self.frame); layout.addWidget(self.telemetry_card)
        self.lbl_uptime = QLabel(self._format_uptime(), self.frame); self.lbl_uptime.setAlignment(Qt.AlignCenter)
        self.lbl_uptime.setObjectName("subtitleLabel"); layout.addWidget(self.lbl_uptime); main_layout.addWidget(self.frame)

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        s = "_dark" if self.is_dark else ""
        for btn, name in ((self.btn_settings, "icon_settings"), (self.btn_forensics, "icon_forensics")):
            p = self.assets_dir / f"{name}{s}.svg"
            p = p if p.exists() else self.assets_dir / f"{name}.svg"
            if p.exists(): btn.setIcon(QIcon(str(p)))
        self._update_guard_ui()

    def open_settings(self) -> None: (self.on_open_settings and self.on_open_settings())
    def open_forensics(self) -> None: (self.on_open_forensics and self.on_open_forensics())

    def _update_guard_ui(self) -> None:
        s = "_dark" if self.is_dark else ""
        self.btn_guard.setObjectName("guardActiveBtn" if self._guard_active else "guardPausedBtn")
        self.btn_guard.setText(tr("pause_guard") if self._guard_active else tr("resume_guard"))
        p = self.assets_dir / (f"icon_pause{s}.svg" if self._guard_active else "icon_shield.svg")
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
            self.lbl_status.setText(tr("state_paused")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.text_secondary};")
            self.lbl_tagline.setText(tr("tagline_paused"))
        else: self.update_security_state(self._security_state, self._last_alert_event)
        self.lbl_uptime.setText(self._format_uptime()); self._update_guard_ui()
        if self.on_toggle_guard: self.on_toggle_guard(self._guard_active)

    def update_telemetry(self, pps: float, flows: int, ram_delta_mb: float = 0.0, ram_total_mb: float = 0.0, mb_s: float = 0.0, **kwargs) -> None:
        self.lbl_uptime.setText(self._format_uptime()); ram = kwargs.get("ram_mb", ram_total_mb)
        self.telemetry_card.update_metrics(pps, flows, f"{ram:.1f} MB RAM" if "ram_mb" in kwargs else f"+{ram_delta_mb:.1f} MB ΔRAM")
        self.radar.set_traffic_rate(pps, mb_s)

    def _expire_threat_banner(self) -> None:
        self._alert_expire_timer.stop()
        self._pinned_for_alert = False
        self.current_threat_ip, self._last_alert_event = None, None
        self.threat_card.lbl_info.setText(tr("no_threat"))
        self.threat_card.setVisible(False)
        self.threat_card.btn_block.setVisible(False)

    def update_security_state(self, state: SecurityState, event: Optional[AlertEvent] = None) -> None:
        self._security_state, colors = state, get_colors(self.is_dark)
        if not self._guard_active: return
        self.radar.set_security_state(state)
        hold_recent_alert = self._last_alert_event is not None and (time.time() - self._last_alert_ts) < 30.0
        if state == SecurityState.SECURE:
            self.lbl_status.setText(tr("state_secure")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.secure};"); self.lbl_tagline.setText(tr("tagline_secure"))
            if not hold_recent_alert:
                self._expire_threat_banner()
        elif state == SecurityState.MONITORING:
            self.lbl_status.setText(tr("state_monitoring")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.monitoring};"); self.lbl_tagline.setText(tr("tagline_monitoring"))
            if not hold_recent_alert: self.threat_card.setVisible(False); self.threat_card.btn_block.setVisible(False)
        elif state == SecurityState.ALERT:
            if event: self._last_alert_event, self._last_alert_ts = event, time.time()
            ev = event or self._last_alert_event
            self.lbl_status.setText(tr("state_alert")); self.lbl_status.setStyleSheet(f"font-size: 19px; font-weight: 800; color: {colors.alert};")
            self.lbl_tagline.setText(tr("tagline_alert"))
            if ev:
                self.threat_card.setVisible(True); self.threat_card.btn_block.setVisible(True)
                self.current_threat_ip = ev.src_ip; self.threat_card.lbl_info.setText(tr("threat_detected", ip=ev.src_ip))
                b = self.firewall.is_blocked(ev.src_ip); self.threat_card.btn_block.setText(tr("blocked") if b else tr("block_now")); self.threat_card.btn_block.setEnabled(not b)
                self._alert_expire_timer.start(5000 if b else 30000)
            else:
                self.threat_card.setVisible(False); self.threat_card.btn_block.setVisible(False)

    def _on_block_clicked(self) -> None:
        if not self.current_threat_ip: return
        ip, ev = self.current_threat_ip, self._last_alert_event
        reason = f"PortScan ({len(ev.ports)} ports)" if (ev and getattr(ev, "ports", None)) else "PortScan"
        if self.firewall.dry_run: self._on_block_finished(ip, self.firewall.block_ip(ip, reason=reason)); return
        self.threat_card.btn_block.setEnabled(False); self.threat_card.btn_block.setText(tr("blocking"))
        threading.Thread(target=self._run_block_worker, args=(ip, reason), daemon=True).start()

    def _run_block_worker(self, ip: str, reason: str) -> None:
        try: ok = self.firewall.block_ip(ip, reason=reason)
        except Exception: ok = False
        self.sig_block_finished.emit(ip, ok)
    def _on_block_finished(self, ip: str, ok: bool) -> None:
        if self.current_threat_ip and ip != self.current_threat_ip:
            return
        self.threat_card.btn_block.setText(tr("blocked") if ok else tr("block_failed")); self.threat_card.btn_block.setEnabled(not ok)
        if ok:
            self._alert_expire_timer.start(5000)

    def update_language(self) -> None:
        self.lbl_title.setText(tr("app_title")); self.lbl_sub.setText(tr("app_subtitle"))
        self.btn_settings.setToolTip(tr("settings_tip")); self.btn_forensics.setToolTip(tr("forensics_tip"))
        self._update_guard_ui(); self.lbl_uptime.setText(self._format_uptime()); self.update_security_state(self._security_state, self._last_alert_event)

    def blossom_show(self, r: Optional[QRect] = None) -> None:
        if not self._is_blossoming: self._anim_group = run_blossom_show(self, 340, 460, r)
    def blossom_hide(self) -> None:
        if self.isVisible() and not self._is_blossoming: self._anim_group = run_blossom_hide(self)
    def toggle_blossom(self, r: Optional[QRect] = None) -> None:
        if self.isVisible() and not self._is_blossoming: self.blossom_hide()
        elif not self.isVisible() and not self._is_blossoming: self.blossom_show(r)
