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


@pytest.mark.xfail(strict=True, reason="Phân loại giữa chừng: luồng 3 gói (bắt tay xong, chưa có dữ liệu) giống dò "
                   "nmap -sT cổng mở; kết nối mở sẵn của trình duyệt bị gắn PortScan. Hết khi chỉ phân loại lúc luồng "
                   "kết thúc (FIN/RST hoặc hết hạn) như kế hoạch.")
def test_browser_preconnect_burst_no_false_alert():
    assert replay(efc.burst(0.003, idle=0.5))["alerts"] == []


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
