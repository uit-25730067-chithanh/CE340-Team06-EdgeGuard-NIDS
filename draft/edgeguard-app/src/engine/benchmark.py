"""EdgeGuard NIDS - CPU Runtime Benchmark and A/B Testing Harness.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 02
"""

import subprocess, sys, time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
import numpy as np

from .benchmark_reporter import BenchmarkReporter
from .inference_engine import FlowRecord, InferenceEngine


@dataclass
class LatencyStats:
    mean_us: float; median_us: float; p90_us: float; p95_us: float
    p99_us: float; min_us: float; max_us: float; std_us: float; throughput_fps: float

    def to_dict(self) -> Dict[str, float]:
        return asdict(self)


def _compute_latency_stats(latencies_us: List[float]) -> LatencyStats:
    lat = np.asarray(latencies_us, dtype=np.float64)
    m_us = round(float(np.mean(lat)), 2)
    return LatencyStats(
        mean_us=m_us, median_us=round(float(np.median(lat)), 2),
        p90_us=round(float(np.percentile(lat, 90)), 2), p95_us=round(float(np.percentile(lat, 95)), 2),
        p99_us=round(float(np.percentile(lat, 99)), 2), min_us=round(float(np.min(lat)), 2),
        max_us=round(float(np.max(lat)), 2), std_us=round(float(np.std(lat)), 2),
        throughput_fps=round((1_000_000.0 / m_us) if m_us > 0 else 0.0, 1),
    )


@dataclass
class BenchmarkResult:
    model_name: str; mode: str; file_size_kb: float
    latency: LatencyStats; rss_delta_mb: float; iterations: int
    pipeline_latency: Optional[LatencyStats] = None

    def to_dict(self) -> Dict[str, Any]:
        res = asdict(self)
        res["latency"] = self.latency.to_dict()
        if self.pipeline_latency:
            res["pipeline_latency"] = self.pipeline_latency.to_dict()
        res["rss_delta_mb"] = None if (self.rss_delta_mb is None or np.isnan(self.rss_delta_mb)) else round(float(self.rss_delta_mb), 2)
        return res


@dataclass
class ComparisonResult:
    baseline: BenchmarkResult; optimized: BenchmarkResult
    speedup_ratio: float; size_reduction_pct: float
    ram_reduction_mb: float; agreement_rate_pct: float

    def to_dict(self) -> Dict[str, Any]:
        ram_red = None if (self.ram_reduction_mb is None or np.isnan(self.ram_reduction_mb)) else round(float(self.ram_reduction_mb), 2)
        return {
            "baseline": self.baseline.to_dict(), "optimized": self.optimized.to_dict(),
            "speedup_ratio": round(self.speedup_ratio, 2),
            "size_reduction_pct": round(self.size_reduction_pct, 2),
            "ram_reduction_mb": ram_red,
            "agreement_rate_pct": round(self.agreement_rate_pct, 2),
        }


class BenchmarkHarness:
    """Core benchmark harness for on-device CPU inference and memory profiling."""

    @staticmethod
    def measure_latency(
        engine: InferenceEngine, test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100
    ) -> LatencyStats:
        """Measure raw inference latency percentiles with nanosecond resolution."""
        if iterations <= 0:
            raise ValueError(f"iterations must be positive, got {iterations}.")
        if warmup < 0:
            raise ValueError(f"warmup must be non-negative, got {warmup}.")
        if test_vectors is None or (hasattr(test_vectors, "__len__") and len(test_vectors) == 0):
            raise ValueError("test_vectors cannot be empty for latency measurement.")
        arr = engine.preprocess(test_vectors)
        if len(arr) == 0:
            raise ValueError("test_vectors cannot be empty for latency measurement.")
        n, lats = len(arr), []
        for i in range(warmup):
            engine.session.run(None, {engine.input_name: arr[i % n : (i % n) + 1]})
        for i in range(iterations):
            t0 = time.perf_counter_ns()
            engine.session.run(None, {engine.input_name: arr[i % n : (i % n) + 1]})
            lats.append((time.perf_counter_ns() - t0) / 1000.0)
        return _compute_latency_stats(lats)

    @staticmethod
    def measure_pipeline_latency(
        engine: InferenceEngine, test_vectors: Any, iterations: int = 1000, warmup: int = 100
    ) -> LatencyStats:
        """Measure end-to-end pipeline latency (preprocessing + ONNX inference) per sample."""
        if iterations <= 0:
            raise ValueError(f"iterations must be positive, got {iterations}.")
        if warmup < 0:
            raise ValueError(f"warmup must be non-negative, got {warmup}.")
        if test_vectors is None or (hasattr(test_vectors, "__len__") and len(test_vectors) == 0):
            raise ValueError("test_vectors cannot be empty for latency measurement.")
        is_rec = (FlowRecord is not None and isinstance(test_vectors, FlowRecord)) or (
            FlowRecord is not None and isinstance(test_vectors, (list, tuple))
            and len(test_vectors) > 0 and isinstance(test_vectors[0], FlowRecord)
        )
        if is_rec:
            items, n = ([test_vectors] if isinstance(test_vectors, FlowRecord) else list(test_vectors)), (1 if isinstance(test_vectors, FlowRecord) else len(test_vectors))
        else:
            arr = np.asarray(test_vectors, dtype=np.float32)
            if arr.ndim == 0:
                raise ValueError("test_vectors cannot be scalar for pipeline latency measurement.")
            if arr.ndim == 1:
                arr = arr.reshape(1, -1)
            elif arr.ndim != 2:
                raise ValueError(f"test_vectors must be 1D or 2D array, got {arr.ndim}D array")
            if len(arr) == 0 or arr.shape[1] == 0:
                raise ValueError("test_vectors cannot be empty for latency measurement.")
            items, n, is_rec = arr, len(arr), False

        lats = []
        if is_rec:
            for i in range(warmup):
                engine.predict(items[i % n])
            for i in range(iterations):
                t0 = time.perf_counter_ns()
                engine.predict(items[i % n])
                lats.append((time.perf_counter_ns() - t0) / 1000.0)
        else:
            for i in range(warmup):
                engine.predict(items[i % n : (i % n) + 1])
            for i in range(iterations):
                t0 = time.perf_counter_ns()
                engine.predict(items[i % n : (i % n) + 1])
                lats.append((time.perf_counter_ns() - t0) / 1000.0)
        return _compute_latency_stats(lats)

    @staticmethod
    def measure_rss_delta_mb(model_path: Union[str, Path], input_dim: int = 13) -> float:
        """Measure clean on-device RAM RSS delta in an isolated sub-process with timeout."""
        p = Path(model_path)
        if not p.is_file():
            raise FileNotFoundError(f"Target model file not found: {p}")
        code = (
            "import psutil, sys, numpy as np, onnxruntime as ort; "
            "p = psutil.Process(); m0 = p.memory_info().rss; "
            "s = ort.InferenceSession(sys.argv[1], providers=['CPUExecutionProvider']); "
            "s.run(None, {s.get_inputs()[0].name: np.zeros((1, int(sys.argv[2])), dtype=np.float32)}); "
            "print((psutil.Process().memory_info().rss - m0) / (1024.0 * 1024.0))"
        )
        try:
            res = subprocess.run([sys.executable, "-c", code, str(p), str(input_dim)],
                                 capture_output=True, text=True, check=True, timeout=30.0)
            return max(0.0, round(float(res.stdout.strip()), 2))
        except Exception as e:
            raise RuntimeError(f"Subprocess memory profiling failed: {e}") from e

    @classmethod
    def profile_engine(
        cls, engine: InferenceEngine, test_vectors: np.ndarray, iterations: int = 1000,
        warmup: int = 100, measure_pipeline: bool = True
    ) -> BenchmarkResult:
        """Profile an individual inference engine instance."""
        info = engine.get_model_info()
        pipe_lat = cls.measure_pipeline_latency(engine, test_vectors, iterations, warmup) if measure_pipeline else None
        try:
            rss_mb = cls.measure_rss_delta_mb(engine.model_path)
        except RuntimeError:
            rss_mb = float("nan")
        return BenchmarkResult(
            model_name=str(info["model_name"]), mode=str(info["mode"]), file_size_kb=float(info["size_kb"]),
            latency=cls.measure_latency(engine, test_vectors, iterations, warmup),
            rss_delta_mb=rss_mb, iterations=iterations, pipeline_latency=pipe_lat,
        )

    @classmethod
    def compare_ab(
        cls, engine_fp32: InferenceEngine, engine_int8: InferenceEngine,
        test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100
    ) -> ComparisonResult:
        """Run empirical A/B comparison between baseline FP32 and optimized INT8."""
        base = cls.profile_engine(engine_fp32, test_vectors, iterations, warmup)
        opt = cls.profile_engine(engine_int8, test_vectors, iterations, warmup)
        preds_b, _, _ = engine_fp32.predict_batch(test_vectors)
        preds_o, _, _ = engine_int8.predict_batch(test_vectors)
        return ComparisonResult(
            baseline=base, optimized=opt, speedup_ratio=base.latency.mean_us / max(0.001, opt.latency.mean_us),
            size_reduction_pct=(1.0 - (opt.file_size_kb / max(0.001, base.file_size_kb))) * 100.0,
            ram_reduction_mb=base.rss_delta_mb - opt.rss_delta_mb,
            agreement_rate_pct=float(np.mean(preds_b == preds_o)) * 100.0,
        )

    export_json = staticmethod(BenchmarkReporter.export_json)
    export_markdown = staticmethod(BenchmarkReporter.export_markdown)
