"""
Phase 01 - Chuẩn bị tập dữ liệu EdgeGuard từ CIC-IDS2017 (Friday-WorkingHours-Afternoon-PortScan).

Đọc CSV gốc (80 cột), loại NaN/Inf, loại dòng trùng, lấy mẫu cân bằng
1,000 BENIGN + 1,000 PortScan (seed 42), ánh xạ 15 đặc trưng biên và ghi
data/processed/features_15_dim.csv (15 đặc trưng + cột label 0/1).

Cách chạy (từ thư mục draft/edgeguard-app):
    python scripts/prepare_dataset.py --src <đường dẫn Friday-...PortScan.pcap_ISCX.csv>

CSV gốc nặng (khoảng 77 MB) nên KHÔNG đưa vào Git; chỉ commit file processed.
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
from src.config import CLASS_LABELS, FEATURE_NAMES_15, RANDOM_STATE  # noqa: E402

# Ánh xạ tên cột CIC-IDS2017 (đã strip khoảng trắng) -> tên đặc trưng của EdgeGuard
COLUMN_MAP = {
    "Flow Duration": "flow_duration",
    "Total Fwd Packets": "tot_fwd_pkts",
    "Total Backward Packets": "tot_bwd_pkts",
    "Total Length of Fwd Packets": "totlen_fwd_pkts",
    "Total Length of Bwd Packets": "totlen_bwd_pkts",
    "Fwd Packet Length Mean": "fwd_pkt_len_mean",
    "Bwd Packet Length Mean": "bwd_pkt_len_mean",
    "Flow Bytes/s": "flow_byts_s",
    "Flow Packets/s": "flow_pkts_s",
    "Flow IAT Mean": "flow_iat_mean",
    "Flow IAT Std": "flow_iat_std",
    "SYN Flag Count": "syn_flag_cnt",
    "ACK Flag Count": "ack_flag_cnt",
    "Down/Up Ratio": "down_up_ratio",
    "Init_Win_bytes_backward": "init_bwd_win_byts",
}
LABEL_TO_INT = {"BENIGN": 0, "PortScan": 1}
PER_CLASS = 1000


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--src", required=True, help="CSV Friday-WorkingHours-Afternoon-PortScan")
    ap.add_argument("--out", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--per-class", type=int, default=PER_CLASS)
    args = ap.parse_args()

    df = pd.read_csv(args.src, encoding="utf-8", encoding_errors="replace", low_memory=False)
    df.columns = [c.strip() for c in df.columns]
    missing = [c for c in [*COLUMN_MAP, "Label"] if c not in df.columns]
    if missing:
        print(f"[ERROR] Thiếu cột trong CSV gốc: {missing}")
        return 1
    print(f"[1] Dòng gốc: {len(df):,} | cột: {df.shape[1]}")
    print("    Nhãn gốc:", df["Label"].str.strip().value_counts().to_dict())

    data = df[[*COLUMN_MAP, "Label"]].rename(columns=COLUMN_MAP)
    data["Label"] = data["Label"].str.strip()
    data = data[data["Label"].isin(LABEL_TO_INT)].copy()
    data[FEATURE_NAMES_15] = data[FEATURE_NAMES_15].apply(pd.to_numeric, errors="coerce")

    bad = data[FEATURE_NAMES_15].isna().any(axis=1) | np.isinf(data[FEATURE_NAMES_15]).any(axis=1)
    print(f"[2] Dòng chứa NaN/Inf bị loại: {int(bad.sum()):,}")
    data = data[~bad]

    before = len(data)
    data = data.drop_duplicates()
    print(f"[3] Dòng trùng bị loại: {before - len(data):,} | còn lại: {len(data):,}")
    counts = data["Label"].value_counts()
    print("    Nhãn còn lại:", counts.to_dict())

    if counts.min() < args.per_class:
        print(f"[ERROR] Lớp thiểu số chỉ có {counts.min()} mẫu < {args.per_class}")
        return 1
    sampled = (
        data.groupby("Label", group_keys=False)
        .sample(n=args.per_class, random_state=RANDOM_STATE)
        .sample(frac=1.0, random_state=RANDOM_STATE)
        .reset_index(drop=True)
    )
    sampled["label"] = sampled.pop("Label").map(LABEL_TO_INT).astype("int64")
    sampled = sampled[[*FEATURE_NAMES_15, "label"]]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sampled.to_csv(out, index=False, encoding="utf-8")
    print(f"[4] Đã ghi {out.name}: shape {sampled.shape}, {out.stat().st_size / 1e6:.2f} MB")
    for k, v in sampled["label"].value_counts().sort_index().items():
        print(f"    {k} ({CLASS_LABELS[k]}): {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
