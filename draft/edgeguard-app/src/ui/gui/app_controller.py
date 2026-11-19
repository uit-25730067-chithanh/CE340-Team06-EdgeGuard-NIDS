"""Application Orchestration Controller for EdgeGuard NIDS Desktop GUI.

Bridges packet sniffer, feature extractor, and ONNX engine with PySide6 UI
using thread-safe Qt Signals and Slots.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import time
from typing import Any, Dict, Optional
from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QApplication, QSystemTrayIcon

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from ..tray_app import TrayApp
from .forensic_window import ForensicWindow
from .popup_window import PopupWindow
from .settings_window import SettingsWindow
from .tray_icon import EdgeGuardTrayIcon


class AppController(QObject):
    """Thread-safe glue controller connecting network pipeline to Qt desktop UI."""

    sig_telemetry = Signal(float, int, float, float)
    sig_state_changed = Signal(object, object)
    sig_flow_logged = Signal(dict)

    def __init__(self, mode: str = "int8", simulate: bool = True, interface: Optional[str] = None):
        super().__init__()
        self.mode = mode
        self.simulate = simulate
        self.interface = interface or "en0"
        self._running = False
        self._last_pkt_count = 0
        self._last_time = time.time()

        self.firewall = FirewallBlocker(dry_run=True)
        self.tray_app = TrayApp(
            interface=self.interface,
            mode=self.mode,
            simulate=self.simulate,
            threshold=3,
            window_sec=3.0,
            on_alert=self._on_tray_alert,
            on_state_change=self._on_tray_state_change,
            on_flow=self._on_tray_flow,
        )

        # UI Components
        self.forensic_win = ForensicWindow()
        self.settings_win: Optional[SettingsWindow] = None
        self.popup = PopupWindow(firewall=self.firewall, on_open_forensics=self.open_forensics, on_open_settings=self.open_settings)
        self.tray = EdgeGuardTrayIcon(on_toggle_popup=self.toggle_popup)

        # Wire Signals
        self.sig_telemetry.connect(self.popup.update_telemetry)
        self.sig_state_changed.connect(self._on_state_changed)
        self.sig_flow_logged.connect(self.forensic_win.add_flow_record)
        self.tray.action_forensics.triggered.connect(self.open_forensics)
        self.tray.action_settings.triggered.connect(self.open_settings)
        self.tray.action_quit.triggered.connect(self.stop)
        self.tray.messageClicked.connect(self.toggle_popup)

        # Telemetry Timer (every 500 ms)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._emit_telemetry)

    def start(self) -> None:
        """Launch background NIDS pipeline and show system tray icon."""
        self._running = True
        self.tray.show()
        self.timer.start(500)
        self.tray_app.start()

    def stop(self) -> None:
        """Gracefully terminate background workers and exit application."""
        self._running = False
        self.timer.stop()
        self.tray_app.stop()
        self.firewall.clear_all()
        app = QApplication.instance()
        if app:
            app.quit()

    def toggle_popup(self) -> None:
        """Show or hide the pop-up utility window."""
        if self.popup.isVisible():
            self.popup.hide()
        else:
            self.popup.show()
            self.popup.raise_()
            self.popup.activateWindow()

    def open_forensics(self) -> None:
        """Open forensic flow investigation window."""
        self.forensic_win.show()
        self.forensic_win.raise_()
        self.forensic_win.activateWindow()

    def open_settings(self) -> None:
        """Open settings configuration window."""
        if not self.settings_win:
            self.settings_win = SettingsWindow(is_dark=self.popup.is_dark)
        else:
            self.settings_win.is_dark = self.popup.is_dark
        self.settings_win.show()
        self.settings_win.raise_()
        self.settings_win.activateWindow()

    def _on_tray_alert(self, event: AlertEvent) -> None:
        """Callback from TrayApp when an intrusion event is detected."""
        self.sig_state_changed.emit(SecurityState.ALERT, event)
        record = {
            "timestamp": event.timestamp,
            "src_ip": event.src_ip,
            "src_port": 0,
            "dst_ip": event.dst_ip,
            "dst_port": event.ports[0] if event.ports else 0,
            "proto": "TCP",
            "verdict": "PORTSCAN",
            "confidence": float(event.confidence),
            "flow_byts_s": 0.0,
            "syn_count": 1,
        }
        self.sig_flow_logged.emit(record)

    def _on_tray_flow(self, record: Dict[str, Any]) -> None:
        """Forward sampled flow record from TrayApp to GUI flow logger."""
        self.sig_flow_logged.emit(record)

    def _on_tray_state_change(self, prev: SecurityState, new_state: SecurityState) -> None:
        """Callback from TrayApp when security state changes."""
        self.sig_state_changed.emit(new_state, None)

    def _on_state_changed(self, state: SecurityState, event: Optional[AlertEvent]) -> None:
        """Handle state change across popup and tray icon."""
        self.popup.update_security_state(state, event)
        self.tray.set_security_state(state, threat_count=self.tray_app.tracker.total_threats)
        if state == SecurityState.ALERT and event:
            self.tray.showMessage(
                "[EdgeGuard] Phát hiện quét cổng",
                f"Phát hiện hành vi quét cổng từ IP {event.src_ip} ({int(event.flow_count)} luồng bất thường)",
                QSystemTrayIcon.MessageIcon.Warning,
                3000,
            )
            if not self.popup.isVisible():
                self.popup.show()
                self.popup.raise_()
                self.popup.activateWindow()

    def _emit_telemetry(self) -> None:
        """Emit periodic system resource metrics to UI based on real process telemetry."""
        telemetry = self.tray_app.get_telemetry()
        now = time.time()
        dt = max(0.001, now - self._last_time)
        curr_pkts = telemetry.get("packets", 0)
        pps = max(0.0, (curr_pkts - self._last_pkt_count) / dt)
        self._last_pkt_count = curr_pkts
        self._last_time = now

        flows = telemetry.get("flows", 0)
        ram_delta_mb = telemetry.get("ram_delta_mb", 0.0)
        ram_total_mb = telemetry.get("ram_mb", 0.0)
        self.sig_telemetry.emit(pps, flows, ram_delta_mb, ram_total_mb)
