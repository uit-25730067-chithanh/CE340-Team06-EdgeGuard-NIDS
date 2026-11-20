"""About and Academic Specifications view for EdgeGuard NIDS Desktop.

Displays project identity, UIT academic attribution, technical specifications,
documentation links, and application termination control.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QSize, QUrl, Qt, Signal
from PySide6.QtGui import QDesktopServices, QIcon
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QMessageBox, QPushButton, QVBoxLayout, QWidget
)
from .i18n import tr
from ...config import get_resource_path

FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"
DOCS_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/tree/main/docs"
LICENSE_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/blob/main/LICENSE"


class AboutView(QWidget):
    """Academic attribution and technical identity view."""

    quit_requested = Signal()

    def __init__(self, parent=None, on_quit: Optional[Callable[[], None]] = None):
        super().__init__(parent)
        self.on_quit = on_quit
        self.assets_dir = get_resource_path("assets")
        self._build_ui()
        self.update_language()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(8)

        # Top Hero Header (Centered Logo & App Name)
        hero = QVBoxLayout(); hero.setAlignment(Qt.AlignCenter); hero.setSpacing(3)
        self.lbl_logo = QLabel(self)
        icon_path = self.assets_dir / "icon_shield.svg"
        if icon_path.exists():
            self.lbl_logo.setPixmap(QIcon(str(icon_path)).pixmap(QSize(42, 42)))
        self.lbl_app_name = QLabel("EdgeGuard NIDS Desktop", self)
        self.lbl_app_name.setStyleSheet("font-size: 15px; font-weight: 800;")
        self.lbl_desc = QLabel(self)
        self.lbl_desc.setObjectName("subtitleLabel")
        self.lbl_desc.setWordWrap(True)
        self.lbl_desc.setAlignment(Qt.AlignCenter)
        hero.addWidget(self.lbl_logo, alignment=Qt.AlignCenter)
        hero.addWidget(self.lbl_app_name, alignment=Qt.AlignCenter)
        hero.addWidget(self.lbl_desc, alignment=Qt.AlignCenter)
        layout.addLayout(hero)

        # Inset Card: Academic Attribution & Tech Specs
        card = QFrame(self); card.setObjectName("groupCard")
        c_layout = QVBoxLayout(card); c_layout.setContentsMargins(14, 10, 14, 10); c_layout.setSpacing(4)
        self.lbl_course = QLabel(self); self.lbl_course.setStyleSheet("font-size: 12px; font-weight: 700;")
        self.lbl_team = QLabel(self); self.lbl_team.setStyleSheet("font-size: 11px;")
        self.lbl_specs = QLabel(self); self.lbl_specs.setObjectName("subtitleLabel"); self.lbl_specs.setStyleSheet("font-size: 11px;")
        c_layout.addWidget(self.lbl_course)
        c_layout.addWidget(self.lbl_team)
        c_layout.addWidget(self.lbl_specs)
        layout.addWidget(card)

        # External Links Row
        links_box = QHBoxLayout(); links_box.setAlignment(Qt.AlignCenter); links_box.setSpacing(8)
        self.btn_repo = QPushButton(self)
        self.btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))
        self.btn_docs = QPushButton(self)
        self.btn_docs.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOCS_URL)))
        self.btn_license = QPushButton(self)
        self.btn_license.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(LICENSE_URL)))
        for b in (self.btn_repo, self.btn_docs, self.btn_license): links_box.addWidget(b)
        layout.addLayout(links_box)

        # Action Button: Check for updates
        self.btn_check_update = QPushButton(self)
        self.btn_check_update.clicked.connect(lambda: QMessageBox.information(self, tr("update_title"), tr("update_msg")))
        layout.addWidget(self.btn_check_update)

        # Version & Copyright Footer
        self.lbl_version = QLabel(self); self.lbl_version.setAlignment(Qt.AlignCenter); self.lbl_version.setObjectName("subtitleLabel")
        self.lbl_copyright = QLabel(self); self.lbl_copyright.setAlignment(Qt.AlignCenter); self.lbl_copyright.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_version)
        layout.addWidget(self.lbl_copyright)

        # Quit Button
        self.btn_quit = QPushButton(self)
        self.btn_quit.setObjectName("dangerButton")
        self.btn_quit.clicked.connect(self._handle_quit)
        layout.addWidget(self.btn_quit)

        # Compatibility hidden button
        self.btn_feedback = QPushButton(self); self.btn_feedback.hide()
        self.btn_feedback.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(FEEDBACK_URL)))

    def _handle_quit(self) -> None:
        self.quit_requested.emit()
        if self.on_quit: self.on_quit()

    def update_language(self) -> None:
        self.lbl_desc.setText(tr("about_desc"))
        self.lbl_course.setText(tr("about_course"))
        self.lbl_team.setText(tr("about_team"))
        self.lbl_specs.setText(tr("about_specs"))
        self.btn_repo.setText(tr("btn_repo"))
        self.btn_docs.setText(tr("btn_docs"))
        self.btn_license.setText(tr("btn_license"))
        self.btn_check_update.setText(tr("btn_check_update"))
        self.lbl_version.setText(tr("about_version"))
        self.lbl_copyright.setText(tr("about_copyright"))
        self.btn_quit.setText(tr("btn_quit"))
        self.btn_feedback.setText(tr("btn_feedback"))
