"""Unit tests cho các hàm thuần của scripts/run_feature_ablation.py (không cần CSV gốc)."""

import sys
from pathlib import Path

import numpy as np
import pytest

pd = pytest.importorskip("pandas", reason="CI hiện chỉ cài pytest và numpy")

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR))
sys.path.insert(0, str(APP_DIR / "scripts"))

from run_feature_ablation import COLUMN_MAP, edge_log1p, feature_sets  # noqa: E402
from src.config import FEATURE_NAMES_15  # noqa: E402

REPORTS = APP_DIR / "reports"


def test_edge_log1p_matches_flow_extractor_rule():
    x = np.array([[0.0, 1.0, 1e6, -1.0, np.nan, np.inf, -0.5]])
    out = edge_log1p(x)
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
