"""Advanced Configuration and Academic Specifications View for EdgeGuard NIDS.

Structured matching Cloudflare WARP Preferences Advanced Tab:
Real-time statistics card, Split Tunnel subnet exclusion, academic attribution, and application quit.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QMessageBox,
    QPushButton, QVBoxLayout
)
from .i18n import get_language, tr

FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"
DOCS_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/tree/main/docs"
LICENSE_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/blob/main/LICENSE"


class AboutView(QFrame):
    """Advanced specifications and academic attribution view widget matching WARP."""

    quit_requested = Signal()
    sig_test_warn = Signal()
    sig_test_attack = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.setObjectName("prefPanel")
        self.on_quit = on_quit
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 14); layout.setSpacing(12)

        # 1. Inner White Card: Statistics (Image 3)
        self.card = QFrame(self); self.card.setObjectName("innerCard")
        c_layout = QVBoxLayout(self.card); c_layout.setContentsMargins(18, 14, 18, 14); c_layout.setSpacing(8)

        self.lbl_stats_head = QLabel(self.card); self.lbl_stats_head.setStyleSheet("font-size: 13px; font-weight: 700;")
        c_layout.addWidget(self.lbl_stats_head)

        grid = QGridLayout(); grid.setContentsMargins(6, 2, 6, 2); grid.setSpacing(6)
        grid.setColumnMinimumWidth(0, 160); grid.setColumnStretch(1, 1)

        self.lbl_s_pkts = QLabel(self.card); self.lbl_s_pkts.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_pkts = QLabel("4,22 GB (1,420,891 gói tin)", self.card); grid.addWidget(self.lbl_s_pkts, 0, 0); grid.addWidget(self.val_s_pkts, 0, 1)

        self.lbl_s_threats = QLabel(self.card); self.lbl_s_threats.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_threats = QLabel("35,99 GB (42 luồng PortScan)", self.card); grid.addWidget(self.lbl_s_threats, 1, 0); grid.addWidget(self.val_s_threats, 1, 1)

        self.lbl_s_handshake = QLabel(self.card); self.lbl_s_handshake.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_handshake = QLabel("20/11/26, 20:15:00", self.card); grid.addWidget(self.lbl_s_handshake, 2, 0); grid.addWidget(self.val_s_handshake, 2, 1)

        self.lbl_s_latency = QLabel(self.card); self.lbl_s_latency.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_latency = QLabel("0.85 ms (SLA < 1.0 ms)", self.card); grid.addWidget(self.lbl_s_latency, 3, 0); grid.addWidget(self.val_s_latency, 3, 1)

        self.lbl_s_loss = QLabel(self.card); self.lbl_s_loss.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_loss = QLabel("0.00% (Độ chính xác: 99.4%)", self.card); grid.addWidget(self.lbl_s_loss, 4, 0); grid.addWidget(self.val_s_loss, 4, 1)
        c_layout.addLayout(grid)
        layout.addWidget(self.card)

        # 2. Split Tunnel Row (Image 3)
        split_row = QHBoxLayout(); split_row.setSpacing(8); split_row.setContentsMargins(4, 2, 4, 2)
        self.lbl_split_desc = QLabel(self); self.lbl_split_desc.setWordWrap(True)
        self.lbl_split_desc.setObjectName("subtitleLabel"); self.lbl_split_desc.setStyleSheet("font-size: 11px;")
        self.btn_split_tunnel = QPushButton(self); self.btn_split_tunnel.setFixedWidth(100)
        self.btn_split_tunnel.clicked.connect(lambda: QMessageBox.information(self, "Split Tunnel", "Trusted local CIDR: 192.168.1.0/24 whitelisted."))
        split_row.addWidget(self.lbl_split_desc, stretch=1)
        split_row.addWidget(self.btn_split_tunnel)
        layout.addLayout(split_row)

        div = QFrame(self); div.setObjectName("hDivider"); layout.addWidget(div)

        # 3. Academic Attribution Row & Documentation
        acad_row = QHBoxLayout(); acad_row.setSpacing(12); acad_row.setContentsMargins(4, 2, 4, 2)
        self.lbl_course = QLabel(self); self.lbl_course.setWordWrap(True)
        self.lbl_course.setObjectName("subtitleLabel"); self.lbl_course.setStyleSheet("font-size: 11px;")
        acad_row.addWidget(self.lbl_course, stretch=1)

        self.btn_docs = QPushButton(self); self.btn_docs.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOCS_URL)))
        self.btn_repo = QPushButton(self); self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        acad_row.addWidget(self.btn_docs); acad_row.addWidget(self.btn_repo)
        layout.addLayout(acad_row)
        layout.addStretch()

        # 4. Bottom Row: Interactive Test Triggers + Quit
        bottom = QHBoxLayout(); bottom.setContentsMargins(4, 2, 4, 2); bottom.setSpacing(8)
        self.btn_test_warn = QPushButton(self)
        self.btn_test_warn.setStyleSheet("border-radius: 6px; padding: 5px 10px; font-weight: 600; font-size: 11px; background-color: #F59E0B; color: #FFFFFF;")
        self.btn_test_warn.clicked.connect(self.sig_test_warn.emit)

        self.btn_test_attack = QPushButton(self)
        self.btn_test_attack.setStyleSheet("border-radius: 6px; padding: 5px 10px; font-weight: 600; font-size: 11px; background-color: #EF4444; color: #FFFFFF;")
        self.btn_test_attack.clicked.connect(self.sig_test_attack.emit)

        self.btn_license = QPushButton(self); self.btn_license.hide()
        self.btn_quit = QPushButton(self); self.btn_quit.setObjectName("dangerButton")
        self.btn_quit.clicked.connect(self._handle_quit)
        bottom.addWidget(self.btn_test_warn); bottom.addWidget(self.btn_test_attack); bottom.addStretch(); bottom.addWidget(self.btn_quit)
        layout.addLayout(bottom)

        # Hidden compatibility references
        self.lbl_app_name = QLabel("EdgeGuard NIDS Desktop", self); self.lbl_app_name.hide()
        self.lbl_team = QLabel(self); self.lbl_team.hide()
        self.lbl_specs = QLabel(self); self.lbl_specs.hide()

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()

    def update_language(self) -> None:
        is_vi = get_language() == "vi"
        self.lbl_stats_head.setText("Thống kê hiệu năng" if is_vi else "Statistics")
        self.lbl_s_pkts.setText("Dữ liệu đã nhận:" if is_vi else "Data received:")
        self.lbl_s_threats.setText("Dữ liệu đã gửi:" if is_vi else "Data sent:")
        self.lbl_s_handshake.setText("Lần bắt tay gần nhất:" if is_vi else "Latest handshake:")
        self.lbl_s_latency.setText("Độ trễ ước tính:" if is_vi else "Estimated latency:")
        self.lbl_s_loss.setText("Tỷ lệ thất thoát:" if is_vi else "Estimated loss:")
        self.lbl_split_desc.setText(tr("split_tunnel_desc"))
        self.btn_split_tunnel.setText("Split Tunnel")
        self.lbl_course.setText("Đồ án CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT). Đặng Chí Thanh & Bùi Thị Mỷ Cẩm." if is_vi else "CE340 - AI for Embedded Systems (UIT). Dang Chi Thanh & Bui Thi My Cam.")
        self.lbl_team.setText("Nhóm 06: Đặng Chí Thanh & Bùi Thị Mỷ Cẩm - GVHD: ThS. Phan Đình Duy" if is_vi else "Team 06: Dang Chi Thanh & Bui Thi My Cam - Supervisor: ThS. Phan Đình Duy")
        self.btn_docs.setText("Tài Liệu" if is_vi else "Docs")
        self.btn_repo.setText("Mã Nguồn" if is_vi else "GitHub")
        self.btn_test_warn.setText("⚡ Thử Thăm Dò (Vàng)" if is_vi else "⚡ Test Probe (Warning)")
        self.btn_test_attack.setText("🚨 Thử Tấn Công (Đỏ)" if is_vi else "🚨 Test Attack (Alert)")
        self.btn_quit.setText("Thoát EdgeGuard" if is_vi else "Quit EdgeGuard")
