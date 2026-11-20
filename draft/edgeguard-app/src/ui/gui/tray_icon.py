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

try:
    from src.config import get_resource_path
except ImportError:
    from ...config import get_resource_path


class EdgeGuardTrayIcon(QSystemTrayIcon):
    """System tray icon with stateful icons and interactive context menu."""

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
        self.setToolTip("EdgeGuard NIDS - Bảo Vệ Wi-Fi")
        self._build_context_menu()
        self.activated.connect(self._on_tray_activated)

    def _build_context_menu(self) -> None:
        """Construct system tray right-click menu."""
        menu = QMenu()

        self.action_open = QAction("Mở Cửa Sổ Radar", self)
        if self.on_toggle_popup:
            self.action_open.triggered.connect(self.on_toggle_popup)
        menu.addAction(self.action_open)

        self.action_forensics = QAction("Xem Nhật Ký Điều Tra (Forensics)", self)
        menu.addAction(self.action_forensics)

        self.action_settings = QAction("Cài Đặt Hệ Thống", self)
        menu.addAction(self.action_settings)

        menu.addSeparator()

        self.action_toggle_guard = QAction("Dừng Giám Sát", self)
        self.action_toggle_guard.setCheckable(True)
        self.action_toggle_guard.toggled.connect(self._on_toggle_guard)
        menu.addAction(self.action_toggle_guard)

        menu.addSeparator()

        self.action_quit = QAction("Thoát Ứng Dụng", self)
        menu.addAction(self.action_quit)

        self.setContextMenu(menu)

    def _on_toggle_guard(self, checked: bool) -> None:
        """Toggle menu action label between Pause and Resume."""
        self.action_toggle_guard.setText("Tiếp Tục Giám Sát" if checked else "Dừng Giám Sát")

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
            SecurityState.SECURE: "Mạng An Toàn",
            SecurityState.MONITORING: "Đang Giám Sát",
            SecurityState.ALERT: f"CẢNH BÁO: {threat_count} Mối Đe Dọa!",
        }
        self.setToolTip(f"EdgeGuard NIDS - {state_names.get(state, 'Bảo Vệ Wi-Fi')}")
