"""EdgeGuard NIDS - Benchmark Reporting & Metric Exporter.
CE340: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Phase 07
"""

import json
import math
from pathlib import Path
from typing import Any, Optional, Union

DEFAULT_EXTENDED_JSON = Path(__file__).resolve().parents[2] / "reports" / "phase07_extended_evaluation.json"
DEFAULT_LIVE_CPU_JSON = DEFAULT_EXTENDED_JSON.with_name("phase07_live_cpu.json")
LATENCY_SLA_MS, CPU_SLA_PCT = 2.0, 1.5  # CE340 acceptance criteria (AGENTS.md)
EXTENDED_HEADING = "## 6. Extended Accuracy Evaluation with Wilson 95% CI"
MODEL_LABELS = {
    "fp32_1dcnn": "1D-CNN FP32", "int8_1dcnn": "1D-CNN INT8 (dynamic QUInt8)",
    "decision_tree_depth3": "Decision tree, depth 3", "threshold_fwd_pkt_len_mean": "Single threshold on fwd_pkt_len_mean",
}


def _rate(r: dict) -> str:
    lo, hi = r["ci95"]
    return "N/A" if r["value"] is None else f"{r['value'] * 100:.2f}% [{lo * 100:.2f}, {hi * 100:.2f}]"


def _p(test: dict) -> str:
    """Exact McNemar p; below ~5e-324 it underflows to 0.0, so print the exact log10 value instead."""
    return f"log10 p = {test['log10_p_value']:.0f}" if test["p_value"] < 1e-16 else f"p = {test['p_value']:.3g}"


def _row(label: str, m: dict) -> str:
    h, e = m["holdout"], m["extended"]
    f1 = "N/A" if e["f1"] is None else f"{e['f1']:.4f}"
    return (f"| {label} | {_rate(h['accuracy'])} | {_rate(e['accuracy'])} | {_rate(e['recall'])} | "
            f"{_rate(e['precision'])} | {_rate(e['false_positive_rate'])} | {f1} |")


def render_extended_section(data: dict) -> str:
    """Section 6 of the benchmark report, rendered from reports/phase07_extended_evaluation.json."""
    d, dep = data["data"], data["deployed_threshold"]
    header = ["| Model | Holdout Accuracy | Extended Accuracy | Extended Recall | Extended Precision | Extended FPR "
              "| Extended F1 |", "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"]
    t, q = data["paired_tests"]["extended"]["fp32_vs_tree"], data["paired_tests"]["extended"]["fp32_vs_int8"]
    qd, ref = dep["paired_tests"]["extended"]["fp32_vs_int8"], data["plan_reference"]
    fn = {k: dep["models"][k]["extended"]["confusion"]["fn"] for k in dep["models"]}
    return "\n".join([
        EXTENDED_HEADING,
        f"- Data: {d['holdout']}-row holdout and {d['extended']:,} unused CIC-IDS2017 flows ({d['extended_benign']:,} BENIGN, "
        f"{d['extended_portscan']:,} PortScan). Baselines are fit on the {d['train']:,} training rows only. Batch "
        f"{data['method']['batch']}; intervals are Wilson 95% CIs (F1 is a point estimate).",
        f"- Decision rule (main table): {data['method']['decision_rule']}.",
        "",
        *header,
        *[_row(label, data["models"][key]) for key, label in MODEL_LABELS.items()],
        "",
        f"- Paired test on the extended set (exact McNemar): 1D-CNN FP32 alone correct on {t['only_a_correct']:,} flows, "
        f"depth-3 tree alone on {t['only_b_correct']:,} ({_p(t)}).",
        f"- FP32 vs INT8 on the extended set: FP32 alone correct on {q['only_a_correct']:,} flows, INT8 alone on "
        f"{q['only_b_correct']:,} ({_p(q)}).",
        "",
        f"At the deployed threshold P(PortScan) >= {dep['value']:g} ({dep['source']}):",
        "",
        *header,
        *[_row(MODEL_LABELS[key], dep["models"][key]) for key in dep["models"]],
        "",
        f"- At the deployed threshold, INT8 misses {fn['int8_1dcnn']} of {d['extended_portscan']} extended PortScan flows "
        f"versus {fn['fp32_1dcnn']} for FP32; FP32 alone correct on {qd['only_a_correct']:,} flows, INT8 alone on "
        f"{qd['only_b_correct']:,} ({_p(qd)}).",
        f"- Plan reference: the 96.15% / 91.6% baseline figures in the Phase 07 plan reproduce as a 5-fold CV on all 2,000 rows "
        f"({ref['tree_depth3_5fold_cv_on_all_2000']['mean'] * 100:.2f}%) and accuracy on all 2,000 rows "
        f"({ref['threshold_accuracy_on_all_2000'] * 100:.2f}%); they are not on the same rows as the 1D-CNN holdout figure.",
        f"- Limitation: {data['method']['limitation']}",
    ])


def render_live_cpu_line(path: Optional[Path]) -> str:
    """CPU criterion line from reports/phase07_live_cpu.json (scripts/measure_live_cpu.py); says so when not measured."""
    if path is None or not Path(path).is_file():
        return f"- Live CPU criterion (< {CPU_SLA_PCT}%): not measured (run scripts/measure_live_cpu.py)."
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    c, ok = d["cpu_one_core_pct"], d["cpu_one_core_pct"]["mean"] < CPU_SLA_PCT
    return (f"- Live CPU criterion (< {CPU_SLA_PCT}%, mean, % of one core): {'Verified' if ok else 'FAILED'} "
            f"({d['command']}, {d['duration_sec']} s, {d['packets_per_sec']} pkts/s, {d['logical_cpus']} logical CPUs on "
            f"{d['platform']}): mean {c['mean']:.2f}%, median {c['median']:.2f}%, P95 {c['p95']:.2f}%, max {c['max']:.2f}%; "
            f"whole machine mean {d['cpu_machine_pct']['mean']:.3f}%; process RSS {d['rss_mb_max']:.1f} MB.")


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
    def export_markdown(comp: Any, path: Union[str, Path], extended_json: Optional[Path] = DEFAULT_EXTENDED_JSON,
                        live_cpu_json: Optional[Path] = DEFAULT_LIVE_CPU_JSON) -> None:
        """Export publication-grade benchmark report; appends Section 6 when the Phase 07 evaluation JSON exists."""
        target, b, o = Path(path), comp.baseline, comp.optimized
        target.parent.mkdir(parents=True, exist_ok=True)
        s_txt = f"{comp.speedup_ratio:.2f}x faster" if comp.speedup_ratio >= 1.0 else f"{1.0 / max(0.001, comp.speedup_ratio):.2f}x slower"
        p_row = ""
        if b.pipeline_latency and o.pipeline_latency:
            p_diff = o.pipeline_latency.throughput_fps - b.pipeline_latency.throughput_fps
            p_row = f"| Pipeline Throughput | {b.pipeline_latency.throughput_fps:,.1f} fps | {o.pipeline_latency.throughput_fps:,.1f} fps | {p_diff:+,.1f} fps |\n"
        b_ram = f"{b.rss_delta_mb:.2f} MB" if (b.rss_delta_mb is not None and math.isfinite(b.rss_delta_mb)) else "N/A"
        o_ram = f"{o.rss_delta_mb:.2f} MB" if (o.rss_delta_mb is not None and math.isfinite(o.rss_delta_mb)) else "N/A"
        # ram_reduction_mb = FP32 - INT8; show INT8 - FP32 like the other delta cells
        d_ram = f"{-comp.ram_reduction_mb:+.2f} MB" if (comp.ram_reduction_mb is not None and math.isfinite(comp.ram_reduction_mb)) else "Delta: N/A"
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
- Idle CPU Sample (benchmark process sleeping 0.2 s, not the capture loop): {st.cpu_percent_normal:.2f}% ({c_norm_ok} < 1.5%)
- Peak Stress CPU: {st.cpu_percent_stress:.2f}% ({c_stress_ok} <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: {st.ram_rss_delta_mb:.2f} MB ({r_stress_ok} <= 10.0 MB SLA)
"""

        md = f"""# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: {b.model_name} ({b.mode.upper()}) | Optimized Model: {o.model_name} ({o.mode.upper()})
- ONNX File Size Reduction: {comp.size_reduction_pct:.2f}% | Latency Impact: {s_txt}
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

## 3. CE340 Architectural Verification
- Mean latency criterion (< {LATENCY_SLA_MS} ms): {"Verified" if (o.latency.mean_us / 1000.0 < LATENCY_SLA_MS) else "FAILED"} (INT8 mean {o.latency.mean_us / 1000.0:.3f} ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): {"Verified" if ram_ok else "FAILED"} (INT8 Dynamic RSS {o_ram}, measured in an isolated subprocess).
- High model fidelity (Agreement >= 98.0%): {"Verified" if (comp.agreement_rate_pct >= 98.0) else "FAILED"} ({comp.agreement_rate_pct:.2f}% match).
{render_live_cpu_line(live_cpu_json)}
{stress_sec}
## 5. Input Robustness & Out-of-Distribution (OOD) Defense
- Negative Value Floor: FlowExtractor.normalize_vector enforces NEGATIVE_FLOOR = -1.0 via np.maximum(arr, NEGATIVE_FLOOR, out=arr) after log1p(x >= 0) without a secondary output array allocation.
- OOD Defense Rationale: Live socket jitter or malformed CIC-IDS2017 telemetry (10 negative BENIGN anomalies down to -1.93e8 across 108,611 extended flows) is clamped safely before ONNX Runtime inference.
- Baseline Fidelity Preserved: Holdout and clean benchmark vectors remain untouched by the floor (current benchmark agreement {comp.agreement_rate_pct:.2f}%)."""
        if extended_json is not None and Path(extended_json).is_file():
            md = md.strip() + "\n\n" + render_extended_section(json.loads(Path(extended_json).read_text(encoding="utf-8")))
        with open(target, "w", encoding="utf-8") as f:
            f.write(md.strip() + "\n")
