"""Design tokens and stylesheet definitions for EdgeGuard NIDS Desktop GUI.

Provides Light/Dark theme color palettes and WARP/macOS-style QSS styling.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import platform
from dataclasses import dataclass


def get_system_font_family() -> str:
    """Detect OS and return native typography font stack."""
    if platform.system() == "Darwin":
        return '".AppleSystemUIFont", "Helvetica Neue", "Helvetica", "Arial"'
    if platform.system() == "Windows":
        return '"Segoe UI Variable Text", "Segoe UI", "Tahoma", "Arial"'
    return '"DejaVu Sans", "Ubuntu", "Roboto", "Arial"'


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
    tab_bg: str
    tab_border: str
    tab_sel_bg: str
    tab_sel_border: str
    dialog_bg: str = "#F0F1F4"


LIGHT_THEME = ThemeColors(
    bg="#FFFFFF", card_bg="#FFFFFF", border="#D8DADE",
    text_primary="#111827", text_secondary="#64748B", accent="#10B981",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#FFFFFF", button_hover="#F3F4F6",
    tab_bg="#E2E4E8", tab_border="#D0D3D8", tab_sel_bg="#FFFFFF", tab_sel_border="#CFD2D7",
    dialog_bg="#ECECEC"
)

DARK_THEME = ThemeColors(
    bg="#0F172A", card_bg="#2A2C31", border="#383B40",
    text_primary="#F3F4F6", text_secondary="#94A3B8", accent="#10B981",
    secure="#10B981", monitoring="#F59E0B", alert="#EF4444",
    button_bg="#2A2C30", button_hover="#35383E",
    tab_bg="#18191B", tab_border="#34373C", tab_sel_bg="#35383E", tab_sel_border="#45484E",
    dialog_bg="#1E1F22"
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
    row_alt = "#24262A" if is_dark else "#F9FAFB"
    item_sel = "#35383E" if is_dark else "#F1F5F9"

    check_icon = ""
    try:
        from src.config import get_resource_path
        p = get_resource_path("assets") / "icon_check.svg"
        if p.exists(): check_icon = f"image: url(\"{p.as_posix()}\");"
    except Exception:
        pass

    return f"""
    QWidget {{ font-family: {f}; font-size: 13px; color: {c.text_primary}; background-color: transparent; }}
    QDialog, QMainWindow {{ background-color: {c.dialog_bg}; color: {c.text_primary}; }}
    QFrame#popupFrame {{ background: transparent; border: none; }}
    QFrame#prefPanel {{
        background-color: {"#222428" if is_dark else "#F4F4F6"};
        border: 1px solid {c.border}; border-radius: 10px;
    }}
    QFrame#innerCard, QFrame#telemetryCard, QFrame#threatCard, QFrame.cardFrame, QFrame.groupCard, QFrame#groupCard {{
        background-color: {c.card_bg}; border: 1px solid {c.border}; border-radius: 8px;
    }}
    QFrame#hDivider {{ border: none; background-color: {c.border}; min-height: 1px; max-height: 1px; margin: 4px 0px; }}
    QLabel#groupTitle {{ font-size: 13px; font-weight: 700; color: {c.text_primary}; }}
    QLabel#titleLabel {{ font-size: 15px; font-weight: 700; color: {c.text_primary}; }}
    QLabel#subtitleLabel {{ font-size: 11px; color: {c.text_secondary}; }}
    QPushButton {{
        background-color: {c.button_bg}; border: 1px solid {c.border}; border-radius: 6px;
        padding: 5px 13px; font-weight: 500; color: {c.text_primary}; font-size: 12px;
    }}
    QPushButton:hover {{ background-color: {c.button_hover}; border-color: {c.tab_sel_border}; }}
    QPushButton:pressed {{ background-color: {c.border}; }}
    QPushButton#iconBtn {{
        background-color: {c.button_bg}; border: 1px solid {c.border}; border-radius: 6px;
        padding: 4px; min-width: 28px; min-height: 28px; max-width: 28px; max-height: 28px;
    }}
    QPushButton#iconBtn:hover {{ background-color: {c.button_hover}; border-color: {c.accent}; }}
    QPushButton#dangerButton {{
        background-color: {c.alert}; color: #FFFFFF; border: none; border-radius: 6px; font-weight: 600; padding: 6px 14px;
    }}
    QPushButton#dangerButton:hover {{ background-color: #DC2626; }}
    QPushButton#primaryButton {{
        background-color: #10B981; color: #FFFFFF; border: none; border-radius: 6px;
        padding: 6px 16px; font-weight: 600; font-size: 12px;
    }}
    QPushButton#primaryButton:hover {{ background-color: #059669; }}
    QPushButton#guardActiveBtn {{
        background-color: {c.button_bg}; border: 1.5px solid {c.border}; border-radius: 16px;
        min-height: 30px; max-height: 30px; padding: 4px 18px; font-weight: 600; font-size: 12px; color: {c.text_primary};
    }}
    QPushButton#guardActiveBtn:hover {{ background-color: {c.button_hover}; border: 1.5px solid {c.text_secondary}; border-radius: 16px; }}
    QPushButton#guardActiveBtn:pressed {{ background-color: {c.border}; border-radius: 16px; }}
    QPushButton#guardPausedBtn {{
        background-color: {c.accent}; border: 1.5px solid {c.accent}; border-radius: 16px;
        min-height: 30px; max-height: 30px; padding: 4px 18px; font-weight: 600; font-size: 12px; color: #FFFFFF;
    }}
    QPushButton#guardPausedBtn:hover {{ background-color: #059669; border: 1.5px solid #059669; border-radius: 16px; }}
    QPushButton#guardPausedBtn:pressed {{ background-color: #047857; border-radius: 16px; }}
    QLineEdit, QTextEdit, QComboBox {{
        background-color: {c.card_bg}; border: 1px solid {c.border}; border-radius: 6px;
        padding: 5px 10px; color: {c.text_primary}; font-size: 12px;
    }}
    QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{ border: 1.5px solid {c.accent}; }}
    QComboBox::drop-down {{ border: none; padding-right: 6px; }}
    QComboBox QAbstractItemView {{
        background-color: {c.card_bg}; color: {c.text_primary}; selection-background-color: {c.accent};
        selection-color: #FFFFFF; border: 1px solid {c.border}; border-radius: 6px; padding: 4px;
    }}
    QCheckBox {{ color: {c.text_primary}; spacing: 8px; font-size: 12px; font-weight: 500; }}
    QCheckBox::indicator {{ width: 16px; height: 16px; border-radius: 4px; border: 1px solid {c.border}; background: {c.card_bg}; }}
    QCheckBox::indicator:hover {{ border-color: #10B981; }}
    QCheckBox::indicator:checked {{ background-color: #10B981; border: 1px solid #10B981; {check_icon} }}
    QTableWidget {{
        background-color: {c.card_bg}; border: 1px solid {c.border}; border-radius: 6px; gridline-color: transparent;
        color: {c.text_primary}; selection-background-color: {item_sel}; selection-color: {c.text_primary};
        alternate-background-color: {row_alt}; font-size: 11px;
    }}
    QTableWidget::item {{ padding: 3px 6px; border-bottom: 1px solid {c.border if is_dark else "#F3F4F6"}; }}
    QTableWidget::item:selected {{ background-color: {item_sel}; color: {c.text_primary}; }}
    QHeaderView::section {{
        background-color: {"#202226" if is_dark else "#F8FAFC"}; color: {c.text_secondary}; font-weight: 600; font-size: 11px;
        border: none; border-bottom: 1px solid {c.border}; padding: 6px 8px;
    }}
    QScrollBar:vertical {{ border: none; background: transparent; width: 6px; margin: 0px; border-radius: 3px; }}
    QScrollBar::handle:vertical {{ background: {sb_h}; min-height: 20px; border-radius: 3px; }}
    QScrollBar::handle:vertical:hover {{ background: {sb_hov}; }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; background: none; }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
    QScrollBar:horizontal {{ border: none; background: transparent; height: 6px; margin: 0px; border-radius: 3px; }}
    QScrollBar::handle:horizontal {{ background: {sb_h}; min-width: 20px; border-radius: 3px; }}
    QScrollBar::handle:horizontal:hover {{ background: {sb_hov}; }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ width: 0px; background: none; }}
    QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{ background: transparent; }}
    QTabWidget::pane {{ border: none; background: transparent; margin-top: 6px; }}
    QTabBar {{ alignment: center; qproperty-drawBase: 0; background-color: {c.tab_bg}; border: 1px solid {c.tab_border}; border-radius: 7px; padding: 2px; }}
    QTabBar::tab {{ background: transparent; color: {c.text_secondary}; border: none; border-radius: 5px; padding: 4px 12px; margin: 1px 1px; font-size: 12px; font-weight: 500; }}
    QTabBar::tab:hover {{ background: {"rgba(255,255,255,0.08)" if is_dark else "rgba(255,255,255,0.5)"}; color: {c.text_primary}; }}
    QTabBar::tab:selected {{ background-color: {c.tab_sel_bg}; color: {c.text_primary}; border: 1px solid {c.tab_sel_border}; font-weight: 600; }}
    """
