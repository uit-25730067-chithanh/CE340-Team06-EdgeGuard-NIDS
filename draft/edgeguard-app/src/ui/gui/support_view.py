"""Support and user feedback diagnostics view for EdgeGuard NIDS.

Structured matching Cloudflare WARP Preferences Feedback Tab:
Help Center banner, email, subject, description, debug info sharing, logs inspection and submit.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QCheckBox, QFrame, QHBoxLayout, QLabel, QLineEdit, QMessageBox,
    QPushButton, QTextEdit, QVBoxLayout, QWidget
)
from .i18n import get_language, tr

DOCS_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/tree/main/docs"
FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class SupportView(QWidget):
    """Interactive Feedback & Diagnostics view widget inside Settings."""

    quit_requested = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.on_quit = on_quit
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6); layout.setSpacing(10)

        # Top Help Center Banner Link (WARP Style)
        banner_box = QHBoxLayout(); banner_box.setContentsMargins(4, 2, 4, 2)
        self.lbl_banner = QLabel(self); self.lbl_banner.setObjectName("subtitleLabel"); self.lbl_banner.setStyleSheet("font-size: 11px;")
        self.btn_help_center = QPushButton(self); self.btn_help_center.setStyleSheet("border: none; color: #10B981; font-weight: 600; font-size: 11px; padding: 0px;")
        self.btn_help_center.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOCS_URL)))
        banner_box.addWidget(self.lbl_banner); banner_box.addWidget(self.btn_help_center); banner_box.addStretch()
        layout.addLayout(banner_box)

        # Inset Form Group Card (Image 2)
        card = QFrame(self); card.setObjectName("groupCard")
        c_layout = QVBoxLayout(card); c_layout.setContentsMargins(18, 14, 18, 14); c_layout.setSpacing(8)

        self.lbl_email = QLabel(card); self.lbl_email.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.txt_email = QLineEdit(card)
        c_layout.addWidget(self.lbl_email); c_layout.addWidget(self.txt_email)

        self.lbl_subject = QLabel(card); self.lbl_subject.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.txt_subject = QLineEdit(card)
        c_layout.addWidget(self.lbl_subject); c_layout.addWidget(self.txt_subject)

        self.lbl_body = QLabel(card); self.lbl_body.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.txt_body = QTextEdit(card); self.txt_body.setFixedHeight(95)
        c_layout.addWidget(self.lbl_body); c_layout.addWidget(self.txt_body)
        layout.addWidget(card)

        # Below Inset Card: Checkbox on Left, Buttons on Right (Image 2)
        bottom_bar = QHBoxLayout(); bottom_bar.setContentsMargins(4, 2, 4, 2)
        self.chk_share_debug = QCheckBox(self); self.chk_share_debug.setChecked(True)
        bottom_bar.addWidget(self.chk_share_debug); bottom_bar.addStretch()

        self.btn_view_logs = QPushButton(self); self.btn_view_logs.clicked.connect(self._view_logs)
        self.btn_submit = QPushButton(self); self.btn_submit.setObjectName("primaryButton"); self.btn_submit.clicked.connect(self._submit_feedback)
        bottom_bar.addWidget(self.btn_view_logs); bottom_bar.addWidget(self.btn_submit)
        layout.addLayout(bottom_bar)

        # Hidden compatibility widgets
        self.lbl_head, self.lbl_desc = QLabel(self), QLabel(self)
        self.lbl_head.hide(); self.lbl_desc.hide()
        self.btn_feedback, self.btn_repo = QPushButton(self), QPushButton(self)
        self.btn_check_update, self.btn_quit = QPushButton(self), QPushButton(self)
        for b in (self.btn_feedback, self.btn_repo, self.btn_check_update, self.btn_quit): b.hide()
        self.btn_feedback.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(FEEDBACK_URL)))
        self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        self.btn_check_update.clicked.connect(lambda: QMessageBox.information(self, tr("update_title"), tr("update_msg")))
        self.btn_quit.clicked.connect(self._handle_quit)

    def _submit_feedback(self) -> None:
        sub = self.txt_subject.text().strip()
        body = self.txt_body.toPlainText().strip()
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
        self.lbl_banner.setText(tr("feedback_banner"))
        self.btn_help_center.setText(tr("visit_help_center"))
        self.lbl_email.setText(tr("feedback_email"))
        self.txt_email.setPlaceholderText(tr("feedback_email_ph"))
        self.lbl_subject.setText(tr("feedback_subject"))
        self.txt_subject.setPlaceholderText(tr("feedback_subject_ph"))
        self.lbl_body.setText(tr("feedback_body"))
        self.txt_body.setPlaceholderText(tr("feedback_body_ph"))
        self.chk_share_debug.setText(tr("feedback_share_debug"))
        self.btn_view_logs.setText(tr("feedback_view_logs"))
        self.btn_submit.setText(tr("feedback_submit"))
        self.btn_quit.setText(tr("btn_quit"))
