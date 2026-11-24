"""EdgeGuard NIDS - Hardware Profiling Helpers for Benchmark and Stress Testing.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Stress Testing & Performance Profiling)
"""

from pathlib import Path
import subprocess
import sys
import time
from typing import Any, Dict, List, Union
import psutil


def measure_rss_delta_mb(model_path: Union[str, Path], input_dim: int = 13) -> float:
    """Measure clean on-device RAM RSS delta in an isolated sub-process with single-thread options."""
    p = Path(model_path)
    if not p.is_file():
        raise FileNotFoundError(f"Target model file not found: {p}")
    code = (
        "import psutil, sys, numpy as np, onnxruntime as ort\n"
        "p = psutil.Process(); m0 = p.memory_info().rss\n"
        "opts = ort.SessionOptions()\n"
        "opts.intra_op_num_threads = 1; opts.inter_op_num_threads = 1\n"
        "opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL\n"
        "s = ort.InferenceSession(sys.argv[1], sess_options=opts, providers=['CPUExecutionProvider'])\n"
        "s.run(None, {s.get_inputs()[0].name: np.zeros((1, int(sys.argv[2])), dtype=np.float32)})\n"
        "print((psutil.Process().memory_info().rss - m0) / (1024.0 * 1024.0))\n"
    )
    try:
        res = subprocess.run(
            [sys.executable, "-c", code, str(p), str(input_dim)],
            capture_output=True, text=True, check=True, timeout=30.0,
        )
        return max(0.0, round(float(res.stdout.strip()), 2))
    except Exception as e:
        raise RuntimeError(f"Subprocess memory profiling failed: {e}") from e


def sample_cpu_normal(duration_sec: float = 0.2) -> float:
    """Sample idle/background CPU utilization rate (%) across interval."""
    proc = psutil.Process()
    proc.cpu_percent(interval=None)
    time.sleep(duration_sec)
    return float(proc.cpu_percent(interval=None))


def create_packet_pool(pool_size: int = 128) -> List[Dict[str, Any]]:
    """Pre-allocate reusable packet pool to eliminate GC allocation churn on embedded CPUs."""
    now = time.time()
    return [
        {
            "src_ip": f"192.168.1.{10 + (i % 240)}",
            "dst_ip": "10.0.0.1",
            "src_port": 40000 + (i % 20000),
            "dst_port": 80 if i % 2 == 0 else 443,
            "proto": "TCP",
            "length": 64,
            "timestamp": now,
            "tcp_flags": {"SYN": 1, "ACK": 0},
        }
        for i in range(pool_size)
    ]
