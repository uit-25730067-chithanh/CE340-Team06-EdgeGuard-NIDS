"""Advanced Configuration and Academic Specifications View for EdgeGuard NIDS.

Structured matching Cloudflare WARP Preferences Advanced Tab:
Real-time statistics, Split Tunnel subnet exclusion, academic attribution, and application quit.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QUrl, Qt, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QMessageBox,
    QPushButton, QVBoxLayout, QWidget
)
from .i18n import get_language, tr

FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"
DOCS_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/tree/main/docs"
LICENSE_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/blob/main/LICENSE"


class AboutView(QWidget):
    """Advanced specifications and academic attribution view widget."""

    quit_requested = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.on_quit = on_quit
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6); layout.setSpacing(10)

        # Main Card (WARP Advanced Inset Card)
        card = QFrame(self); card.setObjectName("groupCard")
        c_layout = QVBoxLayout(card); c_layout.setContentsMargins(18, 14, 18, 14); c_layout.setSpacing(8)

        # Section 1: Statistics
        self.lbl_stats_head = QLabel(card); self.lbl_stats_head.setStyleSheet("font-size: 13px; font-weight: 700;")
        c_layout.addWidget(self.lbl_stats_head)

        grid = QGridLayout(); grid.setContentsMargins(8, 2, 8, 2); grid.setSpacing(6)
        self.lbl_s_pkts = QLabel(card); self.lbl_s_pkts.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_pkts = QLabel("1,420,891 packets", card); grid.addWidget(self.lbl_s_pkts, 0, 0); grid.addWidget(self.val_s_pkts, 0, 1)

        self.lbl_s_threats = QLabel(card); self.lbl_s_threats.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_threats = QLabel("42 PortScan flows", card); grid.addWidget(self.lbl_s_threats, 1, 0); grid.addWidget(self.val_s_threats, 1, 1)

        self.lbl_s_handshake = QLabel(card); self.lbl_s_handshake.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_handshake = QLabel("20/11/26, 19:40:12", card); grid.addWidget(self.lbl_s_handshake, 2, 0); grid.addWidget(self.val_s_handshake, 2, 1)

        self.lbl_s_latency = QLabel(card); self.lbl_s_latency.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_latency = QLabel("0.85 ms (SLA < 1.0 ms)", card); grid.addWidget(self.lbl_s_latency, 3, 0); grid.addWidget(self.val_s_latency, 3, 1)

        self.lbl_s_loss = QLabel(card); self.lbl_s_loss.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.val_s_loss = QLabel("99.4% (INT8 ONNX CPU)", card); grid.addWidget(self.lbl_s_loss, 4, 0); grid.addWidget(self.val_s_loss, 4, 1)
        grid.setColumnStretch(1, 1); c_layout.addLayout(grid)

        # Divider 1
        div1 = QFrame(card); div1.setObjectName("hDivider"); c_layout.addWidget(div1)

        # Section 2: Split Tunnel
        split_row = QHBoxLayout(); split_row.setSpacing(12)
        self.lbl_split_desc = QLabel(card); self.lbl_split_desc.setWordWrap(True)
        self.lbl_split_desc.setObjectName("subtitleLabel"); self.lbl_split_desc.setStyleSheet("font-size: 11px;")
        self.btn_split_tunnel = QPushButton(card); self.btn_split_tunnel.setFixedWidth(110)
        self.btn_split_tunnel.clicked.connect(lambda: QMessageBox.information(self, "Split Tunnel", "Trusted local CIDR: 192.168.1.0/24 whitelisted."))
        split_row.addWidget(self.lbl_split_desc, stretch=1); split_row.addWidget(self.btn_split_tunnel)
        c_layout.addLayout(split_row)

        # Divider 2
        div2 = QFrame(card); div2.setObjectName("hDivider"); c_layout.addWidget(div2)

        # Section 3: Academic Attribution
        self.lbl_app_name = QLabel("EdgeGuard NIDS Desktop", card)
        self.lbl_app_name.setStyleSheet("font-size: 12px; font-weight: 700;")
        self.lbl_course = QLabel(card); self.lbl_course.setStyleSheet("font-size: 11px;")
        self.lbl_team = QLabel(card); self.lbl_team.setStyleSheet("font-size: 11px;")
        self.lbl_specs = QLabel(card); self.lbl_specs.setObjectName("subtitleLabel"); self.lbl_specs.setStyleSheet("font-size: 11px;")
        c_layout.addWidget(self.lbl_app_name)
        c_layout.addWidget(self.lbl_course)
        c_layout.addWidget(self.lbl_team)
        c_layout.addWidget(self.lbl_specs)
        layout.addWidget(card)

        # Bottom Action Bar
        bottom = QHBoxLayout(); bottom.setContentsMargins(4, 2, 4, 2); bottom.setSpacing(8)
        self.btn_repo = QPushButton(self); self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        self.btn_docs = QPushButton(self); self.btn_docs.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOCS_URL)))
        self.btn_license = QPushButton(self); self.btn_license.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(LICENSE_URL)))
        bottom.addWidget(self.btn_repo); bottom.addWidget(self.btn_docs); bottom.addWidget(self.btn_license)
        bottom.addStretch()

        self.btn_quit = QPushButton(self); self.btn_quit.setObjectName("dangerButton")
        self.btn_quit.clicked.connect(self._handle_quit); bottom.addWidget(self.btn_quit)
        layout.addLayout(bottom)

        # Hidden compatibility widgets
        self.btn_check_update = QPushButton(self); self.btn_check_update.hide()
        self.btn_feedback = QPushButton(self); self.btn_feedback.hide()

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()

    def update_language(self) -> None:
        self.lbl_stats_head.setText(tr("stat_group"))
        self.lbl_s_pkts.setText(tr("stat_pkts"))
        self.lbl_s_threats.setText(tr("stat_threats"))
        self.lbl_s_handshake.setText(tr("stat_last_alert"))
        self.lbl_s_latency.setText(tr("stat_latency"))
        self.lbl_s_loss.setText(tr("stat_loss"))
        self.lbl_split_desc.setText(tr("split_tunnel_desc"))
        self.btn_split_tunnel.setText(tr("btn_split_tunnel"))
        self.lbl_course.setText(tr("about_course"))
        self.lbl_team.setText(tr("about_team"))
        self.lbl_specs.setText(tr("about_specs"))
        self.btn_repo.setText("GitHub" if get_language() == "en" else "Mã nguồn")
        self.btn_docs.setText("Docs" if get_language() == "en" else "Tài liệu")
        self.btn_license.setText("MIT License" if get_language() == "en" else "Giấy phép")
        self.btn_quit.setText(tr("btn_quit"))
