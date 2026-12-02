"""Thí nghiệm bổ sung tăng cường RTT (scripts/rtt_augmentation_experiment.py): hàm tăng cường, tính nhất quán của JSON,
và đối chiếu bản gốc seed 42 với số đã công bố ở Phase 07. Không huấn luyện lại trong test.
CE340 - Bùi Thị Mỷ Cẩm (25730013)
"""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pytest

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR / "scripts"))

import rtt_augmentation_experiment as rae  # noqa: E402

REPORT = APP_DIR / "reports" / "rtt_augmentation_experiment.json"
PHASE07 = APP_DIR / "reports" / "phase07_extended_evaluation.json"


def _row(duration_us, fwd, bwd, fwd_len=0.0, bwd_len=0.0, iat_std=0.0):
    r = np.zeros(len(rae.F))
    I = rae.I
    r[I["flow_duration"]], r[I["tot_fwd_pkts"]], r[I["tot_bwd_pkts"]] = duration_us, fwd, bwd
    r[I["totlen_fwd_pkts"]], r[I["totlen_bwd_pkts"]], r[I["flow_iat_std"]] = fwd_len, bwd_len, iat_std
    return r


def test_shift_rtt_recomputes_time_features():
    I = rae.I
    out = rae.shift_rtt(_row(100.0, 1, 1, 0.0, 0.0, iat_std=10.0), 9900.0)
    assert out[I["flow_duration"]] == pytest.approx(10000.0)
    assert out[I["flow_pkts_s"]] == pytest.approx(2 / 0.01)
    assert out[I["flow_byts_s"]] == 0.0
    assert out[I["flow_iat_mean"]] == pytest.approx(10000.0)
    assert out[I["flow_iat_std"]] == pytest.approx(1000.0)
    one = rae.shift_rtt(_row(0.0, 1, 0, 40.0), 5000.0)
    assert one[I["flow_byts_s"]] == pytest.approx(40 / 0.005) and one[I["flow_iat_mean"]] == 0.0


def test_augment_only_short_portscan_rows():
    raw = np.vstack([_row(100.0, 1, 1), _row(100.0, 1, 1), _row(100.0, 3, 3)])
    y = np.array([0, 1, 1])
    ra, ya, n = rae.augment(raw, y, k=2, hi_ms=15.0, seed=0)
    assert n == 2 and ra.shape == (5, len(rae.F)) and list(ya) == [0, 1, 1, 1, 1]
    d = ra[3:, rae.I["flow_duration"]]
    assert np.all((d >= 100.0 + 500.0) & (d <= 100.0 + 15000.0))
    same = rae.augment(raw, y, k=0, hi_ms=0.0, seed=0)
    assert same[2] == 0 and same[0] is raw


def test_script_never_saves_or_exports_models():
    src = (APP_DIR / "scripts" / "rtt_augmentation_experiment.py").read_text(encoding="utf-8")
    assert not re.search(r"export_onnx|torch\.save|onnx\.save|save_model", src)


@pytest.mark.skipif(not REPORT.is_file(), reason="chưa chạy scripts/rtt_augmentation_experiment.py")
def test_report_json_consistent_and_baseline_matches_phase07():
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    assert set(data["configs"]) == set(rae.CONFIGS) and data["threshold"] == rae.THRESHOLD
    for name, cfg in data["configs"].items():
        runs = cfg["runs"]
        assert [r["seed"] for r in runs] == rae.SEEDS
        assert cfg["summary"]["extended_fpr"]["mean"] == pytest.approx(np.mean([r["extended_fpr"] for r in runs]))
        assert all((r["augmented_rows"] == 0) == (name == "baseline") for r in runs)
    base42 = data["configs"]["baseline"]["runs"][0]
    ref = json.loads(PHASE07.read_text(encoding="utf-8"))["deployed_threshold"]["models"]["fp32_1dcnn"]["extended"]
    assert base42["extended_fp"] == ref["false_positive_rate"]["k"]
    assert base42["extended_tp"] == ref["recall"]["k"]
