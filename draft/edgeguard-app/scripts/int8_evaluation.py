"""
Phase 04: chỉ số, tiêu chí nghiệm thu và đánh giá các phương án INT8 so với FP32.

  - `metrics`: accuracy, precision, recall, F1, tỷ lệ báo nhầm, confusion matrix, độ đồng thuận nhãn với FP32.
  - `batch_sensitivity`: recall và báo nhầm ở batch 64 và 4096 so với batch 1. Lượng tử hóa động tính scale
    kích hoạt theo từng batch, nên một luồng có giá trị cực lớn làm sai scale của cả batch.
  - `gate_check`: so một phương án với ngưỡng `GATES`; `evaluate_candidates`: chạy toàn bộ đánh giá.
"""

from pathlib import Path

import numpy as np

from int8_dataset import outlier_mask
from int8_runtime import interleaved_latency, make_session, model_info, predict, weight_bytes

# Ngưỡng nghiệm thu (plans/edgeguard-nids-full-submit/phase-04-int8-quantization-and-onnx-export.md, mục 6).
# Suy giảm tính theo điểm phần trăm tuyệt đối so với FP32.
GATES = {
    "min_weight_compression": 3.0,
    "max_holdout_accuracy_drop": 0.010,
    "max_holdout_f1_drop": 0.010,
    "max_extended_recall_drop": 0.010,
    "max_extended_fpr_increase": 0.005,
    "min_label_agreement": 0.980,
    "max_median_latency_ms": 1.5,
    "max_batch_recall_shift": 0.010,
    "max_batch_fpr_shift": 0.005,
}
BATCH_SIZES_CHECKED = (64, 4096)


def metrics(y: np.ndarray, proba: np.ndarray, ref_proba: np.ndarray = None) -> dict:
    pred = proba.argmax(axis=1)
    tp = int(((pred == 1) & (y == 1)).sum())
    tn = int(((pred == 0) & (y == 0)).sum())
    fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum())
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    out = {
        "n": int(len(y)),
        "accuracy": (tp + tn) / len(y),
        "precision": precision,
        "recall": recall,
        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
        "false_positive_rate": fp / (fp + tn) if fp + tn else 0.0,
        "confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "distinct_attack_probabilities": int(len(np.unique(proba[:, 1]))),
    }
    if ref_proba is not None:
        out["label_agreement_vs_fp32"] = float((pred == ref_proba.argmax(axis=1)).mean())
        out["max_abs_proba_diff_vs_fp32"] = float(np.max(np.abs(proba - ref_proba)))
    return out


def batch_sensitivity(sess, x: np.ndarray, y: np.ndarray, ref: dict) -> dict:
    """Recall và báo nhầm ở các batch lớn, kèm độ lệch so với batch 1 (`ref`)."""
    out = {}
    for bs in BATCH_SIZES_CHECKED:
        m = metrics(y, predict(sess, x, chunk=bs))
        out[str(bs)] = {"recall": m["recall"], "false_positive_rate": m["false_positive_rate"],
                        "recall_shift": abs(m["recall"] - ref["recall"]),
                        "fpr_shift": abs(m["false_positive_rate"] - ref["false_positive_rate"])}
    return out


def gate_check(c: dict, base: dict) -> dict:
    g = {
        "weight_compression": c["model"]["weight_compression_vs_fp32"] >= GATES["min_weight_compression"],
        "holdout_accuracy_drop": base["holdout"]["accuracy"] - c["holdout"]["accuracy"] < GATES["max_holdout_accuracy_drop"],
        "holdout_f1_drop": base["holdout"]["f1"] - c["holdout"]["f1"] < GATES["max_holdout_f1_drop"],
        "holdout_label_agreement": c["holdout"]["label_agreement_vs_fp32"] > GATES["min_label_agreement"],
        "median_latency": c["latency"]["median_ms"] < GATES["max_median_latency_ms"],
    }
    if c.get("extended") and base.get("extended"):
        g["extended_recall_drop"] = base["extended"]["recall"] - c["extended"]["recall"] < GATES["max_extended_recall_drop"]
        g["extended_fpr_increase"] = (c["extended"]["false_positive_rate"] - base["extended"]["false_positive_rate"]
                                      < GATES["max_extended_fpr_increase"])
        g["extended_label_agreement"] = c["extended"]["label_agreement_vs_fp32"] > GATES["min_label_agreement"]
    if c.get("batch_sensitivity"):
        g["batch_invariance"] = all(
            b["recall_shift"] < GATES["max_batch_recall_shift"] and b["fpr_shift"] < GATES["max_batch_fpr_shift"]
            for b in c["batch_sensitivity"].values())
    return g


def evaluate_candidates(paths: dict, x_te, y_te, x_ext=None, y_ext=None, latency_runs: int = 5000) -> dict:
    """`paths` gồm "fp32" và các phương án; trả về số đo, tiêu chí và kết quả đạt/không đạt của từng mô hình."""
    fp32_path = Path(paths["fp32"])
    fp32_sess = make_session(fp32_path)
    base_te = predict(fp32_sess, x_te)
    base_ext = predict(fp32_sess, x_ext) if x_ext is not None else None
    latency = interleaved_latency(paths, x_te, latency_runs)
    fp32_weights = weight_bytes(fp32_path)

    results = {}
    for name, path in paths.items():
        sess = make_session(path)
        info = model_info(Path(path))
        info["weight_compression_vs_fp32"] = fp32_weights / info["weight_bytes"]
        info["file_compression_vs_fp32"] = fp32_path.stat().st_size / info["file_bytes"]
        r = {"model": info, "latency": latency[name],
             "holdout": metrics(y_te, predict(sess, x_te), None if name == "fp32" else base_te)}
        if x_ext is not None:
            r["extended"] = metrics(y_ext, predict(sess, x_ext), None if name == "fp32" else base_ext)
        x_b, y_b = (x_ext, y_ext) if x_ext is not None else (x_te, y_te)
        r["batch_sensitivity"] = batch_sensitivity(sess, x_b, y_b, r.get("extended", r["holdout"]))
        clean = ~outlier_mask(x_b)
        if not clean.all():
            r["batch_sensitivity_without_negative_outliers"] = batch_sensitivity(
                sess, x_b[clean], y_b[clean], metrics(y_b[clean], predict(sess, x_b[clean])))
        results[name] = r
    for name in results:
        if name != "fp32":
            results[name]["gates"] = gate_check(results[name], results["fp32"])
            results[name]["passes_all_gates"] = all(results[name]["gates"].values())
    return results
