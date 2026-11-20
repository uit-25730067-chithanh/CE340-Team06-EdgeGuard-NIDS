"""Preferences Configuration Window for EdgeGuard NIDS.

Directly modeled after Cloudflare WARP Preferences window on macOS.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Callable, Dict, Optional
from PySide6.QtCore import QSize, Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QIcon
from PySide6.QtWidgets import (
    QCheckBox, QDialog, QHBoxLayout, QLabel, QPushButton, QTabWidget, QVBoxLayout, QWidget
)
from .about_view import AboutView
from .preferences_card import PreferencesCard
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from ...config import get_resource_path

REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class SettingsWindow(QDialog):
    """System preferences modal window modeled after Cloudflare WARP."""

    settings_saved = Signal(dict)
    language_changed = Signal(str)
    quit_requested = Signal()

    def __init__(self, parent=None, is_dark: Optional[bool] = None,
                 initial_settings: Optional[Dict[str, Any]] = None,
                 on_save: Optional[Callable[[Dict[str, Any]], None]] = None,
                 on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.on_save, self.on_quit = on_save, on_quit
        self.assets_dir = get_resource_path("assets")
        self.setWindowTitle("Cài Đặt Hệ Thống (Preferences)")
        self.setFixedSize(480, 520)
        self._build_ui()
        if initial_settings:
            self.set_settings(initial_settings)
        self._apply_theme()

    @property
    def is_dark(self) -> bool: return self._is_dark
    @is_dark.setter
    def is_dark(self, val: bool) -> None:
        self._is_dark, self._theme_locked = val, True; self._apply_theme()

    @property
    def combo_interface(self): return self.pref_card.combo_interface
    @property
    def combo_threshold(self): return self.pref_card.combo_threshold
    @property
    def chk_auto_block(self): return self.pref_card.chk_auto_block
    @property
    def chk_desktop_notify(self): return self.pref_card.chk_desktop_notify
    @property
    def combo_lang(self): return self.pref_card.combo_lang

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if not getattr(self, "_theme_locked", False):
            self._is_dark = is_system_dark_mode()
        self._apply_theme()

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        colors = get_colors(self.is_dark)
        icon_path = self.assets_dir / "icon_settings.svg"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))
        self.btn_save.setStyleSheet(
            f"background-color: {colors.accent}; color: #FFFFFF; font-weight: 600;"
            "border: none; border-radius: 6px; padding: 6px 16px;"
        )

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(12)

        # Tab Widget (Segmented Control Pill Style)
        self.tabs = QTabWidget(self)
        self.tabs.tabBar().setElideMode(Qt.ElideNone)
        self.pref_card = PreferencesCard(self)
        self.about_view = AboutView(self, on_quit=self._handle_quit)

        self.tabs.addTab(self.pref_card, "General")
        self.tabs.addTab(self.about_view, "About & Team")
        layout.addWidget(self.tabs)

        # macOS Launch at login checkbox
        self.chk_login = QCheckBox("Launch at login", self)
        self.chk_login.setChecked(True)
        self.lbl_login_sub = QLabel("Automatically start EdgeGuard NIDS when you login to your Mac.", self)
        self.lbl_login_sub.setObjectName("subtitleLabel")
        layout.addWidget(self.chk_login)
        layout.addWidget(self.lbl_login_sub)

        # Footer version and update
        footer = QHBoxLayout()
        self.lbl_ver = QLabel("Version 1.0.0 (1D-CNN INT8)", self)
        self.lbl_ver.setObjectName("subtitleLabel")
        self.btn_updates = QPushButton("Check for Updates", self)
        self.btn_updates.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL + "/releases")))
        footer.addWidget(self.lbl_ver)
        footer.addStretch()
        footer.addWidget(self.btn_updates)
        layout.addLayout(footer)

        # Action Buttons
        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)
        self.btn_close, self.btn_save = QPushButton("Close", self), QPushButton("Save Settings", self)
        self.btn_close.clicked.connect(self.reject)
        self.btn_save.clicked.connect(self.save)
        btn_box.addStretch()
        btn_box.addWidget(self.btn_close)
        btn_box.addWidget(self.btn_save)
        layout.addLayout(btn_box)

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()
        self.reject()

    def update_language(self) -> None:
        self.about_view.update_language()

    def get_settings(self) -> Dict[str, Any]:
        return {
            "interface": self.combo_interface.currentData() or "en0",
            "threshold": self.combo_threshold.currentData() or "3",
            "auto_block": self.chk_auto_block.isChecked(),
            "desktop_notify": self.chk_desktop_notify.isChecked(),
        }

    def set_settings(self, settings: Dict[str, Any]) -> None:
        if "interface" in settings:
            idx = self.combo_interface.findData(settings["interface"])
            if idx >= 0: self.combo_interface.setCurrentIndex(idx)
        if "threshold" in settings:
            idx = self.combo_threshold.findData(str(settings["threshold"]))
            if idx >= 0: self.combo_threshold.setCurrentIndex(idx)
        if "auto_block" in settings:
            self.chk_auto_block.setChecked(bool(settings["auto_block"]))
        if "desktop_notify" in settings:
            self.chk_desktop_notify.setChecked(bool(settings["desktop_notify"]))

    def save(self) -> None:
        data = self.get_settings()
        self.settings_saved.emit(data)
        if self.on_save: self.on_save(data)
        self.accept()
