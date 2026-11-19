"""EdgeGuard NIDS - Test Suite for Desktop System Tray Guard & State Machine.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 06
"""

import threading, time, pytest
from main import parse_args
from src.ui.notification import _sanitize_ip, dispatch_desktop_notification
from src.ui.state import AlertEvent, SecurityState
from src.ui.tray_app import TrayApp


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
    assert SecurityState.SECURE.icon == "🟢" and SecurityState.ALERT.icon == "🔴"
    assert "an toàn" in SecurityState.SECURE.description.lower()
    assert "cảnh báo" in SecurityState.ALERT.description.lower()


def test_debounce_blocks_isolated_single_portscan():
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
    for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 40001, 80, is_attack=True):
        app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert len(app.evaluate_flows()) == 0 and app.state == SecurityState.MONITORING


def test_debounce_triggers_alert_when_threshold_reached():
    alerts_recv = []
    app = TrayApp(interface="lo0", mode="int8", threshold=3, on_alert=alerts_recv.append)
    for i, port in enumerate([21, 22, 80]):
        for p in _make_sim_flow_packets("10.0.0.99", "192.168.1.100", 40000 + i, port, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1 and app.state == SecurityState.ALERT
    assert alerts[0].src_ip == "10.0.0.99" and set(alerts[0].ports) == {21, 22, 80}
    assert alerts[0].latency_ms < 50.0


def test_source_ip_isolation_in_debounce():
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
    for i in range(2):
        for p in _make_sim_flow_packets("10.0.0.1", "192.168.1.100", 41000 + i, 80 + i, is_attack=True):
            app.sniffer.buffer.push(p)
        for p in _make_sim_flow_packets("10.0.0.2", "192.168.1.100", 42000 + i, 80 + i, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert len(app.evaluate_flows()) == 0 and app.state != SecurityState.ALERT


def test_flow_completion_filter_ignores_single_packets():
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
    p = {"src_ip": "10.0.0.99", "dst_ip": "192.168.1.100", "src_port": 40001, "dst_port": 80,
         "proto": "TCP", "length": 0, "timestamp": time.time(),
         "tcp_flags": {"SYN": True, "ACK": False, "FIN": False, "RST": False}, "tcp_window": 1024}
    app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert len(app.evaluate_flows()) == 0 and app.get_telemetry()["inferences"] == 0


def test_tray_app_simulation_lifecycle():
    app = TrayApp(interface="lo0", mode="int8", simulate=True, threshold=3)
    app.start()
    assert app.is_running
    time.sleep(0.2)
    assert app.get_telemetry()["packets"] > 0
    app.stop()
    assert not app.is_running and app._worker_thread is None


def test_cli_argument_parsing(monkeypatch):
    import sys
    monkeypatch.setattr(sys, "argv", ["main.py", "--mode", "fp32", "--simulate", "--interface", "wlan0", "--threshold", "4"])
    args = parse_args()
    assert args.mode == "fp32" and args.simulate and args.interface == "wlan0" and args.threshold == 4


def test_tray_app_ram_and_response_sla():
    app = TrayApp(interface="lo0", mode="int8", threshold=2)
    for i in range(2):
        for p in _make_sim_flow_packets("10.0.0.88", "192.168.1.100", 43000 + i, 8080 + i, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1 and alerts[0].latency_ms < 50.0
    assert app.get_telemetry()["ram_delta_mb"] <= 10.0


def test_notification_safe_from_applescript_injection():
    for bad in ['10.0.0.1" with title "HACKED', '127.0.0.1; rm -rf /', 'invalid', '"><script>']:
        assert _sanitize_ip(bad) == "0.0.0.0"
    assert _sanitize_ip("  192.168.1.50  ") == "192.168.1.50"
    dispatch_desktop_notification(AlertEvent(time.time(), '10.0.0.1" inj', "192.168.1.1", [80], 1, 0.99, 5.0))


def test_tray_app_port_deduplication_prevents_false_positive():
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
    for i in range(3):
        for p in _make_sim_flow_packets("10.0.0.50", "192.168.1.100", 50000 + i, 443, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert len(app.evaluate_flows()) == 0 and app.state != SecurityState.ALERT
    for i, port in enumerate([80, 8080]):
        for p in _make_sim_flow_packets("10.0.0.50", "192.168.1.100", 51000 + i, port, is_attack=True):
            app.sniffer.buffer.push(p)
    app.process_pending_packets()
    alerts = app.evaluate_flows()
    assert len(alerts) == 1 and app.state == SecurityState.ALERT


def test_tray_app_flow_cache_cleanup():
    app = TrayApp(interface="lo0", mode="int8", window_sec=0.5)
    for p in _make_sim_flow_packets("10.0.0.60", "192.168.1.100", 52000, 80, is_attack=True):
        app.sniffer.buffer.push(p)
    app.process_pending_packets()
    app.evaluate_flows()
    assert len(app.tracker._flow_pushed_len) == 1
    app.evaluate_flows(current_time=time.time() + 2.0)
    assert len(app.tracker._flow_pushed_len) == 0


def test_tray_app_freeze_benign_flows():
    app = TrayApp(interface="lo0", mode="int8", threshold=3)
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
    for i in range(2):
        app.sniffer.buffer.push({"src_ip": src, "dst_ip": dst, "src_port": sp, "dst_port": dp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + 0.1 + i * 0.01,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
        app.sniffer.buffer.push({"src_ip": dst, "dst_ip": src, "src_port": dp, "dst_port": sp,
                                 "proto": "TCP", "length": 500, "timestamp": t0 + 0.1 + i * 0.01 + 0.001,
                                 "tcp_flags": {"SYN": False, "ACK": True, "FIN": False, "RST": False}, "tcp_window": 64240})
    app.process_pending_packets()
    app.evaluate_flows()
    assert app.get_telemetry()["inferences"] == inf_1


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
    for t in ths: t.start()
    for t in ths: t.join()
    assert len(errors) == 0 and app.get_telemetry()["packets"] == 150


def test_tray_app_burst_throughput_stability():
    app = TrayApp(interface="lo0", mode="int8", threshold=5)
    pkts = app.sniffer.generate_simulated_packets(count=50, attack_ratio=0.5)
    for p in pkts: app.sniffer.buffer.push(p)
    assert app.process_pending_packets() == len(pkts)
    app.evaluate_flows()
    assert app.get_telemetry()["packets"] == len(pkts)
    assert app.get_telemetry()["ram_delta_mb"] <= 10.0
