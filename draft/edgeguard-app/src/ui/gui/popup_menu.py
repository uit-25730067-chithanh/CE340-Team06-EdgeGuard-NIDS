"""Cloudflare WARP-style dropdown menu for EdgeGuard NIDS popup.

Provides fast access to engine profiles, Preferences, About, and Forensics.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from typing import Callable, Optional
from PySide6.QtCore import QPoint, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QMenu, QWidget

REPO_ISSUES = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/issues"


def show_gear_menu(
    parent: QWidget,
    anchor_btn: QWidget,
    on_preferences: Optional[Callable[[], None]] = None,
    on_about: Optional[Callable[[], None]] = None,
    on_forensics: Optional[Callable[[], None]] = None,
    on_quit: Optional[Callable[[], None]] = None,
) -> QMenu:
    """Construct and execute WARP-style native context menu under the gear icon."""
    menu = QMenu(parent)
    a_engine = menu.addAction("1D-CNN INT8 (On-Device)")
    a_engine.setCheckable(True)
    a_engine.setChecked(True)

    menu.addSeparator()
    a_pref = menu.addAction("Preferences...")
    a_about = menu.addAction("About EdgeGuard")

    menu.addSeparator()
    a_logs = menu.addAction("Forensic Logs...")
    a_feedback = menu.addAction("Send Feedback")

    menu.addSeparator()
    a_quit = menu.addAction("Quit EdgeGuard")

    if on_preferences:
        a_pref.triggered.connect(on_preferences)
    if on_about:
        a_about.triggered.connect(on_about)
    if on_forensics:
        a_logs.triggered.connect(on_forensics)
    a_feedback.triggered.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_ISSUES)))
    if on_quit:
        a_quit.triggered.connect(on_quit)

    pos = anchor_btn.mapToGlobal(QPoint(anchor_btn.width() - 170, anchor_btn.height() + 4))
    menu.exec(pos)
    return menu
