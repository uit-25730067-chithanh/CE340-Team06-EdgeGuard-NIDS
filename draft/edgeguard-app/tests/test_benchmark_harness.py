"""EdgeGuard NIDS - Test Suite for CPU Benchmark Harness & Metrics CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 04 (Benchmark Harness & Empirical Latency Verification)
"""

import json
import subprocess
import sys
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
    """Generates synthetic test vectors for benchmarking."""
    rng = np.random.RandomState(42)
    return rng.uniform(0.0, 50.0, size=(20, 15)).astype(np.float32)


def test_benchmark_latency_measurement(engines, sample_vectors):
    """Verify latency percentiles ordering and throughput calculation."""
    _, eng_int8 = engines
    stats = BenchmarkHarness.measure_latency(
        eng_int8, sample_vectors, iterations=30, warmup=5
    )

    assert stats.min_us <= stats.median_us <= stats.max_us
    assert stats.median_us <= stats.p90_us <= stats.p95_us <= stats.p99_us
    assert stats.throughput_fps > 0.0
    assert stats.mean_us > 0.0

    d = stats.to_dict()
    for key in (
        "mean_us", "median_us", "p90_us", "p95_us", "p99_us",
        "min_us", "max_us", "std_us", "throughput_fps",
    ):
        assert key in d
        assert isinstance(d[key], (int, float))


def test_benchmark_rss_delta_measurement(engines):
    """Verify clean RAM RSS delta measurement via isolated process."""
    _, eng_int8 = engines
    rss_mb = BenchmarkHarness.measure_rss_delta_mb(eng_int8.model_path)
    assert isinstance(rss_mb, float)
    assert 0.0 <= rss_mb <= 50.0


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

    comp_dict = comp.to_dict()
    assert "baseline" in comp_dict
    assert "optimized" in comp_dict
    assert "speedup_ratio" in comp_dict
    assert "agreement_rate_pct" in comp_dict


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


def test_cli_measure_latency_subprocess_ab(tmp_path):
    """Verify measure_latency.py CLI execution for A/B comparison mode."""
    assert CLI_SCRIPT.is_file(), f"CLI script {CLI_SCRIPT} not found!"
    json_path = tmp_path / "cli_metrics.json"
    md_path = tmp_path / "cli_report.md"

    cmd = [
        sys.executable, str(CLI_SCRIPT),
        "--iterations", "5",
        "--warmup", "2",
        "--mode", "both",
        "--output-json", str(json_path),
        "--output-md", str(md_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "EDGEGUARD NIDS: ON-DEVICE CPU INFERENCE BENCHMARK REPORT" in proc.stdout
    assert json_path.is_file() and json_path.stat().st_size > 0
    assert md_path.is_file() and md_path.stat().st_size > 0


def test_cli_measure_latency_subprocess_single_mode():
    """Verify measure_latency.py CLI execution for standalone INT8 mode."""
    cmd = [
        sys.executable, str(CLI_SCRIPT),
        "--iterations", "5",
        "--warmup", "2",
        "--mode", "int8",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "Model:" in proc.stdout
    assert "INT8" in proc.stdout
    assert "Latency:" in proc.stdout
