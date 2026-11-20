"""Settings Configuration Dialog for EdgeGuard NIDS.

Provides configuration for network capture interfaces, detection thresholds,
firewall auto-block, and OS-level notifications in WARP/macOS style.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from pathlib import Path
from typing import Any, Callable, Dict, Optional
from PySide6.QtCore import QSize, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QDialog, QFrame, QHBoxLayout,
    QLabel, QPushButton, QVBoxLayout
)
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from ...config import get_resource_path


class SettingsWindow(QDialog):
    """System configuration modal dialog for EdgeGuard NIDS."""

    settings_saved = Signal(dict)
    INTERFACES = ["en0 (Wi-Fi Cục Bộ)", "eth0 (Cáp Mạng)", "Mô phỏng (Simulation)"]
    THRESHOLDS = ["Tiêu chuẩn (3 luồng / 3s)", "Nhạy cao (2 luồng / 3s)", "Thấp (5 luồng / 5s)"]

    def __init__(self, parent=None, is_dark: Optional[bool] = None,
                 initial_settings: Optional[Dict[str, Any]] = None,
                 on_save: Optional[Callable[[Dict[str, Any]], None]] = None):
        super().__init__(parent)
        self._theme_locked = is_dark is not None
        self._is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.on_save = on_save
        self.assets_dir = get_resource_path("assets")
        self.setWindowTitle("EdgeGuard NIDS - Cài Đặt Hệ Thống")
        self.setFixedSize(380, 360)
        self._build_ui()
        if initial_settings:
            self.set_settings(initial_settings)
        self._apply_theme()

    @property
    def is_dark(self) -> bool:
        return self._is_dark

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
        colors = get_colors(self.is_dark)
        s = "_dark" if self.is_dark else ""
        icon_path = self.assets_dir / f"icon_settings{s}.svg"
        if not icon_path.exists():
            icon_path = self.assets_dir / "icon_settings.svg"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))
            self.lbl_icon.setPixmap(QIcon(str(icon_path)).pixmap(QSize(22, 22)))
        self.btn_save.setStyleSheet(
            f"background-color: {colors.accent}; color: #FFFFFF; font-weight: 600;"
            "border: none; border-radius: 8px; padding: 6px 16px;"
        )

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        # Header
        header = QHBoxLayout()
        header.setSpacing(10)
        self.lbl_icon = QLabel(self)
        self.lbl_icon.setFixedSize(24, 24)
        title_box = QVBoxLayout()
        title_box.setSpacing(1)
        lbl_title, lbl_sub = QLabel("Cài Đặt Hệ Thống", self), QLabel("Cấu hình giám sát biên & tự động hóa", self)
        lbl_title.setObjectName("titleLabel")
        lbl_sub.setObjectName("subtitleLabel")
        title_box.addWidget(lbl_title)
        title_box.addWidget(lbl_sub)
        header.addWidget(self.lbl_icon)
        header.addLayout(title_box)
        header.addStretch()
        layout.addLayout(header)

        # Settings Card Frame
        card = QFrame(self)
        card.setObjectName("telemetryCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 12, 14, 12)
        card_layout.setSpacing(10)

        # Network interface
        lbl_iface = QLabel("Giao tiếp mạng giám sát:", card)
        lbl_iface.setStyleSheet("font-weight: 600; font-size: 12px;")
        self.combo_interface = QComboBox(card)
        self.combo_interface.addItems(self.INTERFACES)
        card_layout.addWidget(lbl_iface)
        card_layout.addWidget(self.combo_interface)

        # Detection threshold
        lbl_thresh = QLabel("Ngưỡng phát hiện quét cổng:", card)
        lbl_thresh.setStyleSheet("font-weight: 600; font-size: 12px;")
        self.combo_threshold = QComboBox(card)
        self.combo_threshold.addItems(self.THRESHOLDS)
        card_layout.addWidget(lbl_thresh)
        card_layout.addWidget(self.combo_threshold)

        # Checkboxes
        self.chk_auto_block = QCheckBox("Tự động kích hoạt tường lửa cô lập IP kẻ tấn công", card)
        self.chk_auto_block.setChecked(True)
        self.chk_desktop_notify = QCheckBox("Bật thông báo hệ điều hành khi có nguy cơ", card)
        self.chk_desktop_notify.setChecked(True)
        card_layout.addWidget(self.chk_auto_block)
        card_layout.addWidget(self.chk_desktop_notify)

        layout.addWidget(card)
        layout.addStretch()

        # Action Buttons
        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)
        self.btn_close, self.btn_save = QPushButton("Đóng", self), QPushButton("Lưu Cài Đặt", self)
        self.btn_close.clicked.connect(self.reject)
        self.btn_save.clicked.connect(self.save)
        btn_box.addStretch()
        btn_box.addWidget(self.btn_close)
        btn_box.addWidget(self.btn_save)
        layout.addLayout(btn_box)

    def get_settings(self) -> Dict[str, Any]:
        """Retrieve current configuration parameters as dictionary."""
        return {
            "interface": self.combo_interface.currentText(),
            "threshold": self.combo_threshold.currentText(),
            "auto_block": self.chk_auto_block.isChecked(),
            "desktop_notify": self.chk_desktop_notify.isChecked(),
        }

    def set_settings(self, settings: Dict[str, Any]) -> None:
        """Apply dictionary configuration values to UI controls."""
        if "interface" in settings and self.combo_interface.findText(settings["interface"]) >= 0:
            self.combo_interface.setCurrentIndex(self.combo_interface.findText(settings["interface"]))
        if "threshold" in settings and self.combo_threshold.findText(settings["threshold"]) >= 0:
            self.combo_threshold.setCurrentIndex(self.combo_threshold.findText(settings["threshold"]))
        if "auto_block" in settings:
            self.chk_auto_block.setChecked(bool(settings["auto_block"]))
        if "desktop_notify" in settings:
            self.chk_desktop_notify.setChecked(bool(settings["desktop_notify"]))

    def save(self) -> None:
        """Emit saved settings signal and accept dialog."""
        data = self.get_settings()
        self.settings_saved.emit(data)
        if self.on_save:
            self.on_save(data)
        self.accept()
