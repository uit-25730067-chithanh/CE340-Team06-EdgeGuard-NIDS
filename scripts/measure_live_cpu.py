"""
Phase 07: đo tải CPU của chính ứng dụng EdgeGuard khi đang chạy pipeline (bắt gói, trích đặc trưng, suy luận INT8),
thay cho mẫu CPU "nền" của measure_latency.py (mẫu đó chỉ đo tiến trình benchmark đang ngủ 0,2 giây).

Chạy từ thư mục gốc repository:
    python scripts/measure_live_cpu.py                # 60 giây, lưu lượng mô phỏng, mô hình INT8
    python scripts/measure_live_cpu.py --duration 120 --no-report

Khởi chạy `main.py --cli --simulate --mode <mode>` thành tiến trình con, bỏ qua giai đoạn khởi động, rồi mỗi giây lấy
`psutil.Process.cpu_percent` (tính theo % một lõi, có thể vượt 100) cộng trên tiến trình con và các tiến trình cháu
(trên Windows, python.exe của venv là trình khởi chạy, tiến trình Python thật là tiến trình cháu).
Ghi `reports/phase07_live_cpu.json`, rồi dựng lại `reports/empirical_benchmark_report.md` từ các file JSON đã có
(`empirical_benchmark_metrics.json`, `phase07_extended_evaluation.json`), không đo lại độ trễ.
"""

import argparse
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import numpy as np  # noqa: E402
import psutil  # noqa: E402

from src.engine.benchmark_reporter import BenchmarkReporter  # noqa: E402

REPORTS = APP_DIR / "reports"


def summarize(samples, logical_cpus: int) -> dict:
    """Thống kê các mẫu CPU (% một lõi) và quy đổi ra % toàn máy."""
    arr = np.asarray(samples, dtype=float)
    if arr.size == 0:
        raise ValueError("không có mẫu CPU nào")
    one = {"mean": float(arr.mean()), "median": float(np.median(arr)), "p95": float(np.percentile(arr, 95)),
           "max": float(arr.max())}
    return {"cpu_one_core_pct": {k: round(v, 3) for k, v in one.items()},
            "cpu_machine_pct": {"mean": round(one["mean"] / logical_cpus, 4), "max": round(one["max"] / logical_cpus, 4)}}


def parse_summary(stdout: str) -> dict:
    """Lấy thời gian chạy, số gói và số luồng từ phần tổng kết mà main.py in ra khi dừng."""
    def grab(label, cast):
        m = re.search(label + r"\s*:\s*([\d.]+)", stdout)
        return cast(m.group(1)) if m else None
    return {"elapsed_sec": grab("Thời gian hoạt động", float), "packets": grab("Gói tin đã bắt", int),
            "flows_classified": grab("Số luồng đã phân loại", int)}


def _tree(root: psutil.Process):
    try:
        return [root] + root.children(recursive=True)
    except psutil.NoSuchProcess:
        return []


def _refresh_tree(root_pid: int, tracked: dict) -> list:
    """Làm mới danh sách tiến trình con đang chạy, giữ state cpu_percent của tiến trình còn sống."""
    try:
        current = _tree(psutil.Process(root_pid))
    except psutil.NoSuchProcess:
        return []
    live_pids = set()
    for p in current:
        live_pids.add(p.pid)
        if p.pid not in tracked:
            try:
                p.cpu_percent(None)
                tracked[p.pid] = p
            except psutil.NoSuchProcess:
                pass
    for pid in list(tracked):
        if pid not in live_pids:
            tracked.pop(pid, None)
    return [tracked[pid] for pid in live_pids if pid in tracked]


def measure(duration: int, warmup: float, mode: str) -> dict:
    # không dùng --quiet: cờ này tắt cả phần tổng kết số gói, số luồng mà parse_summary cần
    cmd = [sys.executable, "main.py", "--cli", "--simulate", "--mode", mode, "--duration", str(duration)]
    env = dict(os.environ, PYTHONUTF8="1", EDGEGUARD_ENABLE_OS_NOTIFICATION="0")
    # ghi output ra file tạm: main.py in telemetry liên tục, dùng PIPE mà không đọc thì pipe đầy và main.py bị treo
    log = tempfile.TemporaryFile()
    child = subprocess.Popen(cmd, cwd=APP_DIR, env=env, stdout=log, stderr=subprocess.STDOUT)
    time.sleep(warmup)
    tracked = {}
    _refresh_tree(child.pid, tracked)
    samples, rss = [], []
    while child.poll() is None:
        time.sleep(1.0)
        procs = _refresh_tree(child.pid, tracked)
        if not procs:
            break
        cpu, mem, sampled = 0.0, 0.0, 0
        for p in procs:
            try:
                cpu += p.cpu_percent(None)
                mem = max(mem, p.memory_info().rss / 1048576)
                sampled += 1
            except psutil.NoSuchProcess:
                tracked.pop(p.pid, None)
        if sampled:
            samples.append(cpu)
            rss.append(mem)
    child.wait()
    log.seek(0)
    out = log.read().decode("utf-8", "replace")
    log.close()
    if child.returncode != 0:
        raise RuntimeError(f"main.py thoát với mã {child.returncode}:\n{out[-2000:]}")
    # mẫu cuối rơi vào lúc main.py dừng và in tổng kết, không thuộc trạng thái chạy ổn định
    return {"samples": samples[:-1] or samples, "rss": rss, "summary": parse_summary(out)}


def _ns(obj):
    if isinstance(obj, dict):
        return SimpleNamespace(**{k: _ns(v) for k, v in obj.items()})
    return obj


def load_comparison(metrics_json: Path) -> SimpleNamespace:
    """Dựng lại đối tượng so sánh từ empirical_benchmark_metrics.json để BenchmarkReporter xuất báo cáo."""
    d = json.loads(Path(metrics_json).read_text(encoding="utf-8"))
    d.setdefault("stress_test", None)
    for side in ("baseline", "optimized"):
        d[side].setdefault("pipeline_latency", None)
    # JSON lưu speedup_ratio đã làm tròn 2 chữ số (0.54 -> 1.85x); tính lại từ độ trễ trung bình như lúc đo
    d["speedup_ratio"] = d["baseline"]["latency"]["mean_us"] / d["optimized"]["latency"]["mean_us"]
    return _ns(d)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Phase 07: đo CPU của ứng dụng khi chạy pipeline thật")
    ap.add_argument("--duration", type=int, default=60, help="thời gian chạy main.py (giây)")
    ap.add_argument("--warmup", type=float, default=5.0, help="bỏ qua giai đoạn khởi động (giây)")
    ap.add_argument("--mode", choices=("int8", "fp32"), default="int8")
    ap.add_argument("--out-json", default=str(REPORTS / "phase07_live_cpu.json"))
    ap.add_argument("--no-report", action="store_true", help="không dựng lại báo cáo benchmark")
    a = ap.parse_args(argv)

    raw = measure(a.duration, a.warmup, a.mode)
    n_cpu = psutil.cpu_count(logical=True) or 1
    s = raw["summary"]
    pps = round(s["packets"] / s["elapsed_sec"], 1) if s["packets"] and s["elapsed_sec"] else None
    result = {
        "command": f"main.py --cli --simulate --mode {a.mode}", "traffic": "simulated (no capture privilege needed)",
        "duration_sec": a.duration, "warmup_sec": a.warmup, "samples": len(raw["samples"]), "logical_cpus": n_cpu,
        "platform": f"{platform.system()} {platform.release()}", "python": platform.python_version(),
        **summarize(raw["samples"], n_cpu), "rss_mb_max": round(max(raw["rss"]), 2),
        "packets": s["packets"], "flows_classified": s["flows_classified"], "packets_per_sec": pps,
        "cpu_unit": "psutil cpu_percent summed over the app process tree; 100 = one logical core",
    }
    out = Path(a.out_json)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    c = result["cpu_one_core_pct"]
    print(f"[OK] CPU (% một lõi): mean {c['mean']:.2f}, median {c['median']:.2f}, P95 {c['p95']:.2f}, max {c['max']:.2f}"
          f" | toàn máy mean {result['cpu_machine_pct']['mean']:.3f}% | {pps} gói/s -> {out.name}")
    if not a.no_report:
        comp = load_comparison(REPORTS / "empirical_benchmark_metrics.json")
        BenchmarkReporter.export_markdown(comp, REPORTS / "empirical_benchmark_report.md", live_cpu_json=out)
        print("[OK] Đã dựng lại reports/empirical_benchmark_report.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
