"""
Phase 00 Environment & Architectural Schema Tests.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
"""

import importlib.util
import pytest


def test_core_dependencies_import():
    """Verify that core Phase 00 environment dependencies can be imported."""
    import numpy as np
    assert np is not None

    # Check that required project packages are installed or importable
    for pkg in ["numpy", "pytest"]:
        assert importlib.util.find_spec(pkg) is not None


def test_reproducibility_seed():
    """Verify that the standard random state is fixed to 42."""
    from src.config import RANDOM_STATE
    assert RANDOM_STATE == 42


def test_feature_space_schema():
    """Verify that exactly 15 edge-optimized features are defined."""
    from src.config import FEATURE_NAMES_15
    assert len(FEATURE_NAMES_15) == 15
    assert "flow_duration" in FEATURE_NAMES_15
    assert "syn_flag_cnt" in FEATURE_NAMES_15
    assert "flow_iat_mean" in FEATURE_NAMES_15
    assert "init_bwd_win_byts" in FEATURE_NAMES_15


def test_class_labels():
    """Verify binary classification label dictionary."""
    from src.config import CLASS_LABELS
    assert CLASS_LABELS[0] == "BENIGN"
    assert CLASS_LABELS[1] == "ATTACK_PORTSCAN"


def test_target_metrics_thresholds():
    """Verify that CE340 target constraints are defined."""
    from src.config import TARGET_METRICS
    assert TARGET_METRICS["MAX_INFERENCE_LATENCY_MS"] <= 2.0
    assert TARGET_METRICS["MAX_MODEL_SIZE_KB"] <= 100.0
    assert TARGET_METRICS["MIN_F1_SCORE"] >= 0.90
    assert TARGET_METRICS["MAX_RAM_USAGE_MB"] <= 15.0
    assert TARGET_METRICS["MAX_RAM_USAGE_MB"] == 10.0


def test_edgeguard_config_instantiation():
    """Verify default runtime configuration class."""
    from src.config import EdgeGuardConfig
    cfg = EdgeGuardConfig()
    assert cfg.interface == "en0"
    assert cfg.use_int8 is True
    assert "edge_ai" in cfg.tags
