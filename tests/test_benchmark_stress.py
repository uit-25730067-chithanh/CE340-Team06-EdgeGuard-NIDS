"""EdgeGuard NIDS - Test Suite for Stress Testing, Queue Flood & Interleaved Latency.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Stress Test & Latency Percentiles Verification)
"""

import json
from pathlib import Path
import subprocess
import sys
import numpy as np
import pytest

from src.capture.buffer import PacketBuffer
from src.engine import (
    BenchmarkHarness,
    InferenceEngine,
    StressProfiler,
)

APP_DIR = Path(__file__).resolve().parents[1]
CLI_SCRIPT = APP_DIR / "scripts" / "measure_latency.py"


@pytest.fixture(scope="module")
def engines():
    return InferenceEngine(mode="fp32"), InferenceEngine(mode="int8")


@pytest.fixture(scope="module")
def sample_vectors():
    rng = np.random.RandomState(42)
    return rng.uniform(0.0, 50.0, size=(50, 15)).astype(np.float32)


def test_interleaved_latency_measurement(engines, sample_vectors):
    """Verify interleaved A/B benchmark percentiles and strict warm-up separation."""
    eng_fp32, eng_int8 = engines
    lat_b, lat_o = BenchmarkHarness.measure_latency_interleaved(
        eng_fp32, eng_int8, sample_vectors, iterations=100, warmup=20
    )
    for stat in (lat_b, lat_o):
        assert 0.0 < stat.min_us <= stat.median_us <= stat.p90_us <= stat.p95_us <= stat.p99_us <= stat.max_us
        assert stat.throughput_fps > 0.0
        assert stat.mean_us < 1000.0


def test_stress_profiler_queue_flood_stability_5000_pkts():
    """Verify queue stability under 5,000 pkts/s flood without crash and RAM delta <= 10.0 MB."""
    st = StressProfiler.run_stress_test(
        target_rate=5000, duration_sec=0.5, buffer_capacity=500
    )
    assert st.packet_rate_target == 5000
    assert st.packet_rate_achieved > 2500.0
    assert st.ram_rss_delta_mb <= 10.0
    assert st.total_packets >= 2000
    assert st.processed_packets > 0


def test_stress_profiler_queue_flood_stability_10000_pkts():
    """Verify queue stability and CPU load under 10,000 pkts/s burst."""
    st = StressProfiler.run_stress_test(
        target_rate=10000, duration_sec=0.5, buffer_capacity=1000
    )
    assert st.packet_rate_target == 10000
    assert st.packet_rate_achieved > 5000.0
    assert st.ram_rss_delta_mb <= 10.0
    assert st.total_packets >= 4000
    assert st.processed_packets > 0


def test_cpu_utilization_bounds_normal_and_stress():
    """Verify that idle CPU remains within runner bounds and stress CPU <= 25.0%."""
    st = StressProfiler.run_stress_test(
        target_rate=5000, duration_sec=0.3, buffer_capacity=500
    )
    assert st.cpu_percent_normal <= 10.0
    assert st.cpu_percent_stress <= 25.0


def test_cli_stress_test_flag(tmp_path):
    """Verify measure_latency.py CLI execution with --stress-test flag."""
    json_path = tmp_path / "stress_metrics.json"
    md_path = tmp_path / "stress_report.md"
    cmd = [
        sys.executable, str(CLI_SCRIPT),
        "--iterations", "10", "--warmup", "2",
        "--stress-test", "--stress-rate", "5000", "--stress-duration", "0.4",
        "--output-json", str(json_path), "--output-md", str(md_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "HIGH-LOAD STRESS PROFILING" in proc.stdout
    assert json_path.is_file() and md_path.is_file()

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert "stress_test" in data
    assert data["stress_test"]["packet_rate_target"] == 5000
    assert data["stress_test"]["ram_rss_delta_mb"] <= 10.0


def test_rfc8259_strict_json_serialization(engines, sample_vectors, tmp_path):
    """Verify strict RFC 8259 JSON compliance with infinite and NaN values in stress metrics."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(eng_fp32, eng_int8, sample_vectors, iterations=5, warmup=1)
    st = StressProfiler.run_stress_test(target_rate=2000, duration_sec=0.2)
    st.ram_rss_delta_mb = float("nan")
    st.packet_rate_achieved = float("inf")
    comp.stress_test = st

    d = comp.to_dict()
    assert d["stress_test"]["ram_rss_delta_mb"] is None
    assert d["stress_test"]["packet_rate_achieved"] is None

    p = tmp_path / "stress_rfc8259.json"
    BenchmarkHarness.export_json(comp, p)
    content = p.read_text(encoding="utf-8")
    assert "NaN" not in content and "Infinity" not in content
    assert '"ram_rss_delta_mb": null' in content


def test_stress_profiler_invalid_arguments():
    """Verify input validation for stress test rates, durations, and buffer capacity."""
    with pytest.raises(ValueError, match="target_rate must be positive"):
        StressProfiler.run_stress_test(target_rate=0)
    with pytest.raises(ValueError, match="duration_sec must be positive"):
        StressProfiler.run_stress_test(duration_sec=-1.0)
    with pytest.raises(ValueError, match="buffer_capacity must be positive"):
        StressProfiler.run_stress_test(buffer_capacity=0)


def test_concurrent_producer_consumer_stress_drop_oldest():
    """Verify multi-threaded asymmetric flood with real drop-oldest and RAM bounding."""
    st = StressProfiler.run_concurrent_stress_test(
        target_rate=10000, duration_sec=0.4, buffer_capacity=200, consumer_delay_sec=0.0003
    )
    assert st.total_packets >= 3000
    assert st.processed_packets > 0
    assert st.dropped_packets > 0
    assert st.drop_rate_pct > 0.0
    assert st.ram_rss_delta_mb <= 10.0
    assert st.cpu_percent_stress <= 35.0


def test_concurrent_stress_invalid_arguments():
    """Verify input validation on concurrent stress test."""
    with pytest.raises(ValueError, match="Invalid parameters"):
        StressProfiler.run_concurrent_stress_test(target_rate=0)
    with pytest.raises(ValueError, match="Invalid parameters"):
        StressProfiler.run_concurrent_stress_test(consumer_delay_sec=-0.1)
