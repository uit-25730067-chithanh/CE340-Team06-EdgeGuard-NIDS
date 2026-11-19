"""EdgeGuard NIDS - Advanced Tests for Concurrency, Stride Evaluation & Targeted Alerts.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Đặng Chí Thanh (25730067) - Phase 06
"""

import threading
import time
import pytest
from src.ui.state import SecurityState
from src.ui.tray_app import TrayApp
from tests.test_tray_app import make_sim_flow_packets


def test_tray_app_targeted_flood_triggers_alert():
    """Verify that multiple malicious flows hitting a single targeted port triggers ALERT (no suppression)."""
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
    for i in range(3):
        for p in make_sim_flow_packets("10.0.0.50", "192.168.1.100", 50000 + i, 443, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1
    assert app.state == SecurityState.ALERT
    assert alerts[0].src_ip == "10.0.0.50"
    assert set(alerts[0].ports) == {443}


def test_tray_app_flow_cache_cleanup():
    app = TrayApp(interface="lo0", mode="int8", window_sec=0.5)
    for p in make_sim_flow_packets("10.0.0.60", "192.168.1.100", 52000, 80, is_attack=True):
        app.sniffer.buffer.push(p)
    app.process_pending_packets()
    app.evaluate_flows()
    assert len(app.tracker._flow_pushed_len) == 1
    app.evaluate_flows(current_time=time.time() + 2.0)
    assert len(app.tracker._flow_pushed_len) == 0


def test_tray_app_stride_evaluation_prevents_benign_freezing():
    """Verify benign flows are not frozen forever; re-evaluated periodically on stride packets."""
    app = TrayApp(interface="lo0", mode="int8", threshold=3, eval_packet_stride=5)
    src, dst, sp, dp, t0 = "192.168.1.10", "192.168.1.1", 53000, 443, time.time()
    for i in range(5):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + i * 0.01,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
        app.sniffer.buffer.push({"src_ip": dst, "dst_ip": src, "src_port": dp, "dst_port": sp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + i * 0.01 + 0.001,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
    app.process_pending_packets()
    app.evaluate_flows()
    inf_1 = app.get_telemetry()["inferences"]
    assert inf_1 >= 1

    # Less than stride packets (< 5 pkts) skips redundant inference
    for i in range(1):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + 0.1 + i * 0.01,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
    app.process_pending_packets()
    app.evaluate_flows()
    assert app.get_telemetry()["inferences"] == inf_1

    # When stride (>= 5 pkts) arrives, flow is re-evaluated (prevents session splicing / benign padding evasion)
    for i in range(5):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + 0.2 + i * 0.01,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
    app.process_pending_packets()
    app.evaluate_flows()
    assert app.get_telemetry()["inferences"] > inf_1


def test_tray_app_deadlock_free_state_change():
    """Verify on_state_change can safely query get_telemetry() without self-deadlock."""
    telemetry_records = []
    def on_state_change_listener(prev, curr):
        telemetry_records.append(app.get_telemetry())

    app = TrayApp(interface="lo0", mode="int8", on_state_change=on_state_change_listener)
    app.set_state(SecurityState.MONITORING)
    app.set_state(SecurityState.ALERT)
    app.set_state(SecurityState.SECURE)
    assert len(telemetry_records) == 3
    assert telemetry_records[1]["state"] == SecurityState.ALERT


def test_tray_app_thread_safety_telemetry():
    app = TrayApp(interface="lo0", mode="int8")
    errors = []
    def writer():
        for i in range(50):
            with app._lock:
                app._stats["packets"] += 1
                app._stats["inferences"] += 1
            app.set_state(SecurityState.MONITORING if i % 2 == 0 else SecurityState.SECURE)
    def reader():
        for _ in range(50):
            if not isinstance(app.get_telemetry(), dict):
                errors.append("err")
    ths = [threading.Thread(target=writer) for _ in range(3)] + [threading.Thread(target=reader) for _ in range(3)]
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    assert len(errors) == 0
    assert app.get_telemetry()["packets"] == 150


def test_tray_app_burst_throughput_stability():
    app = TrayApp(interface="lo0", mode="int8", threshold=5)
    pkts = app.sniffer.generate_simulated_packets(count=50, attack_ratio=0.5)
    for p in pkts:
        app.sniffer.buffer.push(p)
    assert app.process_pending_packets() == len(pkts)
    app.evaluate_flows()
    assert app.get_telemetry()["packets"] == len(pkts)
    assert app.get_telemetry()["ram_delta_mb"] <= 10.0


def test_single_flow_multiple_strides_does_not_trigger_false_alert():
    """Verify that multiple stride evaluations on a single flow do not cause false targeted alert."""
    app = TrayApp(interface="lo0", mode="int8", threshold=3, eval_packet_stride=5)
    src, dst, sp, dp, t0 = "10.0.0.88", "192.168.1.100", 55555, 443, time.time()
    for i in range(15):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + i * 0.01,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 0
    assert app.state != SecurityState.ALERT


def test_tray_app_tail_packet_final_flush_evaluation():
    """Verify final flush evaluation evaluates tail packets when flow is expiring, defeating evasion."""
    app = TrayApp(interface="lo0", mode="int8", window_sec=0.5, eval_packet_stride=5)
    src, dst, sp, dp, t0 = "10.0.0.77", "192.168.1.100", 56666, 80, time.time()
    for i in range(2):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 0, "timestamp": t0 + i * 0.001,
                                 "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024})
    app.process_pending_packets()
    app.evaluate_flows()
    inf_count_1 = app.get_telemetry()["inferences"]
    assert inf_count_1 == 1

    # Attacker injects 2 tail packets (< 5 stride)
    for i in range(2):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + 0.01 + i * 0.001,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": True}, "tcp_window": 0})
    app.process_pending_packets()
    app.evaluate_flows(current_time=t0 + 0.02)
    assert app.get_telemetry()["inferences"] == inf_count_1

    # At t0 + 1.0, flow is expiring -> final flush evaluation triggers on tail packets
    app.evaluate_flows(current_time=t0 + 1.0)
    assert app.get_telemetry()["inferences"] > inf_count_1

