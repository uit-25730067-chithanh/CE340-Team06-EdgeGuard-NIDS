"""Design tokens and stylesheet definitions for EdgeGuard NIDS Desktop GUI.

Provides Light/Dark theme color palettes and WARP/macOS-style QSS styling.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import platform
from dataclasses import dataclass


def get_system_font_family() -> str:
    """Detect OS and return native typography font stack."""
    os_name = platform.system()
    if os_name == "Darwin":
        return '-apple-system, BlinkMacSystemFont, "SF Pro Text", ".AppleSystemUIFont", "Helvetica Neue", "Arial"'
    if os_name == "Windows":
        return '"Segoe UI Variable", "Segoe UI", "Tahoma", "Arial"'
    return '"Inter", "Roboto", "Ubuntu", "DejaVu Sans", "Arial"'


def is_system_dark_mode() -> bool:
    """Detect if operating system is currently running in Dark Mode."""
    try:
        from PySide6.QtGui import QGuiApplication, Qt
        app = QGuiApplication.instance()
        if app and hasattr(app, "styleHints") and hasattr(app.styleHints(), "colorScheme"):
            return app.styleHints().colorScheme() == Qt.ColorScheme.Dark
    except Exception:
        pass
    try:
        if platform.system() == "Darwin":
            import subprocess
            res = subprocess.run(["defaults", "read", "-g", "AppleInterfaceStyle"], capture_output=True, text=True, timeout=0.5)
            return res.returncode == 0 and "Dark" in res.stdout
    except Exception:
        pass
    return False


@dataclass(frozen=True)
class ThemeColors:
    """Semantic color token palette."""
    bg: str
    card_bg: str
    border: str
    text_primary: str
    text_secondary: str
    accent: str
    secure: str
    monitoring: str
    alert: str
    button_bg: str
    button_hover: str


LIGHT_THEME = ThemeColors(
    bg="#FFFFFF", card_bg="#F8FAFC", border="#E2E8F0",
    text_primary="#0F172A", text_secondary="#64748B", accent="#10B981",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#F1F5F9", button_hover="#E2E8F0"
)

DARK_THEME = ThemeColors(
    bg="#0F172A", card_bg="#1E293B", border="#334155",
    text_primary="#F8FAFC", text_secondary="#94A3B8", accent="#10B981",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#334155", button_hover="#475569"
)


def get_colors(is_dark: bool) -> ThemeColors:
    """Retrieve theme tokens based on active dark mode state."""
    return DARK_THEME if is_dark else LIGHT_THEME


def get_stylesheet(is_dark: bool) -> str:
    """Generate global Qt stylesheet for popup and forensic windows."""
    c = get_colors(is_dark)
    f = get_system_font_family()
    sb_h = "rgba(148, 163, 184, 0.4)" if not is_dark else "rgba(148, 163, 184, 0.3)"
    sb_hov = "rgba(148, 163, 184, 0.7)" if not is_dark else "rgba(148, 163, 184, 0.5)"
    row_alt = "#172338" if is_dark else "#FBFDFF"
    item_sel = "#2D3748" if is_dark else "#F1F5F9"

    check_icon = ""
    try:
        from src.config import get_resource_path
        p = get_resource_path("assets") / "icon_check.svg"
        if p.exists():
            check_icon = f"image: url(\"{p.as_posix()}\");"
    except Exception:
        pass

    return f"""
    QWidget {{ font-family: {f}; font-size: 13px; color: {c.text_primary}; background-color: transparent; }}
    QDialog, QMainWindow {{ background-color: {c.bg}; color: {c.text_primary}; }}
    QFrame#popupFrame {{ background: transparent; border: none; }}
    QFrame#telemetryCard, QFrame#threatCard, QFrame.cardFrame {{
        background-color: {c.card_bg}; border: 1px solid {c.border}; border-radius: 8px;
    }}
    QPushButton {{
        background-color: {c.button_bg}; border: 1px solid {c.border}; border-radius: 8px;
        padding: 6px 14px; font-weight: 500; color: {c.text_primary};
    }}
    QPushButton:hover {{ background-color: {c.button_hover}; border-color: {c.accent}; }}
    QPushButton:pressed {{ background-color: {c.border}; }}
    QPushButton#iconBtn {{
        background-color: {c.button_bg}; border: 1px solid {c.border}; border-radius: 8px;
        padding: 4px; min-width: 28px; min-height: 28px; max-width: 28px; max-height: 28px;
    }}
    QPushButton#iconBtn:hover {{ background-color: {c.button_hover}; border-color: {c.accent}; }}
    QPushButton#dangerButton {{
        background-color: {c.alert}; color: #FFFFFF; border: none; border-radius: 8px; font-weight: 600; padding: 6px 14px;
    }}
    QPushButton#dangerButton:hover {{ background-color: #DC2626; }}
    QPushButton#primaryButton {{
        background-color: #10B981; color: #FFFFFF; border: none; border-radius: 8px;
        padding: 6px 16px; font-weight: 600; font-size: 13px;
    }}
    QPushButton#primaryButton:hover {{ background-color: #059669; }}
    QPushButton#guardActiveBtn {{
        background-color: transparent; border: 1.5px solid {c.border}; border-radius: 16px;
        padding: 5px 16px; font-weight: 600; font-size: 12px; color: {c.text_primary};
    }}
    QPushButton#guardActiveBtn:hover {{ background-color: {c.button_bg}; border-color: {c.text_secondary}; }}
    QPushButton#guardPausedBtn {{
        background-color: {c.accent}; border: 1.5px solid {c.accent}; border-radius: 16px;
        padding: 5px 16px; font-weight: 600; font-size: 12px; color: #FFFFFF;
    }}
    QPushButton#guardPausedBtn:hover {{ background-color: #059669; }}
    QLabel#titleLabel {{ font-size: 15px; font-weight: 700; color: {c.text_primary}; }}
    QLabel#subtitleLabel {{ font-size: 11px; color: {c.text_secondary}; }}
    QLineEdit, QComboBox {{
        background-color: {c.card_bg}; border: 1px solid {c.border}; border-radius: 8px;
        padding: 6px 12px; color: {c.text_primary}; selection-background-color: {c.accent};
    }}
    QLineEdit:focus, QComboBox:focus {{ border: 1px solid {c.accent}; }}
    QComboBox::drop-down {{ border: none; padding-right: 8px; }}
    QComboBox QAbstractItemView {{
        background-color: {c.card_bg}; color: {c.text_primary}; selection-background-color: {c.accent};
        selection-color: #FFFFFF; border: 1px solid {c.border}; border-radius: 6px; padding: 4px;
    }}
    QCheckBox {{ color: {c.text_primary}; spacing: 10px; font-size: 12px; font-weight: 500; }}
    QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 5px; border: 1.5px solid {c.border}; background: {c.card_bg}; }}
    QCheckBox::indicator:hover {{ border-color: #10B981; }}
    QCheckBox::indicator:checked {{ background-color: #10B981; border: 1.5px solid #10B981; {check_icon} }}
    QMenu {{
        background-color: {c.card_bg}; color: {c.text_primary};
        border: 1px solid {c.border}; border-radius: 8px; padding: 6px;
    }}
    QMenu::item {{
        padding: 6px 24px 6px 12px; border-radius: 4px;
    }}
    QMenu::item:selected {{
        background-color: {c.button_hover}; color: {c.text_primary};
    }}
    QMenu::separator {{
        height: 1px; background-color: {c.border}; margin: 4px 6px;
    }}
    QTableWidget {{
        background-color: {c.bg}; border: 1px solid {c.border}; border-radius: 8px; gridline-color: transparent;
        color: {c.text_primary}; selection-background-color: {item_sel}; selection-color: {c.text_primary};
        alternate-background-color: {row_alt};
    }}
    QTableWidget::item {{ padding: 4px 8px; border-bottom: 1px solid {c.border if is_dark else "#F1F5F9"}; }}
    QTableWidget::item:selected {{ background-color: {item_sel}; color: {c.text_primary}; }}
    QHeaderView::section {{
        background-color: {c.card_bg}; color: {c.text_secondary}; font-weight: 600; font-size: 11px;
        border: none; border-bottom: 1px solid {c.border}; padding: 8px;
    }}
    QScrollBar:vertical {{ border: none; background: transparent; width: 6px; margin: 0px; border-radius: 3px; }}
    QScrollBar::handle:vertical {{ background: {sb_h}; min-height: 24px; border-radius: 3px; }}
    QScrollBar::handle:vertical:hover {{ background: {sb_hov}; }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; background: none; }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
    QScrollBar:horizontal {{ border: none; background: transparent; height: 6px; margin: 0px; border-radius: 3px; }}
    QScrollBar::handle:horizontal {{ background: {sb_h}; min-width: 24px; border-radius: 3px; }}
    QScrollBar::handle:horizontal:hover {{ background: {sb_hov}; }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ width: 0px; background: none; }}
    QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{ background: transparent; }}
    QTabWidget::pane {{ border: none; background: transparent; margin-top: 6px; }}
    QTabBar {{ alignment: left; qproperty-drawBase: 0; background: transparent; }}
    QTabBar::tab {{
        background: {c.button_bg}; color: {c.text_secondary}; border: 1px solid {c.border};
        border-radius: 8px; padding: 6px 14px; margin-right: 8px; font-size: 12px; font-weight: 600;
    }}
    QTabBar::tab:hover {{ background: {c.card_bg}; color: {c.text_primary}; border-color: {c.accent}; }}
    QTabBar::tab:selected {{ background: {c.accent}; color: #FFFFFF; border: 1px solid {c.accent}; font-weight: 700; }}
    """
