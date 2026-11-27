"""EdgeGuard NIDS - Test Suite for Benchmark Reporter, RFC 8259, and CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 04 (Benchmark Reporter & Compliance Verification)
"""

import json
from pathlib import Path
import subprocess
import sys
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
    """Load sample network flow vectors for reporting tests."""
    rng = np.random.RandomState(42)
    return rng.uniform(0.0, 50.0, size=(20, 15)).astype(np.float32)


def test_benchmark_export_json_and_markdown(engines, sample_vectors, tmp_path):
    """Verify export of benchmark results to JSON and Markdown artifacts."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(eng_fp32, eng_int8, sample_vectors, iterations=10, warmup=2)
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
    assert "Input Robustness & Out-of-Distribution (OOD) Defense" in content


def test_benchmark_export_json_rfc8259_nan_and_inf_handling(engines, sample_vectors, tmp_path):
    """Verify RFC 8259 JSON compliance when metrics contain NaN, +inf, or -inf."""
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(eng_fp32, eng_int8, sample_vectors, iterations=5, warmup=1)

    comp.baseline.rss_delta_mb = float("nan")
    comp.optimized.rss_delta_mb = float("inf")
    comp.ram_reduction_mb = float("-inf")
    d = comp.to_dict()
    assert d["baseline"]["rss_delta_mb"] is None
    assert d["optimized"]["rss_delta_mb"] is None
    assert d["ram_reduction_mb"] is None

    p = tmp_path / "rfc8259_strict.json"
    BenchmarkHarness.export_json(comp, p)
    content = p.read_text(encoding="utf-8")
    assert "NaN" not in content
    assert "Infinity" not in content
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
        sys.executable, str(CLI_SCRIPT),
        "--iterations", "5", "--warmup", "2", "--mode", "int8",
        "--output-json", str(tmp_path / "s_metrics.json"),
        "--output-md", str(tmp_path / "s_report.md"),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert "Model:" in proc.stdout and "INT8" in proc.stdout and "Latency:" in proc.stdout


def test_export_markdown_appends_extended_section_only_when_json_exists(engines, sample_vectors, tmp_path):
    """Verify Section 6 is rendered from the Phase 07 JSON and omitted when no JSON is given."""
    from src.engine.benchmark_reporter import DEFAULT_EXTENDED_JSON, EXTENDED_HEADING

    if not DEFAULT_EXTENDED_JSON.is_file():
        pytest.skip("Phase 07 extended evaluation JSON not generated")
    eng_fp32, eng_int8 = engines
    comp = BenchmarkHarness.compare_ab(eng_fp32, eng_int8, sample_vectors, iterations=5, warmup=1)
    with_section, without = tmp_path / "with.md", tmp_path / "without.md"
    BenchmarkHarness.export_markdown(comp, with_section)
    BenchmarkHarness.export_markdown(comp, without, extended_json=None)
    assert with_section.read_text(encoding="utf-8").count(EXTENDED_HEADING) == 1
    assert EXTENDED_HEADING not in without.read_text(encoding="utf-8")


def test_13_dim_negative_floor_clamping(engines):
    """Verify that 13-dim input vector with negative values is floored at -1.0."""
    _, eng_int8 = engines
    raw_13 = np.array([[-500.0, -10.0, 0.0, 5.0, -2.0] + [1.0] * 8], dtype=np.float32)
    processed = eng_int8.preprocess(raw_13)
    assert np.all(processed >= -1.0)
    assert processed[0, 0] == -1.0
    assert processed[0, 1] == -1.0
    assert processed[0, 4] == -1.0
