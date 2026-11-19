"""EdgeGuard NIDS - Test Suite for CPU Benchmark Harness & Metrics CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 04 (Benchmark Harness & Empirical Latency Verification)
"""

import json, subprocess, sys
from pathlib import Path

import numpy as np
import pytest

from src.engine import BenchmarkHarness, InferenceEngine

APP_DIR = Path(__file__).resolve().parents[1]
CLI_SCRIPT = APP_DIR / "scripts" / "measure_latency.py"


@pytest.fixture(scope="module")
def engines():
    """Initializes both FP32 and INT8 engines for benchmarking."""
    return InferenceEngine(mode="fp32"), InferenceEngine(mode="int8")


@pytest.fixture(scope="module")
def sample_vectors():
    """Load real network flow vectors from features_15_dim.csv or fallback to synthetic array."""
    csv_path = APP_DIR / "data" / "processed" / "features_15_dim.csv"
    if csv_path.is_file():
        import pandas as pd
        from src.config import FEATURE_NAMES_15
        df = pd.read_csv(csv_path)
        cols = [c for c in FEATURE_NAMES_15 if c in df.columns]
        if len(cols) == 15:
            return df[cols].head(100).to_numpy(dtype=np.float32)
    rng = np.random.RandomState(42)
    return rng.uniform(0.0, 50.0, size=(100, 15)).astype(np.float32)


def test_benchmark_latency_measurement(engines, sample_vectors):
    """Verify empirical latency metrics, SLA constraints, and throughput calculation."""
    _, eng_int8 = engines
    stats = BenchmarkHarness.measure_latency(
        eng_int8, sample_vectors, iterations=50, warmup=10
    )
    assert 0.0 < stats.mean_us < 1000.0, f"Mean latency {stats.mean_us}us exceeds SLA"
    assert stats.p95_us < 1500.0, f"P95 latency {stats.p95_us}us exceeds SLA"
    assert np.isclose(stats.throughput_fps, 1_000_000.0 / stats.mean_us, atol=0.5)

    d = stats.to_dict()
    for key in ("mean_us", "median_us", "p90_us", "p95_us", "p99_us", "min_us", "max_us", "std_us", "throughput_fps"):
        assert key in d
        assert isinstance(d[key], (int, float))

    # Defensive validation tests (BUG-03)
    for empty_input in (np.zeros((0, 15), dtype=np.float32), []):
        with pytest.raises(ValueError, match="test_vectors cannot be empty"):
            BenchmarkHarness.measure_latency(eng_int8, empty_input, iterations=10)
    for bad_iter in (0, -5):
        with pytest.raises(ValueError, match="iterations must be positive"):
            BenchmarkHarness.measure_latency(eng_int8, sample_vectors, iterations=bad_iter)
    with pytest.raises(ValueError, match="warmup must be non-negative"):
        BenchmarkHarness.measure_latency(eng_int8, sample_vectors, warmup=-1)


def test_benchmark_pipeline_latency(engines, sample_vectors):
    """Verify dynamic pipeline latency measurement including preprocessing + inference."""
    _, eng_int8 = engines
    stats = BenchmarkHarness.measure_pipeline_latency(
        eng_int8, sample_vectors, iterations=30, warmup=5
    )
    assert 0.0 < stats.mean_us < 2000.0
    assert stats.throughput_fps > 0.0
    assert stats.median_us > 0.0

    # Defensive validation tests (BUG-03)
    for empty_input in (np.zeros((0, 15), dtype=np.float32), []):
        with pytest.raises(ValueError, match="test_vectors cannot be empty"):
            BenchmarkHarness.measure_pipeline_latency(eng_int8, empty_input, iterations=10)
    for bad_iter in (0, -5):
        with pytest.raises(ValueError, match="iterations must be positive"):
            BenchmarkHarness.measure_pipeline_latency(eng_int8, sample_vectors, iterations=bad_iter)
    with pytest.raises(ValueError, match="warmup must be non-negative"):
        BenchmarkHarness.measure_pipeline_latency(eng_int8, sample_vectors, warmup=-1)


def test_benchmark_rss_delta_measurement(engines):
    """Verify clean RAM RSS delta measurement via isolated process and error handling."""
    _, eng_int8 = engines
    rss_mb = BenchmarkHarness.measure_rss_delta_mb(eng_int8.model_path)
    assert isinstance(rss_mb, float)
    assert 0.0 <= rss_mb <= 50.0

    with pytest.raises(FileNotFoundError, match="Target model file not found"):
        BenchmarkHarness.measure_rss_delta_mb("non_existent_model_for_rss.onnx")

    # Anti-silent masking test (BUG-04)
    with pytest.raises(RuntimeError, match="Subprocess memory profiling failed"):
        BenchmarkHarness.measure_rss_delta_mb(eng_int8.model_path, input_dim=-999)


def test_benchmark_compare_ab(engines, sample_vectors):
    """Verify A/B comparison metrics, speedup ratio, and agreement rate >= 98%."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(
        eng_fp32, eng_int8, sample_vectors, iterations=25, warmup=5
    )
    assert comp.agreement_rate_pct >= 98.0
    assert comp.speedup_ratio > 0.0
    assert comp.size_reduction_pct > 0.0
    assert comp.baseline.file_size_kb > comp.optimized.file_size_kb
    assert comp.baseline.pipeline_latency is not None
    assert comp.optimized.pipeline_latency is not None

    comp_dict = comp.to_dict()
    assert "baseline" in comp_dict and "optimized" in comp_dict
    assert "speedup_ratio" in comp_dict and "agreement_rate_pct" in comp_dict


def test_benchmark_export_json_and_markdown(engines, sample_vectors, tmp_path):
    """Verify export of benchmark results to JSON and Markdown artifacts."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(
        eng_fp32, eng_int8, sample_vectors, iterations=10, warmup=2
    )
    json_path = tmp_path / "benchmark_test.json"
    md_path = tmp_path / "benchmark_test.md"

    BenchmarkHarness.export_json(comp, json_path)
    assert json_path.is_file() and json_path.stat().st_size > 0
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data["agreement_rate_pct"] >= 98.0
    assert "baseline" in data and "optimized" in data

    BenchmarkHarness.export_markdown(comp, md_path)
    assert md_path.is_file() and md_path.stat().st_size > 0
    content = md_path.read_text(encoding="utf-8")
    assert "# EdgeGuard NIDS: Empirical Inference Benchmark Report" in content
    assert "Quantitative Performance Comparison" in content
    assert "CE340 Architectural Verification" in content


def test_benchmark_pipeline_latency_polymorphism(engines):
    """Verify polymorphic support for single FlowRecord, List[FlowRecord], 13-dim, and list-of-lists."""
    from src.features.flow_record import FlowRecord
    _, eng_int8 = engines
    f1 = FlowRecord("192.168.1.5", 50000, "10.0.0.1", 80, "tcp", 100.0)
    f2 = FlowRecord("192.168.1.6", 50001, "10.0.0.1", 443, "tcp", 101.0)
    for sample in (f1, [f1, f2], np.zeros(13, dtype=np.float32), np.zeros((2, 13), dtype=np.float32), [[0.0] * 15]):
        stats = BenchmarkHarness.measure_pipeline_latency(eng_int8, sample, iterations=10, warmup=2)
        assert stats.mean_us > 0.0 and stats.throughput_fps > 0.0


def test_benchmark_export_json_rfc8259_nan_handling(engines, sample_vectors, tmp_path):
    """Verify RFC 8259 JSON compliance when RSS delta is NaN (serializes to null)."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(eng_fp32, eng_int8, sample_vectors, iterations=5, warmup=1)
    comp.baseline.rss_delta_mb = float("nan")
    comp.ram_reduction_mb = float("nan")
    d = comp.to_dict()
    assert d["baseline"]["rss_delta_mb"] is None
    assert d["ram_reduction_mb"] is None
    p = tmp_path / "rfc8259.json"
    BenchmarkHarness.export_json(comp, p)
    content = p.read_text(encoding="utf-8")
    assert "NaN" not in content
    assert '"rss_delta_mb": null' in content


def test_cli_measure_latency_subprocess_ab(tmp_path):
    """Verify measure_latency.py CLI execution for A/B comparison mode."""
    assert CLI_SCRIPT.is_file(), f"CLI script {CLI_SCRIPT} not found!"
    json_path = tmp_path / "cli_metrics.json"
    md_path = tmp_path / "cli_report.md"

    cmd = [
        sys.executable, str(CLI_SCRIPT),
        "--iterations", "5", "--warmup", "2", "--mode", "both",
        "--output-json", str(json_path), "--output-md", str(md_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "EDGEGUARD NIDS: ON-DEVICE CPU INFERENCE BENCHMARK REPORT" in proc.stdout
    assert json_path.is_file() and json_path.stat().st_size > 0
    assert md_path.is_file() and md_path.stat().st_size > 0


def test_cli_measure_latency_subprocess_single_mode(tmp_path):
    """Verify measure_latency.py CLI execution for standalone INT8 mode."""
    cmd = [
        sys.executable, str(CLI_SCRIPT), "--iterations", "5", "--warmup", "2", "--mode", "int8",
        "--output-json", str(tmp_path / "s_metrics.json"), "--output-md", str(tmp_path / "s_report.md"),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "Model:" in proc.stdout and "INT8" in proc.stdout and "Latency:" in proc.stdout
