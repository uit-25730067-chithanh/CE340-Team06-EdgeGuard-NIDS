"""Forensic Flow Log View for EdgeGuard NIDS.

Provides interactive table of captured flows, filter controls, and CSV export.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import csv, time
from typing import Any, Callable, Dict, List, Optional
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFileDialog, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout
)
from ...config import get_resource_path
from .i18n import get_language, tr


class SortableItem(QTableWidgetItem):
    """Table item supporting proper numeric and temporal sorting."""

    def __lt__(self, other: "QTableWidgetItem") -> bool:
        v1, v2 = self.data(Qt.ItemDataRole.UserRole), other.data(Qt.ItemDataRole.UserRole) if other else None
        if v1 is not None and v2 is not None:
            try: return float(v1) < float(v2)
            except (ValueError, TypeError): return str(v1) < str(v2)
        return super().__lt__(other)


class ForensicView(QFrame):
    """Interactive network flow inspection table and CSV export view."""

    COLUMNS = ["Thời Gian", "Nguồn", "Đích", "Giao Thức", "Kết Luận", "Độ Tin Cậy", "Lưu Lượng", "Cờ SYN"]

    def __init__(self, parent=None, is_dark: bool = False, on_popout: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.setObjectName("prefPanel")
        self.is_dark, self.on_popout = is_dark, on_popout
        self.flows_data: List[Dict[str, Any]] = []
        self._build_ui(); self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 14); layout.setSpacing(10)

        # Row 1: Query Logging Toggle & Action Buttons
        top_row = QHBoxLayout()
        self.chk_log_queries = QCheckBox("Ghi nhận nhật ký mạng" if get_language() == "vi" else "Log network queries", self)
        self.chk_log_queries.setChecked(True)
        top_row.addWidget(self.chk_log_queries); top_row.addStretch()

        self.btn_export = QPushButton(tr("btn_export_csv"), self)
        self.btn_export.clicked.connect(self.export_csv)
        self.btn_clear = QPushButton(tr("btn_clear_logs"), self)
        self.btn_clear.clicked.connect(self.clear_logs)
        top_row.addWidget(self.btn_export); top_row.addWidget(self.btn_clear)
        if self.on_popout:
            self.btn_popout = QPushButton(tr("btn_popout"), self)
            self.btn_popout.clicked.connect(self.on_popout); top_row.addWidget(self.btn_popout)
        layout.addLayout(top_row)

        # Row 2: Dedicated Spacious Search & Filter Bar
        search_bar = QHBoxLayout(); search_bar.setSpacing(8)
        self.txt_filter_ip = QLineEdit(self)
        self.txt_filter_ip.setPlaceholderText(tr("filter_placeholder")); self.txt_filter_ip.setClearButtonEnabled(True)
        self.txt_filter_ip.setMinimumWidth(260)
        self.txt_filter_ip.textChanged.connect(self._apply_filter)

        self.combo_filter = QComboBox(self)
        self.combo_filter.setFixedWidth(190)
        self._populate_filter_combo()
        self.combo_filter.currentIndexChanged.connect(self._apply_filter)

        search_bar.addWidget(self.txt_filter_ip, stretch=3)
        search_bar.addWidget(self.combo_filter, stretch=1)
        layout.addLayout(search_bar)

        # Table
        self.table = QTableWidget(self)
        self.table.setColumnCount(len(self.COLUMNS)); self.table.setHorizontalHeaderLabels(self.COLUMNS)
        h = self.table.horizontalHeader(); h.setSortIndicatorShown(True)
        h.setSectionResizeMode(QHeaderView.Interactive); h.setStretchLastSection(True)
        self.table.verticalHeader().setDefaultSectionSize(28); self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False); self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows); self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSortingEnabled(True)
        layout.addWidget(self.table)

        # Footer
        footer = QHBoxLayout()
        self.lbl_stats = QLabel(self); self.lbl_stats.setObjectName("subtitleLabel")
        self._update_stats_label(); footer.addWidget(self.lbl_stats); footer.addStretch()
        layout.addLayout(footer)

    def _populate_filter_combo(self) -> None:
        cur = self.combo_filter.currentIndex()
        self.combo_filter.blockSignals(True); self.combo_filter.clear()
        self.combo_filter.addItems([tr("filter_all"), tr("filter_threats"), tr("filter_benign")])
        if cur >= 0 and cur < self.combo_filter.count(): self.combo_filter.setCurrentIndex(cur)
        self.combo_filter.blockSignals(False)

    def add_flow_record(self, record: Dict[str, Any]) -> None:
        """Append real-time flow record and insert table row."""
        if not self.chk_log_queries.isChecked(): return
        self.flows_data.append(record)
        if len(self.flows_data) > 500: self.flows_data.pop(0)
        sorting = self.table.isSortingEnabled(); self.table.setSortingEnabled(False)
        try:
            has_filter = bool(self.txt_filter_ip.text().strip()) or (self.combo_filter.currentIndex() != 0)
            if not has_filter or self._matches_filter(record):
                self.table.insertRow(0); self._set_row_items(0, record)
                if self.table.rowCount() > 500: self.table.removeRow(self.table.rowCount() - 1)
        finally: self.table.setSortingEnabled(sorting)
        self._update_stats_label()

    def _matches_filter(self, r: Dict[str, Any]) -> bool:
        q, idx = self.txt_filter_ip.text().strip().lower(), self.combo_filter.currentIndex()
        src, dst = f"{r.get('src_ip','')}:{r.get('src_port','')}".lower(), f"{r.get('dst_ip','')}:{r.get('dst_port','')}".lower()
        proto, raw = str(r.get("proto", "")).lower(), str(r.get("verdict", "BENIGN")).upper()
        if q and (q not in src and q not in dst and q not in proto): return False
        if idx == 1 and raw != "PORTSCAN": return False
        if idx == 2 and raw != "BENIGN": return False
        return True

    def _set_row_items(self, row_idx: int, r: Dict[str, Any]) -> None:
        t_val, is_threat = r.get("timestamp", time.time()), r.get("verdict") == "PORTSCAN"
        conf, byts = float(r.get("confidence", 0.0)), float(r.get("flow_byts_s") if r.get("flow_byts_s") is not None else r.get("byts_s", 0.0))
        syn = int(r.get("syn_count") if r.get("syn_count") is not None else r.get("syn", 0))
        verdict = ("QUÉT CỔNG (PortScan)" if is_threat else "AN TOÀN (Benign)") if get_language() == "vi" else ("PORTSCAN" if is_threat else "BENIGN")
        defs = [
            (time.strftime("%H:%M:%S", time.localtime(t_val)), t_val, Qt.AlignCenter),
            (f"{r.get('src_ip')}:{r.get('src_port')}", str(r.get("src_ip")), Qt.AlignVCenter | Qt.AlignLeft),
            (f"{r.get('dst_ip')}:{r.get('dst_port')}", str(r.get("dst_ip")), Qt.AlignVCenter | Qt.AlignLeft),
            (str(r.get("proto", "TCP")), str(r.get("proto", "TCP")), Qt.AlignCenter),
            (verdict, str(r.get("verdict", "BENIGN")), Qt.AlignVCenter | Qt.AlignLeft),
            (f"{conf * 100:.1f}%", conf, Qt.AlignVCenter | Qt.AlignRight),
            (f"{byts:.1f}", byts, Qt.AlignVCenter | Qt.AlignRight),
            (str(syn), syn, Qt.AlignCenter)
        ]
        for col_idx, (text, sort_key, align) in enumerate(defs):
            item = SortableItem(text); item.setData(Qt.ItemDataRole.UserRole, sort_key); item.setTextAlignment(align)
            color = "#EF4444" if is_threat else ("#10B981" if col_idx == 4 else None)
            if color: item.setForeground(QColor(color)); (col_idx == 4 and item.font().setBold(True))
            self.table.setItem(row_idx, col_idx, item)

    def _apply_filter(self) -> None:
        sorting = self.table.isSortingEnabled(); self.table.setSortingEnabled(False)
        try:
            self.table.setRowCount(0); filtered = [r for r in self.flows_data if self._matches_filter(r)]
            self.table.setRowCount(len(filtered))
            for row_idx, r in enumerate(reversed(filtered)): self._set_row_items(row_idx, r)
        finally: self.table.setSortingEnabled(sorting)
        self._update_stats_label()

    def _update_stats_label(self) -> None:
        t = f"Total: {len(self.flows_data)} | Showing: {self.table.rowCount()}" if get_language() == "en" else f"Tổng số luồng ghi nhận: {len(self.flows_data)} | Đang hiển thị: {self.table.rowCount()}"
        self.lbl_stats.setText(t)

    def export_csv(self, target_path: str = "") -> str:
        """Export current filtered history to CSV."""
        if not target_path:
            target_path, _ = QFileDialog.getSaveFileName(self, tr("btn_export_csv"), "edgeguard_forensics.csv", "Tệp CSV (*.csv)")
        if not target_path: return ""
        export_data = [r for r in self.flows_data if self._matches_filter(r)]
        fieldnames = ["timestamp", "src_ip", "src_port", "dst_ip", "dst_port", "proto", "verdict", "confidence", "flow_byts_s", "syn_count"]
        with open(target_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore"); w.writeheader(); w.writerows(export_data)
        return target_path

    def clear_logs(self) -> None:
        self.flows_data.clear(); self.table.setRowCount(0); self._update_stats_label()

    def update_language(self) -> None:
        """Update texts and headers when language toggles."""
        is_vi = get_language() == "vi"
        self.chk_log_queries.setText("Ghi nhận nhật ký mạng" if is_vi else "Log DNS queries")
        self.txt_filter_ip.setPlaceholderText(tr("filter_placeholder"))
        self._populate_filter_combo()
        self.btn_export.setText(tr("btn_export_csv"))
        self.btn_clear.setText(tr("btn_clear_logs"))
        if hasattr(self, "btn_popout"): self.btn_popout.setText(tr("btn_popout"))
        cols = ["Time", "Questions", "Answers", "Protocol", "Verdict", "Confidence", "Flow Rate", "SYN"] if not is_vi else self.COLUMNS
        self.table.setHorizontalHeaderLabels(cols); self._update_stats_label()
