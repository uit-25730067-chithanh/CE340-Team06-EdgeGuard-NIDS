"""Shared helper utilities for EdgeGuard NIDS ONNX inference verification.

Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 03 (Baseline Model Training FP32 & Inference Verification)
"""

import csv
import subprocess
import sys
from pathlib import Path

import numpy as np

from src.config import CLASS_LABELS, FEATURE_NAMES_15, RANDOM_STATE


def assert_valid_probabilities(output: np.ndarray, expected_batch: int) -> None:
    """Checks batch probability shape, finiteness, bounds [0, 1], and Softmax unit sum."""
    assert output.shape == (expected_batch, len(CLASS_LABELS))
    assert np.all(np.isfinite(output)), "Đầu ra suy luận chứa NaN hoặc Inf!"
    assert np.all((output >= 0.0) & (output <= 1.0))
    np.testing.assert_allclose(np.sum(output, axis=1), 1.0, rtol=1e-5)


def load_cicids_holdout(path: Path) -> tuple[np.ndarray, np.ndarray]:
    """Loads features_15_dim.csv via stdlib csv and returns the stratified 20% holdout split.

    Returns all 15 extracted columns (FEATURE_NAMES_15); callers select MODEL_FEATURE_INDICES for the model.
    """
    with open(path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    raw = np.array([[float(r[col]) for col in FEATURE_NAMES_15] for r in rows], dtype=np.float64)
    labels = np.array([int(float(r["label"])) for r in rows], dtype=np.int64)

    rng = np.random.RandomState(RANDOM_STATE)
    tr_parts, te_parts = [], []
    for cls in sorted(CLASS_LABELS):
        cls_idx = np.flatnonzero(labels == cls)
        n_tr = round(len(cls_idx) * 0.8)
        perm = rng.permutation(len(cls_idx))
        tr_parts.append(cls_idx[perm[:n_tr]])
        te_parts.append(cls_idx[perm[n_tr:]])
    _ = rng.permutation(np.concatenate(tr_parts))
    te_idx = rng.permutation(np.concatenate(te_parts))
    return raw[te_idx], labels[te_idx]


def measure_ort_native_rss_delta_mb(model_path: Path, n_features: int) -> float:
    """Measures isolated native C++ RSS delta (MB) of ORT InferenceSession plus dynamic batching."""
    probe = (
        "import os, psutil, gc, numpy as np, onnxruntime as ort; "
        f"_ = np.zeros((16, {n_features}), dtype=np.float32); gc.collect(); "
        "p = psutil.Process(os.getpid()); r0 = p.memory_info().rss; "
        "o = ort.SessionOptions(); o.intra_op_num_threads = 1; "
        "o.inter_op_num_threads = 1; o.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL; "
        f"s = ort.InferenceSession({str(model_path)!r}, sess_options=o, providers=['CPUExecutionProvider']); "
        f"[s.run(None, {{'flow_features': np.zeros((b, {n_features}), dtype=np.float32)}}) for b in (1, 4, 16)]; "
        "print(max(0.0, (p.memory_info().rss - r0) / (1024 * 1024)))"
    )
    res = subprocess.run([sys.executable, "-c", probe], capture_output=True, text=True, check=True)
    return float(res.stdout.strip().splitlines()[-1])
