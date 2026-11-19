"""Automated Screenshot Capture Engine for EdgeGuard NIDS Desktop GUI.

Renders actual GUI components into Retina-grade PNG artifacts for visual audit.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import os
import sys
import time
from pathlib import Path

# Insert app root into sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Headless / Offscreen render safety
os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QHeaderView

# Initialize Qt App
app = QApplication.instance() or QApplication(sys.argv)

from src.ui.gui.forensic_window import ForensicWindow
from src.ui.gui.popup_window import PopupWindow
from src.ui.gui.settings_window import SettingsWindow
from src.ui.gui.theme import get_stylesheet
from src.ui.gui.tray_icon import EdgeGuardTrayIcon
from src.ui.state import AlertEvent, SecurityState


def capture_widget(widget, paths: list, scale: int = 2) -> None:
    """Render widget pixels directly to Retina 2x high-fidelity PNG."""
    widget.show()
    if not isinstance(widget, (ForensicWindow, SettingsWindow)):
        widget.adjustSize()
    app.processEvents()

    w = widget.width() * scale
    h = widget.height() * scale
    pixmap = QPixmap(w, h)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
    painter.scale(scale, scale)
    widget.render(painter, QPoint(0, 0))
    painter.end()

    for p in paths:
        p.parent.mkdir(parents=True, exist_ok=True)
        pixmap.save(str(p), "PNG")
    widget.hide()
    print(f"Captured: {paths[0].name} [{w}x{h}] ({paths[0].stat().st_size} bytes)")


def main() -> None:
    app_root = Path(__file__).resolve().parent.parent
    reports_dir = app_root / "reports" / "screenshots"
    docs_dir = app_root.parent.parent / "docs" / "screenshots"
    print(f"Capturing 8 visual audit screenshots to {reports_dir} and {docs_dir}...")

    # 1. 00_tray_popup_paused.png (PAUSED / Chưa Bật Bảo Vệ)
    pop_paused = PopupWindow(is_dark=False)
    pop_paused.start_time = time.time() - (5 * 60 + 20)
    pop_paused.update_telemetry(0.0, 0, 0.0)
    pop_paused.toggle_guard()
    capture_widget(pop_paused, [reports_dir / "00_tray_popup_paused.png", docs_dir / "00_tray_popup_paused.png"])

    # 2. 01_tray_context_menu.png (Native QMenu chuột phải Khay Hệ Thống)
    tray = EdgeGuardTrayIcon()
    menu = tray.contextMenu()
    menu.setStyleSheet(get_stylesheet(False))
    menu.show()
    menu.adjustSize()
    app.processEvents()
    scale = 2
    mw, mh = menu.width() * scale, menu.height() * scale
    menu_pixmap = QPixmap(mw, mh)
    menu_pixmap.fill(Qt.GlobalColor.transparent)
    mpainter = QPainter(menu_pixmap)
    mpainter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    mpainter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
    mpainter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
    mpainter.scale(scale, scale)
    menu.render(mpainter, QPoint(0, 0))
    mpainter.end()
    for p in (reports_dir / "01_tray_context_menu.png", docs_dir / "01_tray_context_menu.png"):
        p.parent.mkdir(parents=True, exist_ok=True)
        menu_pixmap.save(str(p), "PNG")
    menu.hide()
    print(f"Captured: 01_tray_context_menu.png [{mw}x{mh}] ({(reports_dir / '01_tray_context_menu.png').stat().st_size} bytes)")

    # 3. 02_tray_popup_secure.png (MẠNG AN TOÀN - SECURE)
    pop_secure = PopupWindow(is_dark=False)
    pop_secure.start_time = time.time() - (12 * 60 + 48)
    pop_secure.update_telemetry(120.0, 15, 0.0, ram_total_mb=6.8)
    pop_secure.update_security_state(SecurityState.SECURE)
    pop_secure.radar.pulse_phase = 0.35
    capture_widget(pop_secure, [reports_dir / "02_tray_popup_secure.png", docs_dir / "02_tray_popup_secure.png"])

    # 4. 03_tray_popup_monitoring.png (ĐANG GIÁM SÁT LUỒNG - MONITORING)
    pop_mon = PopupWindow(is_dark=False)
    pop_mon.start_time = time.time() - (4 * 60 + 15)
    pop_mon.update_telemetry(185.0, 24, 0.2, ram_total_mb=7.2)
    pop_mon.update_security_state(SecurityState.MONITORING)
    pop_mon.radar.pulse_phase = 0.35
    capture_widget(pop_mon, [reports_dir / "03_tray_popup_monitoring.png", docs_dir / "03_tray_popup_monitoring.png"])

    # 5. 04_tray_popup_alert.png (CẢNH BÁO XÂM NHẬP - ALERT)
    pop_alert = PopupWindow(is_dark=False)
    pop_alert.start_time = time.time() - (15 * 60 + 32)
    pop_alert.update_telemetry(340.0, 48, 0.4, ram_total_mb=8.1)
    ev_alert = AlertEvent(
        timestamp=time.time(),
        src_ip="192.168.1.105",
        dst_ip="192.168.1.1",
        ports=[21, 22, 23, 80, 443, 8080],
        flow_count=6,
        confidence=0.995,
        latency_ms=0.024
    )
    pop_alert.update_security_state(SecurityState.ALERT, ev_alert)
    pop_alert.radar.pulse_phase = 0.35
    capture_widget(pop_alert, [reports_dir / "04_tray_popup_alert.png", docs_dir / "04_tray_popup_alert.png"])

    # 6. 05_forensic_window_flows.png (Forensics Flow Inspector: 820x500px, 8 columns)
    forensic = ForensicWindow(is_dark=False)
    forensic.resize(820, 500)
    sample_flows = [
        {"timestamp": time.time() - 45, "src_ip": "192.168.1.50", "src_port": 51234, "dst_ip": "142.250.71.46", "dst_port": 443, "proto": "TCP", "verdict": "BENIGN", "confidence": 0.002, "flow_byts_s": 4210.5, "syn_count": 1},
        {"timestamp": time.time() - 35, "src_ip": "192.168.1.20", "src_port": 60111, "dst_ip": "1.1.1.1", "dst_port": 53, "proto": "UDP", "verdict": "BENIGN", "confidence": 0.001, "flow_byts_s": 850.0, "syn_count": 0},
        {"timestamp": time.time() - 25, "src_ip": "192.168.1.105", "src_port": 49152, "dst_ip": "192.168.1.1", "dst_port": 22, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.994, "flow_byts_s": 0.0, "syn_count": 4},
        {"timestamp": time.time() - 18, "src_ip": "192.168.1.105", "src_port": 49153, "dst_ip": "192.168.1.1", "dst_port": 80, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.996, "flow_byts_s": 0.0, "syn_count": 3},
        {"timestamp": time.time() - 10, "src_ip": "192.168.1.105", "src_port": 49154, "dst_ip": "192.168.1.1", "dst_port": 443, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.991, "flow_byts_s": 0.0, "syn_count": 3},
        {"timestamp": time.time() - 5, "src_ip": "192.168.1.80", "src_port": 49800, "dst_ip": "13.107.42.14", "dst_port": 443, "proto": "TCP", "verdict": "BENIGN", "confidence": 0.003, "flow_byts_s": 8900.2, "syn_count": 1},
    ]
    for r in sample_flows:
        forensic.add_flow_record(r)
    h = forensic.table.horizontalHeader()
    for i in range(len(forensic.COLUMNS)):
        h.setSectionResizeMode(i, QHeaderView.Interactive)
    col_widths = [72, 138, 128, 68, 155, 72, 98, 60]
    for i, w in enumerate(col_widths):
        forensic.table.setColumnWidth(i, w)
    h.setStretchLastSection(True)
    capture_widget(forensic, [reports_dir / "05_forensic_window_flows.png", docs_dir / "05_forensic_window_flows.png"])

    # 7. 06_settings_window.png (Cài Đặt Hệ Thống: 380x360px)
    settings = SettingsWindow(is_dark=False)
    settings.resize(380, 360)
    capture_widget(settings, [reports_dir / "06_settings_window.png", docs_dir / "06_settings_window.png"])

    # 8. 07_tray_popup_dark_mode.png (Giao diện Dark Mode tự động nền than chì #0F172A)
    pop_dark = PopupWindow(is_dark=True)
    pop_dark.start_time = time.time() - (15 * 60 + 32)
    pop_dark.update_telemetry(210.0, 31, 0.3, ram_total_mb=7.5)
    pop_dark.update_security_state(SecurityState.ALERT, ev_alert)
    pop_dark.radar.pulse_phase = 0.35
    capture_widget(pop_dark, [reports_dir / "07_tray_popup_dark_mode.png", docs_dir / "07_tray_popup_dark_mode.png"])

    print(f"Successfully generated all 8 Retina-grade screenshots in {docs_dir} and {reports_dir}.")


if __name__ == "__main__":
    main()
