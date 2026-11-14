"""Unit tests for EdgeGuard NIDS FP32 ONNX Model Inference on CPU.

Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 03 (Baseline Model Training FP32 & Inference Verification)
"""

import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pytest

ort = pytest.importorskip("onnxruntime")
from onnxruntime.capi.onnxruntime_pybind11_state import InvalidArgument  # noqa: E402

APP_DIR = Path(__file__).resolve().parents[1]
TESTS_DIR = Path(__file__).resolve().parent
for p in (str(APP_DIR), str(TESTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from inference_helpers import assert_valid_probabilities, load_cicids_holdout, measure_ort_native_rss_delta_mb  # noqa: E402
from src.config import (  # noqa: E402
    CLASS_LABELS, FEATURE_NAMES_15, MODEL_FEATURE_INDICES, MODEL_FEATURE_NAMES, RANDOM_STATE, TARGET_METRICS,
)
from src.features.flow_extractor import FlowExtractor  # noqa: E402

MODEL_PATH = APP_DIR / "models" / "edgeguard_fp32.onnx"
DATA_PATH = APP_DIR / "data" / "processed" / "features_15_dim.csv"
N_EXTRACTED = len(FEATURE_NAMES_15)  # FlowExtractor output width
N_FEATURES = len(MODEL_FEATURE_NAMES)  # model input width (13, TCP flag counts excluded)


@pytest.fixture(scope="module")
def onnx_session():
    """Initializes and yields a single-thread sequential CPU ONNX Runtime session."""
    assert MODEL_PATH.is_file(), f"Mô hình {MODEL_PATH} không tồn tại trên đĩa!"
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 1
    opts.inter_op_num_threads = 1
    opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    return ort.InferenceSession(
        str(MODEL_PATH), sess_options=opts, providers=["CPUExecutionProvider"]
    )


def test_fp32_model_file_exists_and_size():
    """Verifies that the FP32 ONNX model file exists and stays within target size limits."""
    assert MODEL_PATH.is_file(), f"Tệp mô hình {MODEL_PATH} không tồn tại!"
    size_kb = MODEL_PATH.stat().st_size / 1024.0
    max_kb = TARGET_METRICS["MAX_MODEL_SIZE_KB"]
    assert 10.0 <= size_kb <= max_kb, (
        f"Kích thước file {size_kb:.2f} KB vượt ngưỡng cho phép (10 - {max_kb} KB)!"
    )


def test_onnx_model_graph_structure_and_validity():
    """Validates computation graph structure, opset version, and tensor schemas."""
    onnx = pytest.importorskip("onnx")
    model = onnx.load(str(MODEL_PATH))
    onnx.checker.check_model(model)

    assert len(model.graph.input) == 1
    input_tensor = model.graph.input[0]
    assert input_tensor.name == "flow_features"
    input_dims = [d.dim_value or d.dim_param for d in input_tensor.type.tensor_type.shape.dim]
    assert input_dims == ["batch", N_FEATURES]

    assert len(model.graph.output) == 1
    output_tensor = model.graph.output[0]
    assert output_tensor.name == "probabilities"
    output_dims = [d.dim_value or d.dim_param for d in output_tensor.type.tensor_type.shape.dim]
    assert output_dims == ["batch", len(CLASS_LABELS)]


def test_inference_session_cpu_execution_provider(onnx_session):
    """Verifies single-thread sequential CPUExecutionProvider edge configuration."""
    providers = onnx_session.get_providers()
    assert "CPUExecutionProvider" in providers
    assert "CPU" in providers[0]
    opts = onnx_session.get_session_options()
    assert opts.intra_op_num_threads == 1
    assert opts.inter_op_num_threads == 1
    assert opts.execution_mode == ort.ExecutionMode.ORT_SEQUENTIAL


def test_single_sample_inference_and_softmax_properties(onnx_session):
    """Checks single-flow inference shape, bounds [0, 1], and row-sum equality to 1.0."""
    rng = np.random.default_rng(RANDOM_STATE)
    dummy_input = rng.standard_normal((1, N_FEATURES)).astype(np.float32)
    output = onnx_session.run(None, {"flow_features": dummy_input})[0]
    assert_valid_probabilities(output, 1)


def test_dynamic_batching_shapes_and_consistency(onnx_session):
    """Verifies dynamic batching, Python heap (tracemalloc), and native C++ ORT RSS delta."""
    pytest.importorskip("psutil")
    rng = np.random.default_rng(RANDOM_STATE)
    started = not tracemalloc.is_tracing()
    if started:
        tracemalloc.start()
    try:
        for batch_size in (1, 4, 16, 64):
            batch_input = rng.standard_normal((batch_size, N_FEATURES)).astype(np.float32)
            output = onnx_session.run(None, {"flow_features": batch_input})[0]
            assert_valid_probabilities(output, batch_size)
        _, heap_peak_bytes = tracemalloc.get_traced_memory()
    finally:
        if started:
            tracemalloc.stop()
    heap_peak_mb = heap_peak_bytes / (1024 * 1024)
    # Note: tracemalloc covers Python heap loop allocations only (not native C++ ORT arenas).
    assert heap_peak_mb < 1.0, f"Python heap loop allocation {heap_peak_mb:.2f} MB >= 1.0 MB!"

    native_rss_delta_mb = measure_ort_native_rss_delta_mb(MODEL_PATH, N_FEATURES)
    budget_mb = TARGET_METRICS["MAX_RAM_USAGE_MB"]
    assert native_rss_delta_mb < budget_mb, (
        f"Native ORT session + batch RSS delta {native_rss_delta_mb:.2f} MB >= {budget_mb} MB!"
    )


def test_inference_with_flow_extractor_normalization(onnx_session):
    """Verifies end-to-end integration between FlowExtractor normalization and model inference."""
    raw_vector = np.array([[1200000.0, 10.0, 8.0, 1500.0, 2400.0, 150.0, 300.0,
                            3250.0, 15.0, 70000.0, 25000.0, 1.0, 1.0, 0.8, 8192.0]], dtype=np.float64)
    assert raw_vector.shape == (1, N_EXTRACTED)
    normalized = FlowExtractor.normalize_vector(raw_vector).astype(np.float32)[:, MODEL_FEATURE_INDICES]
    assert normalized.shape == (1, N_FEATURES)
    output = onnx_session.run(None, {"flow_features": normalized})[0]
    assert_valid_probabilities(output, 1)
    assert int(np.argmax(output, axis=1)[0]) in CLASS_LABELS


def test_inference_accuracy_on_cicids2017_groundtruth(onnx_session):
    """Verifies baseline FP32 Accuracy >= 98%, Recall >= 95%, and F1 >= MIN_F1 on 400 holdout flows."""
    if not DATA_PATH.is_file():
        pytest.skip(f"Dataset {DATA_PATH} không có trên đĩa")

    raw_holdout, y_holdout = load_cicids_holdout(DATA_PATH)
    assert len(y_holdout) == 400
    normalized = FlowExtractor.normalize_vector(raw_holdout).astype(np.float32)[:, MODEL_FEATURE_INDICES]
    preds = np.argmax(onnx_session.run(None, {"flow_features": normalized})[0], axis=1)

    accuracy = float((preds == y_holdout).mean())
    portscan_mask = y_holdout == 1
    portscan_recall = float((preds[portscan_mask] == 1).mean())
    tp = int(np.sum((preds == 1) & portscan_mask))
    fp = int(np.sum((preds == 1) & (~portscan_mask)))
    fn = int(np.sum((preds == 0) & portscan_mask))
    f1 = (2.0 * tp) / (2 * tp + fp + fn)

    assert accuracy >= 0.98, f"Holdout Accuracy {accuracy:.4f} < 0.98!"
    assert portscan_recall >= 0.95, f"Holdout PortScan Recall {portscan_recall:.4f} < 0.95!"
    assert f1 >= TARGET_METRICS["MIN_F1_SCORE"], f"Holdout F1 {f1:.4f} < {TARGET_METRICS['MIN_F1_SCORE']}!"


def test_inference_latency_benchmark_under_budget(onnx_session):
    """Verifies on-device CPU inference latency strictly respects the 1.5ms budget."""
    single_flow = np.zeros((1, N_FEATURES), dtype=np.float32)
    for _ in range(30):
        onnx_session.run(None, {"flow_features": single_flow})

    iterations = 200
    start_time = time.perf_counter()
    for _ in range(iterations):
        onnx_session.run(None, {"flow_features": single_flow})
    latency_ms = ((time.perf_counter() - start_time) / iterations) * 1000.0
    budget_ms = TARGET_METRICS["MAX_INFERENCE_LATENCY_MS"]
    assert latency_ms < budget_ms, f"Độ trễ suy luận {latency_ms:.4f} ms >= {budget_ms} ms!"


def test_inference_edge_cases_and_dimension_validation(onnx_session):
    """Verifies stability on zeros/negative values and InvalidArgument rejection on wrong dimensions."""
    out_zeros = onnx_session.run(None, {"flow_features": np.zeros((1, N_FEATURES), dtype=np.float32)})[0]
    assert_valid_probabilities(out_zeros, 1)

    out_neg = onnx_session.run(None, {"flow_features": np.full((1, N_FEATURES), -1.0, dtype=np.float32)})[0]
    assert_valid_probabilities(out_neg, 1)

    invalid_dim = np.zeros((1, N_FEATURES + 1), dtype=np.float32)
    with pytest.raises((InvalidArgument, ValueError)):
        onnx_session.run(None, {"flow_features": invalid_dim})


def test_inference_handles_nan_and_inf_inputs(onnx_session):
    """Verifies FlowExtractor sanitizes NaN/Inf/outliers from streaming flows before inference."""
    raw_corrupted = np.array([
        [np.nan, np.inf, -np.inf, 100.0] + [0.0] * (N_EXTRACTED - 4),
        [1e12, -500.0, np.nan, np.inf] + [1.0] * (N_EXTRACTED - 4),
    ], dtype=np.float64)
    normalized = FlowExtractor.normalize_vector(raw_corrupted).astype(np.float32)[:, MODEL_FEATURE_INDICES]
    assert np.all(np.isfinite(normalized)), "Vector chuẩn hóa chứa NaN hoặc Inf!"

    output = onnx_session.run(None, {"flow_features": normalized})[0]
    assert_valid_probabilities(output, 2)
    assert all(int(p) in CLASS_LABELS for p in np.argmax(output, axis=1))
