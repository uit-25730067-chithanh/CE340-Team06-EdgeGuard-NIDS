"""About and Support view for EdgeGuard NIDS Desktop Settings.

Displays application identity, academic attribution, feedback links,
and application quit control.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
)
from .i18n import tr

FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


class AboutView(QFrame):
    """About & Feedback presentation widget inside Settings."""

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

        # App Identity
        self.lbl_app_name = QLabel("EdgeGuard NIDS Desktop", self)
        self.lbl_app_name.setStyleSheet("font-size: 14px; font-weight: 700;")
        self.lbl_version = QLabel(tr("about_version"), self)
        self.lbl_version.setObjectName("subtitleLabel")
        self.lbl_desc = QLabel(tr("about_desc"), self)
        self.lbl_desc.setWordWrap(True)
        self.lbl_desc.setStyleSheet("font-size: 11px;")

        layout.addWidget(self.lbl_app_name)
        layout.addWidget(self.lbl_version)
        layout.addWidget(self.lbl_desc)

        # Academic Attribution
        self.lbl_course = QLabel(tr("about_course"), self)
        self.lbl_course.setStyleSheet("font-size: 11px; font-weight: 600;")
        self.lbl_team = QLabel(tr("about_team"), self)
        self.lbl_team.setObjectName("subtitleLabel")
        self.lbl_team.setWordWrap(True)
        layout.addWidget(self.lbl_course)
        layout.addWidget(self.lbl_team)

        layout.addSpacing(4)

        # Action Links
        btn_box = QHBoxLayout()
        btn_box.setSpacing(8)
        self.btn_feedback = QPushButton(tr("btn_feedback"), self)
        self.btn_feedback.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(FEEDBACK_URL)))
        self.btn_repo = QPushButton(tr("btn_repo"), self)
        self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        btn_box.addWidget(self.btn_feedback)
        btn_box.addWidget(self.btn_repo)
        layout.addLayout(btn_box)

        # Quit Application Button
        self.btn_quit = QPushButton(tr("btn_quit"), self)
        self.btn_quit.setObjectName("dangerButton")
        self.btn_quit.clicked.connect(self._handle_quit)
        layout.addWidget(self.btn_quit)

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit:
            self.on_quit()

    def update_language(self) -> None:
        """Dynamically refresh translated strings."""
        self.lbl_version.setText(tr("about_version"))
        self.lbl_desc.setText(tr("about_desc"))
        self.lbl_course.setText(tr("about_course"))
        self.lbl_team.setText(tr("about_team"))
        self.btn_feedback.setText(tr("btn_feedback"))
        self.btn_repo.setText(tr("btn_repo"))
        self.btn_quit.setText(tr("btn_quit"))
