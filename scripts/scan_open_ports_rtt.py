"""
Cảnh báo theo số cổng mở và RTT (báo cáo đồ án, mục 4.3.6).

Từng lần dò cổng mở được phát hiện tới RTT 30 ms (`-sS`), nhưng cảnh báo chỉ bật khi có ít nhất 3 luồng bị gắn nhãn
PortScan trong cửa sổ 3 s của cùng IP nguồn. Script phát lại một đợt quét `nmap -sS` 100 cổng qua `TrayApp` thật
(cùng đường xử lý với `scripts/evaluate_flow_classification.py`), thay đổi RTT và số cổng mở trên máy mục tiêu, đếm số
lần chạy có cảnh báo trên 10 độ lệch pha của nhịp xử lý 50 ms.

Chạy từ thư mục gốc repository:
    python scripts/scan_open_ports_rtt.py
Ghi `reports/scan_open_ports_rtt.json`.
"""

import argparse
import json
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
for _p in (APP_DIR, APP_DIR / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from flow_replay_lib import PROTECTED_HOST, nmap_probe, replay  # noqa: E402

ATTACKER = "10.0.0.66"
PORTS = 100
GAP_SEC = 0.005  # nmap gửi gói dò cách nhau 5 ms
RTTS_MS = [1, 10, 20]
OPEN_PORTS = [1, 2, 3, 5]
PHASES = 10


def scan(rtt_s: float, n_open: int):
    """Đợt quét PORTS cổng, n_open cổng mở rải đều trong dải cổng."""
    step = PORTS // n_open
    packets = []
    for i in range(PORTS):
        is_open = i % step == 0 and i // step < n_open
        packets += nmap_probe("syn", (ATTACKER, 40000 + i), (PROTECTED_HOST, 1000 + i), 1000.0 + i * GAP_SEC, rtt_s, is_open)
    return sorted(packets, key=lambda p: p.get("timestamp", p.get("ts", 0)))


def evaluate():
    rows = []
    for rtt in RTTS_MS:
        for n_open in OPEN_PORTS:
            pk = scan(rtt / 1000, n_open)
            hits = sum(bool(replay(pk, phase=k * 0.005)["alerts"]) for k in range(PHASES))
            rows.append({"rtt_ms": rtt, "open_ports": n_open, "runs": PHASES, "runs_with_alert": hits})
            print(f"RTT {rtt:>3} ms | {n_open} cổng mở / {PORTS} | có cảnh báo {hits}/{PHASES}")
    return {"probe": "nmap -sS", "ports_scanned": PORTS, "probe_gap_ms": GAP_SEC * 1000, "results": rows,
            "note": "synthetic scapy packets through the real sniffer parser, FlowExtractor, ONNX model and TrayApp"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Cảnh báo theo số cổng mở và RTT")
    ap.add_argument("--out-json", default=str(APP_DIR / "reports" / "scan_open_ports_rtt.json"))
    a = ap.parse_args(argv)
    out = Path(a.out_json)
    out.write_text(json.dumps(evaluate(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] -> {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
