"""Unit tests for the Phase 04 quantization pipeline (scripts/int8_*.py) and its JSON report.

Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Author: Bùi Thị Mỷ Cẩm (25730013) & Đặng Chí Thanh (25730067)
Phase: Phase 04 (INT8 Quantization & ONNX Export)
"""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("onnxruntime")
pytest.importorskip("onnx")

APP_DIR = Path(__file__).resolve().parents[1]
for p in (str(APP_DIR), str(APP_DIR / "scripts")):
    if p not in sys.path:
        sys.path.insert(0, p)

from int8_dataset import count_floored_rows  # noqa: E402
from int8_evaluation import gate_check  # noqa: E402
from int8_runtime import TrainCalibrationReader  # noqa: E402
from quantize_int8 import DEFAULT_METHOD  # noqa: E402
from src.config import FEATURE_NAMES_15, MODEL_FEATURE_NAMES  # noqa: E402

INT8_PATH = APP_DIR / "models" / "edgeguard_int8.onnx"
REPORT_PATH = APP_DIR / "reports" / "phase04_int8_quantization.json"
N_FEATURES = len(MODEL_FEATURE_NAMES)


@pytest.fixture(scope="module")
def report():
    assert REPORT_PATH.is_file(), f"Thiếu báo cáo {REPORT_PATH.name}; chạy scripts/quantize_int8.py"
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_matches_model_and_passes_all_gates(report):
    """Báo cáo JSON mô tả đúng tệp mô hình trên đĩa và phương án được chọn đạt mọi tiêu chí."""
    chosen = report["selected_method"]
    assert chosen == DEFAULT_METHOD
    res = report["results"][chosen]
    assert res["model"]["sha256"] == hashlib.sha256(INT8_PATH.read_bytes()).hexdigest()
    assert res["passes_all_gates"] is True
    assert all(res["gates"].values())
    for key in ("extended_recall_drop", "extended_fpr_increase", "extended_label_agreement", "batch_invariance"):
        assert key in res["gates"], f"Báo cáo thiếu tiêu chí {key} (cần chạy với CSV CIC-IDS2017 gốc)"
    assert report["data"]["extended"] > 100_000


def test_report_supports_selection_of_dynamic(report):
    """Căn cứ chọn dynamic_quint8: bám FP32 sát nhất và xác suất mịn hơn hẳn các bản static, đồng thời đạt tiêu chí batch."""
    res = report["results"]
    chosen = res[report["selected_method"]]
    statics = [res["static_qoperator"], res["static_qdq"]]
    for split in ("holdout", "extended"):
        assert chosen[split]["label_agreement_vs_fp32"] >= max(s[split]["label_agreement_vs_fp32"] for s in statics)
    assert chosen["extended"]["distinct_attack_probabilities"] > 100 * max(
        s["extended"]["distinct_attack_probabilities"] for s in statics)
    assert chosen["gates"]["batch_invariance"] is True
    assert report["data"]["extended_rows_floored_by_normalize"] > 0, "báo cáo phải ghi số luồng bị cắt về -1"


def test_gate_check_rejects_batch_dependent_candidate():
    """gate_check đánh trượt phương án đổi kết quả theo batch dù độ chính xác ở batch 1 tốt."""
    base = {"holdout": {"accuracy": 0.985, "f1": 0.985},
            "extended": {"recall": 0.987, "false_positive_rate": 0.0103}}
    cand = {
        "model": {"weight_compression_vs_fp32": 3.9},
        "latency": {"median_ms": 0.08},
        "holdout": {"accuracy": 0.985, "f1": 0.985, "label_agreement_vs_fp32": 1.0},
        "extended": {"recall": 0.987, "false_positive_rate": 0.0103, "label_agreement_vs_fp32": 1.0},
        "batch_sensitivity": {"64": {"recall_shift": 0.093, "fpr_shift": 0.0003}},
    }
    gates = gate_check(cand, base)
    assert gates["batch_invariance"] is False
    assert all(v for k, v in gates.items() if k != "batch_invariance")


def test_calibration_reader_uses_every_train_row_and_rewinds():
    x = np.arange(130 * N_FEATURES, dtype=np.float32).reshape(130, N_FEATURES)
    reader = TrainCalibrationReader(x, batch_size=64)

    def drain():
        out = []
        while (b := reader.get_next()) is not None:
            out.append(b["flow_features"])
        return np.concatenate(out)

    np.testing.assert_array_equal(drain(), x)
    reader.rewind()
    np.testing.assert_array_equal(drain(), x)


def test_count_floored_rows_counts_only_model_columns_below_minus_one():
    """-1 hợp lệ (init_bwd_win_byts); chỉ đếm giá trị < -1 ở 13 cột mô hình, bỏ qua cột cờ TCP không vào mô hình."""
    raw = np.zeros((4, len(FEATURE_NAMES_15)))
    raw[1, FEATURE_NAMES_15.index("init_bwd_win_byts")] = -1.0
    raw[2, FEATURE_NAMES_15.index("flow_byts_s")] = -1.93e8
    raw[3, FEATURE_NAMES_15.index("syn_flag_cnt")] = -5.0
    assert count_floored_rows(raw) == 1
