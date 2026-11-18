"""
Comprehensive Unit Tests for EdgeGuard NIDS 15-D Flow Feature Extractor.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 02 (Feature Engineering & On-Device Normalization)
"""

import time
import numpy as np
import pytest

from src.config import FEATURE_NAMES_15
from src.features.flow_extractor import NEGATIVE_FLOOR, FlowExtractor, FlowRecord


def test_feature_vector_shape_and_dtype():
    """Verify extracted vector matches exactly (1, 15) shape and float32 dtype."""
    extractor = FlowExtractor()
    pkt = {
        "src_ip": "192.168.1.10", "dst_ip": "192.168.1.1",
        "src_port": 4444, "dst_port": 80, "proto": "TCP",
        "length": 64, "timestamp": 1000.0,
        "tcp_flags": {"SYN": 1, "ACK": 0}
    }
    extractor.add_packet(pkt)
    vec = extractor.extract_feature_vector("192.168.1.10", 4444, "192.168.1.1", 80, "TCP")

    assert vec.shape == (1, 15), f"Expected shape (1, 15), got {vec.shape}"
    assert vec.dtype == np.float32, f"Expected float32 dtype, got {vec.dtype}"
    assert len(FEATURE_NAMES_15) == 15, "Config FEATURE_NAMES_15 must have 15 elements"


def test_bidirectional_packet_and_flag_counting():
    """Verify bidirectional forward/backward packet counts, bytes, flags, and duration."""
    extractor = FlowExtractor()
    # 1. Forward packet (Client -> Server SYN)
    pkt1 = {
        "src_ip": "10.0.0.1", "dst_ip": "10.0.0.2",
        "src_port": 5000, "dst_port": 443, "proto": "TCP",
        "length": 60, "timestamp": 100.0,
        "tcp_flags": {"SYN": 1, "ACK": 0}
    }
    # 2. Backward packet (Server -> Client SYN-ACK)
    pkt2 = {
        "src_ip": "10.0.0.2", "dst_ip": "10.0.0.1",
        "src_port": 443, "dst_port": 5000, "proto": "TCP",
        "length": 60, "timestamp": 100.002,
        "tcp_flags": {"SYN": 1, "ACK": 1},
        "tcp_window": 28960
    }
    # 3. Forward packet (Client -> Server ACK)
    pkt3 = {
        "src_ip": "10.0.0.1", "dst_ip": "10.0.0.2",
        "src_port": 5000, "dst_port": 443, "proto": "TCP",
        "length": 52, "timestamp": 100.003,
        "tcp_flags": {"SYN": 0, "ACK": 1}
    }

    extractor.add_packet(pkt1)
    extractor.add_packet(pkt2)
    extractor.add_packet(pkt3)

    raw = extractor.extract_feature_vector("10.0.0.1", 5000, "10.0.0.2", 443, "TCP", normalize=False)

    # Indices in FEATURE_NAMES_15:
    # 0: flow_duration (us)
    # 1: tot_fwd_pkts, 2: tot_bwd_pkts
    # 3: totlen_fwd_pkts, 4: totlen_bwd_pkts
    # 11: syn_flag_cnt, 12: ack_flag_cnt
    # 13: down_up_ratio, 14: init_bwd_win_byts
    assert abs(raw[0, 0] - 3000.0) < 1.0  # 0.003s = 3000 us
    assert raw[0, 1] == 2.0                # 2 forward pkts
    assert raw[0, 2] == 1.0                # 1 backward pkt
    assert raw[0, 3] == 112.0              # 60 + 52 = 112 bytes
    assert raw[0, 4] == 60.0               # 60 bytes
    assert raw[0, 11] == 2.0               # 2 SYN flags
    assert raw[0, 12] == 2.0               # 2 ACK flags
    assert raw[0, 13] == 0.0               # down_up_ratio = 1 // 2 = 0 (CICFlowMeter integer division)
    assert raw[0, 14] == 28960.0           # backward window


def test_down_up_ratio_integer_division_and_zero_length_kept():
    """down_up_ratio follows CIC-IDS2017 (floor of bwd/fwd); a payload length of 0 is not replaced by other keys."""
    extractor = FlowExtractor()
    base = {"src_ip": "10.0.0.1", "dst_ip": "10.0.0.2", "src_port": 5000, "dst_port": 80, "proto": "TCP",
            "tcp_flags": {"SYN": 0, "ACK": 1}}
    rev = {**base, "src_ip": "10.0.0.2", "dst_ip": "10.0.0.1", "src_port": 80, "dst_port": 5000}
    for i, (pkt, length) in enumerate([(base, 0), (base, 0), (rev, 0), (rev, 0), (rev, 0)]):
        extractor.add_packet({**pkt, "length": length, "len": 1500, "timestamp": 10.0 + i * 0.001})
    raw = extractor.extract_raw_features("10.0.0.1", 5000, "10.0.0.2", 80, "TCP")
    assert raw[0, 13] == 1.0               # 3 // 2 = 1 (a float ratio would give 1.5)
    assert raw[0, 3] == 0.0 and raw[0, 4] == 0.0  # "length": 0 wins over "len": 1500


def test_zero_duration_and_division_by_zero_safety():
    """Verify safety: No NaN or Inf when single packet flow or zero duration."""
    extractor = FlowExtractor()
    pkt = {
        "src_ip": "172.16.0.5", "dst_ip": "172.16.0.1",
        "src_port": 8080, "dst_port": 80, "proto": "TCP",
        "length": 0, "timestamp": 500.0,
        "tcp_flags": {}
    }
    extractor.add_packet(pkt)
    raw = extractor.extract_feature_vector("172.16.0.5", 8080, "172.16.0.1", 80, "TCP", normalize=False)
    norm = extractor.extract_feature_vector("172.16.0.5", 8080, "172.16.0.1", 80, "TCP", normalize=True)

    for vec in [raw, norm]:
        assert not np.isnan(vec).any(), "Extracted features must not contain NaN"
        assert not np.isinf(vec).any(), "Extracted features must not contain Inf"

    # Single packet flow duration = 0.0, bytes/s = 0.0, pkts/s = 0.0, unobserved window = -1.0
    assert raw[0, 0] == 0.0
    assert raw[0, 7] == 0.0
    assert raw[0, 8] == 0.0
    assert raw[0, 14] == -1.0
    assert norm[0, 14] == -1.0


def test_log1p_normalization_properties():
    """Verify log1p transformation preserves monotonicity and handles negative window."""
    raw = np.array([0.0, 1.0, 10.0, 100.0, 1000.0] * 3, dtype=np.float32).reshape(1, 15)
    raw[0, 14] = -1.0  # init_bwd_win_byts default unobserved
    norm = FlowExtractor.normalize_vector(raw)

    assert norm[0, 0] == 0.0
    assert abs(norm[0, 1] - np.log(2.0)) < 1e-5
    assert norm[0, 14] == -1.0, "Negative init_bwd_win_byts must be preserved as -1.0"
    assert not np.isnan(norm).any()
    assert not np.isinf(norm).any()


def test_normalization_floors_invalid_negatives_at_minus_one():
    """Giá trị < -1 (lỗi đo, ví dụ Flow Bytes/s = -1.93e8 trong CIC) cắt về -1; -1 và (-1, 0) giữ nguyên."""
    raw = np.zeros((1, 15), dtype=np.float32)
    raw[0, 0], raw[0, 7], raw[0, 9], raw[0, 14] = -3.0, -1.93e8, -0.5, -1.0
    norm = FlowExtractor.normalize_vector(raw)
    assert norm[0, 0] == NEGATIVE_FLOOR and norm[0, 7] == NEGATIVE_FLOOR
    assert norm[0, 9] == -0.5 and norm[0, 14] == -1.0
    assert norm.min() >= NEGATIVE_FLOOR


def test_flow_timeout_and_expiration():
    """Verify cleanup_expired_flows correctly purges stale flows based on timeout."""
    extractor = FlowExtractor(timeout_sec=3.0)
    # Flow A at t=100.0
    extractor.add_packet({"src_ip": "1.1.1.1", "dst_ip": "2.2.2.2", "src_port": 10, "dst_port": 20, "proto": "TCP", "timestamp": 100.0})
    # Flow B at t=104.0
    extractor.add_packet({"src_ip": "3.3.3.3", "dst_ip": "4.4.4.4", "src_port": 30, "dst_port": 40, "proto": "TCP", "timestamp": 104.0})

    assert extractor.active_flow_count == 2
    # Cleanup at t=104.0: Flow A is 4.0s old (> 3.0s threshold) -> evicted
    evicted = extractor.cleanup_expired_flows(current_time=104.0)
    assert evicted == 1
    assert extractor.active_flow_count == 1
    assert ("3.3.3.3", 30, "4.4.4.4", 40, "TCP") in extractor.flows


def test_untracked_flow_query_safety():
    """Verify querying a non-existent flow returns a valid zero vector without crashing."""
    extractor = FlowExtractor()
    vec = extractor.extract_feature_vector("1.2.3.4", 9999, "5.6.7.8", 80, "TCP")
    assert vec.shape == (1, 15)
    assert not np.isnan(vec).any()
    assert vec[0, 14] == -1.0


def test_empirical_extraction_latency_under_1ms():
    """Empirical verification: Feature extraction latency must be strictly < 1.0 ms/flow."""
    extractor = FlowExtractor()
    # Populate a realistic flow with multiple packets
    for i in range(10):
        extractor.add_packet({
            "src_ip": "192.168.1.50", "dst_ip": "192.168.1.1",
            "src_port": 49152, "dst_port": 80, "proto": "TCP",
            "length": 64 + i * 10, "timestamp": 1000.0 + i * 0.001,
            "tcp_flags": {"SYN": 1 if i == 0 else 0, "ACK": 1}
        })

    # Benchmark 100 extractions
    latencies_ms = []
    for _ in range(100):
        t0 = time.perf_counter()
        vec = extractor.extract_feature_vector("192.168.1.50", 49152, "192.168.1.1", 80, "TCP", normalize=True)
        t1 = time.perf_counter()
        latencies_ms.append((t1 - t0) * 1000.0)

    avg_latency = float(np.mean(latencies_ms))
    max_latency = float(np.max(latencies_ms))

    print(f"\n[LATENCY BENCHMARK] 100 Flow Extractions:")
    print(f"  Average: {avg_latency:.4f} ms/flow")
    print(f"  Max:     {max_latency:.4f} ms/flow")

    assert avg_latency < 1.0, f"Average extraction latency {avg_latency:.4f} ms exceeds 1.0 ms threshold!"
    assert vec.shape == (1, 15)
