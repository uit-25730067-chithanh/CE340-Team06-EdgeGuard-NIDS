"""EdgeGuard NIDS - Advanced Empirical Tests for Tray App & Threat Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 06 (Desktop Tray UI Application & Pipeline Integration)
"""

import threading
import time
import pytest

from src.ui.state import AlertEvent, SecurityState
from src.ui.tray_app import TrayApp
from tests.test_tray_app import _make_sim_flow_packets


def test_distinct_ports_prevents_false_alarm_on_retry():
    """Verify 3 retry flows to the same destination port do NOT falsely trigger ALERT."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0)
    # 3 flows from 10.0.0.99 all to port 443
    for i in range(3):
        for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 50000 + i, 443, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 0
    assert app.state != SecurityState.ALERT


def test_distinct_ports_triggers_on_multi_port_scan():
    """Verify 3 flows targeting distinct ports trigger ALERT correctly."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0)
    for i, port in enumerate([21, 22, 23]):
        for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 51000 + i, port, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1
    assert app.state == SecurityState.ALERT
    assert set(alerts[0].ports) == {21, 22, 23}


def test_subnet_sweep_target_aggregation():
    """Verify horizontal sweep across distinct target IPs triggers alert and aggregates targets."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=3.0)
    targets = ["192.168.1.10", "192.168.1.11", "192.168.1.12"]
    for i, target_ip in enumerate(targets):
        for p in _make_sim_flow_packets("10.0.0.77", target_ip, 52000 + i, 445, is_attack=True):
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1
    assert set(alerts[0].target_ips) == set(targets)


def test_benign_flow_freeze_prevents_cpu_burn():
    """Verify long-lived benign flows freeze after initial packets, avoiding O(N^2) re-inferences."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3)
    t0 = time.time()
    # Feed 20 benign packets for one flow
    for i in range(20):
        pkt = {
            "src_ip": "192.168.1.50", "dst_ip": "1.1.1.1", "src_port": 54321, "dst_port": 443,
            "proto": "TCP", "length": 1400 if (i % 2 == 0) else 100, "timestamp": t0 + (i * 0.01),
            "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240,
        }
        app.sniffer.buffer.push(pkt)

    app.process_pending_packets()
    app.evaluate_flows()
    inf_count_1 = app.get_telemetry()["inferences"]

    # Feed 20 more packets to the same flow
    for i in range(20, 40):
        pkt = {
            "src_ip": "192.168.1.50", "dst_ip": "1.1.1.1", "src_port": 54321, "dst_port": 443,
            "proto": "TCP", "length": 1400, "timestamp": t0 + (i * 0.01),
            "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240,
        }
        app.sniffer.buffer.push(pkt)

    app.process_pending_packets()
    app.evaluate_flows()
    inf_count_2 = app.get_telemetry()["inferences"]
    # Re-inference must be frozen (inf_count_2 == inf_count_1)
    assert inf_count_2 == inf_count_1


def test_memory_leak_cleanup_purges_expired_flows():
    """Verify expired flows are cleanly pruned from debounce tracking dictionaries."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3, window_sec=0.5)
    t0 = time.time()
    for i in range(20):
        for p in _make_sim_flow_packets("10.0.0.1", "192.168.1.100", 30000 + i, 8080 + i, is_attack=False):
            p["timestamp"] = t0
            app.sniffer.buffer.push(p)

    app.process_pending_packets()
    app.evaluate_flows(current_time=t0)
    assert len(app.debounce_gate._flow_pushed_len) > 0

    # Advance time beyond timeout and evaluate
    app.evaluate_flows(current_time=t0 + 2.0)
    # Inactive flow keys must be purged from tracking
    assert len(app.debounce_gate._flow_pushed_len) == 0


def test_high_throughput_burst_stress():
    """Stress test pushing 1000 packets through ring buffer, verifying bounded memory and zero crash."""
    app = TrayApp(interface="lo0", mode="int8", simulate=False, threshold=3)
    t0 = time.time()
    for i in range(500):
        p1 = {"src_ip": "10.0.0.1", "dst_ip": "192.168.1.1", "src_port": 40000 + i, "dst_port": 80,
              "proto": "TCP", "length": 0, "timestamp": t0 + i * 0.001,
              "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024}
        p2 = {"src_ip": "192.168.1.1", "dst_ip": "10.0.0.1", "src_port": 80, "dst_port": 40000 + i,
              "proto": "TCP", "length": 0, "timestamp": t0 + i * 0.001 + 0.0003,
              "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": True}, "tcp_window": 0}
        app.sniffer.buffer.push(p1)
        app.sniffer.buffer.push(p2)

    count = app.process_pending_packets()
    assert count == 1000
    app.evaluate_flows()
    telem = app.get_telemetry()
    assert telem["ram_delta_mb"] <= 10.0


def test_multithreaded_concurrency_thread_safety():
    """Verify concurrent telemetry polling while packet processing loop is executing."""
    app = TrayApp(interface="lo0", mode="int8", simulate=True, threshold=3, window_sec=1.0)
    app.start()
    errors = []

    def poll_telemetry():
        for _ in range(50):
            try:
                t = app.get_telemetry()
                assert isinstance(t["packets"], int)
                time.sleep(0.005)
            except Exception as e:
                errors.append(e)

    threads = [threading.Thread(target=poll_telemetry) for _ in range(3)]
    for th in threads:
        th.start()
    for th in threads:
        th.join()

    app.stop()
    assert len(errors) == 0
