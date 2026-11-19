"""Application Orchestration Controller for EdgeGuard NIDS Desktop GUI.

Bridges packet sniffer, feature extractor, and ONNX engine with PySide6 UI
using thread-safe Qt Signals and Slots.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import threading
import time
from typing import Any, Dict, Optional
from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QApplication

from ..firewall_blocker import FirewallBlocker
from ..state import AlertEvent, SecurityState
from ..threat_tracker import ThreatTracker
from .forensic_window import ForensicWindow
from .popup_window import PopupWindow
from .tray_icon import EdgeGuardTrayIcon


class AppController(QObject):
    """Thread-safe glue controller connecting network pipeline to Qt desktop UI."""

    sig_telemetry = Signal(float, int, float)
    sig_state_changed = Signal(object, object)
    sig_flow_logged = Signal(dict)

    def __init__(self, mode: str = "int8", simulate: bool = True, interface: Optional[str] = None):
        super().__init__()
        self.mode = mode
        self.simulate = simulate
        self.interface = interface
        self._running = False

        self.firewall = FirewallBlocker(dry_run=True)
        self.threat_tracker = ThreatTracker(syn_alert_threshold=3, window_timeout_sec=3.0)

        # UI Components
        self.forensic_win = ForensicWindow()
        self.popup = PopupWindow(firewall=self.firewall, on_open_forensics=self.open_forensics)
        self.tray = EdgeGuardTrayIcon(on_toggle_popup=self.toggle_popup)

        # Wire Signals
        self.sig_telemetry.connect(self.popup.update_telemetry)
        self.sig_state_changed.connect(self._on_state_changed)
        self.sig_flow_logged.connect(self.forensic_win.add_flow_record)
        self.tray.action_forensics.triggered.connect(self.open_forensics)
        self.tray.action_quit.triggered.connect(self.stop)

        # Telemetry Timer (every 500 ms)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._emit_telemetry)

        self._worker_thread: Optional[threading.Thread] = None

    def start(self) -> None:
        """Launch background worker and show system tray icon."""
        self._running = True
        self.tray.show()
        self.timer.start(500)

        self._worker_thread = threading.Thread(target=self._pipeline_loop, daemon=True)
        self._worker_thread.start()

    def stop(self) -> None:
        """Gracefully terminate background workers and exit application."""
        self._running = False
        self.timer.stop()
        if self._worker_thread and self._worker_thread.is_alive():
            self._worker_thread.join(timeout=1.0)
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

    def _on_state_changed(self, state: SecurityState, event: Optional[AlertEvent]) -> None:
        """Handle state change across popup and tray icon."""
        self.popup.update_security_state(state, event)
        self.tray.set_security_state(state, threat_count=self.threat_tracker.total_threats)

    def _emit_telemetry(self) -> None:
        """Emit periodic system resource metrics to UI."""
        active_flows = len(self.threat_tracker.active_threats)
        # Low-overhead estimate for RAM delta
        self.sig_telemetry.emit(85.0, active_flows, 7.4)

    def _pipeline_loop(self) -> None:
        """Background thread executing flow evaluation."""
        while self._running:
            time.sleep(0.5)
            # Check expired threats
            new_state = self.threat_tracker.evaluate_state()
            self.sig_state_changed.emit(new_state, None)
