#!/usr/bin/env python3
"""EdgeGuard NIDS - Root Dispatcher for Latency & Stress Measurement CLI.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 07 (Benchmark & Stress Profiling Dispatcher)
"""

from pathlib import Path
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
TARGET_SCRIPT = REPO_ROOT / "draft" / "edgeguard-app" / "scripts" / "measure_latency.py"


def main() -> int:
    """Dispatch command-line arguments to the EdgeGuard app measure_latency CLI."""
    if not TARGET_SCRIPT.is_file():
        sys.stderr.write(f"Error: Target benchmark script not found: {TARGET_SCRIPT}\n")
        return 1
    cmd = [sys.executable, str(TARGET_SCRIPT)] + sys.argv[1:]
    res = subprocess.run(cmd)
    return res.returncode


if __name__ == "__main__":
    sys.exit(main())
