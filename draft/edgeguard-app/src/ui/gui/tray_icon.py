"""System tray icon manager for EdgeGuard NIDS Desktop GUI.

Handles tray icon states (Secure, Monitoring, Alert), right-click context menu,
and left-click popup window toggling.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from pathlib import Path
from typing import Callable, Optional
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QMenu, QSystemTrayIcon

from ..state import SecurityState


class EdgeGuardTrayIcon(QSystemTrayIcon):
    """System tray icon with stateful icons and interactive context menu."""

    def __init__(self, parent=None, on_toggle_popup: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.on_toggle_popup = on_toggle_popup
        self.assets_dir = Path(__file__).resolve().parent.parent.parent / "assets"

        self._icons = {
            SecurityState.SECURE: QIcon(str(self.assets_dir / "icon_secure.png")),
            SecurityState.MONITORING: QIcon(str(self.assets_dir / "icon_monitoring.png")),
            SecurityState.ALERT: QIcon(str(self.assets_dir / "icon_alert.png")),
        }

        self.setIcon(self._icons[SecurityState.SECURE])
        self.setToolTip("EdgeGuard NIDS: Secure (0 threats)")
        self._build_context_menu()

        self.activated.connect(self._on_tray_activated)

    def _build_context_menu(self) -> None:
        """Construct system tray right-click menu."""
        menu = QMenu()

        self.action_open = QAction("Open Guard", self)
        if self.on_toggle_popup:
            self.action_open.triggered.connect(self.on_toggle_popup)
        menu.addAction(self.action_open)

        self.action_forensics = QAction("Forensic Logs...", self)
        menu.addAction(self.action_forensics)

        menu.addSeparator()

        self.action_toggle_guard = QAction("Pause Monitoring", self)
        self.action_toggle_guard.setCheckable(True)
        menu.addAction(self.action_toggle_guard)

        menu.addSeparator()

        self.action_quit = QAction("Quit EdgeGuard", self)
        menu.addAction(self.action_quit)

        self.setContextMenu(menu)

    def _on_tray_activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        """Handle single-click or double-click to toggle the popup window."""
        if reason in (QSystemTrayIcon.Trigger, QSystemTrayIcon.DoubleClick):
            if self.on_toggle_popup:
                self.on_toggle_popup()

    def set_security_state(self, state: SecurityState, threat_count: int = 0) -> None:
        """Update tray icon and tooltip to reflect new security state."""
        icon = self._icons.get(state, self._icons[SecurityState.SECURE])
        self.setIcon(icon)

        state_names = {
            SecurityState.SECURE: "Secure (Protected)",
            SecurityState.MONITORING: "Monitoring (Active Sweep)",
            SecurityState.ALERT: f"ALERT: {threat_count} Threats Detected!",
        }
        self.setToolTip(f"EdgeGuard NIDS: {state_names.get(state, 'Active')}")
