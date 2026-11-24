"""EdgeGuard NIDS - Standalone Empirical Latency, Memory & Stress Measurement CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Benchmark Harness, Interleaved Percentiles & Stress Profiling)
"""

import argparse
import math
from pathlib import Path
import sys
import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))

from src.config import FEATURE_NAMES_15, RANDOM_STATE  # noqa: E402
from src.engine import BenchmarkHarness, InferenceEngine  # noqa: E402


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for latency measurement harness."""
    parser = argparse.ArgumentParser(description="EdgeGuard NIDS on-device inference latency benchmark.")
    parser.add_argument("--iterations", type=int, default=1000, help="Number of measurement runs (default: 1000)")
    parser.add_argument("--warmup", type=int, default=100, help="Number of warmup iterations (default: 100)")
    parser.add_argument("--dataset", type=str, default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    parser.add_argument("--output-json", type=str, default=str(APP_DIR / "reports" / "empirical_benchmark_metrics.json"))
    parser.add_argument("--output-md", type=str, default=str(APP_DIR / "reports" / "empirical_benchmark_report.md"))
    parser.add_argument("--mode", choices=["both", "int8", "fp32"], default="both")
    parser.add_argument("--interleaved", dest="interleaved", action="store_true", default=True)
    parser.add_argument("--no-interleaved", dest="interleaved", action="store_false")
    parser.add_argument("--stress-test", action="store_true", default=False, help="Run packet flood stress test")
    parser.add_argument("--stress-rate", type=int, default=10000, help="Stress target rate in pkts/s (default: 10000)")
    parser.add_argument("--stress-duration", type=float, default=1.5, help="Stress duration in seconds (default: 1.5)")
    parser.add_argument("--concurrent", action="store_true", default=False, help="Run asymmetric concurrent stress test")
    parser.add_argument("--consumer-delay", type=float, default=0.0002, help="Consumer delay in seconds (default: 0.0002)")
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
    if comp.stress_test:
        st = comp.stress_test
        print("=" * 91)
        print("           HIGH-LOAD STRESS PROFILING (5,000 - 10,000 PKTS/S)")
        print("=" * 91)
        print(f"Target Rate: {st.packet_rate_target:,} pkts/s | Achieved: {st.packet_rate_achieved:,.1f} pkts/s | Duration: {st.duration_sec:.2f}s")
        print(f"Queue: Total={st.total_packets:,}, Processed={st.processed_packets:,}, Dropped={st.dropped_packets:,} ({st.drop_rate_pct:.2f}%)")
        print(f"CPU Load: Normal={st.cpu_percent_normal:.2f}% (SLA < 1.5%), Stress={st.cpu_percent_stress:.2f}% (SLA <= 25.0%)")
        print(f"RAM RSS: Start={st.ram_rss_start_mb:.2f} MB, End={st.ram_rss_end_mb:.2f} MB, Delta={st.ram_rss_delta_mb:.2f} MB (SLA <= 10.0 MB)")
        print("=" * 91 + "\n")


def main() -> int:
    """Execute latency, memory and stress benchmarking suite."""
    args = parse_args()
    data_path = Path(args.dataset)
    test_vectors = load_test_data(data_path, sample_size=max(args.iterations, 1000))
    print(f"Loaded {len(test_vectors)} test vectors for CPU runtime benchmark.")

    stress_metrics = None
    if args.stress_test:
        if args.concurrent:
            print(f"Executing concurrent stress test ({args.stress_rate:,} pkts/s, delay={args.consumer_delay:.4f}s)...")
            stress_metrics = BenchmarkHarness.run_concurrent_stress_test(
                target_rate=args.stress_rate, duration_sec=args.stress_duration,
                consumer_delay_sec=args.consumer_delay,
            )
        else:
            print(f"Executing high-load stress test ({args.stress_rate:,} pkts/s, duration={args.stress_duration:.1f}s)...")
            stress_metrics = BenchmarkHarness.run_stress_test(
                target_rate=args.stress_rate, duration_sec=args.stress_duration
            )

    if args.mode == "both":
        eng_fp32 = InferenceEngine(mode="fp32")
        eng_int8 = InferenceEngine(mode="int8")
        mode_str = "Interleaved A/B" if args.interleaved else "Sequential A/B"
        print(f"Running {mode_str} benchmark (iterations={args.iterations}, warmup={args.warmup})...")
        comp = BenchmarkHarness.compare_ab(
            eng_fp32, eng_int8, test_vectors, iterations=args.iterations, warmup=args.warmup,
            interleaved=args.interleaved, stress_test=stress_metrics,
        )
        print_comparison_table(comp)
        BenchmarkHarness.export_json(comp, args.output_json)
        print(f"Saved JSON metrics to: {args.output_json}")
        BenchmarkHarness.export_markdown(comp, args.output_md)
        print(f"Saved Markdown report to: {args.output_md}")
    else:
        eng = InferenceEngine(mode=args.mode)
        res = BenchmarkHarness.profile_engine(eng, test_vectors, iterations=args.iterations, warmup=args.warmup)
        lat = res.latency
        pipe = f", Pipeline={res.pipeline_latency.throughput_fps:,.1f} fps" if res.pipeline_latency else ""
        rss_str = f"{res.rss_delta_mb:.2f} MB" if (res.rss_delta_mb is not None and math.isfinite(res.rss_delta_mb)) else "N/A"
        print(f"\nModel: {res.model_name} ({res.mode.upper()}) | Size: {res.file_size_kb:.2f} KB | RSS: {rss_str}")
        print(f"Latency: Mean={lat.mean_us:.2f}us, P95={lat.p95_us:.2f}us, Raw Throughput={lat.throughput_fps:,.1f} fps{pipe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
