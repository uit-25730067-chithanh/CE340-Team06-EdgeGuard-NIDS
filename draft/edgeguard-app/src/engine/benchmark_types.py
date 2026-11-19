"""EdgeGuard NIDS - Dataclasses and Data Types for CPU Benchmark Harness.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
"""

from dataclasses import asdict, dataclass
import math
from typing import Any, Dict, Optional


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

    def to_dict(self) -> Dict[str, float]:
        return asdict(self)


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

    def to_dict(self) -> Dict[str, Any]:
        return {
            "baseline": self.baseline.to_dict(),
            "optimized": self.optimized.to_dict(),
            "speedup_ratio": round(self.speedup_ratio, 2),
            "size_reduction_pct": round(self.size_reduction_pct, 2),
            "ram_reduction_mb": clean_finite_float(self.ram_reduction_mb, 2),
            "agreement_rate_pct": round(self.agreement_rate_pct, 2),
        }
