"""
Phase 03: huấn luyện 1D-CNN baseline FP32 và xuất mô hình ONNX.

Quy trình:
  - Đọc đủ 15 cột `FEATURE_NAMES_15` từ `data/processed/features_15_dim.csv` (giống đầu ra của FlowExtractor),
    mô hình chỉ nhận 13 cột `MODEL_FEATURE_NAMES` (bỏ `syn_flag_cnt`, `ack_flag_cnt`), xem `src/config.py`.
  - Chuẩn hóa bằng chính `FlowExtractor.normalize_vector` (log1p cho x >= 0, giá trị âm cắt về tối thiểu -1),
    nên dữ liệu lúc huấn luyện và lúc suy luận trên thiết bị đi qua cùng một hàm.
  - Tách train/test phân tầng 80/20 (seed 42) trước mọi bước học tham số. Tập test chỉ dùng một lần ở cuối.
  - Kiểm định chéo 5 fold phân tầng trên phần train để ước lượng độ ổn định.
  - Huấn luyện mô hình cuối trên toàn bộ phần train, đánh giá trên tập test.
  - Kiểm tra độ bền với cờ TCP (chuyển giao từ Phase 02): gán SYN = 1, rồi SYN = 1 và ACK = 1
    cho luồng PortScan trong tập test (sửa trên 15 cột, rồi mới lấy 13 cột đưa vào mô hình).
  - Xuất `models/edgeguard_fp32.onnx` (đầu vào `[batch, n_features]` float32, đầu ra xác suất `[batch, 2]`),
    kiểm tra bằng `onnx.checker`, so khớp đầu ra ONNX Runtime với PyTorch và đo độ trễ suy luận 1 luồng.

Chạy:
  python scripts/train_baseline_fp32.py
  python scripts/train_baseline_fp32.py --epochs 150 --out-model models/edgeguard_fp32.onnx
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
from src.config import CLASS_LABELS, FEATURE_NAMES_15, MODEL_FEATURE_NAMES, RANDOM_STATE  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

import torch  # noqa: E402
from torch import nn  # noqa: E402

TEST_SIZE = 0.2
N_FOLDS = 5
BATCH_SIZE = 64
LEARNING_RATE = 1e-3
DEFAULT_EPOCHS = 150
FLAG_SCENARIOS = {
    "CIC gốc (PortScan SYN=0, ACK=0)": {},
    "PortScan SYN=1": {"syn_flag_cnt": 1.0},
    "PortScan SYN=1, ACK=1": {"syn_flag_cnt": 1.0, "ack_flag_cnt": 1.0},
}


def set_seed(seed: int = RANDOM_STATE) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)


def preprocess(raw: np.ndarray) -> np.ndarray:
    """Dùng đúng hàm chuẩn hóa của FlowExtractor để tránh lệch giữa huấn luyện và suy luận."""
    return FlowExtractor.normalize_vector(np.asarray(raw, dtype=np.float32))


class EdgeCNN(nn.Module):
    """1D-CNN tinh gọn: coi vector đặc trưng là chuỗi 1 kênh độ dài n_features."""

    def __init__(self, n_features: int = len(MODEL_FEATURE_NAMES), channels: int = 16, hidden: int = 32):
        super().__init__()
        self.n_features = n_features
        self.features = nn.Sequential(
            nn.Conv1d(1, channels, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv1d(channels, channels, kernel_size=3, padding=1),
            nn.ReLU(),
        )
        self.head = nn.Sequential(
            nn.Flatten(),
            nn.Linear(channels * n_features, hidden),
            nn.ReLU(),
            nn.Linear(hidden, len(CLASS_LABELS)),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.features(x.unsqueeze(1)))


class ProbabilityModel(nn.Module):
    """Bọc EdgeCNN để mô hình ONNX trả xác suất 2 lớp thay vì logits."""

    def __init__(self, model: EdgeCNN):
        super().__init__()
        self.model = model

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.softmax(self.model(x), dim=1)


def count_parameters(model: nn.Module) -> int:
    return int(sum(p.numel() for p in model.parameters()))


def train_model(x: np.ndarray, y: np.ndarray, epochs: int = DEFAULT_EPOCHS, seed: int = RANDOM_STATE):
    """Huấn luyện số epoch cố định (không dùng tập test để dừng sớm). Trả về mô hình và loss từng epoch."""
    set_seed(seed)
    model = EdgeCNN(n_features=x.shape[1])
    opt = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_fn = nn.CrossEntropyLoss()
    xt = torch.from_numpy(np.asarray(x, dtype=np.float32))
    yt = torch.from_numpy(np.asarray(y, dtype=np.int64))
    gen = torch.Generator().manual_seed(seed)
    history = []
    model.train()
    for _ in range(epochs):
        order = torch.randperm(len(xt), generator=gen)
        total = 0.0
        for start in range(0, len(xt), BATCH_SIZE):
            idx = order[start:start + BATCH_SIZE]
            opt.zero_grad()
            loss = loss_fn(model(xt[idx]), yt[idx])
            loss.backward()
            opt.step()
            total += loss.item() * len(idx)
        history.append(total / len(xt))
    model.eval()
    return model, history


def predict_proba(model: EdgeCNN, x: np.ndarray) -> np.ndarray:
    with torch.no_grad():
        return torch.softmax(model(torch.from_numpy(np.asarray(x, dtype=np.float32))), dim=1).numpy()


def scores(y_true, y_pred) -> dict:
    from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
    }


def cross_validate(x: np.ndarray, y: np.ndarray, epochs: int) -> pd.DataFrame:
    from sklearn.model_selection import StratifiedKFold

    skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=RANDOM_STATE)
    rows = []
    for fold, (tr, va) in enumerate(skf.split(x, y)):
        model, _ = train_model(x[tr], y[tr], epochs=epochs)
        rows.append({"fold": fold, **scores(y[va], predict_proba(model, x[va]).argmax(axis=1))})
    return pd.DataFrame(rows)


def apply_flag_scenario(raw: np.ndarray, y: np.ndarray, features: list, overrides: dict) -> np.ndarray:
    """Gán giá trị cờ TCP cho các luồng PortScan (nhãn 1), giữ nguyên luồng BENIGN và các đặc trưng khác."""
    out = np.array(raw, dtype=np.float64, copy=True)
    attack = np.asarray(y) == 1
    for name, value in overrides.items():
        if name in features:
            out[attack, features.index(name)] = value
    return out


def tcp_flag_stress(model: EdgeCNN, raw_test: np.ndarray, y_test: np.ndarray, features: list,
                    model_features: list = None) -> list:
    """`raw_test` có cột theo `features`; mô hình nhận các cột `model_features` (mặc định bằng `features`)."""
    model_features = list(features) if model_features is None else list(model_features)
    idx = [features.index(f) for f in model_features]
    rows = []
    for scenario, overrides in FLAG_SCENARIOS.items():
        if overrides and not all(f in features for f in overrides):
            continue
        x = preprocess(apply_flag_scenario(raw_test, y_test, features, overrides)[:, idx])
        rows.append({"scenario": scenario, **scores(y_test, predict_proba(model, x).argmax(axis=1))})
    return rows


def export_onnx(model: EdgeCNN, path: Path, n_features: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    wrapper = ProbabilityModel(model).eval()
    dummy = torch.zeros(1, n_features, dtype=torch.float32)
    torch.onnx.export(
        wrapper, (dummy,), str(path),
        input_names=["flow_features"], output_names=["probabilities"],
        dynamic_axes={"flow_features": {0: "batch"}, "probabilities": {0: "batch"}},
        opset_version=17, dynamo=False,
    )


def verify_onnx(path: Path, x: np.ndarray, torch_proba: np.ndarray, n_latency_runs: int = 1000) -> dict:
    import onnx
    import onnxruntime as ort

    onnx.checker.check_model(onnx.load(str(path)))
    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    ort_proba = sess.run(None, {"flow_features": x.astype(np.float32)})[0]
    one = x[:1].astype(np.float32)
    for _ in range(50):
        sess.run(None, {"flow_features": one})
    start = time.perf_counter()
    for _ in range(n_latency_runs):
        sess.run(None, {"flow_features": one})
    latency_ms = (time.perf_counter() - start) * 1000.0 / n_latency_runs
    return {
        "onnx_checker": "passed",
        "max_abs_diff_vs_torch": float(np.max(np.abs(ort_proba - torch_proba))),
        "ort_predictions": ort_proba.argmax(axis=1),
        "latency_ms_per_flow_batch1": float(latency_ms),
        "model_size_kb": round(path.stat().st_size / 1024.0, 2),
    }


def main() -> int:
    from sklearn.model_selection import train_test_split

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--data", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS)
    ap.add_argument("--out-model", default=str(APP_DIR / "models" / "edgeguard_fp32.onnx"))
    ap.add_argument("--out-metrics", default=str(APP_DIR / "reports" / "phase03_baseline_fp32_metrics.json"))
    args = ap.parse_args()

    extracted = list(FEATURE_NAMES_15)
    features = list(MODEL_FEATURE_NAMES)
    idx = [extracted.index(f) for f in features]
    df = pd.read_csv(args.data)
    missing = [f for f in extracted if f not in df.columns]
    if missing:
        raise SystemExit(f"[ERROR] {args.data} thiếu cột {missing}; cần tạo lại dữ liệu theo FEATURE_NAMES_15")
    raw = df[extracted].to_numpy(dtype=np.float64)
    y = df["label"].to_numpy(dtype=np.int64)

    raw_tr, raw_te, y_tr, y_te = train_test_split(
        raw, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)
    x_tr, x_te = preprocess(raw_tr[:, idx]), preprocess(raw_te[:, idx])
    print(f"[1] Dữ liệu: {len(df)} mẫu, mô hình dùng {len(features)}/{len(extracted)} đặc trưng | "
          f"train {len(y_tr)} / test {len(y_te)}")

    cv = cross_validate(x_tr, y_tr, args.epochs)
    cv_summary = {m: {"mean": float(cv[m].mean()), "std": float(cv[m].std())}
                  for m in ("accuracy", "precision", "recall", "f1")}
    print(f"[2] CV {N_FOLDS} fold trên train: accuracy {cv_summary['accuracy']['mean']:.4f} "
          f"± {cv_summary['accuracy']['std']:.4f}, F1 {cv_summary['f1']['mean']:.4f} ± {cv_summary['f1']['std']:.4f}")

    model, history = train_model(x_tr, y_tr, epochs=args.epochs)
    proba_te = predict_proba(model, x_te)
    test_scores = scores(y_te, proba_te.argmax(axis=1))
    print(f"[3] Test (chạm 1 lần): accuracy {test_scores['accuracy']:.4f}, F1 {test_scores['f1']:.4f}, "
          f"loss epoch 1 -> cuối: {history[0]:.4f} -> {history[-1]:.4f}")

    stress = tcp_flag_stress(model, raw_te, y_te, extracted, features)
    for row in stress:
        print(f"    Cờ TCP | {row['scenario']}: recall {row['recall']:.4f}, accuracy {row['accuracy']:.4f}")

    out_model = Path(args.out_model)
    export_onnx(model, out_model, len(features))
    check = verify_onnx(out_model, x_te, proba_te)
    ort_scores = scores(y_te, check.pop("ort_predictions"))
    print(f"[4] ONNX {out_model.name}: {check['model_size_kb']} KB, checker passed, "
          f"lệch tối đa so với PyTorch {check['max_abs_diff_vs_torch']:.2e}, "
          f"accuracy ONNX Runtime {ort_scores['accuracy']:.4f}, "
          f"độ trễ {check['latency_ms_per_flow_batch1']:.4f} ms/luồng")

    metrics = {
        "features": features,
        "extracted_features": extracted,
        "n_samples": int(len(df)), "n_train": int(len(y_tr)), "n_test": int(len(y_te)),
        "model": {"name": "EdgeCNN", "parameters": count_parameters(model),
                  "epochs": args.epochs, "batch_size": BATCH_SIZE, "learning_rate": LEARNING_RATE},
        "cv_on_train": cv_summary,
        "test": test_scores,
        "test_onnxruntime": ort_scores,
        "tcp_flag_stress_test": stress,
        "loss_history_every_10_epochs": [round(v, 6) for v in history[::10]] + [round(history[-1], 6)],
        "onnx": check,
        "seed": RANDOM_STATE,
    }
    out_metrics = Path(args.out_metrics)
    out_metrics.parent.mkdir(parents=True, exist_ok=True)
    out_metrics.write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[5] Đã lưu {out_metrics.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
