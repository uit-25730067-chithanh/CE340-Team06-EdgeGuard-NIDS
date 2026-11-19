"""Design tokens and stylesheet definitions for EdgeGuard NIDS Desktop GUI.

Provides Light/Dark theme color palettes and clean QSS styling.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import platform
from dataclasses import dataclass


def get_system_font_family() -> str:
    """Detect OS and return native typography font stack."""
    os_name = platform.system()
    if os_name == "Darwin":
        return '".AppleSystemUIFont", "Helvetica Neue", "Arial"'
    if os_name == "Windows":
        return '"Segoe UI Variable", "Segoe UI", "Tahoma", "Arial"'
    return '"Inter", "Roboto", "Ubuntu", "DejaVu Sans", "Arial"'


def is_system_dark_mode() -> bool:
    """Detect if operating system is currently running in Dark Mode."""
    try:
        from PySide6.QtGui import QGuiApplication, Qt
        app = QGuiApplication.instance()
        if app and hasattr(app, "styleHints"):
            hints = app.styleHints()
            if hasattr(hints, "colorScheme"):
                return hints.colorScheme() == Qt.ColorScheme.Dark
    except Exception:
        pass
    try:
        if platform.system() == "Darwin":
            import subprocess
            res = subprocess.run(
                ["defaults", "read", "-g", "AppleInterfaceStyle"],
                capture_output=True, text=True, timeout=0.5
            )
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
    text_primary="#0F172A", text_secondary="#64748B", accent="#0284C7",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#F1F5F9", button_hover="#E2E8F0"
)

DARK_THEME = ThemeColors(
    bg="#0F172A", card_bg="#1E293B", border="#334155",
    text_primary="#F8FAFC", text_secondary="#94A3B8", accent="#38BDF8",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#334155", button_hover="#475569"
)


def get_colors(is_dark: bool) -> ThemeColors:
    """Retrieve theme tokens based on active dark mode state."""
    return DARK_THEME if is_dark else LIGHT_THEME


def get_stylesheet(is_dark: bool) -> str:
    """Generate global Qt stylesheet for popup and forensic windows."""
    c = get_colors(is_dark)
    font_stack = get_system_font_family()
    return f"""
    QWidget {{
        font-family: {font_stack};
        font-size: 13px;
        color: {c.text_primary};
        background-color: transparent;
    }}
    QDialog, QMainWindow {{ background-color: {c.bg}; color: {c.text_primary}; }}
    QFrame#popupFrame {{
        background-color: {c.bg};
        border: 1px solid {c.border};
        border-radius: 12px;
    }}
    QFrame#telemetryCard, QFrame#threatCard, QFrame.cardFrame {{
        background-color: {c.card_bg};
        border: 1px solid {c.border};
        border-radius: 8px;
    }}
    QPushButton {{
        background-color: {c.button_bg};
        border: 1px solid {c.border};
        border-radius: 6px;
        padding: 5px 12px;
        font-weight: 500;
        color: {c.text_primary};
    }}
    QPushButton:hover {{ background-color: {c.button_hover}; }}
    QPushButton#iconBtn {{
        background-color: {c.button_bg};
        border: 1px solid {c.border};
        border-radius: 6px;
        padding: 4px;
        min-width: 28px;
        min-height: 28px;
        max-width: 28px;
        max-height: 28px;
        outline: none;
    }}
    QPushButton#iconBtn:hover {{
        background-color: {c.button_hover};
        border-color: {c.accent};
    }}
    QPushButton#iconBtn:pressed {{
        background-color: {c.border};
    }}
    QPushButton#dangerButton {{
        background-color: {c.alert};
        color: #FFFFFF;
        border: none;
        font-weight: 600;
    }}
    QPushButton#dangerButton:hover {{ background-color: #DC2626; }}
    QLabel#titleLabel {{ font-size: 15px; font-weight: 700; color: {c.text_primary}; }}
    QLabel#subtitleLabel {{ font-size: 11px; color: {c.text_secondary}; }}
    QLineEdit, QComboBox {{
        background-color: {c.card_bg};
        border: 1px solid {c.border};
        border-radius: 6px;
        padding: 5px 10px;
        color: {c.text_primary};
        selection-background-color: {c.accent};
    }}
    QComboBox QAbstractItemView {{
        background-color: {c.card_bg};
        color: {c.text_primary};
        selection-background-color: {c.accent};
        border: 1px solid {c.border};
    }}
    QTableWidget {{
        background-color: {c.bg};
        border: 1px solid {c.border};
        gridline-color: {c.border};
        border-radius: 6px;
        color: {c.text_primary};
    }}
    QHeaderView::section {{
        background-color: {c.card_bg};
        color: {c.text_secondary};
        font-weight: 600;
        border: none;
        border-bottom: 1px solid {c.border};
        padding: 6px;
    }}
    """
