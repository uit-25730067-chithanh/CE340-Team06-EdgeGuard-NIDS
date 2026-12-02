"""Kiểm thử luồng phân loại từ đầu đến cuối: gói wire -> sniffer -> FlowExtractor -> ONNX INT8 -> ThreatTracker -> TrayApp,
phát lại theo nhịp 50 ms của TrayApp (scripts/flow_replay_lib.py, scripts/evaluate_flow_classification.py).
CE340 - Bùi Thị Mỷ Cẩm (25730013)
"""

import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("scapy")
APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR / "scripts"))

import evaluate_flow_classification as efc  # noqa: E402
from flow_replay_lib import https_session, nmap_probe, replay  # noqa: E402
from src.engine.inference_engine import InferenceEngine  # noqa: E402
from src.ui.state import SecurityState  # noqa: E402

REPORT = APP_DIR / "reports" / "flow_classification_e2e.json"
SCAN_PORTS = set(range(20, 40))


@pytest.fixture(scope="module")
def int8():
    return InferenceEngine(mode="int8")


@pytest.mark.parametrize("kind,open_port", efc.PROBES)
@pytest.mark.parametrize("phase", [0.0, 0.025])
def test_scan_on_low_latency_lan_raises_alert(kind, open_port, phase):
    """Quét 20 cổng, RTT 1 ms: TrayApp chuyển sang ALERT trong vòng 0,1 s, cổng trong cảnh báo đúng là cổng bị quét."""
    r = replay(efc.scan(kind, open_port, 0.001), phase=phase)
    assert r["alerts"], f"{efc.probe_name(kind, open_port)} không bị phát hiện"
    ev = r["alerts"][0]
    assert ev.src_ip == efc.ATTACKER and set(ev.ports) <= SCAN_PORTS and len(ev.ports) >= 3
    assert ev.timestamp - r["t_first"] <= 0.1
    assert str(SecurityState.ALERT) in r["states"]


@pytest.mark.parametrize("server_delay", [0.0, 0.06])
def test_parallel_https_over_internet_no_alert(server_delay):
    """6 kết nối HTTPS song song tới cổng 443 kèm DNS, RTT 30 ms: không cảnh báo."""
    for phase in (0.0, 0.02, 0.04):
        assert replay(efc.burst(0.03, server_delay), phase=phase)["alerts"] == []


@pytest.mark.parametrize("rtt", [0.0005, 0.003, 0.03])
def test_benign_flow_flagged_neither_at_two_packets_nor_at_end(int8, rtt):
    """Lần đánh giá đầu (SYN, SYN-ACK) và lần đánh giá khi luồng kết thúc đều dưới ngưỡng triển khai."""
    probs = efc.flow_probs(https_session((efc.VICTIM, 51000), ("10.0.0.10", 443), 1000.0, rtt), int8)
    assert probs[1] < int8.threshold and probs[-1] < int8.threshold


@pytest.mark.parametrize("rtt,server_delay,idle", [(0.0005, 0.02, 0.0), (0.0005, 0.0, 0.5), (0.003, 0.0, 0.5),
                                                     (0.03, 0.0, 0.5), (0.003, 0.0, 4.0), (0.003, 0.0, 8.0)])
def test_browser_burst_no_false_alert(rtt, server_delay, idle):
    """Kết nối mở sẵn rồi chờ (preconnect, kể cả chờ quá 3 giây hết hạn luồng) và máy chủ LAN xử lý chậm: trước bản sửa
    báo động nhầm 10/10, 3/3 và 8/10 lần."""
    for phase in (0.0, 0.02, 0.04):
        assert replay(efc.burst(rtt, server_delay, idle), phase=phase)["alerts"] == []


def _pkt(t, flags, sport=51000):
    return {"src_ip": efc.VICTIM, "dst_ip": "10.0.0.10", "src_port": sport, "dst_port": 443, "proto": "TCP",
            "length": 0, "timestamp": t, "tcp_flags": flags, "tcp_window": 64240}


@pytest.mark.parametrize("flags,closed", [({"FIN": True, "ACK": True}, True), ({"RST": True}, True), (0x11, True),
                                          (0x04, True), ("FA", True), ("R", True), ("FIN", True), ("RST", True),
                                          ({"SYN": True}, False), (0x12, False), ("PA", False), ("URG", False)])
def test_fin_or_rst_marks_flow_closed(flags, closed):
    from src.features.flow_extractor import FlowExtractor
    ex = FlowExtractor()
    key = ex.add_packet(_pkt(1000.0, flags))
    assert ex.flows[key].closed is closed


def test_open_flow_waits_for_fin_then_evaluated_once():
    """Luồng chưa kết thúc không được phân loại; có FIN thì phân loại một lần; hết hạn mà có thêm gói thì phân loại lại."""
    from src.ui.tray_app import TrayApp
    app = TrayApp(interface="replay", mode="int8")
    for i, f in enumerate(({"SYN": True}, {"ACK": True}, {"ACK": True})):
        app.sniffer.buffer.push(_pkt(1000.0 + i * 0.01, f))
    app.process_pending_packets()
    app.evaluate_flows(current_time=1000.1)
    assert app.get_telemetry()["inferences"] == 0
    app.sniffer.buffer.push(_pkt(1000.2, {"FIN": True, "ACK": True}))
    app.process_pending_packets()
    app.evaluate_flows(current_time=1000.25)
    app.evaluate_flows(current_time=1000.3)
    assert app.get_telemetry()["inferences"] == 1
    app.sniffer.buffer.push(_pkt(1000.35, {"ACK": True}))
    app.process_pending_packets()
    app.evaluate_flows(current_time=1004.0)
    assert app.get_telemetry()["inferences"] == 2


@pytest.mark.xfail(strict=True, reason="Giới hạn mô hình: dò cổng đóng có thời lượng luồng bằng RTT; PortScan trong "
                   "CIC-IDS2017 có thời lượng trung vị 694 µs nên ở RTT 10 ms P(PortScan) chỉ 0,45 < 0,70.")
def test_closed_port_scan_detected_at_10ms_rtt():
    assert replay(efc.scan("syn", False, 0.01))["alerts"]


def test_report_json_matches_fresh_run(int8):
    """Số liệu trong reports/flow_classification_e2e.json tái lập được (phần offline và một kịch bản phát lại)."""
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    assert data["threshold"] == int8.threshold
    engines = {"fp32": InferenceEngine(mode="fp32"), "int8": int8}
    fresh = efc.probe_rtt_sweep(engines, int8.threshold)
    assert fresh["rtt_ms"] == data["probe_rtt_sweep"]["rtt_ms"]
    for name, row in fresh["probes"].items():
        stored = data["probe_rtt_sweep"]["probes"][name]
        assert row["detected_int8"] == stored["detected_int8"]
        assert all(abs(a - b) < 2e-3 for m in ("fp32", "int8") for a, b in zip(row[m], stored[m]))
    for got, want in zip(efc.benign_prefix_worst_case(int8, int8.threshold), data["benign_prefix_worst_case"]):
        assert got["prefixes_over_threshold"] == want["prefixes_over_threshold"]
        assert abs(got["p_max_prefix"] - want["p_max_prefix"]) < 2e-3
    row = next(b for b in data["tick_replay"]["browser_burst"] if (b["rtt_ms"], b["server_delay_ms"]) == (0.5, 20))
    runs = [replay(efc.burst(0.0005, 0.02), phase=ph) for ph in efc.PHASES]
    assert sum(bool(x["alerts"]) for x in runs) == row["runs_with_alert"]


def test_outbound_flows_never_raise_alert():
    """Cùng mẫu dò cổng: máy được bảo vệ đi quét thì không cảnh báo (vẫn phân loại, gắn outbound); máy khác quét thì có."""
    from flow_replay_lib import PROTECTED_HOST
    from src.ui.tray_app import TrayApp
    seen = []
    app = TrayApp(interface="replay", mode="int8", protected_ips={PROTECTED_HOST}, on_flow=seen.append)
    out = []
    for j in range(20):
        out += nmap_probe("syn", (PROTECTED_HOST, 40000 + j), ("10.0.0.10", 20 + j), 1000.0 + j * 0.005, 0.001, False)
    for p in out:
        app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert app.evaluate_flows(current_time=1000.2) == [] and app.state == SecurityState.SECURE
    assert app.get_telemetry()["inferences"] == 20 and seen and all(f["outbound"] for f in seen)
    assert replay(efc.scan("syn", False, 0.001))["alerts"]


def test_simulated_benign_flows_end_and_get_classified():
    """Lưu lượng mô phỏng: luồng TCP bình thường đóng bằng FIN, cổng nguồn không lặp lại giữa các lần sinh."""
    from src.capture.packet_utils import SIMULATED_HOST_IP, generate_simulated_packets, local_ip_addresses
    from src.ui.tray_app import TrayApp
    a, b = generate_simulated_packets(count=20, attack_ratio=0.0), generate_simulated_packets(count=20, attack_ratio=0.0)
    assert not {p["src_port"] for p in a if p["src_ip"] == SIMULATED_HOST_IP} & {p["src_port"] for p in b if p["src_ip"] == SIMULATED_HOST_IP}
    assert all(p["tcp_flags"]["FIN"] for p in a if p["proto"] == "TCP" and p["src_ip"] != SIMULATED_HOST_IP)
    assert "127.0.0.1" in local_ip_addresses()
    app = TrayApp(interface="lo0", mode="int8", simulate=True)
    assert SIMULATED_HOST_IP in app.protected_ips
    for p in a:
        app.sniffer.buffer.push(p)
    app.process_pending_packets()
    assert app.evaluate_flows() == [] and app.get_telemetry()["inferences"] == 10
