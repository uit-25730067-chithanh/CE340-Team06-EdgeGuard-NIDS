"""System tray icon manager for EdgeGuard NIDS Desktop GUI.

Handles tray icon states (Secure, Monitoring, Alert) and direct radar popup toggling.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QSystemTrayIcon

from ..state import SecurityState
from .i18n import tr

try:
    from src.config import get_resource_path
except ImportError:
    from ...config import get_resource_path


class EdgeGuardTrayIcon(QSystemTrayIcon):
    """System tray icon with stateful icons and direct radar window interaction."""

    def _load_icon(self, base_name: str) -> QIcon:
        for ext in (".svg", ".png"):
            p = self.assets_dir / f"{base_name}{ext}"
            if p.exists():
                return QIcon(str(p))
        return QIcon()

    def __init__(self, parent=None, on_toggle_popup: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.on_toggle_popup = on_toggle_popup
        self.assets_dir = get_resource_path("assets")

        self._icons = {
            SecurityState.SECURE: self._load_icon("icon_secure"),
            SecurityState.MONITORING: self._load_icon("icon_monitoring"),
            SecurityState.ALERT: self._load_icon("icon_alert"),
        }

        self.setIcon(self._icons[SecurityState.SECURE])
        self.setToolTip("EdgeGuard NIDS")

        # Headless/Programmatic actions (without context menu collision on macOS)
        from PySide6.QtGui import QAction
        self.action_forensics = QAction(self)
        self.action_settings = QAction(self)
        self.action_toggle_guard = QAction(self)
        self.action_quit = QAction(self)
        self._last_state, self._last_threat_count = SecurityState.SECURE, 0
        self.update_language()

        # Direct click strictly triggers the radar popup without context menu collision
        self.activated.connect(self._on_tray_activated)

    def update_language(self) -> None:
        """Update actions and tooltips when language toggles."""
        self.action_forensics.setText(tr("action_forensics"))
        self.action_settings.setText(tr("action_settings"))
        self.action_toggle_guard.setText(tr("action_pause"))
        self.action_quit.setText(tr("action_quit"))
        self.set_security_state(getattr(self, "_last_state", SecurityState.SECURE), getattr(self, "_last_threat_count", 0))

    def _on_tray_activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        """Handle single-click or double-click to blossom the radar popup window."""
        if reason in (
            QSystemTrayIcon.Trigger,
            QSystemTrayIcon.DoubleClick,
            QSystemTrayIcon.MiddleClick,
            QSystemTrayIcon.Context,
        ):
            if self.on_toggle_popup:
                self.on_toggle_popup()

    def set_security_state(self, state: SecurityState, threat_count: int = 0) -> None:
        """Update tray icon and tooltip to reflect new security state."""
        self._last_state, self._last_threat_count = state, threat_count
        icon = self._icons.get(state, self._icons[SecurityState.SECURE])
        self.setIcon(icon)

        if state == SecurityState.ALERT:
            tip = f"EdgeGuard NIDS - {tr('state_alert')}: {threat_count}"
        elif state == SecurityState.MONITORING:
            tip = f"EdgeGuard NIDS - {tr('state_monitoring')}"
        else:
            tip = f"EdgeGuard NIDS - {tr('state_secure')}"
        self.setToolTip(tip)
