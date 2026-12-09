"""Automated headless GUI tests for EdgeGuard NIDS PySide6 components.
Tests popup window, theme toggling, telemetry updates, firewall, forensics, and settings.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import os
import sys
import time
from pathlib import Path
import pytest

os.environ["QT_QPA_PLATFORM"] = "offscreen"

try:
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication(sys.argv)
except (ImportError, OSError) as e:
    pytest.skip(f"PySide6 GUI runtime not available on this platform ({e})", allow_module_level=True)

from src.ui.firewall_blocker import FirewallBlocker
from src.ui.gui.app_controller import AppController
from src.ui.gui.forensic_window import ForensicWindow
from src.ui.gui.i18n import set_language, tr
from src.ui.gui.popup_window import PopupWindow
from src.ui.gui.settings_window import SettingsWindow
from src.ui.gui.theme import DARK_THEME, LIGHT_THEME, get_colors
from src.ui.state import AlertEvent, SecurityState


@pytest.fixture(autouse=True)
def _reset_lang():
    set_language("vi")
    yield
    set_language("vi")


def test_theme_tokens():
    """Verify color token contracts for Light and Dark modes."""
    light, dark = get_colors(False), get_colors(True)
    assert light.bg == "#FFFFFF" and dark.bg == "#0F172A"
    assert light.secure == "#10B981" and dark.alert == "#EF4444"


def test_popup_window_lifecycle_and_dimensions():
    """Verify popup dimensions, frameless attributes, theme toggle, and guard control."""
    win = PopupWindow()
    win.show()
    assert win.width() == 340 and win.height() == 460
    assert not win.is_dark
    win.toggle_theme(); assert win.is_dark
    win.toggle_theme(); assert not win.is_dark

    # Guard toggle and animated radar set_active verification
    assert win._guard_active and win.radar.is_active and win.radar.timer.isActive()
    assert "Tạm Dừng Bảo Vệ" in win.btn_guard.text()
    win.toggle_guard()
    assert not win._guard_active and not win.radar.is_active and not win.radar.timer.isActive()
    assert "ĐÃ TẠM DỪNG BẢO VỆ" in win.lbl_status.text() and "Bật Bảo Vệ Ngay" in win.btn_guard.text()
    assert "tạm dừng" in win.lbl_tagline.text().lower() and "Đã tạm dừng" in win.lbl_uptime.text()
    win.toggle_guard()
    assert win._guard_active and win.radar.is_active and win.radar.timer.isActive()
    assert "MẠNG AN TOÀN" in win.lbl_status.text()
    assert win.btn_settings is not None and win.btn_settings.toolTip() == "Cài Đặt Hệ Thống"
    win.hide()


def test_popup_telemetry_and_security_state_transitions():
    """Verify popup hero transitions between Secure, Monitoring, and Alert states."""
    firewall = FirewallBlocker(dry_run=True)
    win = PopupWindow(firewall=firewall)
    win.show()

    # 1. Telemetry update and adaptive radar pulse speed
    win.update_telemetry(pps=250.0, flows=42, ram_mb=8.4, mb_s=5.0)
    assert "250 gói/s" in win.lbl_pkts.text()
    assert "42" in win.lbl_flows.text()
    assert "8.4 MB" in win.lbl_ram.text()
    assert win.radar._pps == 250.0
    assert win.radar._target_step > 0.007
    win.radar.set_traffic_rate(0.0, 0.0)
    assert win.radar._target_step == 0.007

    # 2. Monitoring transition
    win.update_security_state(SecurityState.MONITORING)
    assert "ĐANG GIÁM SÁT LUỒNG" in win.lbl_status.text()
    assert not win.btn_block.isVisible()

    # 3. Alert transition with threat event
    event = AlertEvent(
        timestamp=time.time(), src_ip="192.168.1.188", dst_ip="192.168.1.1",
        ports=[22, 80, 443, 8080], flow_count=4, confidence=0.992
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
        "timestamp": time.time(), "src_ip": "10.0.0.5", "src_port": 54321,
        "dst_ip": "10.0.0.1", "dst_port": 443, "proto": "TCP",
        "verdict": "BENIGN", "confidence": 0.005, "flow_byts_s": 1250.0, "syn_count": 1
    }
    record_attack = {
        "timestamp": time.time(), "src_ip": "192.168.1.99", "src_port": 49152,
        "dst_ip": "192.168.1.1", "dst_port": 80, "proto": "TCP",
        "verdict": "PORTSCAN", "confidence": 0.985, "flow_byts_s": 0.0, "syn_count": 4
    }

    forensic.add_flow_record(record_normal)
    forensic.add_flow_record(record_attack)
    assert forensic.table.rowCount() == 2

    # Filter by IP
    forensic.txt_filter_ip.setText("192.168.1.99")
    assert forensic.table.rowCount() == 1
    forensic.txt_filter_ip.setText("")
    assert forensic.table.rowCount() == 2

    # Filter by verdict: Chỉ mối đe dọa (PortScan)
    forensic.combo_filter.setCurrentText("Chỉ mối đe dọa (PortScan)")
    assert forensic.table.rowCount() == 1
    assert "QUÉT CỔNG" in forensic.table.item(0, 4).text()

    # Export CSV & clear
    export_file = tmp_path / "forensics_test.csv"
    assert forensic.export_csv(str(export_file)) == str(export_file)
    assert export_file.exists() and "PORTSCAN" in export_file.read_text(encoding="utf-8")
    forensic.clear_logs()
    assert forensic.table.rowCount() == 0


def test_settings_window():
    """Verify SettingsWindow initialization, fields, theme sync, and save/reject actions."""
    saved_payload = {}
    win = SettingsWindow(is_dark=False, on_save=lambda d: saved_payload.update(d))
    win.show()

    # 1. Dimensions, title and resizability
    assert win.width() == 720 and win.height() == 540 and win.isSizeGripEnabled() is True
    assert win.minimumWidth() == 580 and win.minimumHeight() == 480 and "Cài Đặt Hệ Thống" in win.windowTitle()

    # 2. Options and default state
    assert win.combo_interface.count() >= 1 and win.combo_threshold.count() == 3
    assert "Tiêu chuẩn" in win.combo_threshold.itemText(0) and not win.chk_auto_block.isChecked() and win.chk_desktop_notify.isChecked()

    # 3. Theme toggling
    win.is_dark = True; assert win.is_dark is True
    win.is_dark = False; assert win.is_dark is False

    # 4. Modify settings and verify get_settings()
    win.set_settings({"interface": "sim", "threshold": "2", "auto_block": False, "desktop_notify": False})
    current = win.get_settings()
    assert current["auto_block"] is False and current["desktop_notify"] is False

    # 5. Save & reject actions
    win.save()
    assert saved_payload["auto_block"] is False
    win.reject(); win.hide()


def test_app_controller_lifecycle_and_signals():
    """Verify AppController initializes TrayApp pipeline, starts, emits telemetry, and stops cleanly."""
    controller = AppController(mode="int8", simulate=True)
    assert controller.tray_app is not None
    assert not controller.tray.icon().isNull()

    controller.start()
    assert controller._running is True and controller.tray_app.is_running is True

    # Simulate alert event propagation to ForensicWindow and PopupWindow
    ev = AlertEvent(time.time(), "192.168.1.99", "192.168.1.1", [80, 443], 2, 0.98, 12.0)
    controller._on_tray_alert(ev)
    assert len(controller.forensic_win.flows_data) == 1
    assert controller.forensic_win.flows_data[0]["verdict"] == "PORTSCAN"

    # Emit telemetry and verify no crash
    controller._emit_telemetry()
    assert "RAM" in controller.popup.lbl_ram.text()

    # Verify tray action settings opens settings window
    controller.tray.action_settings.trigger()
    assert controller.settings_win is not None and controller.settings_win.isVisible()
    controller.settings_win.hide()

    controller.stop()
    assert controller._running is False and controller.tray_app.is_running is False


def test_popup_keeps_block_button_visible_within_hold_window():
    """Verify Block IP button stays visible for 30s when state returns to MONITORING/SECURE."""
    win = PopupWindow(firewall=FirewallBlocker(dry_run=True))
    win.show()
    ev = AlertEvent(time.time(), "192.168.1.132", "192.168.1.164", [8000, 8001, 8002], 3, 0.90)
    win.update_security_state(SecurityState.ALERT, ev)
    assert win.btn_block.isVisible() and win.btn_block.isEnabled()

    win.update_security_state(SecurityState.MONITORING)
    assert win.btn_block.isVisible() and win.current_threat_ip == "192.168.1.132"
    win.update_security_state(SecurityState.SECURE)
    assert win.btn_block.isVisible()

    # Expired hold window hides the threat card
    win._last_alert_ts -= 31.0
    win.update_security_state(SecurityState.SECURE)
    assert not win.btn_block.isVisible() and win.current_threat_ip is None
    win.hide()


def test_popup_live_block_thread_updates_ui_without_hanging(monkeypatch, tmp_path):
    """Verify non-dry-run threaded block marshals back via Signal without hanging on Blocking..."""
    fw = FirewallBlocker(dry_run=False, history_path=tmp_path / "fw_history.json")
    fw._is_privileged = True
    monkeypatch.setattr(fw, "_exec_firewall", lambda ip, is_add: True)

    win = PopupWindow(firewall=fw)
    win.show()
    ev = AlertEvent(time.time(), "192.168.1.132", "192.168.1.164", [22, 80, 443], 3, 0.91)
    win.update_security_state(SecurityState.ALERT, ev)
    win._on_block_clicked()

    deadline = time.time() + 2.0
    while win.btn_block.text() == tr("blocking") and time.time() < deadline:
        QApplication.processEvents()
        time.sleep(0.02)

    assert win.btn_block.text() == tr("blocked")
    assert not win.btn_block.isEnabled()
    assert fw.is_blocked("192.168.1.132")
    win.hide()


def test_blocked_ips_view_history_and_unblock():
    """Verify BlockedIpsView displays block history, device, timestamp, and unblocks IP."""
    fw = FirewallBlocker(dry_run=True)
    assert fw.block_ip("192.168.1.132", reason="PortScan (24 ports)", device="WIN11-LAPTOP")

    settings = SettingsWindow(firewall=fw)
    settings.blocked_view.refresh()
    tbl = settings.blocked_view.table
    assert tbl.rowCount() == 1
    assert tbl.item(0, 0).text() == "192.168.1.132"
    assert tbl.item(0, 1).text() == "WIN11-LAPTOP"
    assert "PortScan" in tbl.item(0, 3).text()
    assert tbl.item(0, 4).text() == tr("blocked_status_active")

    from PySide6.QtWidgets import QPushButton
    cell_w = tbl.cellWidget(0, 5)
    assert cell_w is not None
    btn_unblock = cell_w if isinstance(cell_w, QPushButton) else cell_w.findChild(QPushButton)
    assert btn_unblock is not None
    assert tbl.columnWidth(5) >= btn_unblock.sizeHint().width()
    btn_unblock.click()

    assert not fw.is_blocked("192.168.1.132")
    assert tr("blocked_status_active") != tbl.item(0, 4).text()
    assert tbl.cellWidget(0, 5) is None
    settings.hide()


@pytest.mark.skipif(sys.platform == "win32", reason="Windows cannot send SIGINT to a child process (Popen.send_signal accepts only SIGTERM, CTRL_C_EVENT, CTRL_BREAK_EVENT)")
def test_gui_exits_cleanly_on_sigint():
    """Verify Ctrl+C (SIGINT) terminates main.py --gui cleanly with exit code 0."""
    import signal, subprocess
    app_dir = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["QT_QPA_PLATFORM"] = "offscreen"
    with subprocess.Popen(
        [sys.executable, "main.py", "--gui", "--simulate"],
        cwd=str(app_dir), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ) as proc:
        try:
            time.sleep(1.5)
            proc.send_signal(signal.SIGINT)
            rc = proc.wait(timeout=5.0)
            assert rc == 0, f"GUI did not exit cleanly on SIGINT (rc={rc})"
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait(timeout=2.0)


def test_background_monitoring_does_not_steal_focus_or_pop_up():
    """Background MONITORING state must update silently without popping up or pinning PopupWindow."""
    from src.ui.gui.app_controller import AppController
    ctrl = AppController(dry_run=True, simulate=True)
    ctrl.popup.hide()
    ctrl.popup._pinned_for_alert = False
    ctrl._on_state_changed(SecurityState.MONITORING, None)
    assert ctrl.popup._security_state == SecurityState.MONITORING
    assert not ctrl.popup.isVisible()
    assert not ctrl.popup._pinned_for_alert


def test_already_blocked_ip_alert_does_not_pop_up():
    """ALERT events for an already-blocked IP must be ignored without popping up or pinning."""
    from src.ui.gui.app_controller import AppController
    ctrl = AppController(dry_run=True, simulate=True)
    ctrl.firewall.block_ip("10.0.0.88")
    ctrl.popup.hide()
    ctrl.popup._pinned_for_alert = False
    ev = AlertEvent(time.time(), "10.0.0.88", "192.168.1.100", [22, 80, 443], 3, 0.99)
    ctrl._on_state_changed(SecurityState.ALERT, ev)
    assert not ctrl.popup.isVisible()
    assert not ctrl.popup._pinned_for_alert


def test_popup_threat_banner_auto_expires_via_timer():
    """ThreatBanner must arm auto-expire timer (5s after block, 30s unblocked) and hide cleanly."""
    fw = FirewallBlocker(dry_run=True)
    win = PopupWindow(firewall=fw)
    win.show()
    ev = AlertEvent(time.time(), "192.168.1.132", "192.168.1.164", [22, 80, 443], 3, 0.95)
    win.update_security_state(SecurityState.ALERT, ev)
    assert win._alert_expire_timer.isActive()
    assert win._alert_expire_timer.interval() == 30000

    win._on_block_clicked()
    assert win._alert_expire_timer.isActive()
    assert win._alert_expire_timer.interval() == 5000

    win._expire_threat_banner()
    assert not win.threat_card.isVisible()
    assert not win.btn_block.isVisible()
    assert win.current_threat_ip is None
    assert not win._pinned_for_alert
    win.hide()
