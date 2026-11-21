"""Forensic Inspection Dialog for EdgeGuard NIDS.

Displays real-time captured network flows, extracted 15-dimensional features,
AI classification probabilities, and supports CSV export in WARP/macOS style.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

import csv
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon
from PySide6.QtWidgets import (
    QComboBox, QDialog, QFileDialog, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout
)
from .i18n import get_language, tr
from .theme import get_stylesheet, is_system_dark_mode
from ...config import get_resource_path


class SortableItem(QTableWidgetItem):
    """Table item supporting proper numeric and temporal sorting."""

    def __lt__(self, other: "QTableWidgetItem") -> bool:
        v1, v2 = self.data(Qt.ItemDataRole.UserRole), other.data(Qt.ItemDataRole.UserRole) if other else None
        if v1 is not None and v2 is not None:
            try: return float(v1) < float(v2)
            except (ValueError, TypeError): return str(v1) < str(v2)
        return super().__lt__(other)


class ForensicWindow(QDialog):
    """Forensic investigation table displaying 15-D network flows and AI predictions."""

    COL_KEYS = ["col_time", "col_src", "col_dst", "col_proto", "col_verdict", "col_conf", "col_byts", "col_syn"]

    def __init__(self, parent=None, is_dark: Optional[bool] = None):
        super().__init__(parent)
        self.is_dark = is_system_dark_mode() if is_dark is None else is_dark
        self.flows_data: List[Dict[str, Any]] = []
        self.resize(820, 500); self.setMinimumSize(780, 460)
        self._build_ui(); self.setStyleSheet(get_stylesheet(self.is_dark)); self.update_language()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.is_dark = is_system_dark_mode()
        self.setStyleSheet(get_stylesheet(self.is_dark)); self._apply_theme_icons()

    def _apply_theme_icons(self) -> None:
        assets_dir = get_resource_path("assets")
        s = "_dark" if self.is_dark else ""
        exp, trs = assets_dir / f"icon_export{s}.svg", assets_dir / f"icon_trash{s}.svg"
        self.btn_export.setIcon(QIcon(str(exp if exp.exists() else assets_dir / "icon_export.svg")))
        self.btn_clear.setIcon(QIcon(str(trs if trs.exists() else assets_dir / "icon_trash.svg")))

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self); layout.setContentsMargins(14, 14, 14, 14); layout.setSpacing(10)

        # Top Controls Toolbar
        top_bar = QHBoxLayout(); top_bar.setSpacing(8)
        self.txt_filter_ip = QLineEdit(self); self.txt_filter_ip.setClearButtonEnabled(True)
        self.txt_filter_ip.textChanged.connect(self._apply_filter)
        self.combo_filter = QComboBox(self); self.combo_filter.currentIndexChanged.connect(self._apply_filter)
        self.btn_export, self.btn_clear = QPushButton(self), QPushButton(self)
        for btn, h in ((self.btn_export, self.export_csv), (self.btn_clear, self.clear_logs)):
            btn.setIconSize(QSize(16, 16)); btn.clicked.connect(h)
        self._apply_theme_icons()

        for w in (self.txt_filter_ip, self.combo_filter): top_bar.addWidget(w)
        top_bar.addStretch()
        for w in (self.btn_export, self.btn_clear): top_bar.addWidget(w)
        layout.addLayout(top_bar)

        # Flow Records Table
        self.table = QTableWidget(self)
        self.table.setColumnCount(len(self.COL_KEYS))
        h = self.table.horizontalHeader(); h.setSortIndicatorShown(True)
        h.setSectionResizeMode(QHeaderView.Interactive); h.setStretchLastSection(True)
        self.table.verticalHeader().setDefaultSectionSize(32); self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False); self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows); self.table.setEditTriggers(QTableWidget.NoEditTriggers); self.table.setSortingEnabled(True)
        layout.addWidget(self.table)

        # Footer Stats Summary
        footer = QHBoxLayout(); self.lbl_stats = QLabel(self); self.lbl_stats.setObjectName("subtitleLabel")
        footer.addWidget(self.lbl_stats); footer.addStretch(); layout.addLayout(footer)

    def update_language(self) -> None:
        """Update window title, headers, combo items, and refresh table."""
        self.setWindowTitle(tr("forensic_title"))
        self.table.setHorizontalHeaderLabels([tr(k) for k in self.COL_KEYS])
        self.txt_filter_ip.setPlaceholderText(tr("filter_placeholder"))
        cur = self.combo_filter.currentIndex()
        self.combo_filter.blockSignals(True); self.combo_filter.clear()
        self.combo_filter.addItems([tr("filter_all"), tr("filter_threats"), tr("filter_benign")])
        if 0 <= cur < self.combo_filter.count(): self.combo_filter.setCurrentIndex(cur)
        self.combo_filter.blockSignals(False)
        self.btn_export.setText(tr("btn_export_csv")); self.btn_clear.setText(tr("btn_clear_logs"))
        self._apply_filter()

    def add_flow_record(self, record: Dict[str, Any]) -> None:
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
        src, dst = f"{r.get('src_ip', '')}:{r.get('src_port', '')}".lower(), f"{r.get('dst_ip', '')}:{r.get('dst_port', '')}".lower()
        proto, raw = str(r.get("proto", "")).lower(), str(r.get("verdict", "BENIGN")).upper()
        if q and (q not in src and q not in dst and q not in proto): return False
        if idx == 1 and raw != "PORTSCAN": return False
        if idx == 2 and raw != "BENIGN": return False
        return True

    def _set_row_items(self, row_idx: int, r: Dict[str, Any]) -> None:
        t_val, is_threat = r.get("timestamp", time.time()), r.get("verdict") == "PORTSCAN"
        conf, byts = float(r.get("confidence", 0.0)), float(r.get("flow_byts_s") if r.get("flow_byts_s") is not None else r.get("byts_s", 0.0))
        syn = int(r.get("syn_count") if r.get("syn_count") is not None else r.get("syn", 0))
        display_verdict = tr("verdict_portscan") if is_threat else tr("verdict_benign")

        cell_defs = [
            (time.strftime("%H:%M:%S", time.localtime(t_val)), t_val, Qt.AlignCenter),
            (f"{r.get('src_ip')}:{r.get('src_port')}", str(r.get("src_ip")), Qt.AlignVCenter | Qt.AlignLeft),
            (f"{r.get('dst_ip')}:{r.get('dst_port')}", str(r.get("dst_ip")), Qt.AlignVCenter | Qt.AlignLeft),
            (str(r.get("proto", "TCP")), str(r.get("proto", "TCP")), Qt.AlignCenter),
            (display_verdict, str(r.get("verdict", "BENIGN")), Qt.AlignVCenter | Qt.AlignLeft),
            (f"{conf * 100:.1f}%", conf, Qt.AlignVCenter | Qt.AlignRight),
            (f"{byts:.1f}", byts, Qt.AlignVCenter | Qt.AlignRight),
            (str(syn), syn, Qt.AlignCenter)
        ]
        for col_idx, (text, sort_key, align) in enumerate(cell_defs):
            item = SortableItem(text); item.setData(Qt.ItemDataRole.UserRole, sort_key); item.setTextAlignment(align)
            color = "#EF4444" if is_threat else ("#10B981" if col_idx == 4 else None)
            if color:
                item.setForeground(QColor(color))
                if col_idx == 4: f = item.font(); f.setBold(True); item.setFont(f)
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
        self.lbl_stats.setText(tr("stats_flows", total=len(self.flows_data), shown=self.table.rowCount()))

    def export_csv(self, target_path: str = "") -> str:
        if not target_path:
            target_path, _ = QFileDialog.getSaveFileName(self, tr("btn_export_csv"), "edgeguard_forensics.csv", tr("csv_filter"))
        if not target_path: return ""
        export_data = [r for r in self.flows_data if self._matches_filter(r)]
        fieldnames = ["timestamp", "src_ip", "src_port", "dst_ip", "dst_port", "proto", "verdict", "confidence", "flow_byts_s", "syn_count"]
        with open(target_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader(); writer.writerows(export_data)
        return target_path

    def clear_logs(self) -> None:
        self.flows_data.clear(); self.table.setRowCount(0); self._update_stats_label()
