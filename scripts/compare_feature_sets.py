"""
So sánh tập 15 đặc trưng và 13 đặc trưng (bỏ `syn_flag_cnt`, `ack_flag_cnt`) trên chính 1D-CNN của Phase 03.

Lý do: trong CIC-IDS2017, hai cờ này chỉ nhận 0 hoặc 1 và 100% luồng PortScan có SYN = 0, trong khi
`FlowExtractor` đếm mọi gói mang cờ (luồng TCP thật có SYN >= 1, ACK có thể lên hàng chục). Script đo
mức đánh đổi độ chính xác và độ bền khi cờ TCP của luồng PortScan giống quét `nmap -sS` thật.

Giữ nguyên quy trình của `train_baseline_fp32.py`: cùng hàm chuẩn hóa, cùng tách train/test 80/20 (seed 42),
CV 5 fold trên train, 150 epoch; thêm 5 seed huấn luyện (0 - 4) để ước lượng dao động trên tập test.

Chạy:
  python scripts/compare_feature_sets.py
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
sys.path.insert(0, str(APP_DIR / "scripts"))
from src.config import FEATURE_NAMES_15, RANDOM_STATE  # noqa: E402
import train_baseline_fp32 as T  # noqa: E402

FLAG_FEATURES = ("syn_flag_cnt", "ack_flag_cnt")
FEATURE_SETS = {
    "15": list(FEATURE_NAMES_15),
    "13": [f for f in FEATURE_NAMES_15 if f not in FLAG_FEATURES],
}
EXTRA_SEEDS = range(5)


def nmap_syn_scan_like(raw: np.ndarray, y: np.ndarray, features: list) -> np.ndarray:
    """Cờ PortScan theo cách FlowExtractor đếm khi gặp `nmap -sS`: 1 gói SYN, mỗi gói trả về RST/ACK mang ACK."""
    out = np.array(raw, dtype=np.float64, copy=True)
    attack = np.asarray(y) == 1
    out[attack, features.index("syn_flag_cnt")] = 1.0
    out[attack, features.index("ack_flag_cnt")] = out[attack, features.index("tot_bwd_pkts")]
    return out


def evaluate(features: list, df: pd.DataFrame, epochs: int) -> dict:
    from sklearn.model_selection import train_test_split

    raw = df[features].to_numpy(dtype=np.float64)
    y = df["label"].to_numpy(dtype=np.int64)
    raw_tr, raw_te, y_tr, y_te = train_test_split(
        raw, y, test_size=T.TEST_SIZE, stratify=y, random_state=RANDOM_STATE)
    x_tr, x_te = T.preprocess(raw_tr), T.preprocess(raw_te)

    cv = T.cross_validate(x_tr, y_tr, epochs)
    model, _ = T.train_model(x_tr, y_tr, epochs=epochs)
    stress = T.tcp_flag_stress(model, raw_te, y_te, features)
    if all(f in features for f in FLAG_FEATURES):
        x_nmap = T.preprocess(nmap_syn_scan_like(raw_te, y_te, features))
        stress.append({"scenario": "PortScan kiểu nmap -sS (SYN=1, ACK=tot_bwd_pkts)",
                       **T.scores(y_te, T.predict_proba(model, x_nmap).argmax(axis=1))})

    seeds = pd.DataFrame([
        T.scores(y_te, T.predict_proba(T.train_model(x_tr, y_tr, epochs=epochs, seed=s)[0], x_te).argmax(axis=1))
        for s in EXTRA_SEEDS])
    return {
        "features": features,
        "parameters": T.count_parameters(model),
        "cv_on_train": {m: {"mean": float(cv[m].mean()), "std": float(cv[m].std())} for m in ("accuracy", "f1")},
        "test_seed42": T.scores(y_te, T.predict_proba(model, x_te).argmax(axis=1)),
        "test_seeds_0_4": {m: {"mean": float(seeds[m].mean()), "std": float(seeds[m].std())}
                           for m in ("accuracy", "recall", "f1")},
        "tcp_flag_stress_test": stress,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--data", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--epochs", type=int, default=T.DEFAULT_EPOCHS)
    ap.add_argument("--out", default=str(APP_DIR / "reports" / "phase03_feature_set_comparison.json"))
    args = ap.parse_args()

    df = pd.read_csv(args.data)
    result = {"epochs": args.epochs, "seed": RANDOM_STATE}
    for name, features in FEATURE_SETS.items():
        r = evaluate(features, df, args.epochs)
        result[name] = r
        print(f"[{name} đặc trưng] {r['parameters']} tham số | CV acc {r['cv_on_train']['accuracy']['mean']:.4f} "
              f"± {r['cv_on_train']['accuracy']['std']:.4f} | test seed 42 acc {r['test_seed42']['accuracy']:.4f} | "
              f"5 seed acc {r['test_seeds_0_4']['accuracy']['mean']:.4f} ± {r['test_seeds_0_4']['accuracy']['std']:.4f}")
        for row in r["tcp_flag_stress_test"]:
            print(f"    {row['scenario']}: recall {row['recall']:.4f}, accuracy {row['accuracy']:.4f}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Đã lưu {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
