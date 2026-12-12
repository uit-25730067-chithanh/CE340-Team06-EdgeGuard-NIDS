"""
Kiểm thử luồng phân loại từ đầu đến cuối (kế hoạch Tuần 6) và thời điểm phân loại luồng. Bản cũ của `TrayApp` phân loại
ngay khi luồng đủ 2 gói và đánh giá lại sau mỗi 5 gói; phần 2 dưới đây cho thấy cách đó gắn nhầm PortScan cho kết nối mới
bắt tay xong. `TrayApp` hiện phân loại khi luồng kết thúc (FIN/RST) hoặc hết hạn, như kế hoạch.

Chạy từ thư mục gốc repository:
    python scripts/evaluate_flow_classification.py

Ba phần, ghi vào `reports/flow_classification_e2e.json`:
  1. probe_rtt_sweep: P(PortScan) của một lần dò nmap (-sS, -sT; cổng đóng, mở) theo RTT, FP32 và INT8.
  2. benign_prefix_worst_case: phiên HTTPS bình thường được đánh giá ở MỌI độ dài từ 2 gói tới hết (cận trên rủi ro
     của việc phân loại giữa chừng) so với chỉ đánh giá khi luồng kết thúc.
  3. tick_replay: phát lại qua TrayApp thật theo nhịp 50 ms, 10 độ lệch pha; cảnh báo nhầm khi một máy mở 6 kết nối
     HTTPS song song tới cổng 443 kèm truy vấn DNS (có biến thể mở kết nối sẵn rồi chờ 500 ms và 4 s), và khả năng phát hiện
     khi quét 20 cổng.
Gói tin là gói tổng hợp (scapy) chứ không phải gói bắt từ mạng thật; RTT là tham số của kịch bản.
"""

import argparse
import json
import logging
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
for _p in (APP_DIR, APP_DIR / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from flow_replay_lib import PROTECTED_HOST, dns_query, https_session, nmap_probe, replay  # noqa: E402
from src.engine.inference_engine import InferenceEngine  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

PROBE_RTTS_MS = [0.1, 0.3, 0.5, 1, 2, 3, 4, 5, 6, 7, 8, 10, 20, 30, 80]
PROBES = [("syn", False), ("syn", True), ("connect", False), ("connect", True)]
BENIGN_RTTS_MS = [0.5, 1, 3, 10, 30, 80]
SERVER_DELAYS_MS = [0, 20, 60]
BENIGN_VARIANTS = [(0, 0), (20, 0), (60, 0), (0, 500), (0, 4000)]  # (server_delay_ms, idle_ms); idle = preconnect
REPLAY_RTTS_MS = [0.5, 1, 3, 5, 10, 30, 80]
PHASES = [k * 0.005 for k in range(10)]
ATTACKER = "192.168.1.66"
VICTIM = PROTECTED_HOST


def probe_name(kind, open_port):
    return f"nmap -s{'S' if kind == 'syn' else 'T'} {'open' if open_port else 'closed'}"


def flow_probs(packets, engine):
    """P(PortScan) sau từng gói của một luồng (prefix 1..n)."""
    ex, out = FlowExtractor(timeout_sec=3.0), []
    for p in packets:
        key = ex.add_packet(p)
        out.append(engine.predict_flow(ex.extract_raw_features(key))[1])
    return out


def probe_rtt_sweep(engines, threshold):
    res = {}
    for kind, op in PROBES:
        row = {m: [round(flow_probs(nmap_probe(kind, (ATTACKER, 40000), (VICTIM, 22), 1000.0, r / 1000, op), e)[-1], 4)
                   for r in PROBE_RTTS_MS] for m, e in engines.items()}
        row["detected_int8"] = [p >= threshold for p in row["int8"]]
        res[probe_name(kind, op)] = row
    return {"rtt_ms": PROBE_RTTS_MS, "probes": res}


def benign_prefix_worst_case(engine, threshold):
    rows = []
    for d in SERVER_DELAYS_MS:
        for r in BENIGN_RTTS_MS:
            probs = flow_probs(https_session((VICTIM, 51000), ("10.0.0.10", 443), 1000.0, r / 1000, server_delay=d / 1000),
                               engine)[1:]  # luồng >= 2 gói
            over = [i + 2 for i, p in enumerate(probs) if p >= threshold]
            rows.append({"rtt_ms": r, "server_delay_ms": d, "packets": len(probs) + 1, "p_at_2": round(probs[0], 4),
                         "p_max_prefix": round(max(probs), 4), "p_at_end": round(probs[-1], 4),
                         "prefixes_over_threshold": over})
    return rows


def burst(rtt, server_delay=0.0, idle=0.0):
    pk = []
    for j in range(6):
        t = 1000.0 + j * 0.015
        pk += dns_query((VICTIM, 53000 + j), ("192.168.1.1", 53), t, rtt)
        pk += https_session((VICTIM, 51000 + j), (f"10.0.0.{10 + j % 2}", 443), t + rtt + 1e-3, rtt,
                            server_delay=server_delay, idle=idle)
    return pk


def scan(kind, open_port, rtt, ports=20):
    pk = []
    for j in range(ports):
        pk += nmap_probe(kind, (ATTACKER, 40000 + j), (VICTIM, 20 + j), 1000.0 + j * 0.005, rtt, open_port)
    return pk


def tick_replay():
    benign, scans = [], []
    for d, idle in BENIGN_VARIANTS:
        for r in REPLAY_RTTS_MS:
            runs = [replay(burst(r / 1000, d / 1000, idle / 1000), phase=ph) for ph in PHASES]
            benign.append({"rtt_ms": r, "server_delay_ms": d, "idle_ms": idle, "runs": len(runs),
                           "runs_with_alert": sum(bool(x["alerts"]) for x in runs),
                           "flagged_evaluations": sum(e["label"] for x in runs for e in x["trace"]),
                           "evaluations": sum(len(x["trace"]) for x in runs)})
    for kind, op in PROBES:
        for r in REPLAY_RTTS_MS:
            runs = [replay(scan(kind, op, r / 1000), phase=ph) for ph in PHASES]
            hit = [x for x in runs if x["alerts"]]
            delay = [x["alerts"][0].timestamp - x["t_first"] for x in hit]
            scans.append({"probe": probe_name(kind, op), "rtt_ms": r, "runs": len(runs), "runs_detected": len(hit),
                          "max_time_to_alert_s": round(max(delay), 3) if delay else None,
                          "alert_ports_ok": all(set(x["alerts"][0].ports) <= set(range(20, 40)) for x in hit)})
    return {"tick_sec": 0.05, "phases": len(PHASES), "browser_burst": benign, "scan_20_ports": scans}


def evaluate():
    engines = {m: InferenceEngine(mode=m) for m in ("fp32", "int8")}
    thr = engines["int8"].threshold
    return {"threshold": thr, "deployed_mode": "int8", "probe_rtt_sweep": probe_rtt_sweep(engines, thr),
            "benign_prefix_worst_case": benign_prefix_worst_case(engines["int8"], thr), "tick_replay": tick_replay(),
            "note": "synthetic scapy packets through the real sniffer parser, FlowExtractor, ONNX model and TrayApp"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Kiểm thử luồng phân loại từ đầu đến cuối")
    ap.add_argument("--out-json", default=str(APP_DIR / "reports" / "flow_classification_e2e.json"))
    a = ap.parse_args(argv)
    logging.disable(logging.WARNING)
    res = evaluate()
    Path(a.out_json).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[OK] -> {Path(a.out_json).name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
