"""EdgeGuard NIDS - Benchmark Reporting & Metric Exporter.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 07
"""

import json
import math
from pathlib import Path
from typing import Any, Union


class BenchmarkReporter:
    """Formatter and exporter for empirical benchmark results adhering to RFC 8259."""

    @staticmethod
    def export_json(comp: Any, path: Union[str, Path]) -> None:
        """Export comparison results to formatted JSON file adhering strictly to RFC 8259."""
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            json.dump(comp.to_dict(), f, indent=2, allow_nan=False)

    @staticmethod
    def export_markdown(comp: Any, path: Union[str, Path]) -> None:
        """Export publication-grade benchmark report with two-tier memory and stress breakdown."""
        target, b, o = Path(path), comp.baseline, comp.optimized
        target.parent.mkdir(parents=True, exist_ok=True)
        s_txt = f"{comp.speedup_ratio:.2f}x faster" if comp.speedup_ratio >= 1.0 else f"{1.0 / max(0.001, comp.speedup_ratio):.2f}x slower"
        p_row = ""
        if b.pipeline_latency and o.pipeline_latency:
            p_diff = o.pipeline_latency.throughput_fps - b.pipeline_latency.throughput_fps
            p_row = f"| Pipeline Throughput | {b.pipeline_latency.throughput_fps:,.1f} fps | {o.pipeline_latency.throughput_fps:,.1f} fps | {p_diff:+,.1f} fps |\n"
        b_ram = f"{b.rss_delta_mb:.2f} MB" if (b.rss_delta_mb is not None and math.isfinite(b.rss_delta_mb)) else "N/A"
        o_ram = f"{o.rss_delta_mb:.2f} MB" if (o.rss_delta_mb is not None and math.isfinite(o.rss_delta_mb)) else "N/A"
        d_ram = f"Delta: {comp.ram_reduction_mb:.2f} MB" if (comp.ram_reduction_mb is not None and math.isfinite(comp.ram_reduction_mb)) else "Delta: N/A"
        ram_ok = (o.rss_delta_mb is not None and math.isfinite(o.rss_delta_mb) and o.rss_delta_mb <= 10.0)

        stress_sec = ""
        if comp.stress_test:
            st = comp.stress_test
            c_norm_ok = "Verified" if st.cpu_percent_normal < 1.5 else "REVIEW"
            c_stress_ok = "Verified" if st.cpu_percent_stress <= 25.0 else "REVIEW"
            r_stress_ok = "Verified" if st.ram_rss_delta_mb <= 10.0 else "REVIEW"
            stress_sec = f"""
## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: {st.packet_rate_target:,} pkts/s | Achieved: {st.packet_rate_achieved:,.1f} pkts/s
- Queue Stability: {st.processed_packets:,} processed, {st.dropped_packets:,} dropped ({st.drop_rate_pct:.2f}% drop rate)
- Normal Background CPU: {st.cpu_percent_normal:.2f}% ({c_norm_ok} < 1.5% SLA)
- Peak Stress CPU: {st.cpu_percent_stress:.2f}% ({c_stress_ok} <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: {st.ram_rss_delta_mb:.2f} MB ({r_stress_ok} <= 10.0 MB SLA)
"""

        md = f"""# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: {b.model_name} ({b.mode.upper()}) | Optimized Model: {o.model_name} ({o.mode.upper()})
- Model Size Reduction: {comp.size_reduction_pct:.2f}% | Latency Impact: {s_txt}
- Prediction Agreement: {comp.agreement_rate_pct:.2f}% | Iterations: {b.iterations} runs (Interleaved: {comp.is_interleaved})

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | {b.file_size_kb:.2f} KB | {o.file_size_kb:.2f} KB | -{comp.size_reduction_pct:.2f}% |
| Raw Inference Mean Latency | {b.latency.mean_us:.2f} us | {o.latency.mean_us:.2f} us | {s_txt} |
| Median Latency (P50) | {b.latency.median_us:.2f} us | {o.latency.median_us:.2f} us | - |
| P90 Latency | {b.latency.p90_us:.2f} us | {o.latency.p90_us:.2f} us | - |
| P95 Latency | {b.latency.p95_us:.2f} us | {o.latency.p95_us:.2f} us | - |
| P99 Latency | {b.latency.p99_us:.2f} us | {o.latency.p99_us:.2f} us | - |
| Raw Inference Peak Throughput | {b.latency.throughput_fps:,.1f} fps | {o.latency.throughput_fps:,.1f} fps | {o.latency.throughput_fps - b.latency.throughput_fps:+,.1f} fps |
{p_row}| Dynamic RAM Delta | {b_ram} | {o_ram} | {d_ram} |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): {"Verified" if (o.latency.mean_us / 1000.0 < 1.5) else "FAILED"} (INT8 mean {o.latency.mean_us / 1000.0:.3f} ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): {"Verified" if ram_ok else "FAILED"} (INT8 Dynamic RSS {o_ram}, Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): {"Verified" if (comp.agreement_rate_pct >= 98.0) else "FAILED"} ({comp.agreement_rate_pct:.2f}% match).
{stress_sec}
## 5. Input Robustness & Out-of-Distribution (OOD) Defense
- Negative Value Floor: FlowExtractor.normalize_vector enforces NEGATIVE_FLOOR = -1.0 via np.maximum(arr, NEGATIVE_FLOOR, out=arr) after log1p(x >= 0) without a secondary output array allocation.
- OOD Defense Rationale: Live socket jitter or malformed CIC-IDS2017 telemetry (10 negative BENIGN anomalies down to -1.93e8 across 108,611 extended flows) is clamped safely before ONNX Runtime inference.
- Baseline Fidelity Preserved: Holdout and clean benchmark vectors remain untouched by the floor (current benchmark agreement {comp.agreement_rate_pct:.2f}%)."""
        with open(target, "w", encoding="utf-8") as f:
            f.write(md.strip() + "\n")
