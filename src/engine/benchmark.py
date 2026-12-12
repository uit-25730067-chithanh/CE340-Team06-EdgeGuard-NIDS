"""EdgeGuard NIDS - CPU Runtime Benchmark and A/B Testing Harness.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 07
"""

import time
from typing import Any, Optional, Tuple
import numpy as np

from .benchmark_reporter import BenchmarkReporter
from .benchmark_stress import StressProfiler
from .benchmark_types import (
    BenchmarkResult,
    ComparisonResult,
    LatencyStats,
    StressTestMetrics,
    compute_latency_stats,
)
from .inference_engine import FlowRecord, InferenceEngine

__all__ = [
    "BenchmarkHarness",
    "BenchmarkResult",
    "ComparisonResult",
    "LatencyStats",
    "StressTestMetrics",
]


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
        return compute_latency_stats(lats)

    @staticmethod
    def measure_latency_interleaved(
        engine_fp32: InferenceEngine, engine_int8: InferenceEngine,
        test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100
    ) -> Tuple[LatencyStats, LatencyStats]:
        """Measure FP32 & INT8 latency in interleaved alternating order to eliminate OS jitter."""
        if iterations <= 0:
            raise ValueError(f"iterations must be positive, got {iterations}.")
        if warmup < 0:
            raise ValueError(f"warmup must be non-negative, got {warmup}.")
        if test_vectors is None or (hasattr(test_vectors, "__len__") and len(test_vectors) == 0):
            raise ValueError("test_vectors cannot be empty for latency measurement.")
        arr = engine_fp32.preprocess(test_vectors)
        if len(arr) == 0:
            raise ValueError("test_vectors cannot be empty for latency measurement.")
        n = len(arr)
        # Strict warmup: run both models, strictly discarding timing
        for i in range(warmup):
            engine_fp32.session.run(None, {engine_fp32.input_name: arr[i % n : (i % n) + 1]})
            engine_int8.session.run(None, {engine_int8.input_name: arr[i % n : (i % n) + 1]})
        lats_b, lats_o = [], []
        for i in range(iterations):
            e1, e2 = (engine_fp32, engine_int8) if (i % 2 == 0) else (engine_int8, engine_fp32)
            t0 = time.perf_counter_ns()
            e1.session.run(None, {e1.input_name: arr[i % n : (i % n) + 1]})
            lat1 = (time.perf_counter_ns() - t0) / 1000.0
            t1 = time.perf_counter_ns()
            e2.session.run(None, {e2.input_name: arr[i % n : (i % n) + 1]})
            lat2 = (time.perf_counter_ns() - t1) / 1000.0
            if i % 2 == 0:
                lats_b.append(lat1); lats_o.append(lat2)
            else:
                lats_o.append(lat1); lats_b.append(lat2)
        return compute_latency_stats(lats_b), compute_latency_stats(lats_o)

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
        is_rec = isinstance(test_vectors, FlowRecord) or (
            isinstance(test_vectors, (list, tuple)) and len(test_vectors) > 0 and isinstance(test_vectors[0], FlowRecord)
        )
        if is_rec:
            items = [test_vectors] if isinstance(test_vectors, FlowRecord) else list(test_vectors)
            n = len(items)
        else:
            arr = np.asarray(test_vectors, dtype=np.float32)
            if arr.ndim == 0:
                raise ValueError("test_vectors cannot be scalar for pipeline latency measurement.")
            arr = arr.reshape(1, -1) if arr.ndim == 1 else arr
            if arr.ndim != 2 or len(arr) == 0 or arr.shape[1] == 0:
                raise ValueError(f"Invalid test_vectors shape {arr.shape} for pipeline latency.")
            items, n, is_rec = arr, len(arr), False

        lats = []
        for i in range(warmup):
            engine.predict(items[i % n] if is_rec else items[i % n : (i % n) + 1])
        for i in range(iterations):
            t0 = time.perf_counter_ns()
            engine.predict(items[i % n] if is_rec else items[i % n : (i % n) + 1])
            lats.append((time.perf_counter_ns() - t0) / 1000.0)
        return compute_latency_stats(lats)

    measure_rss_delta_mb = staticmethod(StressProfiler.measure_rss_delta_mb)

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
        test_vectors: np.ndarray, iterations: int = 1000, warmup: int = 100,
        interleaved: bool = True, stress_test: Optional[StressTestMetrics] = None,
    ) -> ComparisonResult:
        """Run empirical A/B comparison between baseline FP32 and optimized INT8."""
        info_b = engine_fp32.get_model_info()
        info_o = engine_int8.get_model_info()
        if interleaved:
            lat_b, lat_o = cls.measure_latency_interleaved(engine_fp32, engine_int8, test_vectors, iterations, warmup)
            pipe_b = cls.measure_pipeline_latency(engine_fp32, test_vectors, iterations, warmup)
            pipe_o = cls.measure_pipeline_latency(engine_int8, test_vectors, iterations, warmup)
            rss_b = cls.measure_rss_delta_mb(engine_fp32.model_path)
            rss_o = cls.measure_rss_delta_mb(engine_int8.model_path)
            base = BenchmarkResult(str(info_b["model_name"]), str(info_b["mode"]), float(info_b["size_kb"]), lat_b, rss_b, iterations, pipe_b)
            opt = BenchmarkResult(str(info_o["model_name"]), str(info_o["mode"]), float(info_o["size_kb"]), lat_o, rss_o, iterations, pipe_o)
        else:
            base = cls.profile_engine(engine_fp32, test_vectors, iterations, warmup)
            opt = cls.profile_engine(engine_int8, test_vectors, iterations, warmup)
        preds_b, _, _ = engine_fp32.predict_batch(test_vectors)
        preds_o, _, _ = engine_int8.predict_batch(test_vectors)
        return ComparisonResult(
            baseline=base, optimized=opt,
            speedup_ratio=base.latency.mean_us / max(0.001, opt.latency.mean_us),
            size_reduction_pct=(1.0 - (opt.file_size_kb / max(0.001, base.file_size_kb))) * 100.0,
            ram_reduction_mb=base.rss_delta_mb - opt.rss_delta_mb,
            agreement_rate_pct=float(np.mean(preds_b == preds_o)) * 100.0,
            is_interleaved=interleaved, stress_test=stress_test,
        )

    run_stress_test = staticmethod(StressProfiler.run_stress_test)
    run_concurrent_stress_test = staticmethod(StressProfiler.run_concurrent_stress_test)
    export_json = staticmethod(BenchmarkReporter.export_json)
    export_markdown = staticmethod(BenchmarkReporter.export_markdown)
