"""EdgeGuard NIDS - Test Suite for ONNX CPU Inference Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 04 (Inference Engine & Real-time Classification Verification)
"""

import time
from pathlib import Path

import numpy as np
import pytest

from src.config import CLASS_LABELS, TARGET_METRICS
from src.engine.inference_engine import InferenceEngine
from src.features.flow_extractor import FlowRecord


@pytest.fixture(scope="module")
def engine_int8():
    """Initializes standard INT8 quantized CPU inference engine."""
    return InferenceEngine(mode="int8", threshold=0.70)


@pytest.fixture(scope="module")
def engine_fp32():
    """Initializes baseline FP32 CPU inference engine."""
    return InferenceEngine(mode="fp32", threshold=0.70)


def test_inference_engine_init(engine_int8, engine_fp32):
    """Verify initialization and metadata for both FP32 and INT8 engines."""
    assert engine_int8.mode == "int8"
    assert engine_int8.threshold == 0.70
    assert engine_int8.session is not None
    assert engine_int8.input_name == "flow_features"

    info_int8 = engine_int8.get_model_info()
    assert info_int8["mode"] == "int8"
    assert info_int8["size_kb"] > 0
    assert info_int8["labels"] == CLASS_LABELS

    assert engine_fp32.mode == "fp32"
    info_fp32 = engine_fp32.get_model_info()
    assert info_fp32["mode"] == "fp32"
    assert info_fp32["size_kb"] > info_int8["size_kb"]


def test_inference_engine_missing_model_raises_error():
    """Verify FileNotFoundError is raised when target model file is absent."""
    with pytest.raises(FileNotFoundError, match="Specified model file does not exist"):
        InferenceEngine(model_path="non_existent_edgeguard_model.onnx")


def test_inference_engine_input_polymorphism(engine_int8):
    """Verify polymorphic input: raw 15-D, preprocessed 13-D, and FlowRecord."""
    # 1. Raw 15-D vector (both 1D and 2D)
    raw_15_1d = np.zeros(15, dtype=np.float32)
    res_15 = engine_int8.predict(raw_15_1d)
    assert res_15["label"] in CLASS_LABELS.values()

    raw_15_2d = np.zeros((1, 15), dtype=np.float32)
    assert engine_int8.predict(raw_15_2d)["label"] in CLASS_LABELS.values()

    # 2. Normalized 13-D vector
    norm_13 = np.zeros(13, dtype=np.float32)
    res_13 = engine_int8.predict(norm_13)
    assert res_13["label"] in CLASS_LABELS.values()

    # 3. FlowRecord edge cases: 0-packet, 1-packet, 2-packet (SEC-01 ZeroDivisionError guard)
    for pkt_count in (0, 1, 2, 5):
        flow = FlowRecord("192.168.1.50", 45000, "192.168.1.1", 80, "TCP", 100.0)
        flow.last_time = 100.0 + 0.01 * max(0, pkt_count - 1)
        flow.packet_times = [100.0 + 0.01 * i for i in range(pkt_count)]
        flow.tot_fwd_pkts = max(0, pkt_count - 1)
        flow.tot_bwd_pkts = 1 if pkt_count > 0 else 0
        flow.totlen_fwd_pkts, flow.totlen_bwd_pkts = 60 * flow.tot_fwd_pkts, 60 * flow.tot_bwd_pkts
        flow.syn_flag_cnt, flow.ack_flag_cnt = 1, 1
        flow.init_bwd_win_byts = 65535
        res_flow = engine_int8.predict(flow)
        assert res_flow["label"] in CLASS_LABELS.values()


def test_inference_engine_batch_guard_and_record_list(engine_int8):
    """Verify batch guards reject batch != 1 in single predict and accept List[FlowRecord] in batch."""
    # 1. Reject batch > 1 in single predict methods
    batch_vec = np.zeros((3, 15), dtype=np.float32)
    with pytest.raises(ValueError, match="predict\\(\\) only accepts single flow"):
        engine_int8.predict(batch_vec)
    with pytest.raises(ValueError, match="predict_flow\\(\\) only accepts single flow"):
        engine_int8.predict_flow(batch_vec)

    # 2. Reject empty batch (shape[0] == 0) in all methods
    empty_vec = np.zeros((0, 15), dtype=np.float32)
    with pytest.raises(ValueError, match="predict\\(\\) only accepts single flow"):
        engine_int8.predict(empty_vec)
    with pytest.raises(ValueError, match="predict_flow\\(\\) only accepts single flow"):
        engine_int8.predict_flow(empty_vec)
    with pytest.raises(ValueError, match="predict_batch\\(\\) requires non-empty batch data"):
        engine_int8.predict_batch(empty_vec)

    # 3. Accept List[FlowRecord] in predict_batch (API-01)
    f1 = FlowRecord("10.0.0.1", 1234, "10.0.0.2", 80, "TCP", 1.0)
    f1.packet_times = [1.0, 1.01]
    f2 = FlowRecord("10.0.0.2", 80, "10.0.0.1", 1234, "TCP", 1.01)
    f2.packet_times = [1.01]
    labels, probs, lat_ms = engine_int8.predict_batch([f1, f2])
    assert len(labels) == 2 and len(probs) == 2 and lat_ms > 0


def test_inference_engine_probability_correctness(engine_int8):
    """Verify probability sum = 1.0, bounds [0, 1], and argmax/threshold alignment."""
    test_vec = np.ones(15, dtype=np.float32) * 2.0
    res = engine_int8.predict(test_vec)

    probs = res["probabilities"]
    assert len(probs) == len(CLASS_LABELS)
    assert all(0.0 <= p <= 1.0 for p in probs)
    assert np.isclose(sum(probs), 1.0, atol=1e-5)

    expected_pred = 1 if probs[1] >= engine_int8.threshold else 0
    assert res["prediction"] == expected_pred
    assert res["label"] == CLASS_LABELS[expected_pred]
    expected_conf = probs[1] if expected_pred == 1 else probs[0]
    assert np.isclose(res["confidence"], expected_conf, atol=1e-5)


def test_inference_engine_predict_methods(engine_int8):
    """Verify single predict, predict_flow, and batch predict_batch."""
    vec = np.zeros(15, dtype=np.float32)

    # 1. predict() dict output
    out_dict = engine_int8.predict(vec)
    for k in ("prediction", "label", "confidence", "probabilities", "latency_us"):
        assert k in out_dict
    assert out_dict["latency_us"] > 0

    # 2. predict_flow() tuple output (label, prob, latency_ms)
    label, prob, lat_ms = engine_int8.predict_flow(vec)
    assert label in (0, 1)
    assert 0.0 <= prob <= 1.0
    assert lat_ms > 0

    # 3. predict_batch() multi-flow output
    batch_size = 8
    batch_data = np.zeros((batch_size, 15), dtype=np.float32)
    labels, probs, batch_lat_ms = engine_int8.predict_batch(batch_data)
    assert len(labels) == batch_size
    assert len(probs) == batch_size
    assert batch_lat_ms > 0


def test_inference_engine_anomaly_handling(engine_int8):
    """Verify robust handling of NaN, Inf, None, scalar, and invalid dimensions."""
    anom_15 = np.zeros(15, dtype=np.float32)
    anom_15[0], anom_15[1], anom_15[2] = np.nan, np.inf, -np.inf
    res_15 = engine_int8.predict(anom_15)
    assert np.all(np.isfinite(res_15["probabilities"]))

    anom_13 = np.zeros(13, dtype=np.float32)
    anom_13[0], anom_13[1] = np.nan, np.inf
    res_13 = engine_int8.predict(anom_13)
    assert np.all(np.isfinite(res_13["probabilities"]))

    # None, scalar (123, 0.5), 3D array, and 4D array guards (BUG-01, BUG-02)
    with pytest.raises(ValueError, match="input_data cannot be None"):
        engine_int8.preprocess(None)
    for bad_scalar in (123, 0.5):
        with pytest.raises(ValueError, match="scalar or 0D array"):
            engine_int8.preprocess(bad_scalar)
    for bad_nd in (np.zeros((1, 15, 2), dtype=np.float32), np.zeros((1, 15, 2, 2), dtype=np.float32)):
        with pytest.raises(ValueError, match="Expected 2D array after reshape"):
            engine_int8.preprocess(bad_nd)

    with pytest.raises(ValueError, match="Expected 15 or 13 features"):
        engine_int8.preprocess(np.zeros(10, dtype=np.float32))


def test_inference_engine_latency_sla(engine_int8):
    """Verify single-flow inference latency meets SLA (< 1.0 ms / flow)."""
    vec = np.zeros(15, dtype=np.float32)
    for _ in range(10):
        engine_int8.predict(vec)

    latencies = [engine_int8.predict(vec)["latency_us"] for _ in range(50)]
    avg_lat_ms = float(np.mean(latencies)) / 1000.0
    max_allowed_ms = TARGET_METRICS.get("MAX_INFERENCE_LATENCY_MS", 1.5)
    assert avg_lat_ms < 1.0, f"Average latency {avg_lat_ms:.3f} ms exceeds 1.0 ms SLA!"
    assert avg_lat_ms < max_allowed_ms
