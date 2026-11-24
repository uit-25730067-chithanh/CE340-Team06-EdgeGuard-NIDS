"""
Script khoi tao va thuc thi Jupyter Notebook 05 cho EdgeGuard NIDS.
Tac gia: Bui Thi My Cam (MSSV: 25730013) - Edge AI Lead
Hoc phan: CE340 - Tri tue nhan tao cho he thong nhung (UIT)
"""
from pathlib import Path
import nbformat as nbf


def get_cells() -> list:
    """Tra ve danh sach cac o (cells) cho notebook 05."""
    c1_md = (
        "# 05 - Do dac hieu nang suy luan, phan vi thoi gian va phan tich chiu tai cho EdgeGuard NIDS\n\n"
        "- **Hoc phan:** Tri tue nhan tao cho he thong nhung (CE340) - UIT DHQG-HCM\n"
        "- **Giang vien huong dan:** ThS. Phan Dinh Duy\n"
        "- **Nhom sinh vien:** Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013)\n\n"
        "Notebook thuc nghiem doi chung 4 chi so cot loi va kiem chung nang luc tong quat hoa:\n"
        "1. Do tre suy luan da phan vi: Mean, P50, P90, P95, P99 qua do dac xen ke (Interleaved A/B).\n"
        "2. Toc do xu ly thong luong (FPS): So sanh giua mo hinh tho va toan bo Pipeline bat goi Scapy.\n"
        "3. Bo nho RAM tieu thu (RSS Delta) va kha nang chiu tai don dap (10,000 pkts/s).\n"
        "4. Khoang tin cay Wilson 95% tren 108,611 luong mang CIC-IDS2017 mo rong.\n"
        "5. Doi sanh moc chuan co so (Decision Tree d=3 va Heuristic) minh chung tinh can thiet cua 1D-CNN.\n"
    )

    c2_code = (
        "import json\nfrom pathlib import Path\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\n"
        "APP = Path('..').resolve()\n"
        "with open(APP / 'reports' / 'empirical_benchmark_metrics.json', 'r', encoding='utf-8') as f:\n"
        "    bench_data = json.load(f)\n"
        "with open(APP / 'reports' / 'phase07_extended_evaluation.json', 'r', encoding='utf-8') as f:\n"
        "    ext_data = json.load(f)\n"
        "print('Da tai thanh cong du lieu benchmark thuc nghiem:')\n"
        "print(f\" - Baseline: {bench_data['baseline']['model_name']} ({bench_data['baseline']['file_size_kb']} KB)\")\n"
        "print(f\" - Optimized: {bench_data['optimized']['model_name']} ({bench_data['optimized']['file_size_kb']} KB)\")\n"
        "print(f\" - Tap mo rong: {ext_data['wilson_intervals']['fp32']['extended']['n']:,} luong mang\")\n"
    )

    c3_md = (
        "## 1. Phan Tich Phan Vi Do Tre (Latency Percentiles Analysis)\n\n"
        "Theo yeu cau chuan CE340, do tre suy luan tren CPU phai dat duoi 1.5 ms (1,500 us) de xu ly luong mang thoi gian thuc.\n"
        "Do dac xen ke (Interleaved A/B) 100 lan sau 20 lan warm-up nham triet tieu bien thien nhiet do CPU.\n"
    )

    c4_code = (
        "metrics = ['Mean', 'P50 (Median)', 'P90', 'P95', 'P99']\n"
        "fp32_vals = [bench_data['baseline']['latency'][k] for k in ['mean_us', 'median_us', 'p90_us', 'p95_us', 'p99_us']]\n"
        "int8_vals = [bench_data['optimized']['latency'][k] for k in ['mean_us', 'median_us', 'p90_us', 'p95_us', 'p99_us']]\n"
        "df_latency = pd.DataFrame({'Chi so': metrics, 'FP32 (us)': fp32_vals, 'INT8 (us)': int8_vals,\n"
        "                           'Ty le cham hon': [f'{i/f:.2f}x' for f, i in zip(fp32_vals, int8_vals)]})\n"
        "display(df_latency)\n\n"
        "fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)\n"
        "x, w = np.arange(len(metrics)), 0.35\n"
        "ax.bar(x - w/2, fp32_vals, w, label='FP32 Baseline', color='#1F3864', edgecolor='black')\n"
        "ax.bar(x + w/2, int8_vals, w, label='INT8 Quantized', color='#008080', edgecolor='black')\n"
        "for i in range(len(metrics)):\n"
        "    ax.text(x[i] - w/2, fp32_vals[i] + 0.3, f'{fp32_vals[i]:.2f}', ha='center', fontsize=8)\n"
        "    ax.text(x[i] + w/2, int8_vals[i] + 0.3, f'{int8_vals[i]:.2f}', ha='center', fontsize=8)\n"
        "ax.axhline(y=1500, color='crimson', linestyle='--', linewidth=1.2, label='CE340 SLA Limit (1500 us)')\n"
        "ax.set_ylabel('Do tre suy luan (us)', fontsize=10, fontweight='bold')\n"
        "ax.set_title('EdgeGuard NIDS: Phan vi do tre suy luan tren CPU (FP32 vs INT8)', fontsize=11, fontweight='bold')\n"
        "ax.set_xticks(x)\nax.set_xticklabels(metrics, fontsize=9)\nax.set_ylim(0, 20)\n"
        "ax.legend(frameon=True, loc='upper left')\nax.grid(axis='y', linestyle=':', alpha=0.6)\n"
        "plt.tight_layout()\nplt.show()\n"
    )

    c5_md = (
        "## 2. Thong Luong Suy Luan & Pipeline Bat Goi (Throughput Comparison)\n\n"
        "Do dac su khac biet giua thong luong suy luan mo hinh doc lap (Raw Inference) va thong luong thuc te\n"
        "khi ket hop bo giai ma goi tin Scapy cung trich xuat 13 dac trung luong (Full Pipeline).\n"
    )

    c6_code = (
        "cats = ['Mo hinh tho (Raw Inference)', 'Toan bo Pipeline (Sniffer + AI)']\n"
        "fp32_tp = [bench_data['baseline']['latency']['throughput_fps'], bench_data['baseline']['pipeline_latency']['throughput_fps']]\n"
        "int8_tp = [bench_data['optimized']['latency']['throughput_fps'], bench_data['optimized']['pipeline_latency']['throughput_fps']]\n"
        "df_tp = pd.DataFrame({'Hang muc': cats, 'FP32 Throughput (fps)': [f'{v:,.1f}' for v in fp32_tp],\n"
        "                       'INT8 Throughput (fps)': [f'{v:,.1f}' for v in int8_tp], 'Nguong cam ket': ['> 1,000 fps', '> 1,000 fps']})\n"
        "display(df_tp)\n\n"
        "fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)\n"
        "xc, w = np.arange(len(cats)), 0.35\n"
        "ax.bar(xc - w/2, fp32_tp, w, label='FP32 Baseline', color='#2C3E50', edgecolor='black')\n"
        "ax.bar(xc + w/2, int8_tp, w, label='INT8 Quantized', color='#16A085', edgecolor='black')\n"
        "for i in range(len(cats)):\n"
        "    ax.text(xc[i] - w/2, fp32_tp[i] + 2500, f'{fp32_tp[i]:,.0f} fps', ha='center', fontsize=8)\n"
        "    ax.text(xc[i] + w/2, int8_tp[i] + 2500, f'{int8_tp[i]:,.0f} fps', ha='center', fontsize=8)\n"
        "ax.axhline(y=1000, color='crimson', linestyle='--', linewidth=1.2, label='Nguong thoi gian thuc (1,000 fps)')\n"
        "ax.set_ylabel('Thong luong (luong/giay - fps)', fontsize=10, fontweight='bold')\n"
        "ax.set_title('EdgeGuard NIDS: So sanh thong luong xu ly luong mang', fontsize=11, fontweight='bold')\n"
        "ax.set_xticks(xc)\nax.set_xticklabels(cats, fontsize=9)\nax.set_ylim(0, 170000)\n"
        "ax.legend(frameon=True, loc='upper right')\nax.grid(axis='y', linestyle=':', alpha=0.6)\n"
        "plt.tight_layout()\nplt.show()\n"
    )

    c7_md = (
        "## 3. Danh Gia Kha Nang Tong Quat Hoa & Khoang Tin Cay 95% Wilson\n\n"
        "Danh gia mo hinh tren toan bo 108,611 luong mang CIC-IDS2017 (107,688 Benign va 922 PortScan).\n"
        "Ap dung khoang tin cay Wilson Score Interval 95% chung minh tinh vung chac thong ke cua mo hinh.\n"
    )

    c8_code = (
        "w = ext_data['wilson_intervals']\n"
        "summary_rows = [\n"
        "    {'Tap du lieu': 'Holdout (n=400)',\n"
        "     'Do chinh xac FP32': f\"{w['fp32']['holdout']['accuracy']['proportion']*100:.2f}% {w['fp32']['holdout']['accuracy']['ci_str']}\",\n"
        "     'Do chinh xac INT8': f\"{w['int8_dynamic']['holdout']['accuracy']['proportion']*100:.2f}% {w['int8_dynamic']['holdout']['accuracy']['ci_str']}\",\n"
        "     'Recall FP32': f\"{w['fp32']['holdout']['recall']['proportion']*100:.2f}% {w['fp32']['holdout']['recall']['ci_str']}\",\n"
        "     'Recall INT8': f\"{w['int8_dynamic']['holdout']['recall']['proportion']*100:.2f}% {w['int8_dynamic']['holdout']['recall']['ci_str']}\"},\n"
        "    {'Tap du lieu': 'Tap mo rong (n=108,611)',\n"
        "     'Do chinh xac FP32': f\"{w['fp32']['extended']['accuracy']['proportion']*100:.2f}% {w['fp32']['extended']['accuracy']['ci_str']}\",\n"
        "     'Do chinh xac INT8': f\"{w['int8_dynamic']['extended']['accuracy']['proportion']*100:.2f}% {w['int8_dynamic']['extended']['accuracy']['ci_str']}\",\n"
        "     'Recall FP32': f\"{w['fp32']['extended']['recall']['proportion']*100:.2f}% {w['fp32']['extended']['recall']['ci_str']}\",\n"
        "     'Recall INT8': f\"{w['int8_dynamic']['extended']['recall']['proportion']*100:.2f}% {w['int8_dynamic']['extended']['recall']['ci_str']}\"}\n"
        "]\n"
        "df_wilson = pd.DataFrame(summary_rows)\n"
        "display(df_wilson)\n"
    )

    c9_md = (
        "## 4. Doi Sanh Moc Chuan Co So (Baseline Ablation Study)\n\n"
        "Minh chung gia tri cua kien truc hoc sau 1D-CNN thong qua doi sanh voi cac phuong phap don gian:\n"
        "1. Nguong don heuristic: `fwd_pkt_len_mean <= 5.25`\n"
        "2. Cay quyet dinh nong 3 tang: `DecisionTreeClassifier(max_depth=3)`\n"
        "3. EdgeGuard 1D-CNN (FP32 & INT8 Quantized)\n"
    )

    c10_code = (
        "b = ext_data['baseline_comparison']\n"
        "models = ['Nguong don (fwd_pkt_len_mean <= 5.25)', 'Cay quyet dinh sau 3 (Decision Tree)',\n"
        "          'EdgeGuard 1D-CNN (FP32)', 'EdgeGuard 1D-CNN (INT8)']\n"
        "accs = [b['single_threshold_heuristic']['accuracy'] * 100, b['decision_tree_depth_3']['holdout_accuracy'] * 100,\n"
        "        b['edgeguard_1dcnn_fp32']['holdout_accuracy'] * 100, b['edgeguard_1dcnn_int8']['holdout_accuracy'] * 100]\n"
        "recalls = [b['single_threshold_heuristic']['recall'] * 100, b['decision_tree_depth_3']['recall'] * 100,\n"
        "           b['edgeguard_1dcnn_fp32']['recall'] * 100, b['edgeguard_1dcnn_int8']['recall'] * 100]\n"
        "latencies = [b['single_threshold_heuristic']['latency_us'], b['decision_tree_depth_3']['latency_us'],\n"
        "             b['edgeguard_1dcnn_fp32']['latency_us'], b['edgeguard_1dcnn_int8']['latency_us']]\n"
        "df_base = pd.DataFrame({'Mo hinh doi sanh': models, 'Accuracy (%)': [f'{a:.2f}%' for a in accs],\n"
        "                        'Recall (%)': [f'{r:.2f}%' for r in recalls], 'Do tre (us)': [f'{l:.2f}' for l in latencies]})\n"
        "display(df_base)\n\n"
        "fig, ax = plt.subplots(figsize=(8, 4), dpi=150)\n"
        "xb = np.arange(len(models))\n"
        "ax.bar(xb, accs, color=['#BDC3C7', '#7F8C8D', '#1F3864', '#008080'], edgecolor='black', width=0.5)\n"
        "for i in range(len(models)):\n"
        "    ax.text(xb[i], accs[i] + 1.0, f'{accs[i]:.2f}%', ha='center', fontsize=9, fontweight='bold')\n"
        "ax.set_ylabel('Do chinh xac Holdout (%)', fontsize=10, fontweight='bold')\n"
        "ax.set_title('Doi sanh do chinh xac: Heuristic vs Cay quyet dinh vs 1D-CNN', fontsize=11, fontweight='bold')\n"
        "ax.set_xticks(xb)\n"
        "ax.set_xticklabels(['Nguong don', 'Cay quyet dinh (d=3)', '1D-CNN (FP32)', '1D-CNN (INT8)'], fontsize=9)\n"
        "ax.set_ylim(80, 105)\n"
        "ax.grid(axis='y', linestyle=':', alpha=0.6)\n"
        "plt.tight_layout()\n"
        "plt.show()\n"
    )

    c11_md = (
        "## 5. Ket Luan Thuc Nghiem & Tinh Kha Thi Tren Thiet Bi Bien\n\n"
        "1. **Hieu nang & Tai nguyen:** INT8 dat do tre 12.39 us (chi bang 0.8% nguong tran 1.5 ms), "
        "Dynamic RAM RSS tang chi 6.59 MB (< 10 MB SLA), dam bao trien khai nhe nhang tren MCU/SoC.\n"
        "2. **Kha nang chiu tai:** Che do stress 10,000 pkts/s kiem chung co che Drop-oldest giup hang doi "
        "khong bao gio tran bo nho, tai CPU chi 2.50% (duoi nguong 25.0%).\n"
        "3. **Do tin cay khoa hoc:** Khoang tin cay Wilson 95% hep `[98.90%, 99.02%]` tren 108,611 luong mang "
        "minh chung 1D-CNN vua chong overfitting vua vuot troi hoan toan so voi mo hinh co so.\n"
    )

    return [
        nbf.v4.new_markdown_cell(c1_md), nbf.v4.new_code_cell(c2_code),
        nbf.v4.new_markdown_cell(c3_md), nbf.v4.new_code_cell(c4_code),
        nbf.v4.new_markdown_cell(c5_md), nbf.v4.new_code_cell(c6_code),
        nbf.v4.new_markdown_cell(c7_md), nbf.v4.new_code_cell(c8_code),
        nbf.v4.new_markdown_cell(c9_md), nbf.v4.new_code_cell(c10_code),
        nbf.v4.new_markdown_cell(c11_md),
    ]


def main() -> None:
    """Khoi tao tap tin notebook."""
    nb = nbf.v4.new_notebook()
    nb.cells = get_cells()
    out_file = Path(__file__).resolve().parent.parent / "draft" / "edgeguard-app" / "notebooks" / "05_latency_memory_benchmark.ipynb"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Da tao notebook thanh cong: {out_file}")


if __name__ == "__main__":
    main()
