"""EdgeGuard NIDS - Standalone Empirical Latency and Memory Measurement CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 02 (Benchmark Harness & Empirical Metrics CLI)
"""

import argparse
import math
import sys
from pathlib import Path
from typing import Tuple

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))

from src.config import FEATURE_NAMES_15, RANDOM_STATE  # noqa: E402
from src.engine import BenchmarkHarness, InferenceEngine  # noqa: E402


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for latency measurement harness."""
    parser = argparse.ArgumentParser(
        description="EdgeGuard NIDS on-device inference latency benchmark."
    )
    parser.add_argument(
        "--iterations", type=int, default=1000,
        help="Number of inference measurement iterations (default: 1000)"
    )
    parser.add_argument(
        "--warmup", type=int, default=100,
        help="Number of warmup iterations before measuring (default: 100)"
    )
    parser.add_argument(
        "--dataset", type=str, default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"),
        help="Path to evaluation CSV dataset"
    )
    parser.add_argument(
        "--output-json", type=str, default=str(APP_DIR / "reports" / "empirical_benchmark_metrics.json"),
        help="Destination path for JSON benchmark metrics"
    )
    parser.add_argument(
        "--output-md", type=str, default=str(APP_DIR / "reports" / "empirical_benchmark_report.md"),
        help="Destination path for Markdown benchmark report"
    )
    parser.add_argument(
        "--mode", choices=["both", "int8", "fp32"], default="both",
        help="Inference mode to evaluate: both (A/B comparison), int8, or fp32 (default: both)"
    )
    return parser.parse_args()


def load_test_data(dataset_path: Path, sample_size: int = 1000) -> np.ndarray:
    """Load real network flow vectors or synthesize fallback evaluation matrix."""
    if dataset_path.is_file():
        df = pd.read_csv(dataset_path)
        cols = [c for c in FEATURE_NAMES_15 if c in df.columns]
        if len(cols) == 15:
            arr = df[cols].to_numpy(dtype=np.float32)
            if len(arr) > sample_size:
                rng = np.random.RandomState(RANDOM_STATE)
                idx = rng.choice(len(arr), size=sample_size, replace=False)
                arr = arr[idx]
            return arr
    rng = np.random.RandomState(RANDOM_STATE)
    return rng.uniform(0.0, 100.0, size=(sample_size, 15)).astype(np.float32)


def print_comparison_table(comp) -> None:
    """Print ASCII comparison table to stdout with dynamic pipeline throughput."""
    b, o = comp.baseline, comp.optimized
    sep = "+" + "-" * 26 + "+" + "-" * 22 + "+" + "-" * 22 + "+" + "-" * 17 + "+"
    print("\n" + "=" * 91)
    print("           EDGEGUARD NIDS: ON-DEVICE CPU INFERENCE BENCHMARK REPORT")
    print("=" * 91)
    print(f"| {'Metric':<24} | {'Baseline (FP32)':<20} | {'Optimized (INT8)':<20} | {'Impact / Delta':<15} |")
    print(sep)
    med_ratio = b.latency.median_us / max(0.001, o.latency.median_us)
    b_pipe = f"{b.pipeline_latency.throughput_fps:,.1f} fps" if b.pipeline_latency else "-"
    o_pipe = f"{o.pipeline_latency.throughput_fps:,.1f} fps" if o.pipeline_latency else "-"
    pipe_diff = f"{o.pipeline_latency.throughput_fps - b.pipeline_latency.throughput_fps:+,.1f}" if (b.pipeline_latency and o.pipeline_latency) else "-"
    b_rss = f"{b.rss_delta_mb:.2f} MB" if (b.rss_delta_mb is not None and math.isfinite(b.rss_delta_mb)) else "N/A"
    o_rss = f"{o.rss_delta_mb:.2f} MB" if (o.rss_delta_mb is not None and math.isfinite(o.rss_delta_mb)) else "N/A"
    d_rss = f"Delta: {comp.ram_reduction_mb:.2f} MB" if (comp.ram_reduction_mb is not None and math.isfinite(comp.ram_reduction_mb)) else "Delta: N/A"
    rows = [
        ("Model Size (KB)", f"{b.file_size_kb:.2f} KB", f"{o.file_size_kb:.2f} KB", f"-{comp.size_reduction_pct:.2f}%"),
        ("Mean Latency (us)", f"{b.latency.mean_us:.2f} us", f"{o.latency.mean_us:.2f} us", f"{comp.speedup_ratio:.2f}x"),
        ("Median Latency (us)", f"{b.latency.median_us:.2f} us", f"{o.latency.median_us:.2f} us", f"{med_ratio:.2f}x (L1 SIMD)"),
        ("P90 Latency (us)", f"{b.latency.p90_us:.2f} us", f"{o.latency.p90_us:.2f} us", "-"),
        ("P95 Latency (us)", f"{b.latency.p95_us:.2f} us", f"{o.latency.p95_us:.2f} us", "-"),
        ("P99 Latency (us)", f"{b.latency.p99_us:.2f} us", f"{o.latency.p99_us:.2f} us", "-"),
        ("Raw Throughput", f"{b.latency.throughput_fps:,.1f} fps", f"{o.latency.throughput_fps:,.1f} fps", f"{o.latency.throughput_fps - b.latency.throughput_fps:+,.1f}"),
        ("Pipeline Throughput", b_pipe, o_pipe, pipe_diff),
        ("Dynamic RAM RSS", b_rss, o_rss, d_rss),
        ("Agreement Rate", "-", f"{comp.agreement_rate_pct:.2f}%", "PASSED" if comp.agreement_rate_pct >= 98.0 else "REVIEW"),
    ]
    for m, col1, col2, col3 in rows:
        print(f"| {m:<24} | {col1:<20} | {col2:<20} | {col3:<15} |")
    print(sep + "\n")


def main() -> int:
    """Execute latency and memory benchmarking suite."""
    args = parse_args()
    data_path = Path(args.dataset)
    test_vectors = load_test_data(data_path, sample_size=max(args.iterations, 1000))
    print(f"Loaded {len(test_vectors)} test vectors for CPU runtime benchmark.")

    if args.mode == "both":
        eng_fp32 = InferenceEngine(mode="fp32")
        eng_int8 = InferenceEngine(mode="int8")
        print(f"Running A/B benchmark (iterations={args.iterations}, warmup={args.warmup})...")
        comp = BenchmarkHarness.compare_ab(
            eng_fp32, eng_int8, test_vectors, iterations=args.iterations, warmup=args.warmup
        )
        print_comparison_table(comp)
        BenchmarkHarness.export_json(comp, args.output_json)
        print(f"Saved JSON metrics to: {args.output_json}")
        BenchmarkHarness.export_markdown(comp, args.output_md)
        print(f"Saved Markdown report to: {args.output_md}")
    else:
        eng = InferenceEngine(mode=args.mode)
        res = BenchmarkHarness.profile_engine(
            eng, test_vectors, iterations=args.iterations, warmup=args.warmup
        )
        lat = res.latency
        pipe = f", Pipeline={res.pipeline_latency.throughput_fps:,.1f} fps" if res.pipeline_latency else ""
        rss_str = f"{res.rss_delta_mb:.2f} MB" if (res.rss_delta_mb is not None and math.isfinite(res.rss_delta_mb)) else "N/A"
        print(f"\nModel: {res.model_name} ({res.mode.upper()}) | Size: {res.file_size_kb:.2f} KB | RSS: {rss_str}")
        print(f"Latency: Mean={lat.mean_us:.2f}us, P95={lat.p95_us:.2f}us, Raw Throughput={lat.throughput_fps:,.1f} fps{pipe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
