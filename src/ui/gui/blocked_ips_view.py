"""Blocked IPs & Firewall History View for EdgeGuard NIDS.

Displays active blocked attacker IPs, device/hostname info, timestamps, and unblock controls.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import threading
import time
from typing import Optional
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
)
from ..firewall_blocker import FirewallBlocker
from .i18n import tr


class BlockedIpsView(QFrame):
    """Interactive table of blocked IPs, device labels, timestamps, and unblock actions."""

    COL_KEYS = [
        "blocked_col_ip", "blocked_col_device", "blocked_col_time",
        "blocked_col_reason", "blocked_col_status", "blocked_col_action",
    ]
    sig_unblock_done = Signal(str, bool)

    def __init__(self, parent=None, firewall: Optional[FirewallBlocker] = None):
        super().__init__(parent)
        self.setObjectName("prefPanel")
        self.firewall = firewall
        self.sig_unblock_done.connect(self._on_unblock_done)
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 14)
        layout.setSpacing(10)

        top_bar = QHBoxLayout()
        top_bar.setSpacing(8)
        self.lbl_summary = QLabel(self)
        self.lbl_summary.setObjectName("subtitleLabel")
        top_bar.addWidget(self.lbl_summary)
        top_bar.addStretch()

        self.btn_refresh = QPushButton(self)
        self.btn_refresh.clicked.connect(self.refresh)
        self.btn_unblock_all = QPushButton(self)
        self.btn_unblock_all.clicked.connect(self._unblock_all_clicked)
        top_bar.addWidget(self.btn_refresh)
        top_bar.addWidget(self.btn_unblock_all)
        layout.addLayout(top_bar)

        self.table = QTableWidget(self)
        self.table.setColumnCount(len(self.COL_KEYS))
        h = self.table.horizontalHeader()
        h.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        h.setSectionResizeMode(1, QHeaderView.Stretch)
        h.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        h.setSectionResizeMode(3, QHeaderView.Stretch)
        h.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        h.setSectionResizeMode(5, QHeaderView.Fixed)
        self.table.setColumnWidth(5, 104)
        self.table.verticalHeader().setDefaultSectionSize(38)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.table)

    def update_language(self) -> None:
        self.table.setHorizontalHeaderLabels([tr(k) for k in self.COL_KEYS])
        self.btn_refresh.setText(tr("btn_refresh"))
        self.btn_unblock_all.setText(tr("btn_unblock_all"))
        self.refresh()

    def refresh(self) -> None:
        records = self.firewall.get_block_history() if self.firewall else []
        active_cnt = sum(1 for r in records if r.get("status") == "active")
        self.lbl_summary.setText(tr("blocked_summary", active=active_cnt, total=len(records)))
        self.btn_unblock_all.setEnabled(active_cnt > 0)

        self.table.setRowCount(len(records))
        for row, rec in enumerate(records):
            ip = str(rec.get("ip", ""))
            device = str(rec.get("device", "LAN Host"))
            ts_str = time.strftime("%H:%M:%S %d/%m/%Y", time.localtime(float(rec.get("blocked_at", 0))))
            reason = str(rec.get("reason", "PortScan"))
            is_active = rec.get("status") == "active"

            if is_active:
                status_txt, status_col = tr("blocked_status_active"), "#EF4444"
            else:
                u_ts = rec.get("unblocked_at") or rec.get("blocked_at", 0)
                u_str = time.strftime("%H:%M:%S", time.localtime(float(u_ts)))
                status_txt, status_col = tr("blocked_status_unblocked", ts=u_str), "#64748B"

            for col, val in enumerate((ip, device, ts_str, reason, status_txt)):
                item = QTableWidgetItem(val)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter if col in (0, 2, 4) else Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
                if col == 4:
                    item.setForeground(QColor(status_col))
                self.table.setItem(row, col, item)

            if is_active:
                holder = QWidget(self.table)
                hl = QHBoxLayout(holder)
                hl.setContentsMargins(4, 4, 4, 4)
                hl.setAlignment(Qt.AlignmentFlag.AlignCenter)
                btn = QPushButton(tr("btn_unblock"), holder)
                btn.setFixedSize(88, 26)
                btn.setStyleSheet("padding: 2px 8px;")
                btn.clicked.connect(lambda _chk=False, target=ip: self._unblock_ip_clicked(target))
                hl.addWidget(btn)
                self.table.setCellWidget(row, 5, holder)
            else:
                self.table.setCellWidget(row, 5, None)
                dash = QTableWidgetItem("-")
                dash.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 5, dash)

        self.table.setColumnWidth(5, 104)

    def _unblock_ip_clicked(self, ip: str) -> None:
        if not self.firewall:
            return
        if self.firewall.dry_run:
            self._on_unblock_done(ip, self.firewall.unblock_ip(ip))
        else:
            threading.Thread(target=self._run_unblock_worker, args=(ip,), daemon=True).start()

    def _unblock_all_clicked(self) -> None:
        if not self.firewall:
            return
        if self.firewall.dry_run:
            self.firewall.clear_all()
            self.refresh()
        else:
            threading.Thread(target=self._run_unblock_all_worker, daemon=True).start()

    def _run_unblock_worker(self, ip: str) -> None:
        try:
            ok = self.firewall.unblock_ip(ip)
        except Exception:
            ok = False
        self.sig_unblock_done.emit(ip, ok)

    def _run_unblock_all_worker(self) -> None:
        try:
            self.firewall.clear_all()
        except Exception:
            pass
        self.sig_unblock_done.emit("*", True)

    def _on_unblock_done(self, _ip: str, _ok: bool) -> None:
        self.refresh()
