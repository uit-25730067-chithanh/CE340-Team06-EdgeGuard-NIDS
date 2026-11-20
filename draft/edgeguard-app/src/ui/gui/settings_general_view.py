"""General settings configuration panel for EdgeGuard NIDS.

Contains language, network interface, threshold, and automation controls.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Dict
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QCheckBox, QComboBox, QFrame, QLabel, QVBoxLayout
from .i18n import get_language, set_language, tr
from ...capture.interfaces import detect_network_interfaces


class SettingsGeneralView(QFrame):
    """General configuration form widget."""

    language_changed = Signal(str)

    THRESHOLDS = [
        ("Tiêu chuẩn (3 luồng / 3s)", "3"),
        ("Nhạy cao (2 luồng / 3s)", "2"),
        ("Thấp (5 luồng / 5s)", "5"),
    ]

    THRESHOLD_KEYS = [
        ("thresh_standard", "3"),
        ("thresh_sensitive", "2"),
        ("thresh_low", "5"),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("telemetryCard")
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(8)

        # Language selection
        self.lbl_lang = QLabel(self)
        self.lbl_lang.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_lang = QComboBox(self)
        self.combo_lang.addItem("Tiếng Việt (vi)", "vi")
        self.combo_lang.addItem("English (en)", "en")
        idx = 0 if get_language() == "vi" else 1
        self.combo_lang.setCurrentIndex(idx)
        self.combo_lang.currentIndexChanged.connect(self._on_lang_changed)
        layout.addWidget(self.lbl_lang)
        layout.addWidget(self.combo_lang)

        # Network interface (Auto-detected)
        self.lbl_iface = QLabel(self)
        self.lbl_iface.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_interface = QComboBox(self)
        self._populate_interfaces()
        layout.addWidget(self.lbl_iface)
        layout.addWidget(self.combo_interface)

        # Detection threshold
        self.lbl_thresh = QLabel(self)
        self.lbl_thresh.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_threshold = QComboBox(self)
        self._populate_thresholds()
        layout.addWidget(self.lbl_thresh)
        layout.addWidget(self.combo_threshold)

        # Checkboxes with crisp checkmark indicator
        self.chk_auto_block = QCheckBox(self)
        self.chk_auto_block.setChecked(True)
        self.chk_desktop_notify = QCheckBox(self)
        self.chk_desktop_notify.setChecked(True)
        layout.addWidget(self.chk_auto_block)
        layout.addWidget(self.chk_desktop_notify)

    def _populate_thresholds(self) -> None:
        cur_val = self.combo_threshold.currentData() or "3"
        self.combo_threshold.blockSignals(True)
        self.combo_threshold.clear()
        for key, val in self.THRESHOLD_KEYS:
            self.combo_threshold.addItem(tr(key), val)
        idx = self.combo_threshold.findData(cur_val)
        if idx >= 0:
            self.combo_threshold.setCurrentIndex(idx)
        self.combo_threshold.blockSignals(False)

    def _populate_interfaces(self) -> None:
        cur_val = self.combo_interface.currentData()
        self.combo_interface.blockSignals(True)
        self.combo_interface.clear()
        for iface in detect_network_interfaces():
            self.combo_interface.addItem(iface.display_name, iface.id)
        if cur_val:
            idx = self.combo_interface.findData(cur_val)
            if idx >= 0:
                self.combo_interface.setCurrentIndex(idx)
        self.combo_interface.blockSignals(False)

    def _on_lang_changed(self, index: int) -> None:
        lang_code = self.combo_lang.currentData() or "vi"
        set_language(lang_code)
        self.update_language()
        self.language_changed.emit(lang_code)

    def update_language(self) -> None:
        """Update texts and all option labels according to active language."""
        self.lbl_lang.setText(tr("label_language"))
        self.lbl_iface.setText(tr("label_interface"))
        self.lbl_thresh.setText(tr("label_threshold"))
        self.chk_auto_block.setText(tr("chk_auto_block"))
        self.chk_desktop_notify.setText(tr("chk_desktop_notify"))
        self._populate_thresholds()
        self._populate_interfaces()

    def get_settings(self) -> Dict[str, Any]:
        """Retrieve form values as dictionary."""
        return {
            "language": self.combo_lang.currentData() or get_language(),
            "interface": self.combo_interface.currentData() or "en0",
            "interface_name": self.combo_interface.currentText(),
            "threshold": self.combo_threshold.currentData() or "3",
            "auto_block": self.chk_auto_block.isChecked(),
            "desktop_notify": self.chk_desktop_notify.isChecked(),
        }

    def set_settings(self, settings: Dict[str, Any]) -> None:
        """Apply dictionary configuration values."""
        if "language" in settings:
            idx = self.combo_lang.findData(settings["language"])
            if idx >= 0: self.combo_lang.setCurrentIndex(idx)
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
