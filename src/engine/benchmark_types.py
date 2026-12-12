"""EdgeGuard NIDS - Dataclasses and Data Types for CPU Benchmark Harness.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
"""

from dataclasses import asdict, dataclass
import math
from typing import Any, Dict, List, Optional
import numpy as np


def clean_finite_float(val: Optional[float], ndigits: int = 2) -> Optional[float]:
    """Clean float value to ensure RFC 8259 compliance (inf/nan -> null)."""
    if val is None or not math.isfinite(val):
        return None
    return round(float(val), ndigits)


@dataclass
class LatencyStats:
    mean_us: float
    median_us: float
    p90_us: float
    p95_us: float
    p99_us: float
    min_us: float
    max_us: float
    std_us: float
    throughput_fps: float

    def to_dict(self) -> Dict[str, Any]:
        return {
            "mean_us": clean_finite_float(self.mean_us, 2),
            "median_us": clean_finite_float(self.median_us, 2),
            "p90_us": clean_finite_float(self.p90_us, 2),
            "p95_us": clean_finite_float(self.p95_us, 2),
            "p99_us": clean_finite_float(self.p99_us, 2),
            "min_us": clean_finite_float(self.min_us, 2),
            "max_us": clean_finite_float(self.max_us, 2),
            "std_us": clean_finite_float(self.std_us, 2),
            "throughput_fps": clean_finite_float(self.throughput_fps, 1),
        }


def compute_latency_stats(latencies_us: List[float]) -> LatencyStats:
    """Compute comprehensive nanosecond-derived percentile latency statistics."""
    lat = np.asarray(latencies_us, dtype=np.float64)
    m_us = round(float(np.mean(lat)), 2)
    return LatencyStats(
        mean_us=m_us,
        median_us=round(float(np.median(lat)), 2),
        p90_us=round(float(np.percentile(lat, 90)), 2),
        p95_us=round(float(np.percentile(lat, 95)), 2),
        p99_us=round(float(np.percentile(lat, 99)), 2),
        min_us=round(float(np.min(lat)), 2),
        max_us=round(float(np.max(lat)), 2),
        std_us=round(float(np.std(lat)), 2),
        throughput_fps=round((1_000_000.0 / m_us) if m_us > 0 else 0.0, 1),
    )


@dataclass
class StressTestMetrics:
    packet_rate_target: int
    packet_rate_achieved: float
    duration_sec: float
    total_packets: int
    processed_packets: int
    dropped_packets: int
    drop_rate_pct: float
    cpu_percent_normal: float
    cpu_percent_stress: float
    ram_rss_start_mb: float
    ram_rss_end_mb: float
    ram_rss_delta_mb: float
    queue_max_size: int
    queue_overflow_count: int

    def to_dict(self) -> Dict[str, Any]:
        return {
            "packet_rate_target": int(self.packet_rate_target),
            "packet_rate_achieved": clean_finite_float(self.packet_rate_achieved, 1),
            "duration_sec": clean_finite_float(self.duration_sec, 2),
            "total_packets": int(self.total_packets),
            "processed_packets": int(self.processed_packets),
            "dropped_packets": int(self.dropped_packets),
            "drop_rate_pct": clean_finite_float(self.drop_rate_pct, 2),
            "cpu_percent_normal": clean_finite_float(self.cpu_percent_normal, 2),
            "cpu_percent_stress": clean_finite_float(self.cpu_percent_stress, 2),
            "ram_rss_start_mb": clean_finite_float(self.ram_rss_start_mb, 2),
            "ram_rss_end_mb": clean_finite_float(self.ram_rss_end_mb, 2),
            "ram_rss_delta_mb": clean_finite_float(self.ram_rss_delta_mb, 2),
            "queue_max_size": int(self.queue_max_size),
            "queue_overflow_count": int(self.queue_overflow_count),
        }


@dataclass
class BenchmarkResult:
    model_name: str
    mode: str
    file_size_kb: float
    latency: LatencyStats
    rss_delta_mb: Optional[float]
    iterations: int
    pipeline_latency: Optional[LatencyStats] = None

    def to_dict(self) -> Dict[str, Any]:
        res = asdict(self)
        res["latency"] = self.latency.to_dict()
        if self.pipeline_latency:
            res["pipeline_latency"] = self.pipeline_latency.to_dict()
        res["rss_delta_mb"] = clean_finite_float(self.rss_delta_mb, 2)
        return res


@dataclass
class ComparisonResult:
    baseline: BenchmarkResult
    optimized: BenchmarkResult
    speedup_ratio: float
    size_reduction_pct: float
    ram_reduction_mb: Optional[float]
    agreement_rate_pct: float
    is_interleaved: bool = False
    stress_test: Optional[StressTestMetrics] = None

    def to_dict(self) -> Dict[str, Any]:
        d = {
            "baseline": self.baseline.to_dict(),
            "optimized": self.optimized.to_dict(),
            "speedup_ratio": clean_finite_float(self.speedup_ratio, 2),
            "size_reduction_pct": clean_finite_float(self.size_reduction_pct, 2),
            "ram_reduction_mb": clean_finite_float(self.ram_reduction_mb, 2),
            "agreement_rate_pct": clean_finite_float(self.agreement_rate_pct, 2),
            "is_interleaved": bool(self.is_interleaved),
        }
        if self.stress_test is not None:
            d["stress_test"] = self.stress_test.to_dict()
        return d
