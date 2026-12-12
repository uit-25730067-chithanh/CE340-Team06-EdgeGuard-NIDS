"""Unit tests cho các hàm thuần của scripts/run_feature_ablation.py (không cần CSV gốc)."""

import sys
from pathlib import Path

import numpy as np
import pytest

pd = pytest.importorskip("pandas", reason="CI hiện chỉ cài pytest và numpy")

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
sys.path.insert(0, str(APP_DIR / "scripts"))

from run_feature_ablation import (  # noqa: E402
    COLUMN_MAP,
    edge_log1p,
    feature_sets,
    holdout_analysis,
    make_mock_data,
    run_cv,
)
from src.config import FEATURE_NAMES_15  # noqa: E402
from src.features.flow_extractor import FlowExtractor  # noqa: E402

REPORTS = APP_DIR / "reports"


def test_edge_log1p_matches_flow_extractor_rule():
    x = np.array([[0.0, 1.0, 1e6, -1.0, np.nan, np.inf, -0.5, -1.93e8, -np.inf]])
    out = edge_log1p(x)
    np.testing.assert_allclose(out, FlowExtractor.normalize_vector(x), rtol=1e-6)
    assert out[0, 7] == -1.0 and out[0, 8] == -1.0, "giá trị < -1 và -inf cắt về -1"
    assert out[0, 0] == 0.0
    assert out[0, 1] == pytest.approx(np.log(2.0))
    assert out[0, 2] == pytest.approx(np.log1p(1e6))
    assert out[0, 3] == -1.0, "init_bwd_win_byts = -1 phải giữ nguyên, không thành -inf"
    assert out[0, 4] == 0.0 and out[0, 5] == 0.0
    assert out[0, 6] == -0.5, "giá trị âm giữ nguyên như FlowExtractor.normalize_vector"
    assert np.isfinite(out).all()


def test_edge_log1p_does_not_mutate_input():
    x = np.array([3.0, -1.0])
    edge_log1p(x)
    assert x.tolist() == [3.0, -1.0]


def test_feature_sets_composition():
    all_cols = [*COLUMN_MAP, "Extra A", "Extra B"]
    sets = feature_sets(all_cols)
    edge = [COLUMN_MAP[c] for c in sets["Edge-15D"]]
    assert edge == FEATURE_NAMES_15
    assert sets["Full-78D"] == all_cols
    assert "SYN Flag Count" not in sets["Edge-14D-noSYN"] and len(sets["Edge-14D-noSYN"]) == 14
    no_flags = sets["Edge-13D-noFlags"]
    assert len(no_flags) == 13 and not {"SYN Flag Count", "ACK Flag Count"} & set(no_flags)


@pytest.mark.skipif(not (REPORTS / "ablation_study_feature_selection.csv").exists(),
                    reason="Chưa chạy run_feature_ablation.py")
def test_ablation_outputs_schema():
    summary = pd.read_csv(REPORTS / "ablation_study_feature_selection.csv")
    assert {"config", "model", "n_features", "f1_mean", "f1_std", "recall_mean"} <= set(summary.columns)
    assert set(summary["config"]) == {"Full-78D", "Edge-15D", "Edge-14D-noSYN", "Edge-13D-noFlags", "Minimal-4D"}
    assert summary["f1_mean"].between(0, 1).all()
    stress = pd.read_csv(REPORTS / "ablation_tcp_flag_stress_test.csv")
    assert stress["scenario"].nunique() == 3
    importance = pd.read_csv(REPORTS / "feature_importance_full78.csv")
    assert len(importance) == 78 and importance["importance"].sum() == pytest.approx(1.0, abs=1e-3)


def test_run_cv_and_holdout_on_synthetic_data(tmp_path):
    """Kiểm thử thực thi độc lập (integration test) của pipeline mà không cần CSV 77MB."""
    data = make_mock_data(n_samples=20)
    all_cols = [c for c in data.columns if c != "label"]
    sets = feature_sets(all_cols)
    summary = run_cv(data, sets)
    assert len(summary) == 10  # 5 configs x 2 models
    assert set(summary["config"]) == {"Full-78D", "Edge-15D", "Edge-14D-noSYN", "Edge-13D-noFlags", "Minimal-4D"}
    assert summary["f1_mean"].between(0, 1).all()

    fig_path = tmp_path / "top15.png"
    importance, stress, n_tr, n_te = holdout_analysis(data, sets, fig_path)
    assert fig_path.exists() and fig_path.stat().st_size > 0
    assert len(importance) == len(all_cols)
    assert len(stress) == 18  # 3 configs x 2 models x 3 scenarios
    assert stress["recall"].between(0, 1).all()
