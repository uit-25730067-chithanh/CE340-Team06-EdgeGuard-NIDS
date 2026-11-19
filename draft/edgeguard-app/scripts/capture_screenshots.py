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

from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication

# Initialize Qt App
app = QApplication.instance() or QApplication(sys.argv)

from src.ui.gui.forensic_window import ForensicWindow
from src.ui.gui.popup_window import PopupWindow
from src.ui.state import AlertEvent, SecurityState


def capture_widget(widget, out_path: Path) -> None:
    """Render widget pixels directly to high-fidelity PNG."""
    widget.show()
    if not isinstance(widget, ForensicWindow):
        widget.adjustSize()
    app.processEvents()

    pixmap = QPixmap(widget.size())
    widget.render(pixmap)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pixmap.save(str(out_path), "PNG")
    widget.hide()
    print(f"Captured: {out_path.name} ({out_path.stat().st_size} bytes)")


def main() -> None:
    reports_dir = Path(__file__).resolve().parent.parent / "reports" / "screenshots"
    print(f"Capturing visual audit screenshots to {reports_dir}...")

    # 1. 01_tray_menu_normal.png
    pop_normal = PopupWindow()
    pop_normal.update_telemetry(185.0, 24, 7.2)
    pop_normal.update_security_state(SecurityState.MONITORING)
    capture_widget(pop_normal, reports_dir / "01_tray_menu_normal.png")

    # 2. 02_tray_popup_secure.png
    pop_secure = PopupWindow()
    pop_secure.update_telemetry(120.0, 15, 6.8)
    pop_secure.update_security_state(SecurityState.SECURE)
    capture_widget(pop_secure, reports_dir / "02_tray_popup_secure.png")

    # 3. 03_tray_popup_alert.png
    pop_alert = PopupWindow()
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
    capture_widget(pop_alert, reports_dir / "03_tray_popup_alert.png")

    # 4. 04_forensic_window_flows.png
    forensic = ForensicWindow(is_dark=False)
    # Populate rich flow records
    sample_flows = [
        {"timestamp": time.time() - 40, "src_ip": "192.168.1.50", "src_port": 51234, "dst_ip": "142.250.71.46", "dst_port": 443, "proto": "TCP", "verdict": "BENIGN", "confidence": 0.002, "flow_byts_s": 4210.5, "syn_count": 1},
        {"timestamp": time.time() - 32, "src_ip": "192.168.1.105", "src_port": 49152, "dst_ip": "192.168.1.1", "dst_port": 22, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.994, "flow_byts_s": 0.0, "syn_count": 4},
        {"timestamp": time.time() - 25, "src_ip": "192.168.1.105", "src_port": 49153, "dst_ip": "192.168.1.1", "dst_port": 80, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.996, "flow_byts_s": 0.0, "syn_count": 3},
        {"timestamp": time.time() - 18, "src_ip": "192.168.1.105", "src_port": 49154, "dst_ip": "192.168.1.1", "dst_port": 443, "proto": "TCP", "verdict": "PORTSCAN", "confidence": 0.991, "flow_byts_s": 0.0, "syn_count": 3},
        {"timestamp": time.time() - 10, "src_ip": "192.168.1.20", "src_port": 60111, "dst_ip": "1.1.1.1", "dst_port": 53, "proto": "UDP", "verdict": "BENIGN", "confidence": 0.001, "flow_byts_s": 850.0, "syn_count": 0},
    ]
    for r in sample_flows:
        forensic.add_flow_record(r)
    capture_widget(forensic, reports_dir / "04_forensic_window_flows.png")

    # 5. 05_tray_popup_dark_mode.png
    pop_dark = PopupWindow()
    pop_dark.toggle_theme()  # Enable dark mode
    pop_dark.update_telemetry(210.0, 31, 7.5)
    pop_dark.update_security_state(SecurityState.ALERT, ev_alert)
    capture_widget(pop_dark, reports_dir / "05_tray_popup_dark_mode.png")

    print(f"Successfully generated 5 visual audit screenshots in {reports_dir}.")


if __name__ == "__main__":
    main()
