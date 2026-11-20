"""Preferences Card view for EdgeGuard NIDS.

Directly modeled after Cloudflare WARP Preferences layout on macOS.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Any, Dict
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
)
from .i18n import get_language, set_language, tr
from ...capture.interfaces import detect_network_interfaces

REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class PreferencesCard(QFrame):
    """Grouped key-value card matching Cloudflare WARP Preferences style."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("telemetryCard")
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        # Section 1: Connectivity Information
        lbl_sec1 = QLabel("Connectivity information", self)
        lbl_sec1.setStyleSheet("font-size: 13px; font-weight: 700; color: #111827;")
        layout.addWidget(lbl_sec1)

        grid1 = QVBoxLayout()
        grid1.setSpacing(6)
        grid1.addLayout(self._create_row("Connection:", "EdgeGuard NIDS (Public Wi-Fi Shield)"))
        grid1.addLayout(self._create_row("AI Engine:", "1D-CNN INT8 Quantized ONNX (2.81 KB)"))
        grid1.addLayout(self._create_row("Inference Runtime:", "100% On-Device CPU (0 VND)"))
        layout.addLayout(grid1)

        # Divider
        sep = QFrame(self)
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("background-color: #E5E7EB; max-height: 1px;")
        layout.addWidget(sep)

        # Section 2: Your Device
        lbl_sec2 = QLabel("Your device & network", self)
        lbl_sec2.setStyleSheet("font-size: 13px; font-weight: 700; color: #111827;")
        layout.addWidget(lbl_sec2)

        # Interface row with combo
        row_iface = QHBoxLayout()
        lbl_iface_title = QLabel("Connection type:", self)
        lbl_iface_title.setStyleSheet("color: #6B7280; font-size: 12px; min-width: 130px;")
        self.combo_interface = QComboBox(self)
        self.combo_interface.setFixedHeight(28)
        self._populate_interfaces()
        row_iface.addWidget(lbl_iface_title)
        row_iface.addWidget(self.combo_interface, stretch=1)
        layout.addLayout(row_iface)

        # Threshold row with combo
        row_thresh = QHBoxLayout()
        lbl_thresh_title = QLabel("Sensitivity threshold:", self)
        lbl_thresh_title.setStyleSheet("color: #6B7280; font-size: 12px; min-width: 130px;")
        self.combo_threshold = QComboBox(self)
        self.combo_threshold.setFixedHeight(28)
        self.combo_threshold.addItem("Tiêu chuẩn (3 luồng / 3s)", "3")
        self.combo_threshold.addItem("Nhạy cao (2 luồng / 3s)", "2")
        self.combo_threshold.addItem("Thấp (5 luồng / 5s)", "5")
        row_thresh.addWidget(lbl_thresh_title)
        row_thresh.addWidget(self.combo_threshold, stretch=1)
        layout.addLayout(row_thresh)

        # Language row with combo
        row_lang = QHBoxLayout()
        lbl_lang_title = QLabel("Language:", self)
        lbl_lang_title.setStyleSheet("color: #6B7280; font-size: 12px; min-width: 130px;")
        self.combo_lang = QComboBox(self)
        self.combo_lang.setFixedHeight(28)
        self.combo_lang.addItem("Tiếng Việt (vi)", "vi")
        self.combo_lang.addItem("English (en)", "en")
        idx = 0 if get_language() == "vi" else 1
        self.combo_lang.setCurrentIndex(idx)
        row_lang.addWidget(lbl_lang_title)
        row_lang.addWidget(self.combo_lang, stretch=1)
        layout.addLayout(row_lang)

        # Checkboxes
        self.chk_auto_block = QCheckBox("Auto-isolate attacker IP via system firewall", self)
        self.chk_auto_block.setChecked(True)
        self.chk_desktop_notify = QCheckBox("Display desktop notifications upon alerts", self)
        self.chk_desktop_notify.setChecked(True)
        layout.addWidget(self.chk_auto_block)
        layout.addWidget(self.chk_desktop_notify)

    def _create_row(self, label: str, value: str) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(12)
        lbl_k = QLabel(label, self)
        lbl_k.setStyleSheet("color: #6B7280; font-size: 12px; min-width: 130px;")
        lbl_v = QLabel(value, self)
        lbl_v.setStyleSheet("color: #111827; font-size: 12px; font-weight: 500;")
        row.addWidget(lbl_k)
        row.addWidget(lbl_v, stretch=1)
        return row

    def _populate_interfaces(self) -> None:
        self.combo_interface.clear()
        for iface in detect_network_interfaces():
            self.combo_interface.addItem(iface.display_name, iface.id)
