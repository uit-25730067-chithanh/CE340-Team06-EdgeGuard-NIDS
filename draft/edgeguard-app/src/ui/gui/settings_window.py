"""Settings Configuration Dialog for EdgeGuard NIDS.

Provides configuration tabs for detection settings and about/support.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Callable, Dict, Optional
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QTabWidget, QVBoxLayout
)
from .about_view import AboutView
from .forensic_view import ForensicView
from .i18n import tr
from .settings_general_view import SettingsGeneralView
from .support_view import SupportView
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from ...config import get_resource_path


class SettingsWindow(QDialog):
    """System configuration modal dialog for EdgeGuard NIDS."""

    settings_saved = Signal(dict)
    language_changed = Signal(str)
    quit_requested = Signal()

    def __init__(self, parent=None, is_dark: Optional[bool] = None,
                 initial_settings: Optional[Dict[str, Any]] = None,
                 on_save: Optional[Callable[[Dict[str, Any]], None]] = None,
                 on_quit: Optional[Callable[[], None]] = None,
                 on_open_forensics: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.on_save, self.on_quit, self.on_open_forensics = on_save, on_quit, on_open_forensics
        self.assets_dir = get_resource_path("assets")
        self.setFixedSize(460, 440)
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
        self._apply_theme()

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        icon_path = self.assets_dir / "icon_settings.svg"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))
            self.lbl_icon.setPixmap(QIcon(str(icon_path)).pixmap(QSize(22, 22)))

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(10)

        # Header
        header = QHBoxLayout()
        header.setSpacing(10)
        self.lbl_icon = QLabel(self)
        self.lbl_icon.setFixedSize(24, 24)
        title_box = QVBoxLayout()
        title_box.setSpacing(1)
        self.lbl_title, self.lbl_sub = QLabel(self), QLabel(self)
        self.lbl_title.setObjectName("titleLabel")
        self.lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(self.lbl_title)
        title_box.addWidget(self.lbl_sub)
        header.addWidget(self.lbl_icon)
        header.addLayout(title_box)
        header.addStretch()
        layout.addLayout(header)

        # Tab Widget
        self.tabs = QTabWidget(self)
        self.tabs.tabBar().setElideMode(Qt.ElideNone)
        self.general_view = SettingsGeneralView(self)
        self.general_view.language_changed.connect(self._on_lang_changed)
        self.forensic_view = ForensicView(self, is_dark=self.is_dark, on_popout=self.on_open_forensics)
        self.about_view = AboutView(self, on_quit=self._handle_quit)
        self.support_view = SupportView(self, on_quit=self._handle_quit)

        self.tabs.addTab(self.general_view, "")
        self.tabs.addTab(self.forensic_view, "")
        self.tabs.addTab(self.about_view, "")
        self.tabs.addTab(self.support_view, "")
        layout.addWidget(self.tabs)
        layout.addStretch()

        # Action Buttons
        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)
        self.btn_close = QPushButton(self)
        self.btn_save = QPushButton(self)
        self.btn_save.setObjectName("primaryButton")
        self.btn_close.clicked.connect(self.reject)
        self.btn_save.clicked.connect(self.save)
        btn_box.addStretch()
        btn_box.addWidget(self.btn_close)
        btn_box.addWidget(self.btn_save)
        layout.addLayout(btn_box)

    def _on_lang_changed(self, lang_code: str) -> None:
        self.update_language()
        self.language_changed.emit(lang_code)

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit:
            self.on_quit()
        self.reject()

    def update_language(self) -> None:
        """Update texts across all tabs according to active language."""
        self.setWindowTitle(tr("settings_title"))
        self.lbl_title.setText(tr("settings_header"))
        self.lbl_sub.setText(tr("settings_sub"))
        self.btn_close.setText(tr("btn_close"))
        self.btn_save.setText(tr("btn_save"))
        self.tabs.setTabText(0, tr("tab_general"))
        self.tabs.setTabText(1, tr("tab_forensics"))
        self.tabs.setTabText(2, tr("tab_about"))
        self.tabs.setTabText(3, tr("tab_support"))
        self.general_view.update_language()
        self.forensic_view.update_language()
        self.about_view.update_language()
        self.support_view.update_language()

    def add_flow_record(self, record: Dict[str, Any]) -> None:
        """Forward live flow record into forensic view tab."""
        self.forensic_view.add_flow_record(record)

    def get_settings(self) -> Dict[str, Any]:
        """Retrieve current configuration parameters."""
        return self.general_view.get_settings()

    def set_settings(self, settings: Dict[str, Any]) -> None:
        """Apply dictionary configuration values."""
        self.general_view.set_settings(settings)

    def save(self) -> None:
        """Emit saved settings signal and accept dialog."""
        data = self.get_settings()
        self.settings_saved.emit(data)
        if self.on_save:
            self.on_save(data)
        self.accept()
