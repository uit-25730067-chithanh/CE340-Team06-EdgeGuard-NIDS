"""Unit tests for the EdgeGuard NIDS INT8 ONNX model versus FP32 (Phase 04 post-training quantization).

Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Bùi Thị Mỷ Cẩm (25730013) & Đặng Chí Thanh (25730067)
Phase: Phase 04 (INT8 Quantization & ONNX Export)

So sánh trực tiếp `edgeguard_int8.onnx` với `edgeguard_fp32.onnx` trên cùng dữ liệu, suy luận batch 1 như
lúc triển khai. Kiểm thử trên tập mở rộng cần CSV CIC-IDS2017 gốc (không có trong Git) nên tự bỏ qua khi
thiếu tệp; số đo tập mở rộng vẫn được kiểm qua báo cáo trong `test_quantization_pipeline.py`.
"""

import sys
import time
from pathlib import Path

import numpy as np
import pytest

ort = pytest.importorskip("onnxruntime")
onnx = pytest.importorskip("onnx")
from onnx import numpy_helper  # noqa: E402

APP_DIR = Path(__file__).resolve().parents[1]
TESTS_DIR = Path(__file__).resolve().parent
for p in (str(APP_DIR), str(TESTS_DIR), str(APP_DIR / "scripts")):
    if p not in sys.path:
        sys.path.insert(0, p)

from inference_helpers import assert_valid_probabilities, load_cicids_holdout, measure_ort_native_rss_delta_mb  # noqa: E402
from int8_dataset import DEFAULT_CIC_CSV, load_extended  # noqa: E402
from int8_evaluation import GATES, metrics  # noqa: E402
from int8_runtime import make_session, predict  # noqa: E402
from src.config import CLASS_LABELS, FEATURE_NAMES_15, MODEL_FEATURE_INDICES, MODEL_FEATURE_NAMES, TARGET_METRICS  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

FP32_PATH = APP_DIR / "models" / "edgeguard_fp32.onnx"
INT8_PATH = APP_DIR / "models" / "edgeguard_int8.onnx"
DATA_PATH = APP_DIR / "data" / "processed" / "features_15_dim.csv"
N_FEATURES = len(MODEL_FEATURE_NAMES)


def _session(path: Path) -> "ort.InferenceSession":
    assert path.is_file(), f"Mô hình {path} không tồn tại trên đĩa!"
    return make_session(path)


def _weight_bytes(path: Path) -> int:
    return sum(numpy_helper.to_array(t).nbytes for t in onnx.load(str(path)).graph.initializer)


@pytest.fixture(scope="module")
def int8_session():
    return _session(INT8_PATH)


@pytest.fixture(scope="module")
def fp32_session():
    return _session(FP32_PATH)


@pytest.fixture(scope="module")
def holdout():
    raw, y = load_cicids_holdout(DATA_PATH)
    return FlowExtractor.normalize_vector(raw[:, MODEL_FEATURE_INDICES]), y


def test_int8_model_size_and_weight_compression():
    """File INT8 nhỏ hơn FP32 và dưới ngưỡng 100 KB; trọng số (initializer) giảm ít nhất 3 lần."""
    size_kb = INT8_PATH.stat().st_size / 1024.0
    assert size_kb < FP32_PATH.stat().st_size / 1024.0
    assert size_kb <= TARGET_METRICS["MAX_MODEL_SIZE_KB"]
    ratio = _weight_bytes(FP32_PATH) / _weight_bytes(INT8_PATH)
    assert ratio >= GATES["min_weight_compression"], f"Trọng số chỉ giảm {ratio:.2f}x (< 3x)"


def test_int8_graph_is_valid_dynamic_quantized_and_standard_ops_only():
    """Đồ thị hợp lệ, cùng giao diện với FP32, lượng tử hóa động (trọng số uint8) và chỉ dùng toán tử chuẩn ai.onnx."""
    model = onnx.load(str(INT8_PATH))
    onnx.checker.check_model(model)
    fp32 = onnx.load(str(FP32_PATH))
    assert model.ir_version == fp32.ir_version

    domains = {o.domain or "ai.onnx" for o in model.opset_import}
    assert domains == {"ai.onnx"}, f"Mô hình dùng domain ngoài chuẩn: {domains}"
    ops = {n.op_type for n in model.graph.node}
    assert {"DynamicQuantizeLinear", "ConvInteger", "MatMulInteger"} <= ops
    quantized = [t for t in model.graph.initializer if t.name.endswith("_quantized")]
    assert len(quantized) == 4, "Phải có đủ 4 tensor trọng số (2 Conv, 2 Gemm) đã lượng tử hóa"
    assert all(t.data_type == onnx.TensorProto.UINT8 for t in quantized)

    def dims(t):
        return [d.dim_value or d.dim_param for d in t.type.tensor_type.shape.dim]

    assert [i.name for i in model.graph.input] == ["flow_features"]
    assert dims(model.graph.input[0]) == ["batch", N_FEATURES]
    assert [o.name for o in model.graph.output] == ["probabilities"]
    assert dims(model.graph.output[0]) == ["batch", len(CLASS_LABELS)]


def test_int8_session_single_thread_cpu(int8_session):
    """Nạp được trên CPUExecutionProvider với cấu hình luồng đơn tuần tự."""
    assert int8_session.get_providers() == ["CPUExecutionProvider"]
    opts = int8_session.get_session_options()
    assert opts.intra_op_num_threads == 1
    assert opts.inter_op_num_threads == 1
    assert opts.execution_mode == ort.ExecutionMode.ORT_SEQUENTIAL


@pytest.mark.parametrize("batch", [1, 4, 64])
def test_int8_outputs_valid_probabilities(int8_session, holdout, batch):
    x, _ = holdout
    out = int8_session.run(None, {"flow_features": x[:batch]})[0]
    assert_valid_probabilities(out, batch)


def test_int8_accuracy_drop_and_agreement_vs_fp32_on_holdout(int8_session, fp32_session, holdout):
    """Trên 400 mẫu holdout: accuracy và F1 giảm dưới 1 điểm, đồng thuận nhãn với FP32 trên 98%."""
    x, y = holdout
    base = predict(fp32_session, x)
    quant = predict(int8_session, x)
    m_base, m_quant = metrics(y, base), metrics(y, quant, base)
    assert m_base["accuracy"] - m_quant["accuracy"] < GATES["max_holdout_accuracy_drop"]
    assert m_base["f1"] - m_quant["f1"] < GATES["max_holdout_f1_drop"]
    assert m_quant["label_agreement_vs_fp32"] > GATES["min_label_agreement"]
    assert m_quant["f1"] >= TARGET_METRICS["MIN_F1_SCORE"]


def test_int8_batching_holdout_keeps_labels(int8_session, holdout):
    """Bản dynamic tính scale kích hoạt theo batch: gộp cả 400 luồng holdout vào một lần gọi không được đổi nhãn."""
    x, _ = holdout
    single = predict(int8_session, x)
    whole = int8_session.run(None, {"flow_features": x})[0]
    np.testing.assert_array_equal(single.argmax(axis=1), whole.argmax(axis=1))


def test_int8_corrupt_flow_does_not_change_other_flows_in_batch(int8_session):
    """Luồng lỗi đo (Flow Bytes/s = -1.93e8 như trong CIC) chạy chung batch không được làm đổi nhãn luồng khác.

    Trước khi normalize_vector cắt giá trị < -1 về -1, luồng như vậy kéo giãn scale của cả batch và làm luồng
    PortScan bị phân loại thành BENIGN.
    """
    raw, y = load_cicids_holdout(DATA_PATH)
    attack = raw[y == 1][:50]
    corrupt = np.zeros((1, len(FEATURE_NAMES_15)))
    for name in ("flow_byts_s", "flow_pkts_s"):
        corrupt[0, FEATURE_NAMES_15.index(name)] = -1.93e8
    x = FlowExtractor.normalize_vector(np.vstack([attack, corrupt])[:, MODEL_FEATURE_INDICES])
    alone = predict(int8_session, x[:-1]).argmax(axis=1)
    together = int8_session.run(None, {"flow_features": x})[0][:-1].argmax(axis=1)
    np.testing.assert_array_equal(alone, together)


def test_int8_handles_nan_and_inf_after_flow_extractor(int8_session):
    """Luồng có NaN/Inf được FlowExtractor làm sạch trước, mô hình INT8 vẫn trả xác suất hợp lệ."""
    raw = np.array([
        [np.nan, np.inf, -np.inf, 100.0] + [0.0] * (len(FEATURE_NAMES_15) - 4),
        [1e12, -500.0, np.nan, np.inf] + [1.0] * (len(FEATURE_NAMES_15) - 4),
    ], dtype=np.float64)
    x = FlowExtractor.normalize_vector(raw[:, MODEL_FEATURE_INDICES])
    assert_valid_probabilities(int8_session.run(None, {"flow_features": x})[0], 2)


def test_int8_latency_under_budget(int8_session, holdout):
    """Median độ trễ batch 1 dưới ngưỡng 1.5 ms/luồng (không giả định nhanh hơn FP32)."""
    x, _ = holdout
    rows = [x[i:i + 1] for i in range(len(x))]
    for r in rows[:100]:
        int8_session.run(None, {"flow_features": r})
    samples = []
    for i in range(2000):
        t0 = time.perf_counter()
        int8_session.run(None, {"flow_features": rows[i % len(rows)]})
        samples.append((time.perf_counter() - t0) * 1000.0)
    assert float(np.median(samples)) < TARGET_METRICS["MAX_INFERENCE_LATENCY_MS"]


def test_int8_native_rss_delta_under_budget():
    """RAM tăng thêm khi nạp session INT8 và suy luận (đo trong tiến trình riêng) không vượt 10 MB."""
    deltas = [measure_ort_native_rss_delta_mb(INT8_PATH, N_FEATURES) for _ in range(3)]
    delta = min(deltas)
    assert delta <= TARGET_METRICS["MAX_RAM_USAGE_MB"], f"RSS delta {delta:.2f} MB vượt ngưỡng"


@pytest.mark.skipif(not DEFAULT_CIC_CSV.is_file(), reason="Không có CSV CIC-IDS2017 gốc (tmp/, không đưa vào Git)")
def test_int8_extended_set_recall_and_false_positive_rate(int8_session, fp32_session):
    """Trên toàn bộ luồng CIC chưa dùng: recall giảm dưới 1 điểm, báo nhầm tăng dưới 0.5 điểm."""
    x, y = load_extended(DEFAULT_CIC_CSV, DATA_PATH)
    base = metrics(y, predict(fp32_session, x))
    quant = metrics(y, predict(int8_session, x))
    assert base["recall"] - quant["recall"] < GATES["max_extended_recall_drop"]
    assert quant["false_positive_rate"] - base["false_positive_rate"] < GATES["max_extended_fpr_increase"]
