"""Application Orchestration Controller for EdgeGuard NIDS Desktop GUI (CE340).
Bridges packet sniffer, feature extractor, and ONNX engine with PySide6 UI.
"""

import time
from typing import Any, Dict, Optional
from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QApplication, QSystemTrayIcon

from ...capture.trigger_listener import TriggerListener
from ...settings_manager import load_user_settings, save_user_settings
from ..firewall_blocker import FirewallBlocker
from ..notification import send_direct_notification
from ..state import AlertEvent, SecurityState
from ..tray_app import TrayApp
from .forensic_window import ForensicWindow; from .i18n import set_language, tr
from .popup_window import PopupWindow; from .settings_window import SettingsWindow; from .tray_icon import EdgeGuardTrayIcon


class AppController(QObject):
    """Thread-safe glue controller connecting network pipeline to Qt desktop UI."""

    sig_telemetry = Signal(float, int, float, float, float); sig_state_changed = Signal(object, object)
    sig_flow_logged = Signal(dict); sig_cli_trigger = Signal(str)

    def __init__(self, mode: str = "int8", simulate: bool = True, interface: Optional[str] = None, dry_run: bool = True):
        super().__init__()
        self.settings = load_user_settings()
        self.mode, self.simulate = mode, simulate
        self.interface = interface if interface is not None else self.settings.get("interface", "en0")
        self.auto_block = bool(self.settings.get("auto_block", False))
        self.desktop_notify = bool(self.settings.get("desktop_notify", True))
        set_language(self.settings.get("language", "vi"))
        self._running, self._last_pkt_count, self._last_byte_count = False, 0, 0
        self._last_time, self.flow_history = time.time(), []

        self.firewall = FirewallBlocker(dry_run=dry_run)
        self.tray_app = TrayApp(
            interface=self.interface, mode=self.mode, simulate=self.simulate,
            threshold=int(self.settings.get("threshold", 3)), window_sec=3.0, on_alert=self._on_tray_alert,
            on_state_change=self._on_tray_state_change, on_flow=self._on_tray_flow,
            enable_os_notification=self.desktop_notify, is_ip_blocked=self.firewall.is_blocked,
        )

        # UI Components
        self.forensic_win = ForensicWindow(); self.forensic_win.btn_clear.clicked.connect(self.flow_history.clear)
        self.settings_win: Optional[SettingsWindow] = None
        self.popup = PopupWindow(firewall=self.firewall, on_open_forensics=self.open_forensics,
                                 on_open_settings=self.open_settings, on_toggle_guard=self.toggle_guard)
        self.tray = EdgeGuardTrayIcon(on_toggle_popup=self.toggle_popup)
        self.trigger_listener = TriggerListener(on_trigger=self.sig_cli_trigger.emit)
        self.sig_cli_trigger.connect(self._on_cli_trigger)

        # Wire Signals
        for sig, slot in ((self.sig_telemetry, self.popup.update_telemetry), (self.sig_state_changed, self._on_state_changed), (self.sig_flow_logged, self._on_flow_logged)): sig.connect(slot)
        self.popup.sig_block_finished.connect(self._on_manual_block_finished)
        for act, slot in ((self.tray.action_forensics, self.open_forensics), (self.tray.action_settings, self.open_settings), (self.tray.action_quit, self.stop)): act.triggered.connect(slot)
        self.tray.action_toggle_guard.triggered.connect(lambda: self.toggle_guard(self.tray_app.is_paused)); self.tray.messageClicked.connect(self.toggle_popup)
        self.timer = QTimer(self); self.timer.timeout.connect(self._emit_telemetry)

    def start(self) -> None:
        """Launch background NIDS pipeline and show system tray icon."""
        self._running = True
        self.tray.show(); self.timer.start(500); self.tray_app.start(); self.trigger_listener.start()
        self.tray.showMessage("EdgeGuard NIDS", tr("tray_started_msg"), QSystemTrayIcon.MessageIcon.Information, 2000)

    def stop(self) -> None:
        """Gracefully terminate background workers and exit application."""
        self._running = False
        self.timer.stop(); self.trigger_listener.stop(); self.tray_app.stop()
        app = QApplication.instance()
        if app: app.quit()

    def toggle_guard(self, active: bool) -> None:
        """Synchronize pause/resume across TrayApp and UI widgets."""
        self.tray_app.resume() if active else self.tray_app.pause()
        if self.popup._guard_active != active: self.popup.toggle_guard()

    def toggle_popup(self) -> None:
        self.popup.toggle_blossom(self.tray.geometry())

    def open_forensics(self) -> None:
        self.forensic_win.show(); self.forensic_win.raise_(); self.forensic_win.activateWindow()

    def _on_flow_logged(self, record: dict) -> None:
        self.flow_history.append(record)
        if len(self.flow_history) > 500: self.flow_history.pop(0)
        self.forensic_win.add_flow_record(record)
        if self.settings_win: self.settings_win.add_flow_record(record)

    def open_settings(self) -> None:
        """Open settings configuration window."""
        if not self.settings_win:
            self.settings_win = SettingsWindow(is_dark=self.popup.is_dark, initial_settings=self.settings,
                                               on_quit=self.stop, on_open_forensics=self.open_forensics, firewall=self.firewall)
            for rec in self.flow_history: self.settings_win.add_flow_record(rec)
            self.settings_win.settings_saved.connect(self._on_settings_saved); self.settings_win.language_changed.connect(self._on_language_changed)
            self.settings_win.quit_requested.connect(self.stop); self.settings_win.sig_test_warn.connect(lambda: self.trigger_warning_scenario())
            self.settings_win.sig_test_attack.connect(lambda: self.trigger_test_attack()); self.settings_win.forensic_view.btn_clear.clicked.connect(self.flow_history.clear)
        else:
            self.settings_win.is_dark = self.popup.is_dark
        self.settings_win.show(); self.settings_win.raise_(); self.settings_win.activateWindow()

    def _on_cli_trigger(self, cmd: str) -> None:
        parts = cmd.split(":")
        act = parts[0].strip().upper()
        ip = parts[1].strip() if len(parts) > 1 and parts[1].strip() else "192.168.1.189"
        sec = float(parts[2].strip()) if (len(parts) > 2 and parts[2].strip().replace(".", "", 1).isdigit()) else None
        if any(k in act for k in ("RESET", "SECURE", "NORMAL", "REVERT")):
            self.revert_test_attack(src_ip=ip)
        elif any(k in act for k in ("WARN", "PROBE")):
            self.trigger_warning_scenario(src_ip=ip, auto_revert_sec=6.0 if sec is None else sec)
        else:
            self.trigger_test_attack(src_ip=ip, auto_revert_sec=8.0 if sec is None else sec)

    def _safe_notify(self, title: str, body: str, sound: str = "") -> None:
        if self.desktop_notify:
            try: send_direct_notification(title, body, sound=sound)
            except Exception: pass

    def trigger_warning_scenario(self, src_ip: str = "192.168.1.189", auto_revert_sec: float = 6.0) -> None:
        """Inject simulated single-port reconnaissance probe (Warning / Yellow state)."""
        self.tray_app.sniffer.inject_attack_burst(src_ip, [80])
        self.popup._pinned_for_alert = True; self.popup.update_security_state(SecurityState.MONITORING)
        self.tray.set_security_state(SecurityState.MONITORING, threat_count=1)
        self.popup.blossom_show(self.tray.geometry()); self.popup.show(); self.popup.raise_(); self.popup.activateWindow()
        self._safe_notify(tr("notify_warn_title"), tr("notify_warn_body", ip=src_ip), sound="")
        if auto_revert_sec > 0: QTimer.singleShot(int(auto_revert_sec * 1000), lambda: self.revert_test_attack(src_ip))

    def trigger_test_attack(self, src_ip: str = "192.168.1.189", auto_revert_sec: float = 8.0) -> None:
        """Inject simulated PortScan attack scenario (Alert / Red state)."""
        self.tray_app.sniffer.inject_attack_burst(src_ip, [22, 80, 443, 8080, 3389])
        prev_auto = self.auto_block
        self.auto_block = False
        try:
            self.tray_app.process_pending_packets()
            self.tray_app.evaluate_flows()
        finally:
            self.auto_block = prev_auto
        ev = AlertEvent(time.time(), src_ip, "192.168.1.100", [22, 80, 443, 8080, 3389], 5, 0.994)
        self.popup._pinned_for_alert = True; self.popup.update_security_state(SecurityState.ALERT, ev)
        self.tray.set_security_state(SecurityState.ALERT, threat_count=5)
        self.popup.blossom_show(self.tray.geometry()); self.popup.show(); self.popup.raise_(); self.popup.activateWindow()
        if self.auto_block and not self.firewall.is_blocked(src_ip):
            try: self.firewall.block_ip(src_ip)
            except ValueError: pass
        self._safe_notify(tr("notify_alert_title"), tr("notify_alert_body", ip=src_ip, count=5), sound="Ping")
        if auto_revert_sec > 0: QTimer.singleShot(int(auto_revert_sec * 1000), lambda: self.revert_test_attack(src_ip))

    def revert_test_attack(self, src_ip: str = "192.168.1.189") -> None:
        """Teardown & Revert: Unblock IP, purge threat window, and restore SECURE state."""
        if self.firewall.is_blocked(src_ip): self.firewall.unblock_ip(src_ip)
        self.tray_app.tracker.reset_ip(src_ip); self.tray_app.set_state(SecurityState.SECURE)
        self.popup._pinned_for_alert = False; self.popup.update_security_state(SecurityState.SECURE, None)
        self.tray.set_security_state(SecurityState.SECURE, threat_count=self.tray_app.tracker.total_threats)

    def _on_language_changed(self, lang_code: str = "") -> None:
        self.popup.update_language(); self.tray.update_language(); self.forensic_win.update_language()

    def _on_settings_saved(self, data: dict) -> None:
        self.settings.update(data); save_user_settings(self.settings)
        if "threshold" in data:
            th = int(data["threshold"]); self.tray_app.threshold = th; self.tray_app.tracker.syn_alert_threshold = th
        if "interface" in data and data["interface"]:
            if data["interface"] != self.interface:
                self.interface = data["interface"]; self.tray_app.set_interface(self.interface)
        if "auto_block" in data: self.auto_block = bool(data["auto_block"])
        if "desktop_notify" in data:
            self.desktop_notify = bool(data["desktop_notify"]); self.tray_app.enable_os_notification = self.desktop_notify
        if "language" in data: self._on_language_changed(data["language"])
        else: self.popup.update_language()

    def _on_tray_alert(self, ev: AlertEvent) -> None:
        if self.firewall.is_blocked(ev.src_ip):
            return
        self.sig_state_changed.emit(SecurityState.ALERT, ev)
        self.sig_flow_logged.emit({"timestamp": ev.timestamp, "src_ip": ev.src_ip, "src_port": 0, "dst_ip": ev.dst_ip,
                                   "dst_port": ev.ports[0] if ev.ports else 0, "proto": "TCP",
                                   "verdict": "PORTSCAN", "confidence": float(ev.confidence), "flow_byts_s": 0.0, "syn_count": 1})

    def _on_tray_flow(self, record: Dict[str, Any]) -> None: self.sig_flow_logged.emit(record)
    def _on_tray_state_change(self, prev: SecurityState, new_state: SecurityState) -> None: self.sig_state_changed.emit(new_state, None)

    def _on_manual_block_finished(self, ip: str, ok: bool) -> None:
        if ok:
            self.tray_app.tracker.reset_ip(ip)
        if self.settings_win:
            self.settings_win.blocked_view.refresh()

    def _on_state_changed(self, state: SecurityState, event: Optional[AlertEvent]) -> None:
        """Handle state change across popup and tray icon."""
        if state == SecurityState.ALERT and event and self.firewall.is_blocked(event.src_ip):
            self.tray_app.tracker.reset_ip(event.src_ip)
            return
        if state == SecurityState.ALERT and event and self.auto_block and not self.firewall.is_blocked(event.src_ip):
            try:
                if self.firewall.block_ip(event.src_ip):
                    self.tray_app.tracker.reset_ip(event.src_ip)
                    if self.settings_win:
                        self.settings_win.blocked_view.refresh()
            except ValueError: pass
        self.popup.update_security_state(state, event)
        self.tray.set_security_state(state, threat_count=self.tray_app.tracker.total_threats)
        if state == SecurityState.ALERT and event:
            self.popup._pinned_for_alert = True
            self._safe_notify(tr("notify_alert_title"), tr("notify_alert_body", ip=event.src_ip, count=int(event.flow_count)), sound="Ping")
            self.popup.blossom_show(self.tray.geometry()); self.popup.show(); self.popup.raise_()

    def _emit_telemetry(self) -> None:
        """Emit periodic system resource metrics to UI based on real process telemetry."""
        telemetry = self.tray_app.get_telemetry()
        now = time.time(); dt = max(0.001, now - self._last_time)
        curr_pkts, curr_bytes = telemetry.get("packets", 0), telemetry.get("bytes", 0)
        pps = max(0.0, (curr_pkts - self._last_pkt_count) / dt)
        mb_s = max(0.0, ((curr_bytes - self._last_byte_count) / dt) / (1024 * 1024))
        self._last_pkt_count, self._last_byte_count, self._last_time = curr_pkts, curr_bytes, now
        self.sig_telemetry.emit(pps, telemetry.get("flows", 0), telemetry.get("ram_delta_mb", 0.0), telemetry.get("ram_mb", 0.0), mb_s)
