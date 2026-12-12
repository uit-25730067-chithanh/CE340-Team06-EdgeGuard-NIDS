"""Telemetry and threat banner sub-components for EdgeGuard NIDS pop-up.

Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
from .i18n import tr


class ThreatBanner(QFrame):
    """Collapsible alert banner displayed upon attack detection."""

    def __init__(self, parent=None, on_block: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.setObjectName("threatCard")
        self.on_block = on_block
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)
        self.lbl_info = QLabel(tr("no_threat"), self)
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setAlignment(Qt.AlignCenter)
        self.lbl_info.setStyleSheet("color: #EF4444; font-size: 11px; font-weight: 600;")
        self.btn_block = QPushButton(tr("block_now"), self)
        self.btn_block.setObjectName("dangerButton")
        self.btn_block.setMinimumHeight(30)
        if on_block:
            self.btn_block.clicked.connect(on_block)
        layout.addWidget(self.lbl_info)
        layout.addWidget(self.btn_block)
        self.setVisible(False)


class TelemetryCard(QFrame):
    """Three-column operational telemetry card showing pps, flows, and RAM."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("telemetryCard")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)
        self.lbl_pkts = QLabel(f"0 {tr('pkts_per_sec')}", self)
        self.lbl_flows = QLabel(f"0 {tr('flows_unit')}", self)
        self.lbl_ram = QLabel("+0.0 MB ΔRAM", self)
        for lbl in (self.lbl_pkts, self.lbl_flows, self.lbl_ram):
            lbl.setAlignment(Qt.AlignCenter)
            lbl.setStyleSheet("font-size: 12px; font-weight: 600;")
            layout.addWidget(lbl)

    def update_metrics(self, pps: float, flows: int, ram_text: str) -> None:
        self.lbl_pkts.setText(f"{int(pps)} {tr('pkts_per_sec')}")
        self.lbl_flows.setText(f"{flows} {tr('flows_unit')}")
        self.lbl_ram.setText(ram_text)
