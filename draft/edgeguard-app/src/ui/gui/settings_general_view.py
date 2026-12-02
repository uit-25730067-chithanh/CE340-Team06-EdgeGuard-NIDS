"""General settings configuration panel for EdgeGuard NIDS.

Structured matching Cloudflare WARP macOS Preferences: unified group card,
connectivity information, device identity, notifications, and footer updates.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Dict
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QMessageBox, QPushButton, QVBoxLayout
)
from .i18n import get_language, set_language, tr
from ...capture.interfaces import detect_network_interfaces


class SettingsGeneralView(QFrame):
    """General configuration form widget matching Cloudflare WARP Preferences."""

    language_changed = Signal(str)
    setting_changed = Signal()

    THRESHOLD_KEYS = [("thresh_standard", "3"), ("thresh_sensitive", "2"), ("thresh_low", "5")]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("prefPanel")
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(18, 16, 18, 14); main_layout.setSpacing(10)

        # 1. Inner White Card (WARP Style Inner Container)
        self.card_main = QFrame(self); self.card_main.setObjectName("innerCard")
        c_layout = QVBoxLayout(self.card_main)
        c_layout.setContentsMargins(18, 14, 18, 14); c_layout.setSpacing(8)

        # Section 1: Connectivity information
        self.lbl_card1_title = QLabel(self.card_main)
        self.lbl_card1_title.setStyleSheet("font-weight: 700; font-size: 13px;")
        c_layout.addWidget(self.lbl_card1_title)

        grid1 = QGridLayout(); grid1.setContentsMargins(6, 2, 6, 2); grid1.setSpacing(6)
        grid1.setColumnMinimumWidth(0, 160); grid1.setColumnStretch(1, 1)

        self.lbl_conn_status = QLabel(self.card_main); self.lbl_conn_status.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.val_conn_status = QLabel("EdgeGuard Active (1D-CNN INT8)", self.card_main)
        grid1.addWidget(self.lbl_conn_status, 0, 0); grid1.addWidget(self.val_conn_status, 0, 1)

        self.lbl_proto = QLabel(self.card_main); self.lbl_proto.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.val_proto = QLabel("ONNX Runtime CPU (<0.5ms SLA)", self.card_main)
        grid1.addWidget(self.lbl_proto, 1, 0); grid1.addWidget(self.val_proto, 1, 1)

        self.lbl_iface = QLabel(self.card_main); self.lbl_iface.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_interface = QComboBox(self.card_main); self.combo_interface.setFixedWidth(270)
        self._populate_interfaces(); self.combo_interface.currentIndexChanged.connect(self._on_field_changed)
        grid1.addWidget(self.lbl_iface, 2, 0); grid1.addWidget(self.combo_interface, 2, 1)

        self.lbl_thresh = QLabel(self.card_main); self.lbl_thresh.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_threshold = QComboBox(self.card_main); self.combo_threshold.setFixedWidth(270)
        self._populate_thresholds(); self.combo_threshold.currentIndexChanged.connect(self._on_field_changed)
        grid1.addWidget(self.lbl_thresh, 3, 0); grid1.addWidget(self.combo_threshold, 3, 1)
        c_layout.addLayout(grid1)

        # Horizontal Divider
        h_div = QFrame(self.card_main); h_div.setObjectName("hDivider"); c_layout.addWidget(h_div)

        # Section 2: Your device
        self.lbl_card2_title = QLabel(self.card_main); self.lbl_card2_title.setStyleSheet("font-weight: 700; font-size: 13px;")
        c_layout.addWidget(self.lbl_card2_title)

        grid2 = QGridLayout(); grid2.setContentsMargins(6, 2, 6, 2); grid2.setSpacing(6)
        grid2.setColumnMinimumWidth(0, 160); grid2.setColumnStretch(1, 1)

        self.lbl_dev_conn = QLabel(self.card_main); self.lbl_dev_conn.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.val_dev_conn = QLabel("Ethernet / Wi-Fi", self.card_main)
        grid2.addWidget(self.lbl_dev_conn, 0, 0); grid2.addWidget(self.val_dev_conn, 0, 1)

        self.lbl_dev_ip = QLabel(self.card_main); self.lbl_dev_ip.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.val_dev_ip = QLabel("192.168.1.105", self.card_main)
        grid2.addWidget(self.lbl_dev_ip, 1, 0); grid2.addWidget(self.val_dev_ip, 1, 1)

        self.lbl_lang = QLabel(self.card_main); self.lbl_lang.setStyleSheet("font-weight: 600; font-size: 11px;")
        self.combo_lang = QComboBox(self.card_main); self.combo_lang.setFixedWidth(270)
        self.combo_lang.addItem("Tiếng Việt (vi)", "vi"); self.combo_lang.addItem("English (en)", "en")
        idx = 0 if get_language() == "vi" else 1
        self.combo_lang.setCurrentIndex(idx); self.combo_lang.currentIndexChanged.connect(self._on_lang_changed)
        grid2.addWidget(self.lbl_lang, 2, 0); grid2.addWidget(self.combo_lang, 2, 1)
        c_layout.addLayout(grid2)
        main_layout.addWidget(self.card_main)

        # 2. Options Below Card (WARP Style Checkboxes & Descriptions)
        sub_box = QVBoxLayout(); sub_box.setContentsMargins(6, 4, 6, 4); sub_box.setSpacing(6)
        self.chk_launch_login = QCheckBox(self); self.chk_launch_login.setChecked(True)
        self.lbl_launch_desc = QLabel(self); self.lbl_launch_desc.setObjectName("subtitleLabel")
        self.lbl_launch_desc.setStyleSheet("margin-left: 24px; font-size: 11px;")
        sub_box.addWidget(self.chk_launch_login); sub_box.addWidget(self.lbl_launch_desc)

        self.chk_desktop_notify = QCheckBox(self); self.chk_desktop_notify.setChecked(True)
        self.chk_desktop_notify.toggled.connect(self._on_field_changed)
        self.lbl_notify_desc = QLabel(self); self.lbl_notify_desc.setObjectName("subtitleLabel")
        self.lbl_notify_desc.setStyleSheet("margin-left: 24px; font-size: 11px;")
        sub_box.addWidget(self.chk_desktop_notify); sub_box.addWidget(self.lbl_notify_desc)

        self.chk_auto_block = QCheckBox(self); self.chk_auto_block.setChecked(False)
        self.chk_auto_block.toggled.connect(self._on_field_changed)
        sub_box.addWidget(self.chk_auto_block)
        main_layout.addLayout(sub_box)
        main_layout.addStretch()

        # 3. Bottom Footer Row: Version on Left, Check for Updates on Right (Image 1)
        footer_box = QHBoxLayout(); footer_box.setContentsMargins(6, 2, 6, 2)
        self.lbl_version_footer = QLabel(self); self.lbl_version_footer.setObjectName("subtitleLabel")
        self.lbl_version_footer.setStyleSheet("font-size: 11px;")
        self.btn_check_update = QPushButton(self)
        self.btn_check_update.clicked.connect(lambda: QMessageBox.information(self, tr("update_title"), tr("update_msg")))
        footer_box.addWidget(self.lbl_version_footer); footer_box.addStretch(); footer_box.addWidget(self.btn_check_update)
        main_layout.addLayout(footer_box)

        self.card_engine = self.card_main; self.card_system = self.card_main; self.lbl_engine_note = self.lbl_notify_desc

    def _populate_thresholds(self) -> None:
        cur = self.combo_threshold.currentData() or "3"
        self.combo_threshold.blockSignals(True); self.combo_threshold.clear()
        for k, v in self.THRESHOLD_KEYS: self.combo_threshold.addItem(tr(k), v)
        idx = self.combo_threshold.findData(cur)
        if idx >= 0: self.combo_threshold.setCurrentIndex(idx)
        self.combo_threshold.blockSignals(False)

    def _populate_interfaces(self) -> None:
        cur = self.combo_interface.currentData()
        self.combo_interface.blockSignals(True); self.combo_interface.clear()
        for iface in detect_network_interfaces(): self.combo_interface.addItem(iface.display_name, iface.id)
        if cur:
            idx = self.combo_interface.findData(cur)
            if idx >= 0: self.combo_interface.setCurrentIndex(idx)
        self.combo_interface.blockSignals(False)

    def _on_field_changed(self) -> None:
        self.setting_changed.emit()

    def _on_lang_changed(self, index: int) -> None:
        lang_code = self.combo_lang.currentData()
        if lang_code:
            set_language(lang_code); self.update_language()
            self.language_changed.emit(lang_code); self.setting_changed.emit()

    def update_language(self) -> None:
        is_vi = get_language() == "vi"
        self.lbl_card1_title.setText(tr("conn_info"))
        self.lbl_card2_title.setText(tr("your_device"))
        self.lbl_conn_status.setText("Trạng thái:" if is_vi else "Connection:")
        self.val_conn_status.setText(tr("conn_status_active"))
        self.lbl_proto.setText("Giao thức AI:" if is_vi else "AI protocol:")
        self.lbl_dev_conn.setText("Loại kết nối:" if is_vi else "Connection type:")
        self.lbl_dev_ip.setText("Địa chỉ IP:" if is_vi else "Device IP:")
        self.lbl_iface.setText(tr("label_interface"))
        self.lbl_thresh.setText(tr("label_threshold"))
        self.chk_launch_login.setText(tr("launch_at_login"))
        self.lbl_launch_desc.setText(tr("launch_at_login_desc"))
        self.chk_desktop_notify.setText(tr("chk_desktop_notify"))
        self.lbl_notify_desc.setText(tr("notify_desc"))
        self.chk_auto_block.setText(tr("chk_auto_block"))
        self.lbl_lang.setText(tr("label_language"))
        self.lbl_version_footer.setText("Phiên bản 1.0.0 (Bản dựng 2026.11)" if is_vi else "Version 1.0.0 (Build 2026.11)")
        self.btn_check_update.setText(tr("btn_check_update"))
        self._populate_thresholds(); self._populate_interfaces()

    def get_settings(self) -> Dict[str, Any]:
        return {
            "interface": self.combo_interface.currentData() or "en0",
            "threshold": self.combo_threshold.currentData() or "3",
            "auto_block": self.chk_auto_block.isChecked(),
            "desktop_notify": self.chk_desktop_notify.isChecked(),
            "language": self.combo_lang.currentData() or "vi",
        }

    def set_settings(self, settings: Dict[str, Any]) -> None:
        for k, combo in (("interface", self.combo_interface), ("threshold", self.combo_threshold), ("language", self.combo_lang)):
            if k in settings:
                idx = combo.findData(str(settings[k]))
                if idx >= 0: combo.setCurrentIndex(idx)
        if "auto_block" in settings: self.chk_auto_block.setChecked(bool(settings["auto_block"]))
        if "desktop_notify" in settings: self.chk_desktop_notify.setChecked(bool(settings["desktop_notify"]))
