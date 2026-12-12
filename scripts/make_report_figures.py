"""
Biểu đồ số liệu cho báo cáo đồ án (Phase 09), vẽ hoàn toàn từ các file JSON trong `reports/` (không nhập số tay).

Chạy từ thư mục gốc repository:
    python scripts/make_report_figures.py
    python scripts/make_report_figures.py --data-dir <thư mục chứa các file JSON>

Cần: phase04_int8_quantization.json, phase07_extended_evaluation.json, phase07_latency_memory.json,
empirical_benchmark_metrics.json, phase07_live_cpu.json, flow_classification_e2e.json, rtt_augmentation_experiment.json,
flow_classification_e2e_before_fix.json (số đo trước khi sửa thời điểm phân loại, bản của PR #37) cho biểu đồ trước và
sau. Xuất PNG 300 DPI `reports/figures/report_*.png`.
"""

import argparse
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

APP_DIR = Path(__file__).resolve().parents[1]
BLUE, ORANGE, GREEN, RED, GREY = "#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8C8C8C"


def load(d: Path, name: str):
    p = d / name
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def save(fig, out: Path):
    fig.tight_layout()
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"[OK] {out.name}")


def rtt_sweep(e2e, aug, out):
    s, thr = e2e["probe_rtt_sweep"], e2e["threshold"]
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    styles = {"nmap -sS closed": (BLUE, "-", "o"), "nmap -sS open": (ORANGE, "-", "s"), "nmap -sT open": (GREEN, "-", "^")}
    for name, (c, ls, mk) in styles.items():
        ax.plot(s["rtt_ms"], s["probes"][name]["int8"], color=c, ls=ls, marker=mk, ms=4,
                label=f"{name} (mô hình triển khai, INT8)")
    if aug:
        sm = aug["configs"]["mild_k1_15ms"]["summary"]
        hits = "/".join(str(v) for v in sm["seeds_detecting_closed_by_rtt"])
        ax.plot(aug["probe_rtts_ms"], sm["p_closed_probe_by_rtt_mean"], color=BLUE, ls="--", marker="o", ms=4, mfc="white",
                label=f"nmap -sS closed, tăng cường RTT nhẹ (FP32, TB 5 seed; số seed vượt ngưỡng {hits})")
    ax.axhline(thr, color=RED, lw=1, ls=":")
    ax.text(s["rtt_ms"][0], thr + 0.02, f"ngưỡng cảnh báo {thr:g}", color=RED, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlabel("RTT giữa máy quét và máy được bảo vệ (ms, thang log)")
    ax.set_ylabel("P(PortScan) của một lần dò")
    ax.set_ylim(-0.02, 1.05)
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=7, loc="lower left")
    save(fig, out)


def false_alerts(after, before, out):
    def per_variant(d):
        res = {}
        for r in d["tick_replay"]["browser_burst"]:
            k = (r["server_delay_ms"], r.get("idle_ms", 0))
            a, n = res.get(k, (0, 0))
            res[k] = (a + r["runs_with_alert"], n + r["runs"])
        return res
    aft = per_variant(after)
    bef = per_variant(before) if before else {}
    keys = sorted(aft, key=lambda k: (k[1], k[0]))
    names = [("kết nối mở sẵn\nchờ %g s" % (k[1] / 1000)) if k[1] else f"máy chủ xử lý\n{k[0]} ms" for k in keys]
    x, w = np.arange(len(keys)), 0.38
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    if bef:
        vals = [100 * bef[k][0] / bef[k][1] if k in bef else np.nan for k in keys]
        ax.bar(x - w / 2, vals, w, color=RED, label="trước khi sửa (phân loại giữa chừng)")
        for xi, v, k in zip(x, vals, keys):
            ax.text(xi - w / 2, (0 if np.isnan(v) else v) + 1, "chưa đo" if k not in bef else f"{bef[k][0]}/{bef[k][1]}",
                    ha="center", fontsize=7)
    vals = [100 * aft[k][0] / aft[k][1] for k in keys]
    ax.bar(x + w / 2, vals, w, color=GREEN, label="sau khi sửa (khi luồng kết thúc, chỉ luồng từ máy khác)")
    for xi, k in zip(x, keys):
        ax.text(xi + w / 2, 1, f"{aft[k][0]}/{aft[k][1]}", ha="center", fontsize=7)
    ax.set_xticks(x, names, fontsize=8)
    ax.set_ylabel("% lần chạy có cảnh báo nhầm")
    ax.set_ylim(0, 105)
    ax.legend(fontsize=7, loc="upper left")
    ax.grid(axis="y", alpha=0.3)
    save(fig, out)


def embedded_budget(bench, lat_mem, cpu, ext, out):
    m = ext["models"]
    f1_drop_pp = 100 * (m["fp32_1dcnn"]["extended"]["f1"] - m["int8_1dcnn"]["extended"]["f1"])
    rows = [  # (nhãn, giá trị đo, giới hạn, đơn vị)
        ("Độ trễ TB INT8, 1.000 lượt (máy 2)", bench["optimized"]["latency"]["mean_us"] / 1000, 2.0, "ms"),
        ("Độ trễ TB INT8, 10.000 lượt (máy 1)", lat_mem["latency_us"]["pooled"]["int8"]["mean"] / 1000, 2.0, "ms"),
        ("RAM tăng thêm khi nạp INT8", bench["optimized"]["rss_delta_mb"], 10.0, "MB"),
        ("CPU ứng dụng, % một lõi (máy 1)", cpu["cpu_one_core_pct"]["mean"], 1.5, "%"),
        ("CPU ứng dụng, % toàn máy (máy 1)", cpu["cpu_machine_pct"]["mean"], 1.5, "%"),
        ("Suy giảm F1 INT8 so với FP32 (tập mở rộng)", f1_drop_pp, 1.0, "điểm %"),
    ]
    pct = [100 * v / lim for _, v, lim, _ in rows]
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    y = np.arange(len(rows))[::-1]
    ax.barh(y, pct, color=[RED if p > 100 else GREEN for p in pct])
    ax.axvline(100, color=GREY, ls="--", lw=1)
    for yi, p, (lab, v, lim, u) in zip(y, pct, rows):
        ax.text(p + 2, yi, f"{v:.3g} / {lim:g} {u} ({p:.1f}%)", va="center", fontsize=7)
    ax.set_yticks(y, [r[0] for r in rows], fontsize=8)
    ax.set_xlabel("% ngân sách của tiêu chí CE340 (100% = giới hạn)")
    ax.set_xlim(0, max(pct) * 1.45)
    ax.grid(axis="x", alpha=0.3)
    save(fig, out)


def model_size(q, out):
    order = [("fp32", "FP32"), ("dynamic_quint8", "INT8 động\n(triển khai)"), ("static_qoperator", "INT8 tĩnh\nQOperator"),
             ("static_qdq", "INT8 tĩnh\nQDQ")]
    r = q["results"]
    labels = [n for _, n in order]
    wb = [r[k]["model"]["weight_bytes"] / 1024 for k, _ in order]
    fb = [r[k]["model"]["file_bytes"] / 1024 for k, _ in order]
    lat = [r[k]["latency"]["median_ms"] * 1000 for k, _ in order]
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.3))
    x, w = np.arange(len(order)), 0.38
    axes[0].bar(x - w / 2, wb, w, color=BLUE, label="trọng số")
    axes[0].bar(x + w / 2, fb, w, color=GREY, label="tệp ONNX")
    for xi, v in zip(x, wb):
        axes[0].text(xi - w / 2, v + 0.5, f"{v:.1f}", ha="center", fontsize=7)
    axes[0].set_ylabel("KB (1 KB = 1.024 byte)")
    axes[0].set_title("Dung lượng", fontsize=10)
    axes[0].legend(fontsize=7)
    axes[1].bar(x, lat, 0.55, color=[BLUE, ORANGE, ORANGE, ORANGE])
    for xi, v in zip(x, lat):
        axes[1].text(xi, v + 0.4, f"{v:.1f}", ha="center", fontsize=7)
    axes[1].set_ylabel("µs / luồng (trung vị, batch 1)")
    axes[1].set_title(f"Độ trễ trên máy 1 ({r['fp32']['latency']['runs']:,} lượt)", fontsize=10)
    for ax in axes:
        ax.set_xticks(x, labels, fontsize=7)
        ax.grid(axis="y", alpha=0.3)
    save(fig, out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Vẽ biểu đồ số liệu cho báo cáo đồ án")
    ap.add_argument("--data-dir", default=str(APP_DIR / "reports"))
    ap.add_argument("--out-dir", default=str(APP_DIR / "reports" / "figures"))
    a = ap.parse_args(argv)
    d, out = Path(a.data_dir), Path(a.out_dir)
    need = ["phase04_int8_quantization.json", "phase07_extended_evaluation.json", "phase07_latency_memory.json",
            "empirical_benchmark_metrics.json", "phase07_live_cpu.json", "flow_classification_e2e.json",
            "rtt_augmentation_experiment.json", "flow_classification_e2e_before_fix.json"]
    missing = [n for n in need if not (d / n).is_file()]
    if missing:
        print(f"[ERROR] Thiếu file số liệu: {', '.join(missing)}", file=sys.stderr)
        return 1
    e2e = load(d, "flow_classification_e2e.json")
    rtt_sweep(e2e, load(d, "rtt_augmentation_experiment.json"), out / "report_rtt_sweep.png")
    false_alerts(e2e, load(d, "flow_classification_e2e_before_fix.json"), out / "report_false_alerts.png")
    embedded_budget(load(d, "empirical_benchmark_metrics.json"), load(d, "phase07_latency_memory.json"),
                    load(d, "phase07_live_cpu.json"), load(d, "phase07_extended_evaluation.json"),
                    out / "report_embedded_budget.png")
    model_size(load(d, "phase04_int8_quantization.json"), out / "report_model_size.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
