"""
Phase 07 (phân hệ Edge AI): đánh giá FP32, INT8 và hai mốc so sánh đơn giản trên holdout 400 mẫu và
108,611 luồng CIC-IDS2017 chưa dùng, kèm khoảng tin cậy Wilson 95%.

Chạy từ thư mục gốc repository (cần CSV CIC-IDS2017 gốc trong tmp/, không đưa vào Git):
    python scripts/evaluate_extended.py

Ghi `reports/phase07_extended_evaluation.json` và làm mới mục 6 của `reports/empirical_benchmark_report.md`
(chỉ thay mục 6, các mục khác giữ nguyên). Mô hình chạy batch 1. Hai luật quyết định:
  - argmax trên đầu ra softmax (tương đương P(PortScan) > 0.5), giống đánh giá Phase 04;
  - ngưỡng triển khai: ngưỡng mặc định của `InferenceEngine`, là ngưỡng ứng dụng khay hệ thống đang dùng.
Hai mốc so sánh chỉ học trên 1,600 mẫu train, nên holdout và tập mở rộng đều là dữ liệu chúng chưa thấy.
"""

import argparse
import inspect
import json
import platform
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
for _p in (APP_DIR, APP_DIR / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import numpy as np  # noqa: E402

from int8_dataset import DEFAULT_CIC_CSV, load_extended, preprocess  # noqa: E402
from int8_runtime import make_session, predict  # noqa: E402
from phase07_metrics import (  # noqa: E402
    fit_baselines, load_raw, load_raw_split, mcnemar_exact, metrics_ci, plan_reference,
)
from src.config import FEATURE_NAMES_15, MODEL_FEATURE_INDICES  # noqa: E402
from src.engine.benchmark_reporter import EXTENDED_HEADING, render_extended_section  # noqa: E402
from src.engine.inference_engine import InferenceEngine  # noqa: E402

LIMITATION = ("the extended flows come from the same CIC-IDS2017 capture file as the training rows, so they are not "
              "fully independent; Wilson intervals assume independent flows and may understate the true uncertainty.")
CNN_MODELS = ("fp32_1dcnn", "int8_1dcnn")


def deployed_threshold() -> float:
    """Ngưỡng mặc định của InferenceEngine; TrayApp tạo engine không truyền ngưỡng nên dùng đúng giá trị này."""
    return float(inspect.signature(InferenceEngine.__init__).parameters["threshold"].default)


def evaluate(data_path: Path, fp32_path: Path, int8_path: Path, cic_csv: Path) -> dict:
    from sklearn.tree import export_text

    raw_tr, raw_te, y_tr, y_te = load_raw_split(data_path)
    _, y_ext, raw_ext = load_extended(cic_csv, data_path, return_raw=True)
    sets = {"holdout": (raw_te, y_te), "extended": (raw_ext, y_ext)}
    thr = deployed_threshold()

    preds, deployed = {}, {}
    for name, path in zip(CNN_MODELS, (fp32_path, int8_path)):
        sess = make_session(path)
        proba = {split: predict(sess, preprocess(raw)) for split, (raw, _) in sets.items()}
        preds[name] = {split: p.argmax(axis=1) for split, p in proba.items()}
        deployed[name] = {split: (p[:, 1] >= thr).astype(np.int64) for split, p in proba.items()}
    baselines = fit_baselines(raw_tr, y_tr)
    for name, (_, fn) in baselines.items():
        preds[name] = {split: fn(raw) for split, (raw, _) in sets.items()}

    score = lambda by_model: {name: {split: metrics_ci(sets[split][1], p) for split, p in by_split.items()}
                              for name, by_split in by_model.items()}
    paired = {split: {
        "fp32_vs_tree": mcnemar_exact(y, preds["fp32_1dcnn"][split], preds["decision_tree_depth3"][split]),
        "fp32_vs_int8": mcnemar_exact(y, preds["fp32_1dcnn"][split], preds["int8_1dcnn"][split]),
    } for split, (_, y) in sets.items()}
    paired_deployed = {split: {"fp32_vs_int8": mcnemar_exact(y, deployed["fp32_1dcnn"][split], deployed["int8_1dcnn"][split])}
                       for split, (_, y) in sets.items()}

    tree, stump = baselines["decision_tree_depth3"][0], baselines["threshold_fwd_pkt_len_mean"][0]
    model_names = [FEATURE_NAMES_15[i] for i in MODEL_FEATURE_INDICES]
    raw_all, y_all = load_raw(data_path)
    return {
        "data": {"train": int(len(y_tr)), "holdout": int(len(y_te)), "extended": int(len(y_ext)),
                 "extended_benign": int((y_ext == 0).sum()), "extended_portscan": int((y_ext == 1).sum())},
        "method": {"decision_rule": "argmax of softmax output (equivalent to P(PortScan) > 0.5), as in Phase 04",
                   "batch": 1, "confidence_interval": "Wilson score, 95%",
                   "paired_test": "exact McNemar (two-sided binomial on discordant flows); when p underflows to 0.0, "
                                  "log10_p_value still holds the exact value",
                   "baselines_trained_on": "train split only (1,600 rows, stratified 80/20, seed 42)",
                   "limitation": LIMITATION},
        "models": score(preds),
        "paired_tests": paired,
        "deployed_threshold": {
            "value": thr,
            "source": "InferenceEngine default in src/engine/inference_engine.py, used unchanged by TrayApp",
            "models": score(deployed),
            "paired_tests": paired_deployed,
        },
        "baselines": {"decision_tree_depth3": {"input": "13 normalized model features",
                                               "rules": export_text(tree, feature_names=model_names)},
                      "threshold_fwd_pkt_len_mean": {"input": "raw fwd_pkt_len_mean", "rule": stump.rule()}},
        "plan_reference": plan_reference(raw_all, y_all, stump),
        "environment": {"python": platform.python_version(), "numpy": np.__version__,
                        "onnxruntime": __import__("onnxruntime").__version__,
                        "scikit-learn": __import__("sklearn").__version__, "platform": sys.platform},
    }


def refresh_report_section(report_md: Path, result: dict) -> None:
    """Thay đúng mục 6 của báo cáo benchmark (tới tiêu đề `## ` kế tiếp); chưa có mục 6 thì nối vào cuối."""
    text = report_md.read_text(encoding="utf-8").rstrip()
    section = render_extended_section(result)
    marker = "\n" + EXTENDED_HEADING
    if marker not in text:
        report_md.write_text(text + "\n\n" + section + "\n", encoding="utf-8")
        return
    head, rest = text.split(marker, 1)
    nxt = rest.find("\n## ")
    tail = "" if nxt < 0 else "\n\n" + rest[nxt + 1:].strip()
    report_md.write_text(head.rstrip() + "\n\n" + section + tail + "\n", encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Phase 07: đánh giá trên tập CIC mở rộng kèm Wilson CI 95%")
    ap.add_argument("--data", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--fp32", default=str(APP_DIR / "models" / "edgeguard_fp32.onnx"))
    ap.add_argument("--int8", default=str(APP_DIR / "models" / "edgeguard_int8.onnx"))
    ap.add_argument("--cic-csv", default=str(DEFAULT_CIC_CSV))
    ap.add_argument("--out-json", default=str(APP_DIR / "reports" / "phase07_extended_evaluation.json"))
    ap.add_argument("--report-md", default=str(APP_DIR / "reports" / "empirical_benchmark_report.md"))
    ap.add_argument("--no-report", action="store_true", help="không sửa báo cáo benchmark")
    a = ap.parse_args(argv)
    if not Path(a.cic_csv).is_file():
        print(f"[ERROR] Không có CSV CIC-IDS2017 gốc: {Path(a.cic_csv).name} (đặt trong tmp/, không đưa vào Git)",
              file=sys.stderr)
        return 1
    if not a.no_report and not Path(a.report_md).is_file():
        print(f"[ERROR] Không có báo cáo benchmark: {Path(a.report_md).name} (chạy measure_latency.py trước hoặc "
              "dùng --no-report)", file=sys.stderr)
        return 1

    result = evaluate(Path(a.data), Path(a.fp32), Path(a.int8), Path(a.cic_csv))
    out = Path(a.out_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    if not a.no_report:
        refresh_report_section(Path(a.report_md), result)

    rows = [(name, m) for name, m in result["models"].items()]
    rows += [(f"{name} @{result['deployed_threshold']['value']:g}", m)
             for name, m in result["deployed_threshold"]["models"].items()]
    print(f"{'Mô hình':30s} {'Holdout acc':>12s} {'Mở rộng acc':>12s} {'Recall':>8s} {'Báo nhầm':>9s} {'F1':>7s}")
    for name, m in rows:
        e = m["extended"]
        print(f"{name:30s} {m['holdout']['accuracy']['value']:12.4%} {e['accuracy']['value']:12.4%} "
              f"{e['recall']['value']:8.4f} {e['false_positive_rate']['value']:9.4%} {e['f1']:7.4f}")
    print(f"[OK] Đã ghi {out.name}" + ("" if a.no_report else f" và mục 6 của {Path(a.report_md).name}"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
