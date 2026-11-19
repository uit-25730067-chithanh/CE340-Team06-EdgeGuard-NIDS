"""Forensic Inspection Dialog for EdgeGuard NIDS.

Displays real-time captured network flows, extracted 15-dimensional features,
AI classification probabilities, and supports CSV export.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import csv
import time
from typing import Any, Dict, List
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox, QDialog, QFileDialog, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout
)

from .theme import get_stylesheet


class ForensicWindow(QDialog):
    """Forensic investigation table displaying 15-D network flows and AI predictions."""

    COLUMNS = ["Timestamp", "Source", "Destination", "Proto", "Verdict", "Confidence", "Flow Bytes/s", "SYN"]

    def __init__(self, parent=None, is_dark: bool = False):
        super().__init__(parent)
        self.is_dark = is_dark
        self.flows_data: List[Dict[str, Any]] = []

        self.setWindowTitle("EdgeGuard NIDS - Forensic Flow Inspector")
        self.resize(760, 480)
        self._build_ui()
        self.setStyleSheet(get_stylesheet(self.is_dark))

    def _build_ui(self) -> None:
        """Construct filter bar, table widget, and export controls."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # 1. Top Controls Bar
        top_bar = QHBoxLayout()
        self.txt_filter_ip = QLineEdit(self)
        self.txt_filter_ip.setPlaceholderText("Filter by IP...")
        self.txt_filter_ip.textChanged.connect(self._apply_filter)
        top_bar.addWidget(self.txt_filter_ip)

        self.combo_filter = QComboBox(self)
        self.combo_filter.addItems(["All Verdicts", "Threats Only", "Benign Only"])
        self.combo_filter.currentIndexChanged.connect(self._apply_filter)
        top_bar.addWidget(self.combo_filter)

        top_bar.addStretch()

        self.btn_export = QPushButton("Export CSV", self)
        self.btn_export.clicked.connect(self.export_csv)
        top_bar.addWidget(self.btn_export)

        self.btn_clear = QPushButton("Clear", self)
        self.btn_clear.clicked.connect(self.clear_logs)
        top_bar.addWidget(self.btn_clear)
        layout.addLayout(top_bar)

        # 2. Flow Records Table
        self.table = QTableWidget(self)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels(self.COLUMNS)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.table)

        # 3. Status Footer
        self.lbl_stats = QLabel("Total captured flows: 0 | Displayed: 0", self)
        self.lbl_stats.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_stats)

    def add_flow_record(self, record: Dict[str, Any]) -> None:
        """Append a newly analyzed flow record to forensic history."""
        self.flows_data.append(record)
        if len(self.flows_data) > 500:
            self.flows_data.pop(0)  # Bound RAM SLA
        self._apply_filter()

    def _apply_filter(self) -> None:
        """Filter table rows based on IP query and classification verdict."""
        ip_query = self.txt_filter_ip.text().strip().lower()
        verdict_filter = self.combo_filter.currentText()

        filtered: List[Dict[str, Any]] = []
        for r in self.flows_data:
            src = str(r.get("src_ip", ""))
            dst = str(r.get("dst_ip", ""))
            verdict = str(r.get("verdict", "BENIGN"))

            if ip_query and (ip_query not in src and ip_query not in dst):
                continue
            if verdict_filter == "Threats Only" and verdict != "PORTSCAN":
                continue
            if verdict_filter == "Benign Only" and verdict != "BENIGN":
                continue
            filtered.append(r)

        self.table.setRowCount(len(filtered))
        for row_idx, r in enumerate(filtered):
            t_str = time.strftime("%H:%M:%S", time.localtime(r.get("timestamp", time.time())))
            conf_val = r.get("confidence", 0.0)
            conf_str = f"{conf_val * 100:.1f}%" if isinstance(conf_val, (int, float)) else str(conf_val)
            byts_val = r.get("flow_byts_s") if r.get("flow_byts_s") is not None else r.get("byts_s", 0.0)
            byts_str = f"{byts_val:.1f}" if isinstance(byts_val, (int, float)) else str(byts_val)
            syn_val = r.get("syn_count") if r.get("syn_count") is not None else r.get("syn", 0)

            items = [
                t_str,
                f"{r.get('src_ip')}:{r.get('src_port')}",
                f"{r.get('dst_ip')}:{r.get('dst_port')}",
                str(r.get("proto", "TCP")),
                str(r.get("verdict", "BENIGN")),
                conf_str,
                byts_str,
                str(syn_val),
            ]
            for col_idx, text in enumerate(items):
                item = QTableWidgetItem(text)
                if r.get("verdict") == "PORTSCAN":
                    item.setForeground(Qt.red)
                self.table.setItem(row_idx, col_idx, item)

        self.lbl_stats.setText(f"Total captured flows: {len(self.flows_data)} | Displayed: {len(filtered)}")

    def export_csv(self, target_path: str = "") -> str:
        """Export current forensic history to a CSV file."""
        if not target_path:
            target_path, _ = QFileDialog.getSaveFileName(self, "Export Forensics", "edgeguard_forensics.csv", "CSV Files (*.csv)")
        if not target_path:
            return ""

        with open(target_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(self.flows_data[0].keys()) if self.flows_data else self.COLUMNS)
            writer.writeheader()
            for r in self.flows_data:
                writer.writerow(r)
        return target_path

    def clear_logs(self) -> None:
        """Clear all stored flow logs."""
        self.flows_data.clear()
        self.table.setRowCount(0)
        self.lbl_stats.setText("Total captured flows: 0 | Displayed: 0")
