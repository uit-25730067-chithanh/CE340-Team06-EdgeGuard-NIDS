"""
Phase 04: lượng tử hóa sau huấn luyện (PTQ) mô hình 1D-CNN FP32 sang INT8 trên ONNX Runtime CPU.

Quy trình (chi tiết ở các module `int8_dataset.py`, `int8_runtime.py`, `int8_evaluation.py`):
  - Hiệu chỉnh trên phần train (1,600 mẫu); đánh giá trên holdout 400 mẫu và toàn bộ 108,611 luồng CIC-IDS2017
    chưa dùng (cần CSV gốc, không có trong Git).
  - Lượng tử hóa 3 phương án: dynamic `QUInt8`, static QOperator, static QDQ (static giữ Softmax ở FP32).
  - Đánh giá ở batch 1, đo lại ở batch 64 và 4096, đo độ trễ xen kẽ với FP32, so với ngưỡng `GATES`.
    Tập mở rộng có 10 luồng BENIGN mang giá trị thô âm cực lớn (lỗi đo CIC); trước khi `normalize_vector` cắt
    giá trị < -1 về -1, chúng làm recall của bản dynamic tụt còn 0.894 ở batch 64 và 0.212 ở batch 4096.
  - Chỉ ghi `models/edgeguard_int8.onnx` khi phương án được chọn (mặc định dynamic `QUInt8`) đạt mọi tiêu chí;
    số đo ghi ra `reports/phase04_int8_quantization.json`.

Chạy (từ thư mục draft/edgeguard-app; Windows đặt PYTHONUTF8=1 để in tiếng Việt):
  python scripts/quantize_int8.py
  python scripts/quantize_int8.py --cic-csv <Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv>
  python scripts/quantize_int8.py --method static_qdq --latency-runs 5000
"""

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort

from int8_dataset import APP_DIR, DEFAULT_CIC_CSV, count_floored_rows, load_extended, load_split
from int8_evaluation import GATES, evaluate_candidates
from int8_runtime import METHODS, quantize_all
from src.config import RANDOM_STATE  # int8_dataset đã thêm APP_DIR vào sys.path

DEFAULT_METHOD = "dynamic_quint8"
SELECTION_RULE = (
    "Cả 3 phương án đạt mọi tiêu chí trong `gates` sau khi sửa normalize_vector và khác biệt giữa chúng nhỏ. Chọn "
    "dynamic_quint8 vì: (1) bám FP32 sát nhất (label_agreement_vs_fp32 cao nhất trên holdout và tập mở rộng); "
    "(2) xác suất gần mịn như FP32 (distinct_attack_probabilities), thuận lợi cho việc chọn ngưỡng cảnh báo; "
    "(3) không cần và không phụ thuộc dữ liệu hiệu chỉnh; (4) khớp đề cương và kế hoạch đã duyệt (Post-Training "
    "Dynamic Quantization, QUInt8). Đánh đổi: chậm hơn FP32 và hơn bản static (vẫn xa ngưỡng 1.5 ms); kết quả phụ "
    "thuộc nhẹ các luồng chạy chung batch (batch_sensitivity) nên engine nên suy luận từng luồng; nhạy với đầu vào "
    "cực lớn, đã chặn bằng NEGATIVE_FLOOR trong normalize_vector và test hồi quy. Cố định qua DEFAULT_METHOD."
)


def print_summary(results: dict) -> None:
    print(f"[4] {'Phương án':<17} {'file KB':>8} {'trọng số B':>10} {'nén':>6} {'acc':>7} {'F1':>7} "
          f"{'recall mr':>9} {'FPR mr':>7} {'đồng thuận':>10} {'median ms':>9}  gate")
    for name, r in results.items():
        ext = r.get("extended", {})
        agree = r["holdout"].get("label_agreement_vs_fp32", 1.0)
        gate = "-" if name == "fp32" else ("PASS" if r["passes_all_gates"] else "FAIL")
        print(f"    {name:<17} {r['model']['file_kb']:>8.2f} {r['model']['weight_bytes']:>10,} "
              f"{r['model']['weight_compression_vs_fp32']:>5.2f}x {r['holdout']['accuracy']:>7.4f} "
              f"{r['holdout']['f1']:>7.4f} {ext.get('recall', float('nan')):>9.4f} "
              f"{ext.get('false_positive_rate', float('nan')):>7.4f} {agree:>10.4f} "
              f"{r['latency']['median_ms']:>9.4f}  {gate}")
    for name in METHODS:
        shifts = ", ".join(f"batch {bs}: recall {b['recall']:.4f}, FPR {b['false_positive_rate']:.5f}"
                           for bs, b in results[name]["batch_sensitivity"].items())
        failed = [k for k, v in results[name]["gates"].items() if not v]
        print(f"    {name:<17} {shifts} | không đạt: {failed or 'không có'}")


def build_report(method: str, results: dict, n_train: int, n_holdout: int, n_extended, n_floored: int) -> dict:
    return {
        "selected_method": method,
        "selection_rule": SELECTION_RULE,
        "notes": [
            "Đánh giá ở batch 1; dynamic_quint8 ở batch 1 cho kết quả gần như FP32.",
            f"normalize_vector cắt giá trị < -1 về -1 (sửa 16/11/2026). Tập mở rộng có {n_floored} luồng BENIGN mang "
            "giá trị thô âm cực lớn (lỗi đo CIC ở flow_duration, flow_byts_s, flow_pkts_s, flow_iat_mean, tới -1.93e8). "
            "Với quy tắc cũ (giữ nguyên số âm) các giá trị này đi thẳng vào mô hình và làm recall của dynamic_quint8 "
            "tụt còn 0.894 ở batch 64, 0.212 ở batch 4096. Train và holdout không có giá trị < -1 nên mô hình FP32 "
            "huấn luyện lại và mô hình INT8 lượng tử hóa lại trùng từng byte với bản trước khi sửa.",
            "dynamic_quint8 chỉ lượng tử hóa trọng số Conv/Gemm (uint8, có zero point) và tính scale kích hoạt lúc chạy; "
            "bias và Softmax giữ FP32. Hai bản static giữ nút Softmax ở FP32 (nodes_to_exclude) để xác suất cộng lại "
            "bằng 1, nhưng xác suất vẫn thô hơn nhiều so với FP32 (distinct_attack_probabilities).",
            "Tập mở rộng loại 2,000 mẫu theo chỉ số dòng: 108,611 luồng. Con số 108,610 trong plan thiếu 1 luồng "
            "BENIGN có 15 đặc trưng trùng với một mẫu PortScan đã lấy (loại theo giá trị thay vì theo dòng).",
            "Độ trễ đo xen kẽ trên máy phát triển; INT8 không được giả định nhanh hơn FP32.",
        ],
        "gates": GATES,
        "environment": {"onnxruntime": ort.__version__, "onnx": onnx.__version__, "numpy": np.__version__,
                        "platform": sys.platform, "session": "intra_op=1, inter_op=1, ORT_SEQUENTIAL, batch 1"},
        "data": {"calibration": f"train split ({n_train} mẫu, seed {RANDOM_STATE})",
                 "holdout": n_holdout, "extended": n_extended, "extended_rows_floored_by_normalize": n_floored},
        "quantization": {"dynamic_quint8": "quantize_dynamic, weight QUInt8",
                         "static_qoperator": "quantize_static QOperator, activation QUInt8, weight QInt8, MinMax, Softmax FP32",
                         "static_qdq": "quantize_static QDQ, activation QUInt8, weight QInt8, MinMax, Softmax FP32"},
        "results": results,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--data", default=str(APP_DIR / "data" / "processed" / "features_15_dim.csv"))
    ap.add_argument("--fp32", default=str(APP_DIR / "models" / "edgeguard_fp32.onnx"))
    ap.add_argument("--out-model", default=str(APP_DIR / "models" / "edgeguard_int8.onnx"))
    ap.add_argument("--out-report", default=str(APP_DIR / "reports" / "phase04_int8_quantization.json"))
    ap.add_argument("--cic-csv", default=str(DEFAULT_CIC_CSV),
                    help="CSV CIC-IDS2017 gốc (không có trong Git) cho tập kiểm thử mở rộng")
    ap.add_argument("--method", choices=METHODS, default=DEFAULT_METHOD)
    ap.add_argument("--latency-runs", type=int, default=5000)
    args = ap.parse_args()

    fp32_path = Path(args.fp32)
    x_tr, y_tr, x_te, y_te = load_split(Path(args.data))
    print(f"[1] Dữ liệu: train {len(y_tr)} (hiệu chỉnh), holdout {len(y_te)} | ORT {ort.__version__}, onnx {onnx.__version__}")

    cic = Path(args.cic_csv)
    if cic.is_file():
        x_ext, y_ext, raw_ext = load_extended(cic, Path(args.data), return_raw=True)
        n_floored = count_floored_rows(raw_ext)
        print(f"[2] Tập mở rộng: {len(y_ext):,} luồng chưa dùng (BENIGN {int((y_ext == 0).sum()):,}, "
              f"PortScan {int((y_ext == 1).sum()):,}), đã kiểm tra 2,000 mẫu cũ khớp từng dòng; "
              f"{n_floored} luồng có giá trị thô < -1 được cắt về -1")
    else:
        x_ext = y_ext = None
        n_floored = 0
        print(f"[2] [WARN] Không thấy CSV gốc {cic.name}; bỏ qua tập mở rộng (báo cáo sẽ thiếu tiêu chí này)")

    cand_dir = Path(tempfile.mkdtemp(prefix="edgeguard_cand_"))
    try:
        paths = {"fp32": fp32_path, **quantize_all(fp32_path, x_tr, cand_dir)}
        print(f"[3] Đã lượng tử hóa {len(METHODS)} phương án: {', '.join(METHODS)}")
        results = evaluate_candidates(paths, x_te, y_te, x_ext, y_ext, args.latency_runs)
        print_summary(results)

        chosen = results[args.method]
        if not chosen["passes_all_gates"]:
            failed = [k for k, v in chosen["gates"].items() if not v]
            print(f"[ERROR] Phương án {args.method} không đạt tiêu chí: {failed}; không ghi mô hình")
            return 1
        out_model = Path(args.out_model)
        out_model.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(paths[args.method], out_model)
        print(f"[5] Đã ghi {out_model.name} ({args.method}, {out_model.stat().st_size / 1024:.2f} KB)")
    finally:
        shutil.rmtree(cand_dir, ignore_errors=True)

    report = build_report(args.method, results, len(y_tr), len(y_te), None if y_ext is None else len(y_ext), n_floored)
    out_report = Path(args.out_report)
    out_report.parent.mkdir(parents=True, exist_ok=True)
    out_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[6] Đã lưu {out_report.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
