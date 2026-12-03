"""Settings Configuration Dialog for EdgeGuard NIDS.

Provides configuration tabs for detection settings, forensics, feedback and about.
Structured matching Cloudflare WARP Preferences dialog.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Callable, Dict, Optional
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QDialog, QLabel, QMessageBox, QPushButton, QTabWidget, QVBoxLayout
)
from .about_view import AboutView
from .blocked_ips_view import BlockedIpsView
from .forensic_view import ForensicView
from ..firewall_blocker import FirewallBlocker
from .i18n import get_language, tr
from .settings_general_view import SettingsGeneralView
from .support_view import SupportView
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from ...config import get_resource_path


class SettingsWindow(QDialog):
    """System configuration modal dialog matching Cloudflare WARP Preferences."""

    settings_saved = Signal(dict)
    language_changed = Signal(str)
    quit_requested = Signal()
    sig_test_warn = Signal()
    sig_test_attack = Signal()

    def __init__(self, parent=None, is_dark: Optional[bool] = None,
                 initial_settings: Optional[Dict[str, Any]] = None,
                 on_save: Optional[Callable[[Dict[str, Any]], None]] = None,
                 on_quit: Optional[Callable[[], None]] = None,
                 on_open_forensics: Optional[Callable[[], None]] = None,
                 firewall: Optional[FirewallBlocker] = None):
        super().__init__(parent)
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.on_save, self.on_quit, self.on_open_forensics, self.firewall = on_save, on_quit, on_open_forensics, firewall
        self.assets_dir = get_resource_path("assets")
        self.resize(720, 540)
        self.setMinimumSize(580, 480)
        self.setSizeGripEnabled(True)
        self.setWindowFlags(self.windowFlags() | Qt.WindowMinMaxButtonsHint)
        self._build_ui()
        if initial_settings:
            self.set_settings(initial_settings)
        self._apply_theme()
        self.update_language()

    @property
    def is_dark(self) -> bool: return self._is_dark
    @property
    def combo_interface(self): return self.general_view.combo_interface
    @property
    def combo_threshold(self): return self.general_view.combo_threshold
    @property
    def chk_auto_block(self): return self.general_view.chk_auto_block
    @property
    def chk_desktop_notify(self): return self.general_view.chk_desktop_notify
    @property
    def combo_lang(self): return self.general_view.combo_lang

    @is_dark.setter
    def is_dark(self, val: bool) -> None:
        self._is_dark, self._theme_locked = val, True
        self._apply_theme()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if not getattr(self, "_theme_locked", False):
            self._is_dark = is_system_dark_mode()
        self._apply_theme(); self.blocked_view.refresh()

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        icon_path = self.assets_dir / "icon_settings.svg"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))
            self.lbl_icon.setPixmap(QIcon(str(icon_path)).pixmap(QSize(22, 22)))

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 12, 18, 14); layout.setSpacing(10)

        # Hidden compatibility labels
        self.lbl_icon, self.lbl_title, self.lbl_sub = QLabel(self), QLabel(self), QLabel(self)
        self.lbl_icon.hide(); self.lbl_title.hide(); self.lbl_sub.hide()

        # Tab Widget with Native Segmented Control Style (WARP Preferences Tabs)
        self.tabs = QTabWidget(self)
        self.tabs.tabBar().setElideMode(Qt.ElideNone)
        self.tabs.tabBar().setExpanding(False)

        self.general_view = SettingsGeneralView(self)
        self.general_view.language_changed.connect(self._on_lang_changed)
        self.general_view.setting_changed.connect(self._auto_save)

        self.forensic_view = ForensicView(self, is_dark=self.is_dark, on_popout=self.on_open_forensics)
        self.blocked_view = BlockedIpsView(self, firewall=self.firewall)
        self.support_view = SupportView(self, on_quit=self._handle_quit)
        self.about_view = AboutView(self, on_quit=self._handle_quit)
        self.about_view.sig_test_warn.connect(self.sig_test_warn.emit)
        self.about_view.sig_test_attack.connect(self.sig_test_attack.emit)

        self.tabs.addTab(self.general_view, "")
        self.tabs.addTab(self.forensic_view, "")
        self.tabs.addTab(self.blocked_view, "")
        self.tabs.addTab(self.support_view, "")
        self.tabs.addTab(self.about_view, "")
        self.tabs.currentChanged.connect(lambda idx: idx == 2 and self.blocked_view.refresh())
        layout.addWidget(self.tabs)

        # Footer references from general view
        self.lbl_version_footer = self.general_view.lbl_version_footer
        self.btn_check_update = self.general_view.btn_check_update

        # Hidden action buttons for test/programmatic compatibility
        self.btn_close = QPushButton(self); self.btn_close.hide()
        self.btn_save = QPushButton(self); self.btn_save.hide()
        self.btn_close.clicked.connect(self.reject)
        self.btn_save.clicked.connect(self.save)

    def _auto_save(self) -> None:
        cfg = self.get_settings()
        if self.on_save: self.on_save(cfg)
        self.settings_saved.emit(cfg)

    def _on_lang_changed(self, lang_code: str) -> None:
        self.update_language()
        self.language_changed.emit(lang_code)

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()
        self.reject()

    def update_language(self) -> None:
        """Update texts across all tabs according to active language."""
        self.setWindowTitle("EdgeGuard NIDS - Cài Đặt Hệ Thống (Preferences)" if get_language() == "vi" else "Preferences - EdgeGuard NIDS")
        self.tabs.setTabText(0, tr("tab_general"))
        self.tabs.setTabText(1, tr("tab_forensics"))
        self.tabs.setTabText(2, tr("tab_blocked"))
        self.tabs.setTabText(3, tr("tab_support"))
        self.tabs.setTabText(4, tr("tab_about"))
        self.general_view.update_language()
        self.forensic_view.update_language()
        self.blocked_view.update_language()
        self.support_view.update_language()
        self.about_view.update_language()

    def get_settings(self) -> Dict[str, Any]:
        return self.general_view.get_settings()

    def set_settings(self, settings: Dict[str, Any]) -> None:
        self.general_view.set_settings(settings)

    def save(self) -> None:
        cfg = self.get_settings()
        if self.on_save: self.on_save(cfg)
        self.settings_saved.emit(cfg)
        self.accept()

    def closeEvent(self, event) -> None:
        self._auto_save()
        super().closeEvent(event)

    def add_flow_record(self, record: dict) -> None:
        self.forensic_view.add_flow_record(record)
