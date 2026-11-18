"""EdgeGuard NIDS - Test Suite for Desktop System Tray Guard & State Machine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import time
import pytest

from src.ui.state import AlertEvent, SecurityState
from src.ui.tray_app import TrayApp
from main import parse_args


def _make_sim_flow_packets(src_ip: str, dst_ip: str, sport: int, dport: int, is_attack: bool = True):
    t0 = time.time()
    if is_attack:
        return [
            {"src_ip": src_ip, "dst_ip": dst_ip, "src_port": sport, "dst_port": dport,
             "proto": "TCP", "length": 0, "timestamp": t0,
             "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024},
            {"src_ip": dst_ip, "dst_ip": src_ip, "src_port": dport, "dst_port": sport,
             "proto": "TCP", "length": 0, "timestamp": t0 + 0.0003,
             "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": True}, "tcp_window": 0},
        ]
    return [
        {"src_ip": src_ip, "dst_ip": dst_ip, "src_port": sport, "dst_port": dport,
         "proto": "TCP", "length": 1448, "timestamp": t0,
         "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240},
        {"src_ip": dst_ip, "dst_ip": src_ip, "src_port": dport, "dst_port": sport,
         "proto": "TCP", "length": 500, "timestamp": t0 + 0.001,
         "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240},
    ]


def test_security_state_enum_properties():
    """Verify security state properties, icons, and description strings."""
    assert SecurityState.SECURE.icon == "🟢"
    assert SecurityState.MONITORING.icon == "🟡"
    assert SecurityState.ALERT.icon == "🔴"
    assert "an toàn" in SecurityState.SECURE.description.lower()
    assert "cảnh báo" in SecurityState.ALERT.description.lower()


def test_debounce_blocks_isolated_single_portscan():
    """Verify single isolated PortScan flow does NOT trigger ALERT (avoids 1% model FP)."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0)
    assert app.state == SecurityState.SECURE

    # Push 1 attack flow (2 packets)
    for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 40001, 80, is_attack=True):
        app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()

    assert len(alerts) == 0
    assert app.state == SecurityState.MONITORING  # Active traffic, but NOT alert


def test_debounce_triggers_alert_when_threshold_reached():
    """Verify >= threshold PortScan flows from same source IP triggers ALERT."""
    alerts_received = []
    app = TrayApp(
        interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0,
        on_alert=lambda ev: alerts_received.append(ev),
    )

    # Push 3 separate attack flows from 10.0.0.99
    for i, port in enumerate([21, 22, 80]):
        for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 40000 + i, port, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()

    assert len(alerts) == 1
    assert app.state == SecurityState.ALERT
    assert alerts[0].src_ip == "10.0.0.99"
    assert alerts[0].flow_count == 3
    assert set(alerts[0].ports) == {21, 22, 80}
    assert alerts[0].latency_ms < 50.0  # SLA response latency


def test_source_ip_isolation_in_debounce():
    """Verify attacks distributed across different source IPs do not combine falsely."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0)

    # 2 flows from 10.0.0.1, 2 flows from 10.0.0.2 (neither reaches threshold 3)
    for i in range(2):
        for p in _make_sim_flow_packets("10.0.0.1", "192.168.1.100", 41000 + i, 80 + i, is_attack=True):
            app.sniffer.buffer.push(p)
        for p in _make_sim_flow_packets("10.0.0.2", "192.168.1.100", 42000 + i, 80 + i, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 0
    assert app.state != SecurityState.ALERT


def test_flow_completion_filter_ignores_single_packets():
    """Single packet flows (< 2 packets) are not fed to the 1D-CNN classifier."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3)
    single_pkt = {
        "src_ip": "10.0.0.99", "dst_ip": "192.168.1.100", "src_port": 40001, "dst_port": 80,
        "proto": "TCP", "length": 0, "timestamp": time.time(),
        "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024,
    }
    app.sniffer.buffer.push(single_pkt)
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 0
    assert app.get_telemetry()["inferences"] == 0


def test_tray_app_simulation_lifecycle():
    """Verify TrayApp lifecycle with background worker thread and clean termination."""
    app = TrayApp(interface="lo0", mode="int8", simulate=True, threshold=3, window_sec=2.0)
    assert not app.is_running
    app.start()
    assert app.is_running

    time.sleep(0.3)
    telemetry = app.get_telemetry()
    assert telemetry["packets"] > 0
    assert telemetry["ram_delta_mb"] <= 10.0

    app.stop()
    assert not app.is_running
    assert app._worker_thread is None


def test_cli_argument_parsing():
    """Verify CLI options: --mode, --simulate, --interface, --duration, --threshold."""
    import sys
    test_argv = ["main.py", "--mode", "fp32", "--simulate", "--interface", "wlan0", "--duration", "5", "--threshold", "4"]
    old_argv = sys.argv
    try:
        sys.argv = test_argv
        args = parse_args()
        assert args.mode == "fp32"
        assert args.simulate is True
        assert args.interface == "wlan0"
        assert args.duration == 5.0
        assert args.threshold == 4
    finally:
        sys.argv = old_argv


def test_tray_app_ram_and_response_sla():
    """Assert resident memory delta <= 10.0 MB and UI alert response latency < 50 ms."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=2)
    # Trigger alert
    for i in range(2):
        for p in _make_sim_flow_packets("10.0.0.88", "192.168.1.100", 43000 + i, 8080 + i, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1
    assert alerts[0].latency_ms < 50.0  # Alert response latency SLA < 50ms

    telem = app.get_telemetry()
    assert telem["ram_delta_mb"] <= 10.0  # Edge RAM SLA <= 10MB
