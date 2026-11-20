"""Support, feedback and diagnostics view for EdgeGuard NIDS.

Provides links to GitHub repository, issues tracker, update checking,
and safe application termination.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QMessageBox, QPushButton, QVBoxLayout
)
from .i18n import tr

FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class SupportView(QFrame):
    """Support and user actions view widget for Settings dialog."""

    quit_requested = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.setObjectName("telemetryCard")
        self.on_quit = on_quit
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(10)

        self.lbl_head = QLabel(tr("support_header"), self)
        self.lbl_head.setStyleSheet("font-size: 13px; font-weight: 700;")
        self.lbl_desc = QLabel(tr("support_desc"), self)
        self.lbl_desc.setWordWrap(True)
        self.lbl_desc.setStyleSheet("font-size: 11px;")
        layout.addWidget(self.lbl_head)
        layout.addWidget(self.lbl_desc)

        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)
        self.btn_feedback = QPushButton(tr("btn_feedback"), self)
        self.btn_feedback.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(FEEDBACK_URL)))
        self.btn_repo = QPushButton(tr("btn_repo"), self)
        self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        btn_box.addWidget(self.btn_feedback)
        btn_box.addWidget(self.btn_repo)
        layout.addLayout(btn_box)

        self.btn_check_update = QPushButton(tr("btn_check_update"), self)
        self.btn_check_update.clicked.connect(self._check_updates)
        layout.addWidget(self.btn_check_update)

        layout.addStretch()

        self.btn_quit = QPushButton(tr("btn_quit"), self)
        self.btn_quit.setObjectName("dangerButton")
        self.btn_quit.clicked.connect(self._handle_quit)
        layout.addWidget(self.btn_quit)

    def _check_updates(self) -> None:
        QMessageBox.information(
            self, tr("update_title"), tr("update_msg")
        )

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit:
            self.on_quit()

    def update_language(self) -> None:
        """Update texts dynamically when language toggles."""
        self.lbl_head.setText(tr("support_header"))
        self.lbl_desc.setText(tr("support_desc"))
        self.btn_feedback.setText(tr("btn_feedback"))
        self.btn_repo.setText(tr("btn_repo"))
        self.btn_check_update.setText(tr("btn_check_update"))
        self.btn_quit.setText(tr("btn_quit"))
