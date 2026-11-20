"""About Window for EdgeGuard NIDS.

Directly modeled after Cloudflare WARP About modal dialog on macOS.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QDesktopServices, QIcon
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout
from .theme import get_colors, get_stylesheet, is_system_dark_mode
from ...config import get_resource_path

REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"
FEEDBACK_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"


class AboutWindow(QDialog):
    """About dialog modeled after Cloudflare WARP About screen."""

    def __init__(self, parent=None, is_dark: bool = False):
        super().__init__(parent)
        self.is_dark = is_dark
        self.assets_dir = get_resource_path("assets")
        self.setWindowTitle("About EdgeGuard")
        self.setFixedSize(320, 380)
        self._build_ui()
        self._apply_theme()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(12)
        layout.setAlignment(Qt.AlignCenter)

        # App Logo Icon
        self.lbl_logo = QLabel(self)
        self.lbl_logo.setAlignment(Qt.AlignCenter)
        icon_path = self.assets_dir / "icon_secure_128.png"
        if icon_path.exists():
            self.lbl_logo.setPixmap(QIcon(str(icon_path)).pixmap(QSize(64, 64)))
        layout.addWidget(self.lbl_logo)

        # Title
        self.lbl_title = QLabel("EdgeGuard NIDS", self)
        self.lbl_title.setAlignment(Qt.AlignCenter)
        self.lbl_title.setStyleSheet("font-size: 16px; font-weight: 700;")
        layout.addWidget(self.lbl_title)

        # Subtitle
        self.lbl_sub = QLabel("CE340 - AI for Embedded Systems (UIT)", self)
        self.lbl_sub.setAlignment(Qt.AlignCenter)
        self.lbl_sub.setObjectName("subtitleLabel")
        layout.addWidget(self.lbl_sub)

        layout.addSpacing(6)

        # Hyperlinks (macOS native style)
        link_style = "color: #0066CC; font-size: 13px; text-decoration: none;"
        self.lbl_link_repo = QLabel(f'<a href="{REPO_URL}" style="{link_style}">Repository & Docs</a>', self)
        self.lbl_link_issues = QLabel(f'<a href="{FEEDBACK_URL}" style="{link_style}">Report Issues & Feedback</a>', self)
        self.lbl_link_license = QLabel(f'<a href="{REPO_URL}#license" style="{link_style}">MIT License & Governance</a>', self)

        for link in (self.lbl_link_repo, self.lbl_link_issues, self.lbl_link_license):
            link.setAlignment(Qt.AlignCenter)
            link.setOpenExternalLinks(True)
            layout.addWidget(link)

        layout.addSpacing(10)

        # Check for Updates Button
        self.btn_update = QPushButton("Check for Updates", self)
        self.btn_update.setFixedHeight(30)
        self.btn_update.setCursor(Qt.PointingHandCursor)
        self.btn_update.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL + "/releases")))
        layout.addWidget(self.btn_update, alignment=Qt.AlignCenter)

        layout.addSpacing(4)

        # Version & Attribution
        self.lbl_ver = QLabel("Version: 1.0.0 (1D-CNN INT8 ONNX 2.81 KB)", self)
        self.lbl_ver.setObjectName("subtitleLabel")
        self.lbl_ver.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.lbl_ver)

        self.lbl_copy = QLabel("Copyright © 2026 Team 06 - UIT CE340", self)
        self.lbl_copy.setObjectName("subtitleLabel")
        self.lbl_copy.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.lbl_copy)

    def _apply_theme(self) -> None:
        self.setStyleSheet(get_stylesheet(self.is_dark))
        colors = get_colors(self.is_dark)
        self.btn_update.setStyleSheet(
            f"background-color: {colors.button_bg}; border: 1px solid {colors.border}; "
            f"border-radius: 6px; padding: 4px 16px; font-size: 12px; color: {colors.text_primary};"
        )
