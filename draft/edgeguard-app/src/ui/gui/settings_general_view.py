"""General settings configuration panel for EdgeGuard NIDS.

Contains language, network interface, threshold, and automation controls.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Dict
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget
from .i18n import get_language, set_language, tr
from ...capture.interfaces import detect_network_interfaces


class SettingsGeneralView(QWidget):
    """General configuration form widget with grouped inset cards."""

    language_changed = Signal(str)

    THRESHOLD_KEYS = [
        ("thresh_standard", "3"),
        ("thresh_sensitive", "2"),
        ("thresh_low", "5"),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(4, 4, 4, 4)
        main_layout.setSpacing(10)

        # Card 1: Network & AI Engine
        self.card_engine = QFrame(self)
        self.card_engine.setObjectName("groupCard")
        c1_layout = QVBoxLayout(self.card_engine)
        c1_layout.setContentsMargins(14, 12, 14, 12); c1_layout.setSpacing(8)

        self.lbl_card1_title = QLabel(self.card_engine)
        self.lbl_card1_title.setStyleSheet("font-weight: 700; font-size: 13px;")
        c1_layout.addWidget(self.lbl_card1_title)

        # Network interface (Auto-detected)
        self.lbl_iface = QLabel(self.card_engine)
        self.lbl_iface.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_interface = QComboBox(self.card_engine)
        self._populate_interfaces()
        c1_layout.addWidget(self.lbl_iface)
        c1_layout.addWidget(self.combo_interface)

        # Detection threshold
        self.lbl_thresh = QLabel(self.card_engine)
        self.lbl_thresh.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_threshold = QComboBox(self.card_engine)
        self._populate_thresholds()
        c1_layout.addWidget(self.lbl_thresh)
        c1_layout.addWidget(self.combo_threshold)

        # Checkbox Auto Block
        self.chk_auto_block = QCheckBox(self.card_engine)
        self.chk_auto_block.setChecked(True)
        c1_layout.addWidget(self.chk_auto_block)
        main_layout.addWidget(self.card_engine)

        # Card 2: System Preferences & Language
        self.card_system = QFrame(self)
        self.card_system.setObjectName("groupCard")
        c2_layout = QVBoxLayout(self.card_system)
        c2_layout.setContentsMargins(14, 12, 14, 12); c2_layout.setSpacing(8)

        self.lbl_card2_title = QLabel(self.card_system)
        self.lbl_card2_title.setStyleSheet("font-weight: 700; font-size: 13px;")
        c2_layout.addWidget(self.lbl_card2_title)

        self.chk_desktop_notify = QCheckBox(self.card_system)
        self.chk_desktop_notify.setChecked(True)
        c2_layout.addWidget(self.chk_desktop_notify)

        # Language selection
        self.lbl_lang = QLabel(self.card_system)
        self.lbl_lang.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_lang = QComboBox(self.card_system)
        self.combo_lang.addItem("Tiếng Việt (vi)", "vi")
        self.combo_lang.addItem("English (en)", "en")
        idx = 0 if get_language() == "vi" else 1
        self.combo_lang.setCurrentIndex(idx)
        self.combo_lang.currentIndexChanged.connect(self._on_lang_changed)
        c2_layout.addWidget(self.lbl_lang)
        c2_layout.addWidget(self.combo_lang)
        main_layout.addWidget(self.card_system)

        # Footer notes
        self.lbl_engine_note = QLabel(self)
        self.lbl_engine_note.setObjectName("subtitleLabel")
        self.lbl_engine_note.setStyleSheet("font-size: 11px;")
        main_layout.addWidget(self.lbl_engine_note)
        main_layout.addStretch()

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
        lang_code = self.combo_lang.currentData()
        if lang_code:
            set_language(lang_code)
            self.update_language()
            self.language_changed.emit(lang_code)

    def update_language(self) -> None:
        self.lbl_card1_title.setText(tr("card_engine"))
        self.lbl_card2_title.setText(tr("card_system"))
        self.lbl_iface.setText(tr("label_interface"))
        self.lbl_thresh.setText(tr("label_threshold"))
        self.chk_auto_block.setText(tr("chk_auto_block"))
        self.chk_desktop_notify.setText(tr("chk_desktop_notify"))
        self.lbl_lang.setText(tr("label_language"))
        self.lbl_engine_note.setText(tr("about_specs"))
        self._populate_thresholds()

    def get_settings(self) -> Dict[str, Any]:
        return {
            "interface": self.combo_interface.currentData() or "en0",
            "threshold": self.combo_threshold.currentData() or "3",
            "auto_block": self.chk_auto_block.isChecked(),
            "desktop_notify": self.chk_desktop_notify.isChecked(),
            "language": self.combo_lang.currentData() or "vi",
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
        if "language" in settings:
            idx = self.combo_lang.findData(settings["language"])
            if idx >= 0: self.combo_lang.setCurrentIndex(idx)
