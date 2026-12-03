"""Tests for EdgeGuard NIDS Demo Recording Scenario & Replay Engine.

Validates cafe traffic synthesis, UDP trigger datagram handling, sequential state
transitions (SECURE -> MONITORING -> ALERT -> SECURE), 8s auto-revert, and clean firewall unblock.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import os, socket, sys, time
from typing import List
import pytest

os.environ["QT_QPA_PLATFORM"] = "offscreen"

try:
    from PySide6.QtWidgets import QApplication
    _app = QApplication.instance() or QApplication(sys.argv)
    HAS_QT = True
except (ImportError, OSError):
    HAS_QT = False

from src.capture.buffer import PacketBuffer
from src.capture.trigger_listener import TriggerListener
from src.engine.inference_engine import InferenceEngine
from src.features.flow_extractor import FlowExtractor
from src.ui.firewall_blocker import FirewallBlocker
from src.ui.state import SecurityState
from scripts.simulate_cafe_traffic import (
    CafeTrafficSimulator, generate_cafe_packet_batch, GATEWAY_IP, PROTECTED_HOST_IP
)
from scripts.run_demo_recording_scenario import DemoScenarioCoordinator

if HAS_QT:
    from src.ui.gui.app_controller import AppController


@pytest.fixture
def qapp():
    if not HAS_QT:
        pytest.skip("PySide6 GUI runtime not available on this platform")
    return _app


def test_cafe_traffic_packet_schema_and_types():
    pkts = generate_cafe_packet_batch(count=30)
    assert len(pkts) == 30
    required_keys = {"src_ip", "dst_ip", "src_port", "dst_port", "proto", "length", "timestamp", "tcp_flags", "tcp_window"}
    for p in pkts:
        assert required_keys.issubset(p.keys())
        assert p["proto"] in ("TCP", "UDP")
        assert isinstance(p["length"], int) and p["length"] >= 0
        assert isinstance(p["timestamp"], float) and p["timestamp"] > 0
        assert isinstance(p["tcp_flags"], dict)


def test_cafe_traffic_interleaving_and_ports():
    pkts = generate_cafe_packet_batch(count=50)
    ports = {p["dst_port"] for p in pkts}.union({p["src_port"] for p in pkts})
    assert 53 in ports  # DNS
    assert 443 in ports or 80 in ports  # Web
    protos = {p["proto"] for p in pkts}
    assert protos == {"TCP", "UDP"}


def test_cafe_traffic_simulator_stream_and_buffer():
    sim = CafeTrafficSimulator()
    buf = PacketBuffer(maxsize=100)
    injected = sim.inject_to_buffer(buf, count=24)
    assert injected == 24
    assert buf.size() == 24
    p = buf.pop(block=False)
    assert p is not None and "proto" in p


def test_cafe_traffic_flows_classified_benign():
    pkts = generate_cafe_packet_batch(count=40)
    extractor = FlowExtractor(timeout_sec=3.0)
    engine = InferenceEngine(mode="int8")
    for p in pkts:
        extractor.add_packet(p)

    assert len(extractor.flows) > 0
    for key in list(extractor.flows.keys()):
        raw_vec = extractor.extract_raw_features(key)
        label, prob, lat = engine.predict_flow(raw_vec)
        assert label == 0  # 100% Benign
        assert lat < 5.0  # Real-time SLA


def test_udp_trigger_datagram_serialization():
    coord = DemoScenarioCoordinator(host="127.0.0.1", port=49198, attacker_ip="192.168.1.189")
    try:
        assert coord.attacker_ip == "192.168.1.189"
        assert coord.port == 49198
    finally:
        coord.close()


def test_trigger_listener_full_command_reception():
    received: List[str] = []
    test_port = 49197
    listener = TriggerListener(on_trigger=received.append, port=test_port)
    listener.start()
    time.sleep(0.05)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        for cmd in ("WARN:192.168.1.189", "ATTACK:192.168.1.189", "RESET:192.168.1.189", "SECURE:192.168.1.189"):
            sock.sendto(cmd.encode("utf-8"), ("127.0.0.1", test_port))
            time.sleep(0.02)
    finally:
        sock.close()
        listener.stop()

    assert len(received) == 4
    assert "WARN:192.168.1.189" in received
    assert "ATTACK:192.168.1.189" in received
    assert "RESET:192.168.1.189" in received
    assert "SECURE:192.168.1.189" in received


def test_app_controller_cli_trigger_state_transitions(qapp):
    ctrl = AppController(simulate=True, dry_run=True)
    ctrl.auto_block = True
    attacker_ip = "192.168.1.189"
    try:
        # Phase 1: Warn
        ctrl._on_cli_trigger(f"WARN:{attacker_ip}")
        assert ctrl.popup._security_state == SecurityState.MONITORING

        # Phase 2: Attack
        ctrl._on_cli_trigger(f"ATTACK:{attacker_ip}")
        assert ctrl.popup._security_state == SecurityState.ALERT
        assert ctrl.firewall.is_blocked(attacker_ip) is True

        # Phase 3: Reset
        ctrl._on_cli_trigger(f"RESET:{attacker_ip}")
        assert ctrl.popup._security_state == SecurityState.SECURE
        assert ctrl.firewall.is_blocked(attacker_ip) is False
    finally:
        ctrl.firewall.clear_all()


def test_auto_reversion_and_clean_firewall_unblock(qapp):
    ctrl = AppController(simulate=True, dry_run=True)
    ctrl.auto_block = True
    attacker_ip = "192.168.1.189"
    try:
        # Trigger attack with rapid 0.1s auto-revert
        ctrl.trigger_test_attack(src_ip=attacker_ip, auto_revert_sec=0.1)
        assert ctrl.popup._security_state == SecurityState.ALERT
        assert ctrl.firewall.is_blocked(attacker_ip) is True

        time.sleep(0.18)
        qapp.processEvents()

        # System auto-reverts to SECURE and drops block rule
        assert ctrl.popup._security_state == SecurityState.SECURE
        assert ctrl.firewall.is_blocked(attacker_ip) is False
        assert len(ctrl.firewall.get_blocked_ips()) == 0
    finally:
        ctrl.firewall.clear_all()


def test_forensic_log_captures_all_five_scan_ports(qapp):
    ctrl = AppController(simulate=True, dry_run=True)
    attacker_ip = "192.168.1.189"
    try:
        ctrl.trigger_test_attack(src_ip=attacker_ip, auto_revert_sec=0.0)
        ctrl.tray_app.process_pending_packets()
        ctrl.tray_app.evaluate_flows()
        qapp.processEvents()

        ports_scanned = [22, 80, 443, 8080, 3389]
        # Verify flows in history
        history_dports = {rec.get("dst_port") for rec in ctrl.flow_history}
        assert set(ports_scanned).issubset(history_dports)
    finally:
        ctrl.revert_test_attack(attacker_ip)
        ctrl.firewall.clear_all()


def test_demo_coordinator_lifecycle_phases():
    coord = DemoScenarioCoordinator(host="127.0.0.1", port=49196, attacker_ip="192.168.1.189")
    try:
        assert coord.send_command("RESET") is True
        assert coord.send_command("WARN") is True
        assert coord.send_command("ATTACK") is True
        coord.phase_1_secure()
        coord.phase_2_warning()
        coord.phase_3_attack()
        coord.phase_4_recovery()
    finally:
        coord.close()
