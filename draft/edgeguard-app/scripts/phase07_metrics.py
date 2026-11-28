"""
Phase 07: chỉ số kèm khoảng tin cậy và hai mốc so sánh đơn giản cho đánh giá trên tập mở rộng.

  - `wilson_ci`: khoảng tin cậy Wilson 95% cho một tỷ lệ k/n (accuracy, recall, precision, tỷ lệ báo nhầm).
    F1 không phải tỷ lệ k/n nên chỉ báo giá trị điểm.
  - `metrics_ci`: các chỉ số của một mô hình từ nhãn dự đoán; `mcnemar_exact`: kiểm định cặp hai mô hình.
  - `load_raw_split`: tách train/test giống `int8_dataset.load_split` nhưng giữ giá trị thô 15 cột.
  - `fit_baselines`: cây quyết định sâu 3 (13 đặc trưng đã chuẩn hóa) và ngưỡng một đặc trưng
    `fwd_pkt_len_mean` (giá trị thô), cả hai CHỈ học trên phần train.
"""

import math
from pathlib import Path

import numpy as np
import pandas as pd

from int8_dataset import TEST_SIZE, preprocess
from src.config import FEATURE_NAMES_15, RANDOM_STATE

Z_95 = 1.959963984540054
THRESHOLD_FEATURE = "fwd_pkt_len_mean"
TREE_DEPTH = 3


def wilson_ci(k: int, n: int, z: float = Z_95) -> list:
    """Khoảng Wilson [thấp, cao] của k/n; `[None, None]` khi n = 0."""
    if n < 0 or not 0 <= k <= max(n, 0):
        raise ValueError(f"wilson_ci cần 0 <= k <= n, n >= 0 (nhận k={k}, n={n})")
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    # Ở k = 0 hoặc k = n, cận tương ứng đúng bằng 0 hoặc 1; phép tính số thực có thể lệch 1 ulp ra khỏi [0, 1].
    lo = 0.0 if k == 0 else max(0.0, center - half)
    hi = 1.0 if k == n else min(1.0, center + half)
    return [lo, hi]


def _rate(k: int, n: int) -> dict:
    return {"value": k / n if n else None, "k": int(k), "n": int(n), "ci95": wilson_ci(k, n)}


def metrics_ci(y: np.ndarray, pred: np.ndarray) -> dict:
    """Chỉ số cho lớp PortScan (nhãn 1) từ nhãn thật `y` và nhãn dự đoán `pred` (đều chỉ gồm 0 và 1)."""
    y, pred = np.asarray(y), np.asarray(pred)
    if y.shape != pred.shape or not (np.isin(y, (0, 1)).all() and np.isin(pred, (0, 1)).all()):
        raise ValueError("metrics_ci cần y và pred cùng kích thước, chỉ gồm nhãn 0/1 (không nhận xác suất)")
    tp = int(((pred == 1) & (y == 1)).sum())
    tn = int(((pred == 0) & (y == 0)).sum())
    fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum())
    return {
        "n": int(len(y)),
        "confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "accuracy": _rate(tp + tn, len(y)),
        "precision": _rate(tp, tp + fp),
        "recall": _rate(tp, tp + fn),
        "false_positive_rate": _rate(fp, fp + tn),
        # F1 = 2tp / (2tp + fp + fn); không xác định (None) khi không có PortScan thật lẫn dự đoán.
        "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None,
    }


def mcnemar_exact(y: np.ndarray, pred_a: np.ndarray, pred_b: np.ndarray) -> dict:
    """Kiểm định McNemar chính xác (nhị thức hai phía, p = 0.5) trên các mẫu hai mô hình phân loại khác nhau.

    Trả thêm `log10_p_value`, tính bằng logsumexp trên log xác suất từng điểm: khi lệch rất lớn, p nhỏ hơn số
    double nhỏ nhất (~5e-324) nên `p_value` bị làm tròn về 0.0 (cả `binom.logcdf` cũng ra -inf), còn log10 p vẫn đúng.
    """
    from scipy.special import logsumexp
    from scipy.stats import binom

    ok_a, ok_b = np.asarray(pred_a) == y, np.asarray(pred_b) == y
    only_a, only_b = int((ok_a & ~ok_b).sum()), int((~ok_a & ok_b).sum())
    n = only_a + only_b
    log_cdf = float(logsumexp(binom.logpmf(np.arange(min(only_a, only_b) + 1), n, 0.5))) if n else 0.0
    log_p = min(0.0, log_cdf + math.log(2.0)) if n else 0.0
    return {"only_a_correct": only_a, "only_b_correct": only_b,
            "p_value": math.exp(log_p), "log10_p_value": log_p / math.log(10.0)}


def load_raw(data_path: Path):
    """Toàn bộ 2,000 mẫu theo đúng thứ tự dòng trong CSV: `raw` (thô, 15 cột), `y`."""
    df = pd.read_csv(data_path)
    return df[FEATURE_NAMES_15].to_numpy(dtype=np.float64), df["label"].to_numpy(dtype=np.int64)


def load_raw_split(data_path: Path):
    """`raw_tr, raw_te, y_tr, y_te` (thô, 15 cột), cùng phép tách 80/20 phân tầng seed 42 với Phase 03/04."""
    from sklearn.model_selection import train_test_split

    raw, y = load_raw(data_path)
    return train_test_split(raw, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)


class ThresholdBaseline:
    """Gốc cây một tầng trên giá trị thô của một đặc trưng: luồng ở phía ngưỡng nào thì gán nhãn đa số phía đó."""

    def __init__(self, raw_tr: np.ndarray, y_tr: np.ndarray, feature: str = THRESHOLD_FEATURE):
        from sklearn.tree import DecisionTreeClassifier

        self.feature, self.col = feature, FEATURE_NAMES_15.index(feature)
        self.stump = DecisionTreeClassifier(max_depth=1, random_state=RANDOM_STATE)
        self.stump.fit(raw_tr[:, [self.col]], y_tr)
        self.threshold = float(self.stump.tree_.threshold[0])
        left = self.stump.tree_.children_left[0]
        self.label_at_or_below = int(np.argmax(self.stump.tree_.value[left]))

    def predict(self, raw: np.ndarray) -> np.ndarray:
        return self.stump.predict(np.asarray(raw)[:, [self.col]]).astype(np.int64)

    def rule(self) -> str:
        name = "PortScan" if self.label_at_or_below == 1 else "BENIGN"
        return f"{self.feature} <= {self.threshold:g} -> {name}"


def fit_baselines(raw_tr: np.ndarray, y_tr: np.ndarray) -> dict:
    """Hai mốc so sánh, chỉ học trên phần train; trả về {tên: (mô hình, hàm dự đoán từ giá trị thô 15 cột)}."""
    from sklearn.tree import DecisionTreeClassifier

    tree = DecisionTreeClassifier(max_depth=TREE_DEPTH, random_state=RANDOM_STATE).fit(preprocess(raw_tr), y_tr)
    stump = ThresholdBaseline(raw_tr, y_tr)
    return {
        "decision_tree_depth3": (tree, lambda raw: tree.predict(preprocess(raw)).astype(np.int64)),
        "threshold_fwd_pkt_len_mean": (stump, stump.predict),
    }


def plan_reference(raw_all: np.ndarray, y_all: np.ndarray, stump: ThresholdBaseline) -> dict:
    """Tái lập hai số trong plan Phase 07 (96.15%, 91.6%) để ghi rõ chúng đo trên toàn bộ 2,000 mẫu.

    `raw_all` phải theo thứ tự dòng của CSV: kiểm định chéo có xáo trộn nên đổi thứ tự dòng là đổi các fold.
    `stump` là ngưỡng đã học trên train; độ chính xác tính bằng chính luật của nó trên cả 2,000 mẫu.
    """
    from sklearn.model_selection import StratifiedKFold, cross_val_score
    from sklearn.tree import DecisionTreeClassifier

    cv = StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE)
    tree = DecisionTreeClassifier(max_depth=TREE_DEPTH, random_state=RANDOM_STATE)
    scores = cross_val_score(tree, preprocess(raw_all), y_all, cv=cv)
    return {
        "tree_depth3_5fold_cv_on_all_2000": {"mean": float(scores.mean()), "std": float(scores.std())},
        "threshold_accuracy_on_all_2000": float((stump.predict(raw_all) == y_all).mean()),
        "note": "Hai số trong plan tính trên toàn bộ 2,000 mẫu, không cùng tập với accuracy 98.50% của 1D-CNN "
                "(400 mẫu holdout); so sánh chính dùng holdout và tập mở rộng.",
    }
