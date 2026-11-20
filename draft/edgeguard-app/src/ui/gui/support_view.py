"""Support and user feedback diagnostics view for EdgeGuard NIDS.

Structured matching Cloudflare WARP Preferences Feedback Tab:
Help Center banner, email, subject, description, debug info sharing, logs inspection and submit.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QCheckBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QMessageBox, QPushButton, QTextEdit, QVBoxLayout
)
from .i18n import get_language, tr

DOCS_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/tree/main/docs"
FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class SupportView(QFrame):
    """Interactive Feedback & Diagnostics view widget matching Cloudflare WARP Preferences."""

    quit_requested = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.setObjectName("prefPanel")
        self.on_quit = on_quit
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 14); layout.setSpacing(12)

        # 1. Top Help Center Banner Link (Image 2)
        banner_box = QHBoxLayout(); banner_box.setContentsMargins(2, 2, 2, 2)
        self.lbl_banner = QLabel(self); self.lbl_banner.setObjectName("subtitleLabel"); self.lbl_banner.setStyleSheet("font-size: 12px;")
        self.btn_help_center = QPushButton(self)
        self.btn_help_center.setStyleSheet("border: none; color: #10B981; font-weight: 600; font-size: 12px; padding: 0px;")
        self.btn_help_center.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOCS_URL)))
        banner_box.addWidget(self.lbl_banner); banner_box.addWidget(self.btn_help_center); banner_box.addStretch()
        layout.addLayout(banner_box)

        # 2. Form Grid with Left-Aligned Labels (Image 2)
        grid = QGridLayout(); grid.setContentsMargins(4, 4, 4, 4); grid.setSpacing(10)
        grid.setColumnMinimumWidth(0, 110); grid.setColumnStretch(1, 1)

        self.lbl_email = QLabel(self); self.lbl_email.setStyleSheet("font-size: 12px; font-weight: 600;")
        self.lbl_email.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.txt_email = QLineEdit(self)
        grid.addWidget(self.lbl_email, 0, 0); grid.addWidget(self.txt_email, 0, 1)

        self.lbl_subject = QLabel(self); self.lbl_subject.setStyleSheet("font-size: 12px; font-weight: 600;")
        self.lbl_subject.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.txt_subject = QLineEdit(self)
        grid.addWidget(self.lbl_subject, 1, 0); grid.addWidget(self.txt_subject, 1, 1)

        self.lbl_body = QLabel(self); self.lbl_body.setStyleSheet("font-size: 12px; font-weight: 600;")
        self.lbl_body.setAlignment(Qt.AlignRight | Qt.AlignTop)
        self.txt_body = QTextEdit(self); self.txt_body.setMinimumHeight(120)
        grid.addWidget(self.lbl_body, 2, 0); grid.addWidget(self.txt_body, 2, 1)
        layout.addLayout(grid)
        layout.addStretch()

        # 3. Bottom Row: Checkbox on Left, Buttons on Right (Image 2)
        bottom_bar = QHBoxLayout(); bottom_bar.setContentsMargins(4, 2, 4, 2); bottom_bar.setSpacing(10)
        self.chk_share_debug = QCheckBox(self); self.chk_share_debug.setChecked(True)
        bottom_bar.addWidget(self.chk_share_debug); bottom_bar.addStretch()

        self.btn_view_logs = QPushButton(self); self.btn_view_logs.clicked.connect(self._view_logs)
        self.btn_submit = QPushButton(self); self.btn_submit.setObjectName("primaryButton")
        self.btn_submit.clicked.connect(self._submit_feedback)
        bottom_bar.addWidget(self.btn_view_logs); bottom_bar.addWidget(self.btn_submit)
        layout.addLayout(bottom_bar)

        # Compatibility hidden widgets
        self.lbl_head, self.lbl_desc = QLabel(self), QLabel(self); self.lbl_head.hide(); self.lbl_desc.hide()
        self.btn_feedback, self.btn_repo = QPushButton(self), QPushButton(self)
        self.btn_check_update, self.btn_quit = QPushButton(self), QPushButton(self)
        for b in (self.btn_feedback, self.btn_repo, self.btn_check_update, self.btn_quit): b.hide()
        self.btn_feedback.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(FEEDBACK_URL)))
        self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        self.btn_check_update.clicked.connect(lambda: QMessageBox.information(self, tr("update_title"), tr("update_msg")))
        self.btn_quit.clicked.connect(self._handle_quit)

    def _submit_feedback(self) -> None:
        sub, body = self.txt_subject.text().strip(), self.txt_body.toPlainText().strip()
        if not sub and not body:
            QDesktopServices.openUrl(QUrl(FEEDBACK_URL))
            return
        QMessageBox.information(self, tr("feedback_success_title"), tr("feedback_success_msg"))
        self.txt_subject.clear(); self.txt_body.clear()

    def _view_logs(self) -> None:
        p = self.window()
        if hasattr(p, "on_open_forensics") and p.on_open_forensics: p.on_open_forensics()
        elif hasattr(p, "tabs"): p.tabs.setCurrentIndex(1)
        else: QMessageBox.information(self, tr("tab_forensics"), "Logs: On-device SQLite telemetry active.")

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()

    def update_language(self) -> None:
        is_vi = get_language() == "vi"
        self.lbl_banner.setText("Trung tâm hỗ trợ thường xuyên được cập nhật giải đáp. " if is_vi else "Our Help Center is regularly updated with answers to common questions. ")
        self.btn_help_center.setText("Xem tài liệu" if is_vi else "Visit Help Center")
        self.lbl_email.setText("Địa chỉ email:" if is_vi else "Email address:")
        self.txt_email.setPlaceholderText("nhap_email@uit.edu.vn" if is_vi else "user@example.com")
        self.lbl_subject.setText("Chủ đề:" if is_vi else "Subject:")
        self.txt_subject.setPlaceholderText("Tóm tắt ngắn gọn vấn đề." if is_vi else "Briefly describe the issue.")
        self.lbl_body.setText("Mô tả chi tiết:" if is_vi else "Description:")
        self.txt_body.setPlaceholderText("Mô tả chi tiết sự cố hoặc cải tiến..." if is_vi else "Describe the issue/improvement in as much detail as you can. Include steps to replicate if relevant.")
        self.chk_share_debug.setText("Chia sẻ thông tin chẩn đoán kỹ thuật" if is_vi else "Share debug information")
        self.btn_view_logs.setText("Xem Nhật Ký" if is_vi else "View Logs")
        self.btn_submit.setText("Gửi Phản Hồi" if is_vi else "Submit feedback")
