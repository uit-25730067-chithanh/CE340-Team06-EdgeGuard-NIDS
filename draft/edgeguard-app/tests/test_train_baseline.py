"""Unit test cho scripts/train_baseline_fp32.py (Phase 03), chạy trên dữ liệu tổng hợp, không cần CSV gốc."""

import sys
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch", reason="PyTorch chỉ cài cho môi trường huấn luyện offline")
pytest.importorskip("sklearn", reason="CI hiện chỉ cài pytest và numpy")
onnx = pytest.importorskip("onnx")
ort = pytest.importorskip("onnxruntime")

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR / "scripts"))
import train_baseline_fp32 as tb  # noqa: E402
from src.config import FEATURE_NAMES_15, MODEL_FEATURE_INDICES, MODEL_FEATURE_NAMES  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

N_FEAT = len(FEATURE_NAMES_15)


def _synthetic(n: int = 200, seed: int = 0):
    rng = np.random.default_rng(seed)
    y = np.repeat([0, 1], n // 2)
    raw = rng.uniform(0, 50, size=(n, N_FEAT))
    raw[y == 1, 0] += 500.0  # tách được theo đặc trưng đầu tiên
    return raw, y


def test_model_output_shape():
    model = tb.EdgeCNN(N_FEAT)
    out = model(torch.zeros(4, N_FEAT))
    assert tuple(out.shape) == (4, 2)


def test_preprocess_matches_flow_extractor():
    raw = np.array([[0.0, 1.0, 1e6, -1.0] + [2.0] * (N_FEAT - 4)])
    np.testing.assert_allclose(tb.preprocess(raw), FlowExtractor.normalize_vector(raw))
    assert tb.preprocess(raw)[0, 3] == -1.0


def test_train_reaches_high_accuracy_on_separable_data():
    raw, y = _synthetic()
    model, history = tb.train_model(tb.preprocess(raw), y, epochs=30)
    acc = (tb.predict_proba(model, tb.preprocess(raw)).argmax(axis=1) == y).mean()
    assert acc >= 0.95
    assert history[-1] < history[0]


def test_training_is_reproducible_with_same_seed():
    raw, y = _synthetic(n=60)
    x = tb.preprocess(raw)
    p1 = tb.predict_proba(tb.train_model(x, y, epochs=5)[0], x)
    p2 = tb.predict_proba(tb.train_model(x, y, epochs=5)[0], x)
    np.testing.assert_allclose(p1, p2)


def test_apply_flag_scenario_only_changes_attack_flag_columns():
    raw = np.zeros((4, N_FEAT))
    y = np.array([0, 1, 0, 1])
    out = tb.apply_flag_scenario(raw, y, FEATURE_NAMES_15, {"syn_flag_cnt": 1.0, "ack_flag_cnt": 1.0})
    syn, ack = FEATURE_NAMES_15.index("syn_flag_cnt"), FEATURE_NAMES_15.index("ack_flag_cnt")
    assert out[y == 1][:, [syn, ack]].tolist() == [[1.0, 1.0], [1.0, 1.0]]
    assert np.count_nonzero(out[y == 0]) == 0
    assert np.count_nonzero(np.delete(out, [syn, ack], axis=1)) == 0
    assert np.count_nonzero(raw) == 0  # không sửa mảng đầu vào


def test_export_onnx_matches_torch_and_supports_dynamic_batch(tmp_path):
    raw, y = _synthetic(n=40)
    x = tb.preprocess(raw)
    model, _ = tb.train_model(x, y, epochs=3)
    path = tmp_path / "edgeguard_fp32.onnx"
    tb.export_onnx(model, path, N_FEAT)
    check = tb.verify_onnx(path, x, tb.predict_proba(model, x), n_latency_runs=10)
    assert check["onnx_checker"] == "passed"
    assert check["max_abs_diff_vs_torch"] < 1e-5

    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    for batch in (1, 7):
        proba = sess.run(None, {"flow_features": x[:batch].astype(np.float32)})[0]
        assert proba.shape == (batch, 2)
        np.testing.assert_allclose(proba.sum(axis=1), 1.0, rtol=1e-5)


def test_flag_stress_is_invariant_when_model_excludes_flag_columns():
    raw, y = _synthetic(n=60)
    model, _ = tb.train_model(tb.preprocess(raw[:, MODEL_FEATURE_INDICES]), y, epochs=5)
    assert model.n_features == len(MODEL_FEATURE_NAMES) == 13
    rows = tb.tcp_flag_stress(model, raw, y, FEATURE_NAMES_15, MODEL_FEATURE_NAMES)
    assert [r["scenario"] for r in rows] == list(tb.FLAG_SCENARIOS)
    base = {k: v for k, v in rows[0].items() if k != "scenario"}
    for r in rows[1:]:
        assert {k: v for k, v in r.items() if k != "scenario"} == base
