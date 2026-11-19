"""Automated headless GUI tests for EdgeGuard NIDS PySide6 components.
Tests popup window, theme toggling, telemetry updates, firewall, and forensics.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import os
import sys
import time
from pathlib import Path
import pytest

# Ensure offscreen Qt platform for CI/headless runners
os.environ["QT_QPA_PLATFORM"] = "offscreen"

try:
    from PySide6.QtWidgets import QApplication
    # Singleton Qt application
    app = QApplication.instance() or QApplication(sys.argv)
except (ImportError, OSError) as e:
    pytest.skip(f"PySide6 GUI runtime not available on this platform ({e})", allow_module_level=True)

from src.ui.firewall_blocker import FirewallBlocker
from src.ui.gui.app_controller import AppController
from src.ui.gui.forensic_window import ForensicWindow
from src.ui.gui.popup_window import PopupWindow
from src.ui.gui.theme import DARK_THEME, LIGHT_THEME, get_colors
from src.ui.state import AlertEvent, SecurityState


def test_theme_tokens():
    """Verify color token contracts for Light and Dark modes."""
    light = get_colors(False)
    dark = get_colors(True)

    assert light.bg == "#FFFFFF"
    assert dark.bg == "#0F172A"
    assert light.secure == "#10B981"
    assert dark.alert == "#EF4444"


def test_popup_window_lifecycle_and_dimensions():
    """Verify popup dimensions, frameless attributes, and theme toggle."""
    win = PopupWindow()
    win.show()

    assert win.width() == 340
    assert win.height() == 460
    assert not win.is_dark

    # Toggle theme
    win.toggle_theme()
    assert win.is_dark
    win.toggle_theme()
    assert not win.is_dark
    win.hide()


def test_popup_telemetry_and_security_state_transitions():
    """Verify popup hero transitions between Secure, Monitoring, and Alert states."""
    firewall = FirewallBlocker(dry_run=True)
    win = PopupWindow(firewall=firewall)
    win.show()

    # 1. Telemetry update
    win.update_telemetry(pps=250.0, flows=42, ram_mb=8.4)
    assert "250 gói/s" in win.lbl_pkts.text()
    assert "42" in win.lbl_flows.text()
    assert "8.4 MB" in win.lbl_ram.text()

    # 2. Monitoring transition
    win.update_security_state(SecurityState.MONITORING)
    assert "ĐANG GIÁM SÁT LUỒNG" in win.lbl_status.text()
    assert not win.btn_block.isVisible()

    # 3. Alert transition with threat event
    event = AlertEvent(
        timestamp=time.time(),
        src_ip="192.168.1.188",
        dst_ip="192.168.1.1",
        ports=[22, 80, 443, 8080],
        flow_count=4,
        confidence=0.992
    )
    win.update_security_state(SecurityState.ALERT, event)
    assert "CẢNH BÁO XÂM NHẬP!" in win.lbl_status.text()
    assert win.btn_block.isVisible()
    assert "192.168.1.188" in win.lbl_threat_info.text()

    # 4. Trigger one-click firewall isolation
    win._on_block_clicked()
    assert firewall.is_blocked("192.168.1.188")
    assert win.btn_block.text() == "Đã Cô Lập IP (Chặn)"
    assert not win.btn_block.isEnabled()
    win.hide()


def test_forensic_window_filtering_and_csv_export(tmp_path: Path):
    """Verify forensic log insertion, query filtering, and CSV export."""
    forensic = ForensicWindow(is_dark=False)

    record_normal = {
        "timestamp": time.time(),
        "src_ip": "10.0.0.5",
        "src_port": 54321,
        "dst_ip": "10.0.0.1",
        "dst_port": 443,
        "proto": "TCP",
        "verdict": "BENIGN",
        "confidence": 0.005,
        "flow_byts_s": 1250.0,
        "syn_count": 1,
    }
    record_attack = {
        "timestamp": time.time(),
        "src_ip": "192.168.1.99",
        "src_port": 49152,
        "dst_ip": "192.168.1.1",
        "dst_port": 80,
        "proto": "TCP",
        "verdict": "PORTSCAN",
        "confidence": 0.985,
        "flow_byts_s": 0.0,
        "syn_count": 4,
    }

    forensic.add_flow_record(record_normal)
    forensic.add_flow_record(record_attack)
    assert forensic.table.rowCount() == 2

    # Filter by IP
    forensic.txt_filter_ip.setText("192.168.1.99")
    assert forensic.table.rowCount() == 1

    # Clear filter
    forensic.txt_filter_ip.setText("")
    assert forensic.table.rowCount() == 2

    # Filter by verdict: Chỉ mối đe dọa (PortScan)
    forensic.combo_filter.setCurrentText("Chỉ mối đe dọa (PortScan)")
    assert forensic.table.rowCount() == 1
    assert "QUÉT CỔNG" in forensic.table.item(0, 4).text()

    # Export CSV
    export_file = tmp_path / "forensics_test.csv"
    saved = forensic.export_csv(str(export_file))
    assert saved == str(export_file)
    assert export_file.exists()
    assert "PORTSCAN" in export_file.read_text(encoding="utf-8")

    # Clear logs
    forensic.clear_logs()
    assert forensic.table.rowCount() == 0


def test_app_controller_lifecycle_and_signals():
    """Verify AppController initializes TrayApp pipeline, starts, emits telemetry, and stops cleanly."""
    controller = AppController(mode="int8", simulate=True)
    assert controller.tray_app is not None
    assert not controller.tray.icon().isNull()

    controller.start()
    assert controller._running is True
    assert controller.tray_app.is_running is True

    # Simulate alert event propagation to ForensicWindow and PopupWindow
    ev = AlertEvent(time.time(), "192.168.1.99", "192.168.1.1", [80, 443], 2, 0.98, 12.0)
    controller._on_tray_alert(ev)
    assert len(controller.forensic_win.flows_data) == 1
    assert controller.forensic_win.flows_data[0]["verdict"] == "PORTSCAN"

    # Emit telemetry and verify no crash
    controller._emit_telemetry()
    assert "RAM" in controller.popup.lbl_ram.text()

    controller.stop()
    assert controller._running is False
    assert controller.tray_app.is_running is False

