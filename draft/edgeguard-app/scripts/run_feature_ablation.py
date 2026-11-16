"""
Phase 02 - Ablation chọn lọc đặc trưng trên CIC-IDS2017 Friday PortScan.

So sánh các tập đặc trưng trên cùng 2,000 luồng của Phase 01:
  - Full-78D: toàn bộ 78 cột số của CICFlowMeter
  - Edge-15D: 15 đặc trưng trong src/config.py
  - Edge-14D-noSYN: bỏ syn_flag_cnt
  - Edge-13D-noFlags: bỏ syn_flag_cnt và ack_flag_cnt
  - Minimal-4D: 4 đặc trưng quan trọng nhất trong 15-D (chọn bên trong từng fold)

Quy trình chống rò rỉ dữ liệu:
  - Tách train/test (holdout 80/20 và 5-fold phân tầng) TRƯỚC mọi bước có học tham số.
  - log1p là biến đổi không có tham số, áp dụng giống normalize_vector của FlowExtractor
    (x >= 0 -> log1p(x), giữ -1 như init_bwd_win_byts = -1, giá trị < -1 cắt về -1).
  - Độ quan trọng đặc trưng và việc chọn Minimal-4D chỉ tính trên phần train.

Kiểm tra riêng cờ TCP: trên CIC-IDS2017, 100% luồng PortScan có SYN = 0 và ACK = 0. Với
luồng quét SYN thật (nmap -sS), gói đầu luôn mang SYN, và cổng đóng trả về RST-ACK, nên khi
FlowExtractor tự đếm cờ thì SYN >= 1 và thường ACK >= 1. Script gán các giá trị này cho luồng
PortScan trong tập test và đo recall để xem mô hình có phụ thuộc vào đặc điểm của CIC hay không.

Cách chạy (từ thư mục draft/edgeguard-app):
    python scripts/run_feature_ablation.py --src <Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv>

Đầu ra:
    reports/ablation_study_feature_selection.csv
    reports/feature_importance_full78.csv
    reports/ablation_tcp_flag_stress_test.csv
    reports/figures/feature_importance_top15.png
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
sys.path.insert(0, str(APP_DIR / "scripts"))
from prepare_dataset import COLUMN_MAP, LABEL_TO_INT, PER_CLASS  # noqa: E402
from src.config import FEATURE_NAMES_15, RANDOM_STATE  # noqa: E402
from src.features.flow_extractor import NEGATIVE_FLOOR  # noqa: E402

N_FOLDS = 5
TEST_SIZE = 0.2
MINIMAL_K = 4
FLAG_FEATURES = ["syn_flag_cnt", "ack_flag_cnt"]
CIC_TO_EDGE = COLUMN_MAP
EDGE_TO_CIC = {v: k for k, v in COLUMN_MAP.items()}


def edge_log1p(values: np.ndarray) -> np.ndarray:
    """Cùng quy tắc với FlowExtractor.normalize_vector: log1p cho x >= 0, giá trị âm cắt về tối thiểu -1."""
    arr = np.nan_to_num(np.array(values, dtype=np.float64, copy=True), nan=0.0, posinf=0.0, neginf=NEGATIVE_FLOOR)
    mask = arr >= 0.0
    arr[mask] = np.log1p(arr[mask])
    return np.maximum(arr, NEGATIVE_FLOOR)


def feature_sets(all_cols: list) -> dict:
    """Các tập đặc trưng cố định (Minimal-4D được chọn động trong từng fold)."""
    edge15 = [EDGE_TO_CIC[f] for f in FEATURE_NAMES_15]
    no_syn = [c for c in edge15 if CIC_TO_EDGE[c] != "syn_flag_cnt"]
    no_flags = [c for c in edge15 if CIC_TO_EDGE[c] not in FLAG_FEATURES]
    return {
        "Full-78D": list(all_cols),
        "Edge-15D": edge15,
        "Edge-14D-noSYN": no_syn,
        "Edge-13D-noFlags": no_flags,
    }


def load_phase01_rows(src: Path) -> pd.DataFrame:
    """Tái tạo đúng 2,000 dòng của Phase 01 nhưng giữ toàn bộ cột gốc."""
    df = pd.read_csv(src, encoding="utf-8", encoding_errors="replace", low_memory=False)
    df.columns = [c.strip() for c in df.columns]
    df["Label"] = df["Label"].str.strip()
    df = df[df["Label"].isin(LABEL_TO_INT)].copy()
    cic15 = list(COLUMN_MAP)
    df[cic15] = df[cic15].apply(pd.to_numeric, errors="coerce")
    bad = df[cic15].isna().any(axis=1) | np.isinf(df[cic15]).any(axis=1)
    df = df[~bad]
    df = df[~df[[*cic15, "Label"]].duplicated()]
    sampled = (
        df.groupby("Label", group_keys=False)
        .sample(n=PER_CLASS, random_state=RANDOM_STATE)
        .sample(frac=1.0, random_state=RANDOM_STATE)
        .reset_index(drop=True)
    )
    sampled["label"] = sampled.pop("Label").map(LABEL_TO_INT).astype("int64")
    return sampled


def check_matches_phase01(sampled: pd.DataFrame, processed_csv: Path) -> None:
    ref = pd.read_csv(processed_csv)
    mine = sampled[list(COLUMN_MAP)].rename(columns=COLUMN_MAP)
    same = np.allclose(mine[FEATURE_NAMES_15].to_numpy(float), ref[FEATURE_NAMES_15].to_numpy(float))
    same = same and (sampled["label"].to_numpy() == ref["label"].to_numpy()).all()
    if not same:
        raise SystemExit("[ERROR] 2,000 dòng tái tạo không khớp features_15_dim.csv của Phase 01")


def make_models() -> dict:
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.neural_network import MLPClassifier

    return {
        "RandomForest": lambda: RandomForestClassifier(
            n_estimators=200, random_state=RANDOM_STATE, n_jobs=-1
        ),
        "MLP-32-16": lambda: MLPClassifier(
            hidden_layer_sizes=(32, 16), max_iter=1000, random_state=RANDOM_STATE
        ),
    }


def top_k_by_rf(x_train: np.ndarray, y_train: np.ndarray, cols: list, k: int) -> list:
    from sklearn.ensemble import RandomForestClassifier

    rf = RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE, n_jobs=-1)
    rf.fit(x_train, y_train)
    order = np.argsort(rf.feature_importances_)[::-1][:k]
    return [cols[i] for i in order]


def scores(y_true, y_pred) -> dict:
    from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
    }


def run_cv(data: pd.DataFrame, sets: dict) -> pd.DataFrame:
    from sklearn.model_selection import StratifiedKFold

    y = data["label"].to_numpy()
    edge15 = sets["Edge-15D"]
    skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=RANDOM_STATE)
    models = make_models()
    rows = []
    chosen_minimal = []
    for fold, (tr, te) in enumerate(skf.split(data, y)):
        x15_tr = edge_log1p(data.iloc[tr][edge15].to_numpy())
        minimal = top_k_by_rf(x15_tr, y[tr], edge15, MINIMAL_K)
        chosen_minimal.append(minimal)
        fold_sets = {**sets, f"Minimal-{MINIMAL_K}D": minimal}
        for name, cols in fold_sets.items():
            x = edge_log1p(data[cols].to_numpy())
            for mname, factory in models.items():
                model = factory()
                model.fit(x[tr], y[tr])
                rows.append({"config": name, "model": mname, "fold": fold,
                             "n_features": len(cols), **scores(y[te], model.predict(x[te]))})
    per_fold = pd.DataFrame(rows)
    summary = (
        per_fold.groupby(["config", "model", "n_features"], sort=False)[["accuracy", "precision", "recall", "f1"]]
        .agg(["mean", "std"])
    )
    summary.columns = [f"{m}_{s}" for m, s in summary.columns]
    summary = summary.reset_index()
    minimal_desc = "; ".join(
        f"fold{i}: " + ", ".join(CIC_TO_EDGE[c] for c in cols) for i, cols in enumerate(chosen_minimal)
    )
    summary["notes"] = np.where(summary["config"].str.startswith("Minimal"), minimal_desc, "")
    return summary


def holdout_analysis(data: pd.DataFrame, sets: dict, fig_path: Path):
    """Độ quan trọng 78-D (chỉ trên train) và kiểm tra syn_flag_cnt trên tập test."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split

    y = data["label"].to_numpy()
    idx_tr, idx_te = train_test_split(
        np.arange(len(data)), test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE
    )
    full = sets["Full-78D"]
    rf = RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE, n_jobs=-1)
    rf.fit(edge_log1p(data.iloc[idx_tr][full].to_numpy()), y[idx_tr])
    edge15 = set(sets["Edge-15D"])
    importance = (
        pd.DataFrame({"feature": full, "importance": rf.feature_importances_})
        .sort_values("importance", ascending=False)
        .reset_index(drop=True)
    )
    importance["rank"] = np.arange(1, len(importance) + 1)
    importance["in_edge15"] = importance["feature"].isin(edge15)
    plot_top15(importance.head(15), fig_path)

    syn_col, ack_col = EDGE_TO_CIC["syn_flag_cnt"], EDGE_TO_CIC["ack_flag_cnt"]
    test = data.iloc[idx_te].copy()
    is_scan = test["label"] == 1
    syn1 = test.copy()
    syn1.loc[is_scan, syn_col] = 1
    syn1_ack1 = syn1.copy()
    syn1_ack1.loc[is_scan, ack_col] = 1
    scenarios = (
        ("CIC gốc (PortScan SYN=0, ACK=0)", test),
        ("PortScan SYN=1", syn1),
        ("PortScan SYN=1, ACK=1", syn1_ack1),
    )
    rows = []
    for name in ("Edge-15D", "Edge-14D-noSYN", "Edge-13D-noFlags"):
        cols = sets[name]
        for mname, factory in make_models().items():
            model = factory()
            model.fit(edge_log1p(data.iloc[idx_tr][cols].to_numpy()), y[idx_tr])
            for scenario, frame in scenarios:
                pred = model.predict(edge_log1p(frame[cols].to_numpy()))
                rows.append({"config": name, "model": mname, "scenario": scenario,
                             "n_test": len(frame), **scores(frame["label"].to_numpy(), pred)})
    return importance, pd.DataFrame(rows), len(idx_tr), len(idx_te)


def plot_top15(top: pd.DataFrame, fig_path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    top = top.iloc[::-1]
    colors = ["#1F3864" if e else "#BFBFBF" for e in top["in_edge15"]]
    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    ax.barh(top["feature"], top["importance"], color=colors, edgecolor="#000000", linewidth=0.4)
    ax.set_xlabel("Độ quan trọng Random Forest (giảm Gini trung bình)", color="#000000")
    ax.set_title("Top 15 / 78 đặc trưng CIC-IDS2017 (train 80%, Friday PortScan)", color="#000000", fontsize=11)
    ax.tick_params(colors="#000000", labelsize=8)
    from matplotlib.patches import Patch

    ax.legend(handles=[Patch(color="#1F3864", label="Thuộc tập Edge-15D"),
                       Patch(color="#BFBFBF", label="Không thuộc Edge-15D")],
              loc="lower right", fontsize=8, frameon=False)
    for spine in ax.spines.values():
        spine.set_color("#000000")
    fig.tight_layout()
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)


def make_mock_data(n_samples: int = 40) -> pd.DataFrame:
    """Tạo dữ liệu synthetic giả lập đủ các cột COLUMN_MAP để test pipeline mà không cần CSV gốc."""
    cols = list(COLUMN_MAP) + ["Extra A", "Extra B"]
    rng = np.random.default_rng(RANDOM_STATE)
    values = rng.uniform(0, 100, size=(n_samples, len(cols)))
    df = pd.DataFrame(values, columns=cols)
    df["label"] = np.array([0] * (n_samples // 2) + [1] * (n_samples // 2), dtype="int64")
    return df


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--src", help="CSV Friday-WorkingHours-Afternoon-PortScan")
    ap.add_argument("--mock", action="store_true", help="Chạy chế độ mock nhanh với dữ liệu synthetic (không cần CSV gốc)")
    ap.add_argument("--processed", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--reports", default=str(APP_DIR / "reports"))
    args = ap.parse_args()
    reports = Path(args.reports)
    reports.mkdir(parents=True, exist_ok=True)

    if args.mock:
        print("[0] Chế độ mock: sinh 40 mẫu synthetic giả lập để kiểm thử pipeline...")
        data = make_mock_data(40)
    else:
        if not args.src:
            ap.error("Cần truyền --src <đường dẫn file CSV> hoặc sử dụng cờ --mock để kiểm thử nhanh")
        data = load_phase01_rows(Path(args.src))
        check_matches_phase01(data, Path(args.processed))

    all_cols = [c for c in data.columns if c != "label"]
    nonfinite = int((~np.isfinite(data[all_cols].to_numpy(float))).sum())
    print(f"[1] Tái tạo {len(data):,} dòng Phase 01, khớp features_15_dim.csv | {len(all_cols)} cột số")
    print(f"    Giá trị NaN/Inf ở các cột ngoài 15-D (log1p sẽ đưa về 0): {nonfinite}")

    sets = feature_sets(all_cols)
    summary = run_cv(data, sets)
    summary.to_csv(reports / "ablation_study_feature_selection.csv", index=False, float_format="%.4f")
    print(f"[2] {N_FOLDS}-fold CV phân tầng (seed {RANDOM_STATE}):")
    for _, r in summary.iterrows():
        print(f"    {r['config']:<18} {r['model']:<12} n={r['n_features']:<3} "
              f"F1 {r['f1_mean']:.4f} ± {r['f1_std']:.4f} | recall {r['recall_mean']:.4f}")
    print(f"    Minimal-{MINIMAL_K}D theo fold: {summary['notes'].iloc[-1]}")

    fig_path = reports / "figures" / "feature_importance_top15.png"
    importance, stress, n_tr, n_te = holdout_analysis(data, sets, fig_path)
    importance.to_csv(reports / "feature_importance_full78.csv", index=False, float_format="%.6f")
    stress.to_csv(reports / "ablation_tcp_flag_stress_test.csv", index=False, float_format="%.4f")
    overlap = int(importance.head(15)["in_edge15"].sum())
    print(f"[3] Holdout {n_tr}/{n_te}: top-15 RF trên 78-D trùng {overlap}/15 với Edge-15D")
    for _, r in importance.head(15).iterrows():
        mark = "*" if r["in_edge15"] else " "
        print(f"    {r['rank']:>2}. {mark} {r['feature']:<28} {r['importance']:.4f}")
    print("[4] Kiểm tra cờ TCP trên tập test:")
    for _, r in stress.iterrows():
        print(f"    {r['config']:<18} {r['model']:<12} {r['scenario']:<32} "
              f"recall {r['recall']:.4f} | F1 {r['f1']:.4f}")
    try:
        display_path = fig_path.relative_to(APP_DIR)
    except ValueError:
        display_path = fig_path
    print(f"[5] Đã ghi {display_path} và 3 file CSV trong {reports}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
