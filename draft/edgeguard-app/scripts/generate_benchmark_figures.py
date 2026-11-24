"""
Script sinh biểu đồ nghiên cứu thực nghiệm độ trễ và thông lượng cho EdgeGuard NIDS.
Tác giả: Bùi Thị Mỷ Cẩm (MSSV: 25730013) - Edge AI Lead
Học phần: CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT)
"""

import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def generate_benchmark_figures() -> None:
    """Tạo biểu đồ 300 DPI phục vụ báo cáo khoa học và Jupyter Notebook 05."""
    base_dir = Path(__file__).resolve().parent.parent
    metrics_path = base_dir / "reports" / "empirical_benchmark_metrics.json"
    figures_dir = base_dir / "reports" / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    with open(metrics_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Biểu đồ phân vị độ trễ (benchmark_latency_percentiles.png)
    plt.figure(figsize=(9, 5.5), dpi=300)
    metrics = ["Mean", "P50 (Median)", "P90", "P95", "P99"]
    fp32_vals = [
        data["baseline"]["latency"]["mean_us"],
        data["baseline"]["latency"]["median_us"],
        data["baseline"]["latency"]["p90_us"],
        data["baseline"]["latency"]["p95_us"],
        data["baseline"]["latency"]["p99_us"],
    ]
    int8_vals = [
        data["optimized"]["latency"]["mean_us"],
        data["optimized"]["latency"]["median_us"],
        data["optimized"]["latency"]["p90_us"],
        data["optimized"]["latency"]["p95_us"],
        data["optimized"]["latency"]["p99_us"],
    ]

    x = np.arange(len(metrics))
    width = 0.35

    plt.bar(x - width / 2, fp32_vals, width, label="FP32 Baseline", color="#1F3864", edgecolor="black")
    plt.bar(x + width / 2, int8_vals, width, label="INT8 Quantized", color="#008080", edgecolor="black")

    for i in range(len(metrics)):
        plt.text(x[i] - width / 2, fp32_vals[i] + 0.3, f"{fp32_vals[i]:.2f}", ha="center", fontsize=8)
        plt.text(x[i] + width / 2, int8_vals[i] + 0.3, f"{int8_vals[i]:.2f}", ha="center", fontsize=8)

    plt.axhline(y=1500, color="crimson", linestyle="--", linewidth=1.2, label="CE340 SLA Limit (1.5 ms = 1500 us)")
    plt.ylabel("Inference Latency (microseconds - us)", fontsize=10, fontweight="bold")
    plt.title("EdgeGuard NIDS: Latency Percentiles (FP32 vs INT8 CPU On-Device)", fontsize=11, fontweight="bold")
    plt.xticks(x, metrics, fontsize=9)
    plt.ylim(0, max(max(int8_vals) * 1.3, 20))
    plt.legend(frameon=True, loc="upper left")
    plt.grid(axis="y", linestyle=":", alpha=0.6)
    plt.tight_layout()

    fig1_path = figures_dir / "benchmark_latency_percentiles.png"
    plt.savefig(fig1_path, dpi=300)
    plt.close()
    print(f"Biểu đồ phân vị đã lưu: {fig1_path}")

    # 2. Biểu đồ thông lượng (benchmark_throughput_comparison.png)
    plt.figure(figsize=(8, 5), dpi=300)
    categories = ["Raw Inference Throughput", "Full Pipeline Throughput\n(Sniffing + Features + AI)"]
    fp32_tps = [
        data["baseline"]["latency"]["throughput_fps"],
        data["baseline"]["pipeline_latency"]["throughput_fps"],
    ]
    int8_tps = [
        data["optimized"]["latency"]["throughput_fps"],
        data["optimized"]["pipeline_latency"]["throughput_fps"],
    ]

    x_cat = np.arange(len(categories))
    plt.bar(x_cat - width / 2, fp32_tps, width, label="FP32 Baseline", color="#2C3E50", edgecolor="black")
    plt.bar(x_cat + width / 2, int8_tps, width, label="INT8 Quantized", color="#16A085", edgecolor="black")

    for i in range(len(categories)):
        plt.text(x_cat[i] - width / 2, fp32_tps[i] + 2000, f"{fp32_tps[i]:,.0f} fps", ha="center", fontsize=8)
        plt.text(x_cat[i] + width / 2, int8_tps[i] + 2000, f"{int8_tps[i]:,.0f} fps", ha="center", fontsize=8)

    plt.axhline(y=1000, color="crimson", linestyle="--", linewidth=1.2, label="Real-time Minimum (1,000 fps)")
    plt.ylabel("Throughput (flows per second - fps)", fontsize=10, fontweight="bold")
    plt.title("EdgeGuard NIDS: Processing Throughput Comparison", fontsize=11, fontweight="bold")
    plt.xticks(x_cat, categories, fontsize=9)
    plt.ylim(0, max(fp32_tps) * 1.15)
    plt.legend(frameon=True, loc="upper right")
    plt.grid(axis="y", linestyle=":", alpha=0.6)
    plt.tight_layout()

    fig2_path = figures_dir / "benchmark_throughput_comparison.png"
    plt.savefig(fig2_path, dpi=300)
    plt.close()
    print(f"Biểu đồ thông lượng đã lưu: {fig2_path}")


if __name__ == "__main__":
    generate_benchmark_figures()
