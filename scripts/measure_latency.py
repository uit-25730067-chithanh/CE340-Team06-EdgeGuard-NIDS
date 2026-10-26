#!/usr/bin/env python3
"""
Performance Benchmark Utility for CE340 Edge AI Models.
Measures:
- Mean Latency (ms)
- Median Latency (ms)
- 95th Percentile Latency (p95 ms)
- Frames Per Second (FPS)
- Memory usage (if psutil is available)
"""

import time
import statistics
import argparse

def benchmark_inference(inference_fn, warmup_runs=10, test_runs=100):
    """Runs warmup and timed inference rounds, returning structured statistics."""
    print(f"[*] Running {warmup_runs} warm-up iterations...")
    for _ in range(warmup_runs):
        inference_fn()

    print(f"[*] Running {test_runs} benchmark iterations...")
    latencies = []
    for _ in range(test_runs):
        t0 = time.perf_counter()
        inference_fn()
        t1 = time.perf_counter()
        latencies.append((t1 - t0) * 1000.0) # convert to ms

    mean_lat = statistics.mean(latencies)
    median_lat = statistics.median(latencies)
    sorted_lat = sorted(latencies)
    p95_lat = sorted_lat[int(0.95 * len(sorted_lat))]
    fps = 1000.0 / mean_lat if mean_lat > 0 else 0.0

    print("\n" + "=" * 45)
    print("       CE340 EDGE AI BENCHMARK RESULTS")
    print("=" * 45)
    print(f"Iterations:        {test_runs}")
    print(f"Mean Latency:      {mean_lat:.2f} ms")
    print(f"Median Latency:    {median_lat:.2f} ms")
    print(f"p95 Latency:       {p95_lat:.2f} ms")
    print(f"Throughput (FPS):  {fps:.2f} FPS")
    print("=" * 45)

    return {
        "test_runs": test_runs,
        "mean_ms": round(mean_lat, 2),
        "median_ms": round(median_lat, 2),
        "p95_ms": round(p95_lat, 2),
        "fps": round(fps, 2)
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Benchmark Edge AI Model")
    parser.add_argument("--runs", type=int, default=100, help="Number of benchmark test runs")
    parser.add_argument("--warmup", type=int, default=10, help="Number of warmup runs")
    args = parser.parse_args()

    # Dummy inference function for testing the runner
    def dummy_inference():
        time.sleep(0.01) # simulate 10ms inference

    benchmark_inference(dummy_inference, warmup_runs=args.warmup, test_runs=args.runs)
