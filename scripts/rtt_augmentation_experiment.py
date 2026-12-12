"""
Thí nghiệm bổ sung (báo cáo đồ án): huấn luyện lại 1D-CNN FP32 có tăng cường RTT để phân tích đánh đổi giữa khả năng phát
hiện dò cổng theo RTT và tỷ lệ báo nhầm. KHÔNG thay mô hình đang triển khai: script không ghi gì vào `models/`.

Chạy từ thư mục gốc repository (cần CSV CIC-IDS2017 gốc trong tmp/, không đưa vào Git):
    python scripts/rtt_augmentation_experiment.py

Một lần dò cổng đóng có thời lượng luồng bằng RTT; PortScan trong CIC-IDS2017 có thời lượng trung vị khoảng 0.7 ms nên
mô hình bỏ sót dò cổng khi RTT từ khoảng 6 ms (reports/flow_classification_e2e.json). Tăng cường: với mỗi mẫu PortScan
ngắn (<= 4 gói) của tập train, thêm k bản sao có thời lượng cộng thêm RTT ngẫu nhiên trong [0.5, hi] ms, tính lại các đặc
trưng phụ thuộc thời gian. Mỗi cấu hình chạy 5 seed huấn luyện; tách train/holdout cố định seed 42 như Phase 03.
Ghi `reports/rtt_augmentation_experiment.json`.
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

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from src.config import FEATURE_NAMES_15, MODEL_FEATURE_NAMES  # noqa: E402

F = list(FEATURE_NAMES_15)
I = {f: F.index(f) for f in F}
IDX = [F.index(f) for f in MODEL_FEATURE_NAMES]
THRESHOLD = 0.70  # ngưỡng triển khai của InferenceEngine
CONFIGS = {"baseline": (0, 0.0), "mild_k1_15ms": (1, 15.0), "strong_k3_40ms": (3, 40.0)}  # (k, hi_ms)
SEEDS = [42, 43, 44, 45, 46]
PROBE_RTTS_MS = [1, 5, 10, 20, 30, 50]


def shift_rtt(row: np.ndarray, rtt_us: float) -> np.ndarray:
    """Cộng thêm RTT vào thời lượng luồng thô (15 cột) và tính lại tốc độ, khoảng cách gói theo thời lượng mới."""
    r = row.copy()
    n = r[I["tot_fwd_pkts"]] + r[I["tot_bwd_pkts"]]
    old = max(r[I["flow_duration"]], 0.0)
    new = old + rtt_us
    r[I["flow_duration"]] = new
    r[I["flow_byts_s"]] = (r[I["totlen_fwd_pkts"]] + r[I["totlen_bwd_pkts"]]) / (new / 1e6)
    r[I["flow_pkts_s"]] = n / (new / 1e6)
    if n > 1:
        r[I["flow_iat_std"]] = r[I["flow_iat_std"]] * (new / old) if old > 0 else 0.0
        r[I["flow_iat_mean"]] = new / (n - 1)
    return r


def augment(raw: np.ndarray, y: np.ndarray, k: int, hi_ms: float, seed: int):
    """Thêm k bản sao dịch RTT cho mỗi mẫu PortScan <= 4 gói; mẫu BENIGN và luồng dài giữ nguyên."""
    rng = np.random.default_rng(seed)
    extra = [shift_rtt(row, rng.uniform(500.0, hi_ms * 1000.0)) for row, lab in zip(raw, y)
             if k and lab == 1 and row[I["tot_fwd_pkts"]] + row[I["tot_bwd_pkts"]] <= 4 for _ in range(k)]
    if not extra:
        return raw, y, 0
    return np.vstack([raw, extra]), np.concatenate([y, np.ones(len(extra), dtype=y.dtype)]), len(extra)


def probe_features(packets) -> np.ndarray:
    from src.features.flow_extractor import FlowExtractor
    ex, key = FlowExtractor(), None
    for p in packets:
        key = ex.add_packet(p)
    return ex.extract_raw_features(key)[:, IDX]


def run_one(tb, data, k, hi_ms, seed):
    from flow_replay_lib import https_session, nmap_probe
    r_tr, y_tr, r_te, y_te, x_ext, y_ext = data
    ra, ya, n_extra = augment(r_tr, y_tr, k, hi_ms, seed)
    model, _ = tb.train_model(tb.preprocess(ra[:, IDX]), ya, seed=seed)
    def proba(x):
        return tb.predict_proba(model, x)[:, 1]

    def flow_p(packets):
        return float(proba(tb.preprocess(probe_features(packets)))[0])

    def probe(kind, op, rtt_ms):
        return flow_p(nmap_probe(kind, ("10.0.0.66", 40000), ("10.0.0.100", 22), 1000.0, rtt_ms / 1000, op))

    pt, pe = proba(tb.preprocess(r_te[:, IDX])), proba(x_ext)
    b, a = y_ext == 0, y_ext == 1
    closed = [probe("syn", False, r) for r in PROBE_RTTS_MS]
    benign = [flow_p(https_session(("10.0.0.100", 51000), ("1.2.3.4", 443), 1000.0, r / 1000)) for r in PROBE_RTTS_MS]
    return {"seed": seed, "augmented_rows": n_extra,
            "holdout_accuracy": float(((pt >= THRESHOLD) == y_te).mean()),
            "extended_fp": int((pe[b] >= THRESHOLD).sum()), "extended_benign": int(b.sum()),
            "extended_tp": int((pe[a] >= THRESHOLD).sum()), "extended_portscan": int(a.sum()),
            "extended_fpr": float((pe[b] >= THRESHOLD).mean()), "extended_recall": float((pe[a] >= THRESHOLD).mean()),
            "p_closed_probe_by_rtt": [round(p, 4) for p in closed],
            "p_open_connect_probe_50ms": round(probe("connect", True, 50), 4),
            "p_benign_https_end_max": round(max(benign), 4),
            "max_rtt_ms_closed_detected": max([r for r, p in zip(PROBE_RTTS_MS, closed) if p >= THRESHOLD], default=0)}


def summarize(rows):
    keys = ("holdout_accuracy", "extended_fpr", "extended_recall", "max_rtt_ms_closed_detected")
    out = {k: {"mean": float(np.mean([r[k] for r in rows])), "std": float(np.std([r[k] for r in rows], ddof=1))}
           for k in keys}
    probes = np.array([r["p_closed_probe_by_rtt"] for r in rows])
    out["p_closed_probe_by_rtt_mean"] = [round(float(v), 4) for v in probes.mean(0)]
    # trung bình che mất độ dao động giữa các seed: đếm số seed phát hiện được dò cổng đóng ở từng RTT
    out["seeds_detecting_closed_by_rtt"] = [int(v) for v in (probes >= THRESHOLD).sum(0)]
    out["extended_fpr_range"] = [min(r["extended_fpr"] for r in rows), max(r["extended_fpr"] for r in rows)]
    return out


def load_data(cic_csv: Path):
    from sklearn.model_selection import train_test_split
    import train_baseline_fp32 as tb
    from int8_dataset import load_extended
    processed = APP_DIR / "data" / "processed" / "features_15_dim.csv"
    df = pd.read_csv(processed)
    raw, y = df[F].to_numpy(np.float64), df["label"].to_numpy(np.int64)
    r_tr, r_te, y_tr, y_te = train_test_split(raw, y, test_size=tb.TEST_SIZE, stratify=y, random_state=tb.RANDOM_STATE)
    x_ext, y_ext = load_extended(cic_csv, processed)
    return tb, (r_tr, y_tr, r_te, y_te, x_ext, y_ext)


def main(argv=None) -> int:
    from int8_dataset import DEFAULT_CIC_CSV
    ap = argparse.ArgumentParser(description="Thí nghiệm bổ sung: tăng cường RTT khi huấn luyện")
    ap.add_argument("--cic-csv", default=str(DEFAULT_CIC_CSV))
    ap.add_argument("--out-json", default=str(APP_DIR / "reports" / "rtt_augmentation_experiment.json"))
    a = ap.parse_args(argv)
    if not Path(a.cic_csv).is_file():
        print(f"[ERROR] Không có CSV CIC-IDS2017 gốc: {Path(a.cic_csv).name} (đặt trong tmp/)", file=sys.stderr)
        return 1
    logging.disable(logging.WARNING)
    tb, data = load_data(Path(a.cic_csv))
    result = {"threshold": THRESHOLD, "seeds": SEEDS, "probe_rtts_ms": PROBE_RTTS_MS, "configs": {},
              "note": "FP32 retrained in memory only; deployed models/ are unchanged. Probes are synthetic scapy flows."}
    for name, (k, hi) in CONFIGS.items():
        rows = [run_one(tb, data, k, hi, s) for s in SEEDS]
        result["configs"][name] = {"k": k, "rtt_hi_ms": hi, "summary": summarize(rows), "runs": rows}
        sm = result["configs"][name]["summary"]
        print(f"[{name}] FPR {sm['extended_fpr']['mean']:.4f}±{sm['extended_fpr']['std']:.4f} | recall "
              f"{sm['extended_recall']['mean']:.4f}±{sm['extended_recall']['std']:.4f} | max RTT closed "
              f"{sm['max_rtt_ms_closed_detected']['mean']:.1f} ms")
    Path(a.out_json).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] -> {Path(a.out_json).name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
