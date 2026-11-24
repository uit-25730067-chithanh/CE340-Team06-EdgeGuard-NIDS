"""EdgeGuard NIDS - Edge AI Inference Engine & Benchmark Module.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Engine Runtime, Benchmark Harness & Stress Profiling)
"""

from .benchmark import (
    BenchmarkHarness,
    BenchmarkResult,
    ComparisonResult,
    LatencyStats,
    StressTestMetrics,
)
from .benchmark_memory import measure_rss_delta_mb
from .benchmark_reporter import BenchmarkReporter
from .benchmark_stress import StressProfiler
from .benchmark_types import compute_latency_stats
from .inference_engine import InferenceEngine

__all__ = [
    "InferenceEngine",
    "BenchmarkHarness",
    "BenchmarkReporter",
    "BenchmarkResult",
    "ComparisonResult",
    "LatencyStats",
    "StressTestMetrics",
    "StressProfiler",
    "compute_latency_stats",
    "measure_rss_delta_mb",
]
