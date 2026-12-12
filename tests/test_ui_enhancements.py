"""Automated tests for UI enhancements: interfaces, i18n, animation, and about view.

Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import os
import sys
import pytest

os.environ["QT_QPA_PLATFORM"] = "offscreen"

try:
    from PySide6.QtCore import QRect
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication(sys.argv)
except (ImportError, OSError) as e:
    pytest.skip(f"PySide6 GUI runtime not available on this platform ({e})", allow_module_level=True)

from src.capture.interfaces import NetworkInterface, detect_network_interfaces
from src.ui.gui.about_view import AboutView
from src.ui.gui.i18n import get_language, set_language, tr
from src.ui.gui.popup_window import PopupWindow
from src.ui.gui.settings_general_view import SettingsGeneralView
from src.ui.gui.window_animator import run_blossom_hide, run_blossom_show


def test_network_interfaces_detection():
    """Verify interface detection returns structured interfaces including simulation."""
    ifaces = detect_network_interfaces()
    assert len(ifaces) >= 1
    sim_found = any(i.id in ("sim", "simulate") for i in ifaces)
    assert sim_found
    for iface in ifaces:
        assert isinstance(iface, NetworkInterface)
        assert iface.id
        assert iface.name
        assert iface.display_name


def test_i18n_translation_and_fallback():
    """Verify bilingual translation lookup, interpolation, and language switching."""
    set_language("vi")
    assert get_language() == "vi"
    assert tr("app_title") == "EdgeGuard NIDS"
    assert "MẠNG AN TOÀN" in tr("state_secure")
    assert "192.168.1.1" in tr("threat_detected", ip="192.168.1.1")

    # Switch to English
    set_language("en")
    assert get_language() == "en"
    assert tr("app_subtitle") == "Public Wi-Fi Shield"
    assert "NETWORK SECURE" in tr("state_secure")
    assert "10.0.0.1" in tr("threat_detected", ip="10.0.0.1")

    # Fallback to key if unknown
    assert tr("unknown_key_xyz") == "unknown_key_xyz"

    # Reset back to vi
    set_language("vi")


def test_blossom_animation_runners():
    """Verify blossom show and hide animation groups build valid properties."""
    win = PopupWindow()
    win.show()
    anchor = QRect(100, 25, 30, 30)

    # Blossom show animation group
    anim_show = run_blossom_show(win, 340, 460, anchor)
    assert anim_show is not None
    assert anim_show.animationCount() == 2

    # Blossom hide animation group
    anim_hide = run_blossom_hide(win)
    assert anim_hide is not None
    assert anim_hide.animationCount() == 2
    win.hide()


def test_about_view_and_settings_general():
    """Verify AboutView and SettingsGeneralView widgets and language updates."""
    set_language("vi")
    quit_called = []
    about = AboutView(on_quit=lambda: quit_called.append(True))
    about.show()

    assert "EdgeGuard" in about.lbl_app_name.text()
    assert "CE340" in about.lbl_course.text()
    assert "ThS. Phan Đình Duy" in about.lbl_team.text()

    # Quit signal
    about._handle_quit()
    assert len(quit_called) == 1

    # SettingsGeneralView
    gen = SettingsGeneralView()
    gen.show()
    assert gen.combo_interface.count() >= 1
    assert gen.combo_threshold.count() == 3
    assert not gen.chk_auto_block.isChecked()

    # Dynamic language switch
    set_language("en")
    about.update_language()
    gen.update_language()
    assert "Quit" in about.btn_quit.text()
    assert "Adapter" in gen.lbl_iface.text()
    assert "Standard" in gen.combo_threshold.itemText(0)

    set_language("vi")
    gen.update_language()
    assert "Tiêu chuẩn" in gen.combo_threshold.itemText(0)
    about.hide()
    gen.hide()


def test_forensic_view_filtering_and_csv(tmp_path):
    """Verify ForensicView table rendering, ring buffer, search filter, and CSV export."""
    from src.ui.gui.forensic_view import ForensicView
    view = ForensicView()
    view.show()

    # Add sample records
    view.add_flow_record({
        "timestamp": 1700000000.0,
        "src_ip": "192.168.1.105",
        "dst_ip": "10.0.0.1",
        "proto": "TCP",
        "verdict": "PORTSCAN",
        "confidence": 0.985,
        "flow_byts_s": 125000.0,
        "syn_count": 12,
    })
    view.add_flow_record({
        "timestamp": 1700000005.0,
        "src_ip": "192.168.1.50",
        "dst_ip": "8.8.8.8",
        "proto": "UDP",
        "verdict": "BENIGN",
        "confidence": 0.12,
        "flow_byts_s": 450.0,
        "syn_count": 0,
    })
    assert view.table.rowCount() == 2

    # Test IP filtering
    view.txt_filter_ip.setText("105")
    view._apply_filter()
    assert view.table.rowCount() == 1

    # Test export CSV
    csv_file = str(tmp_path / "forensic_export.csv")
    view.export_csv(csv_file)
    assert os.path.exists(csv_file)
    with open(csv_file, "r", encoding="utf-8") as f:
        content = f.read()
    assert "192.168.1.105" in content
    assert "PORTSCAN" in content

    # Outbound PortScan should not render as threat or appear under Threats Only filter
    view.txt_filter_ip.clear()
    view.add_flow_record({
        "timestamp": 1700000010.0, "src_ip": "192.168.1.100", "dst_ip": "1.1.1.1",
        "proto": "TCP", "verdict": "PORTSCAN", "outbound": True, "confidence": 0.88,
        "flow_byts_s": 0.0, "syn_count": 1,
    })
    view.combo_filter.setCurrentIndex(1)
    assert view.table.rowCount() == 1
    view.combo_filter.setCurrentIndex(0)
    assert tr("verdict_outbound_portscan") in view.table.item(0, 4).text()

    # Test clear
    view.clear_logs()
    assert view.table.rowCount() == 0
    view.hide()

