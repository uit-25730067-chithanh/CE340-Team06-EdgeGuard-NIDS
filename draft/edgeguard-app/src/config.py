"""
EdgeGuard NIDS - Configuration & Architectural Constants.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) - Nhóm 6 (CE340.G12.LT.TTNT)
Phase: Phase 00 (Scaffold & Environment Setup)
"""

from dataclasses import dataclass, field
import sys
from pathlib import Path
from typing import Dict, List

# Reproducibility seed
RANDOM_STATE: int = 42

# Target technical thresholds for CE340 project deliverables
TARGET_METRICS: Dict[str, float] = {
    "MAX_INFERENCE_LATENCY_MS": 1.5,   # Maximum allowed CPU inference latency per flow (ms)
    "MAX_MODEL_SIZE_KB": 100.0,        # Maximum quantized INT8 ONNX model size (KB)
    "MIN_F1_SCORE": 0.95,              # Minimum F1-score for PortScan detection
    "MAX_RAM_USAGE_MB": 10.0,          # Maximum resident memory footprint for edge CPU (MB)
}

# Binary classification labels for network flow intrusion detection
CLASS_LABELS: Dict[int, str] = {
    0: "BENIGN",
    1: "ATTACK_PORTSCAN",
}

# Standardized 15-dimensional edge-optimized feature space (CIC-IDS2017 subset)
FEATURE_NAMES_15: List[str] = [
    "flow_duration",
    "tot_fwd_pkts",
    "tot_bwd_pkts",
    "totlen_fwd_pkts",
    "totlen_bwd_pkts",
    "fwd_pkt_len_mean",
    "bwd_pkt_len_mean",
    "flow_byts_s",
    "flow_pkts_s",
    "flow_iat_mean",
    "flow_iat_std",
    "syn_flag_cnt",
    "ack_flag_cnt",
    "down_up_ratio",
    "init_bwd_win_byts",
]

# 13 features fed to the 1D-CNN. FlowExtractor still extracts all 15; the two TCP flag counts are
# dropped from the model input because their CIC-IDS2017 values (binary, PortScan always SYN=0)
# do not match how FlowExtractor counts flags on live packets.
# Evidence: reports/phase03_feature_set_comparison.json (scripts/compare_feature_sets.py).
EXCLUDED_MODEL_FEATURES: List[str] = ["syn_flag_cnt", "ack_flag_cnt"]
MODEL_FEATURE_NAMES: List[str] = [f for f in FEATURE_NAMES_15 if f not in EXCLUDED_MODEL_FEATURES]
MODEL_FEATURE_INDICES: List[int] = [FEATURE_NAMES_15.index(f) for f in MODEL_FEATURE_NAMES]


@dataclass
class EdgeGuardConfig:
    """Core runtime configuration for EdgeGuard NIDS application."""

    interface: str = "en0"
    window_timeout_sec: float = 3.0
    syn_alert_threshold: int = 10
    use_int8: bool = True
    model_fp32_name: str = "edgeguard_fp32.onnx"
    model_int8_name: str = "edgeguard_int8.onnx"
    log_level: str = "INFO"
    tags: List[str] = field(default_factory=lambda: ["edge_ai", "ce340", "nids"])


def get_resource_path(subpath: str) -> Path:
    """Resolve resource path for both local development and frozen PyInstaller bundles."""
    if getattr(sys, "frozen", False):
        if hasattr(sys, "_MEIPASS"):
            p = Path(sys._MEIPASS) / subpath
            if p.exists():
                return p
        exe_dir = Path(sys.executable).parent
        if (exe_dir / subpath).exists():
            return exe_dir / subpath
        if (exe_dir / "_internal" / subpath).exists():
            return exe_dir / "_internal" / subpath
        if (exe_dir.parent / "Resources" / subpath).exists():
            return exe_dir.parent / "Resources" / subpath
    app_root = Path(__file__).resolve().parents[1]
    return app_root / subpath
