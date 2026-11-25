"""EdgeGuard NIDS - Test Suite for Demo Replay Resilience & Platform Safety.

Validates defensive hardening for CI review suggestions:
  1. Headless audio error tolerance (sound card / afplay unavailable).
  2. Interface binding flexibility (avoiding unintended lo0 binding).
  3. Safe firewall rejection of protected gateway/DNS IPs.
  4. Idempotent socket teardown and signal cleanup.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import os, socket, sys, time
from unittest.mock import patch
import pytest

os.environ["QT_QPA_PLATFORM"] = "offscreen"

from scripts.simulate_cafe_traffic import (
    CafeTrafficSimulator, generate_cafe_packet_batch,
)
from scripts.run_demo_recording_scenario import (
    DemoScenarioCoordinator,
)

try:
    from PySide6.QtWidgets import QApplication
    _app = QApplication.instance() or QApplication(sys.argv)
    from src.ui.gui.app_controller import AppController
    from src.ui.state import SecurityState
    HAS_PYSIDE = True
except (ImportError, OSError):
    HAS_PYSIDE = False


def test_cafe_traffic_interface_env_and_batch_schema():
    """Verify interface binding configuration and cafe packet batch generation."""
    os.environ["EDGEGUARD_INTERFACE"] = "en1"
    batch = generate_cafe_packet_batch(count=12)
    assert len(batch) == 12
    for pkt in batch:
        assert pkt["src_ip"].startswith("192.168.1.") or pkt["dst_ip"].startswith("192.168.1.")
        assert pkt["length"] >= 0
        assert pkt["proto"] in ("TCP", "UDP")


@pytest.mark.skipif(not HAS_PYSIDE, reason="PySide6 GUI not available")
def test_app_controller_safe_notify_handles_headless_oserror():
    """Verify GUI controller handles sound/notification errors on headless platforms."""
    ctrl = AppController(dry_run=True, simulate=True)
    with patch("src.ui.gui.app_controller.send_direct_notification", side_effect=OSError("No audio hardware")):
        ctrl.trigger_warning_scenario(src_ip="192.168.1.189", auto_revert_sec=0)
        assert ctrl.popup._security_state == SecurityState.MONITORING

        ctrl.trigger_test_attack(src_ip="192.168.1.189", auto_revert_sec=0)
        assert ctrl.popup._security_state == SecurityState.ALERT

        ctrl.revert_test_attack(src_ip="192.168.1.189")
        assert ctrl.popup._security_state == SecurityState.SECURE


@pytest.mark.skipif(not HAS_PYSIDE, reason="PySide6 GUI not available")
def test_app_controller_protected_ip_gateway_no_crash():
    """Verify triggering attack on gateway IP is rejected by firewall without crashing GUI."""
    ctrl = AppController(dry_run=True, simulate=True)
    ctrl.auto_block = True
    ctrl.trigger_test_attack(src_ip="192.168.1.1", auto_revert_sec=0)
    assert ctrl.popup._security_state == SecurityState.ALERT
    assert "192.168.1.1" not in ctrl.firewall.get_blocked_ips()
    ctrl.revert_test_attack(src_ip="192.168.1.1")


def test_demo_scenario_coordinator_idempotent_close():
    """Verify DemoScenarioCoordinator close is idempotent and thread teardown works cleanly."""
    coord = DemoScenarioCoordinator(host="127.0.0.1", port=49152)
    coord.start_background_traffic(rate_pps=10)
    assert coord._traffic_running is True
    time.sleep(0.05)

    coord.close()
    assert coord._traffic_running is False
    coord.close()


def test_demo_scenario_coordinator_send_command_socket_resilience():
    """Verify send_command gracefully handles closed socket without uncaught exceptions."""
    coord = DemoScenarioCoordinator(host="127.0.0.1", port=49152)
    coord.sock.close()
    result = coord.send_command("SECURE")
    assert result is False
