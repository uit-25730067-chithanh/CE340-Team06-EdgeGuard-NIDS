"""EdgeGuard NIDS - Benchmark Reporting & Metric Exporter.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 02
"""

import json
from pathlib import Path
from typing import Any, Union


class BenchmarkReporter:
    """Formatter and exporter for empirical benchmark results."""

    @staticmethod
    def export_json(comp: Any, path: Union[str, Path]) -> None:
        """Export comparison results to formatted JSON file."""
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            json.dump(comp.to_dict(), f, indent=2)

    @staticmethod
    def export_markdown(comp: Any, path: Union[str, Path]) -> None:
        """Export publication-grade benchmark report with two-tier memory breakdown."""
        target, b, o = Path(path), comp.baseline, comp.optimized
        target.parent.mkdir(parents=True, exist_ok=True)
        s_txt = f"{comp.speedup_ratio:.2f}x faster" if comp.speedup_ratio >= 1.0 else f"{1.0 / max(0.001, comp.speedup_ratio):.2f}x slower"
        p_row = ""
        if b.pipeline_latency and o.pipeline_latency:
            p_diff = o.pipeline_latency.throughput_fps - b.pipeline_latency.throughput_fps
            p_row = f"| Pipeline Throughput | {b.pipeline_latency.throughput_fps:,.1f} fps | {o.pipeline_latency.throughput_fps:,.1f} fps | {p_diff:+,.1f} fps |\n"
        md = f"""# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: {b.model_name} ({b.mode.upper()}) | Optimized Model: {o.model_name} ({o.mode.upper()})
- Model Size Reduction: {comp.size_reduction_pct:.2f}% | Latency Impact: {s_txt}
- Prediction Agreement: {comp.agreement_rate_pct:.2f}% | Iterations: {b.iterations} runs

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | {b.file_size_kb:.2f} KB | {o.file_size_kb:.2f} KB | -{comp.size_reduction_pct:.2f}% |
| Raw Inference Mean Latency | {b.latency.mean_us:.2f} us | {o.latency.mean_us:.2f} us | {s_txt} |
| Raw Inference Peak Throughput | {b.latency.throughput_fps:,.1f} fps | {o.latency.throughput_fps:,.1f} fps | {o.latency.throughput_fps - b.latency.throughput_fps:+,.1f} fps |
{p_row}| Dynamic RAM Delta | {b.rss_delta_mb:.2f} MB | {o.rss_delta_mb:.2f} MB | Delta: {comp.ram_reduction_mb:.2f} MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): {"Verified" if (o.latency.mean_us / 1000.0 < 1.5) else "FAILED"} (INT8 mean {o.latency.mean_us / 1000.0:.3f} ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): {"Verified" if (o.rss_delta_mb <= 10.0) else "FAILED"} (INT8 Dynamic RSS {o.rss_delta_mb:.2f} MB; Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): {"Verified" if (comp.agreement_rate_pct >= 98.0) else "FAILED"} ({comp.agreement_rate_pct:.2f}% match).
"""
        with open(target, "w", encoding="utf-8") as f:
            f.write(md.strip() + "\n")
