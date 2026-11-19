"""Forensic Inspection Dialog for EdgeGuard NIDS.

Displays real-time captured network flows, extracted 15-dimensional features,
AI classification probabilities, and supports CSV export.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import csv
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QComboBox, QDialog, QFileDialog, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout
)
from .theme import get_stylesheet, is_system_dark_mode


class SortableItem(QTableWidgetItem):
    """Table item supporting proper numeric and temporal sorting."""

    def __lt__(self, other: "QTableWidgetItem") -> bool:
        v1 = self.data(Qt.ItemDataRole.UserRole)
        v2 = other.data(Qt.ItemDataRole.UserRole) if other else None
        if v1 is not None and v2 is not None:
            try:
                return float(v1) < float(v2)
            except (ValueError, TypeError):
                return str(v1) < str(v2)
        return super().__lt__(other)


class ForensicWindow(QDialog):
    """Forensic investigation table displaying 15-D network flows and AI predictions."""

    COLUMNS = ["Thời Gian", "Nguồn (IP:Cổng)", "Đích (IP:Cổng)", "Giao Thức", "Kết Luận", "Độ Tin Cậy", "Lưu Lượng (B/s)", "Cờ SYN"]

    def __init__(self, parent=None, is_dark: Optional[bool] = None):
        super().__init__(parent)
        self.is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.flows_data: List[Dict[str, Any]] = []
        self.setWindowTitle("EdgeGuard NIDS - Nhật Ký Điều Tra & Pháp Y Mạng")
        self.resize(760, 480)
        self.setMinimumSize(740, 440)
        self._build_ui()
        self.setStyleSheet(get_stylesheet(self.is_dark))

    def showEvent(self, event) -> None:
        """Sync theme with OS upon opening."""
        super().showEvent(event)
        self.is_dark = is_system_dark_mode()
        self.setStyleSheet(get_stylesheet(self.is_dark))

    def _build_ui(self) -> None:
        """Construct filter bar, table widget, and export controls."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Top Controls Bar
        top_bar = QHBoxLayout()
        self.txt_filter_ip = QLineEdit(self)
        self.txt_filter_ip.setPlaceholderText("Lọc theo IP, Cổng, Giao thức...")
        self.txt_filter_ip.textChanged.connect(self._apply_filter)
        self.combo_filter = QComboBox(self)
        self.combo_filter.addItems(["Tất cả kết luận", "Chỉ mối đe dọa (PortScan)", "Chỉ luồng an toàn (Benign)"])
        self.combo_filter.currentIndexChanged.connect(self._apply_filter)

        assets_dir = Path(__file__).resolve().parents[3] / "assets"
        self.btn_export, self.btn_clear = QPushButton("Xuất Báo Cáo CSV", self), QPushButton("Xóa Nhật Ký", self)
        self.btn_export.setIcon(QIcon(str(assets_dir / "icon_export.svg")))
        self.btn_export.setIconSize(QSize(16, 16))
        self.btn_export.clicked.connect(self.export_csv)
        self.btn_clear.setIcon(QIcon(str(assets_dir / "icon_trash.svg")))
        self.btn_clear.setIconSize(QSize(16, 16))
        self.btn_clear.clicked.connect(self.clear_logs)

        for w in (self.txt_filter_ip, self.combo_filter): top_bar.addWidget(w)
        top_bar.addStretch()
        for w in (self.btn_export, self.btn_clear): top_bar.addWidget(w)
        layout.addLayout(top_bar)

        # Flow Records Table
        self.table = QTableWidget(self)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels(self.COLUMNS)
        header = self.table.horizontalHeader()
        header.setSortIndicatorShown(True)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        for col in (1, 2): header.setSectionResizeMode(col, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSortingEnabled(True)
        layout.addWidget(self.table)

        self.lbl_stats = QLabel("Tổng số luồng ghi nhận: 0 | Đang hiển thị: 0", self)
        self.lbl_stats.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_stats)

    def add_flow_record(self, record: Dict[str, Any]) -> None:
        """Append a newly analyzed flow record and insert row incrementally."""
        self.flows_data.append(record)
        if len(self.flows_data) > 500:
            self.flows_data.pop(0)

        sorting = self.table.isSortingEnabled()
        self.table.setSortingEnabled(False)
        try:
            has_filter = bool(self.txt_filter_ip.text().strip()) or (self.combo_filter.currentIndex() != 0)
            if not has_filter:
                self.table.insertRow(0)
                self._set_row_items(0, record)
                if self.table.rowCount() > 500:
                    self.table.removeRow(self.table.rowCount() - 1)
            else:
                self._apply_filter()
        finally:
            self.table.setSortingEnabled(sorting)
        self._update_stats_label()

    def _matches_filter(self, record: Dict[str, Any]) -> bool:
        """Check if a record satisfies active IP/port search and verdict filters."""
        q = self.txt_filter_ip.text().strip().lower()
        vf = self.combo_filter.currentText()
        src = f"{record.get('src_ip', '')}:{record.get('src_port', '')}".lower()
        dst = f"{record.get('dst_ip', '')}:{record.get('dst_port', '')}".lower()
        proto, raw_verdict = str(record.get("proto", "")).lower(), str(record.get("verdict", "BENIGN")).upper()
        if q and (q not in src and q not in dst and q not in proto): return False
        if vf in ("Chỉ mối đe dọa (PortScan)", "Threats Only") and raw_verdict != "PORTSCAN": return False
        if vf in ("Chỉ luồng an toàn (Benign)", "Benign Only") and raw_verdict != "BENIGN": return False
        return True

    def _set_row_items(self, row_idx: int, r: Dict[str, Any]) -> None:
        """Format and populate table cells with sortable numeric backing data."""
        t_val = r.get("timestamp", time.time())
        t_str = time.strftime("%H:%M:%S", time.localtime(t_val))
        conf_val = float(r.get("confidence", 0.0))
        byts_val = float(r.get("flow_byts_s") if r.get("flow_byts_s") is not None else r.get("byts_s", 0.0))
        syn_val = int(r.get("syn_count") if r.get("syn_count") is not None else r.get("syn", 0))
        display_verdict = "QUÉT CỔNG (PortScan)" if r.get("verdict") == "PORTSCAN" else "AN TOÀN (Benign)"

        cell_defs = [
            (t_str, t_val), (f"{r.get('src_ip')}:{r.get('src_port')}", str(r.get("src_ip"))),
            (f"{r.get('dst_ip')}:{r.get('dst_port')}", str(r.get("dst_ip"))),
            (str(r.get("proto", "TCP")), str(r.get("proto", "TCP"))),
            (display_verdict, str(r.get("verdict", "BENIGN"))),
            (f"{conf_val * 100:.1f}%", conf_val), (f"{byts_val:.1f}", byts_val), (str(syn_val), syn_val)
        ]
        for col_idx, (text, sort_key) in enumerate(cell_defs):
            item = SortableItem(text)
            item.setData(Qt.ItemDataRole.UserRole, sort_key)
            if r.get("verdict") == "PORTSCAN":
                item.setForeground(Qt.red)
            self.table.setItem(row_idx, col_idx, item)

    def _apply_filter(self) -> None:
        """Rebuild entire table on explicit user filter interaction."""
        sorting = self.table.isSortingEnabled()
        self.table.setSortingEnabled(False)
        try:
            self.table.setRowCount(0)
            filtered = [r for r in self.flows_data if self._matches_filter(r)]
            self.table.setRowCount(len(filtered))
            for row_idx, r in enumerate(reversed(filtered)):
                self._set_row_items(row_idx, r)
        finally:
            self.table.setSortingEnabled(sorting)
        self._update_stats_label()

    def _update_stats_label(self) -> None:
        """Refresh summary label at footer."""
        self.lbl_stats.setText(f"Tổng số luồng ghi nhận: {len(self.flows_data)} | Đang hiển thị: {self.table.rowCount()}")

    def export_csv(self, target_path: str = "") -> str:
        """Export current forensic history to a CSV file."""
        if not target_path:
            target_path, _ = QFileDialog.getSaveFileName(self, "Xuất Báo Cáo CSV", "edgeguard_forensics.csv", "Tệp CSV (*.csv)")
        if not target_path:
            return ""

        export_data = [r for r in self.flows_data if self._matches_filter(r)]
        fieldnames = ["timestamp", "src_ip", "src_port", "dst_ip", "dst_port", "proto", "verdict", "confidence", "flow_byts_s", "syn_count"]
        with open(target_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(export_data)
        return target_path

    def clear_logs(self) -> None:
        """Clear all stored flow logs."""
        self.flows_data.clear()
        self.table.setRowCount(0)
        self._update_stats_label()
