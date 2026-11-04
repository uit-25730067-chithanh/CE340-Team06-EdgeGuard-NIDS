"""
Phase 01 - Kiểm định features_15_dim.csv theo ma trận nghiệm thu.

Kiểm tra: shape, schema 15 đặc trưng + label, phân bố nhãn 45-55%, NaN/Inf = 0,
dung lượng < 5 MB, dòng trùng, rồi in thống kê mô tả theo lớp.
Trả về exit code 1 nếu có tiêu chí không đạt.

Cách chạy (từ thư mục draft/edgeguard-app):
    python scripts/validate_dataset.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
from src.config import CLASS_LABELS, FEATURE_NAMES_15  # noqa: E402

CSV = APP_DIR / "data" / "processed" / "features_15_dim.csv"
MIN_SAMPLES, BAL_LO, BAL_HI, MAX_MB = 1500, 0.45, 0.55, 5.0
KEY_FEATURES = ["flow_duration", "tot_fwd_pkts", "syn_flag_cnt", "init_bwd_win_byts"]


def main() -> int:
    if not CSV.exists():
        print(f"[FAILED] Không thấy {CSV}. Chạy scripts/prepare_dataset.py trước.")
        return 1
    df = pd.read_csv(CSV)
    results = []

    print(f"Dataset Shape: {df.shape}")
    schema_ok = list(df.columns) == [*FEATURE_NAMES_15, "label"]
    results.append(("Schema 15 đặc trưng + label", schema_ok))

    counts = df["label"].value_counts().sort_index()
    print("Label Distribution:")
    for k, v in counts.items():
        print(f"  {k} ({CLASS_LABELS[int(k)]}): {v}")
    ratio = counts.min() / len(df)
    results.append((f"Quy mô >= {MIN_SAMPLES} mẫu", len(df) >= MIN_SAMPLES))
    results.append((f"Cân bằng nhãn {BAL_LO:.0%}-{BAL_HI:.0%} (lớp nhỏ nhất {ratio:.1%})", BAL_LO <= ratio <= BAL_HI))

    nan_count = int(df.isna().sum().sum())
    inf_count = int(np.isinf(df.select_dtypes(include=np.number)).sum().sum())
    print(f"Total NaN: {nan_count}, Total Inf: {inf_count}")
    results.append(("NaN = 0 và Inf = 0", nan_count == 0 and inf_count == 0))

    size_mb = CSV.stat().st_size / 1e6
    print(f"File size: {size_mb:.2f} MB | Duplicate rows: {int(df.duplicated().sum())}")
    results.append((f"Dung lượng < {MAX_MB} MB", size_mb < MAX_MB))

    print("\nThống kê đặc trưng chính theo lớp (mean / median):")
    stats = df.groupby("label")[KEY_FEATURES].agg(["mean", "median"]).round(2)
    print(stats.to_string())

    print("\nKết quả:")
    for name, ok in results:
        print(f"  [{'PASSED' if ok else 'FAILED'}] {name}")
    return 0 if all(ok for _, ok in results) else 1


if __name__ == "__main__":
    sys.exit(main())
