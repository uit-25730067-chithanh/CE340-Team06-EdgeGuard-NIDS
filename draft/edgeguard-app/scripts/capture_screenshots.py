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
from src.ui.state import AlertEvent, SecurityState


def capture_widget(widget, paths: list, scale: int = 2) -> None:
    """Render widget pixels directly to Retina 2x high-fidelity PNG."""
    widget.show()
    if not isinstance(widget, ForensicWindow):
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
    print(f"Capturing visual audit screenshots to {reports_dir} and {docs_dir}...")

    # 1. 01_tray_menu_normal.png (MONITORING state)
    pop_normal = PopupWindow(is_dark=False)
    pop_normal.start_time = time.time() - (4 * 60 + 15)
    pop_normal.update_telemetry(185.0, 24, 7.2)
    pop_normal.update_security_state(SecurityState.MONITORING)
    pop_normal.radar.pulse_phase = 0.35
    capture_widget(pop_normal, [reports_dir / "01_tray_menu_normal.png", docs_dir / "01_tray_menu_normal.png"])

    # 2. 02_tray_popup_secure.png (SECURE state)
    pop_secure = PopupWindow(is_dark=False)
    pop_secure.start_time = time.time() - (12 * 60 + 48)
    pop_secure.update_telemetry(120.0, 15, 6.8)
    pop_secure.update_security_state(SecurityState.SECURE)
    pop_secure.radar.pulse_phase = 0.35
    capture_widget(pop_secure, [reports_dir / "02_tray_popup_secure.png", docs_dir / "02_tray_popup_secure.png"])

    # 3. 03_tray_popup_alert.png (ALERT state)
    pop_alert = PopupWindow(is_dark=False)
    pop_alert.start_time = time.time() - (15 * 60 + 32)
    pop_alert.update_telemetry(340.0, 48, 8.1)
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
    capture_widget(pop_alert, [reports_dir / "03_tray_popup_alert.png", docs_dir / "03_tray_popup_alert.png"])

    # 4. 04_forensic_window_flows.png (Forensics Flow Inspector: 820x500px, 8 columns)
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
    capture_widget(forensic, [reports_dir / "04_forensic_window_flows.png", docs_dir / "04_forensic_window_flows.png"])

    # 5. 05_tray_popup_dark_mode.png (Dark Mode Popup)
    pop_dark = PopupWindow(is_dark=True)
    pop_dark.start_time = time.time() - (15 * 60 + 32)
    pop_dark.update_telemetry(210.0, 31, 7.5)
    pop_dark.update_security_state(SecurityState.ALERT, ev_alert)
    pop_dark.radar.pulse_phase = 0.35
    capture_widget(pop_dark, [reports_dir / "05_tray_popup_dark_mode.png", docs_dir / "05_tray_popup_dark_mode.png"])

    print(f"Successfully generated all 5 Retina-grade screenshots in {docs_dir}.")


if __name__ == "__main__":
    main()
