"""
Phase 07: đo mức xả pin khi máy chạy và không chạy EdgeGuard (Windows, máy 1), để ước lượng năng lượng ứng dụng tiêu thụ
thêm thay cho đại lượng thay thế là thời gian CPU.

Mỗi lần chạy thêm một lượt đo cho một nhãn; nên đo xen kẽ baseline, edgeguard, baseline, edgeguard:
    python scripts/measure_battery_drain.py --label baseline              # không chạy ứng dụng
    python scripts/measure_battery_drain.py --label edgeguard --with-app  # chạy main.py --cli --simulate --mode int8
    python scripts/measure_battery_drain.py --reset ...                   # xóa các lượt cũ trước khi đo

Cách đo: một tiến trình PowerShell đọc lớp WMI `root/wmi:BatteryStatus` mỗi `--interval` giây (dung lượng còn lại theo
mWh, công suất xả theo mW). Tiến trình đọc pin chạy ở cả hai nhãn nên chi phí của nó như nhau. Rút sạc trước khi chạy;
script dừng nếu máy đang cắm sạc (trừ khi `--allow-ac` để thử script). Giữ nguyên độ sáng màn hình, Wi-Fi bật, đóng
ứng dụng khác, không dùng máy trong lúc đo: phần EdgeGuard tiêu thụ thêm chỉ cỡ vài trăm mW trên tổng khoảng 12 W nên
hoạt động nền dễ lấn át. Kết quả lưu theo nhãn vào `reports/phase07_battery_drain.json`.
"""

import argparse
import json
import os
import platform
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
OUT_JSON = APP_DIR / "reports" / "phase07_battery_drain.json"
PS_LOOP = ("while ($true) {{ $b = Get-CimInstance -Namespace root/wmi -ClassName BatteryStatus | Select-Object -First 1; "
           "'{{0}},{{1}},{{2}},{{3}}' -f [DateTimeOffset]::Now.ToUnixTimeMilliseconds(), $b.RemainingCapacity, "
           "$b.DischargeRate, [int]$b.PowerOnline; Start-Sleep -Seconds {interval} }}")
MIN_START_PERCENT = 25  # dưới mức này Windows có thể bật tiết kiệm pin (mặc định 20%), làm sai số đo


def keep_awake(on: bool) -> None:
    """Giữ máy và màn hình không ngủ trong lúc đo (Windows), không đổi cài đặt nguồn của người dùng."""
    if os.name != "nt":
        return
    import ctypes
    es_continuous, es_system, es_display = 0x80000000, 0x00000001, 0x00000002
    ctypes.windll.kernel32.SetThreadExecutionState(es_continuous | (es_system | es_display if on else 0))


def parse_line(line: str):
    """'ms,remaining_mWh,discharge_mW,ac' -> dict, hoặc None nếu dòng không hợp lệ."""
    parts = line.strip().split(",")
    if len(parts) != 4:
        return None
    try:
        t, rem, rate, ac = (int(p) for p in parts)
    except ValueError:
        return None
    return {"t": t / 1000.0, "remaining_mwh": rem, "discharge_mw": rate, "on_ac": bool(ac)}


def summarize(samples, warmup_sec: float) -> dict:
    """Bỏ giai đoạn khởi động, loại mẫu đang cắm sạc, tính công suất xả và năng lượng tiêu thụ."""
    if not samples:
        raise ValueError("không có mẫu pin nào")
    t0 = samples[0]["t"]
    use = [s for s in samples if s["t"] - t0 >= warmup_sec and not s["on_ac"]]
    if len(use) < 2:
        raise ValueError("không đủ mẫu sau giai đoạn khởi động (cần ít nhất 2 mẫu không cắm sạc)")
    rates = [s["discharge_mw"] for s in use]
    hours = (use[-1]["t"] - use[0]["t"]) / 3600.0
    used = use[0]["remaining_mwh"] - use[-1]["remaining_mwh"]
    return {
        "samples": len(use), "excluded_on_ac": sum(s["on_ac"] for s in samples),
        "measured_sec": round(hours * 3600.0, 1),
        "discharge_mw": {"mean": round(statistics.fmean(rates), 1), "median": round(statistics.median(rates), 1),
                         "min": min(rates), "max": max(rates)},
        "capacity_used_mwh": used,
        "average_power_mw_from_capacity": round(used / hours, 1) if hours > 0 else None,
    }


ESTIMATORS = {  # ba cách tính công suất của một lượt; trung bình bị kéo bởi các đỉnh do tác vụ nền của Windows
    "mean_discharge": lambda r: r["discharge_mw"]["mean"],
    "median_discharge": lambda r: r["discharge_mw"]["median"],
    "capacity": lambda r: r["average_power_mw_from_capacity"],
}


def compare(runs: dict):
    """So edgeguard với baseline theo từng cách tính: trung bình các lượt, dải, chênh lệch và số cặp lượt liền kề
    (theo thứ tự đo) mà lượt edgeguard xả nhiều hơn."""
    if not runs.get("baseline") or not runs.get("edgeguard"):
        return None
    out = {"runs": {k: len(runs[k]) for k in ("baseline", "edgeguard")}, "by_estimator": {}}
    for name, get in ESTIMATORS.items():
        b_vals, e_vals = [get(r) for r in runs["baseline"]], [get(r) for r in runs["edgeguard"]]
        b, e = statistics.fmean(b_vals), statistics.fmean(e_vals)
        pairs = list(zip(b_vals, e_vals))
        out["by_estimator"][name] = {
            "baseline_mw": round(b, 1), "edgeguard_mw": round(e, 1),
            "range_mw": {"baseline": [min(b_vals), max(b_vals)], "edgeguard": [min(e_vals), max(e_vals)]},
            "extra_power_mw": round(e - b, 1), "extra_power_pct": round(100.0 * (e - b) / b, 2) if b else None,
            "pairs_edgeguard_higher": f"{sum(y > x for x, y in pairs)}/{len(pairs)}"}
    return out


def record(duration: int, interval: int, with_app: bool, allow_ac: bool):
    import psutil
    bat = psutil.sensors_battery()
    if bat is not None and bat.percent < MIN_START_PERCENT and not allow_ac:
        raise RuntimeError(f"pin còn {bat.percent}%, dưới {MIN_START_PERCENT}%: sạc thêm rồi đo lại")
    keep_awake(True)
    reader = subprocess.Popen(["powershell", "-NoProfile", "-Command", PS_LOOP.format(interval=interval)],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1)
    app, log = None, None
    samples, deadline = [], time.time() + duration
    try:
        first = parse_line(reader.stdout.readline())
        if first is None:
            raise RuntimeError("không đọc được root/wmi:BatteryStatus (máy không có pin hoặc không phải Windows)")
        if first["on_ac"] and not allow_ac:
            raise RuntimeError("máy đang cắm sạc: rút sạc rồi chạy lại (hoặc --allow-ac khi chỉ thử script)")
        samples.append(first)
        if with_app:
            env = dict(os.environ, PYTHONUTF8="1", EDGEGUARD_ENABLE_OS_NOTIFICATION="0")
            log = tempfile.TemporaryFile()
            app = subprocess.Popen([sys.executable, "main.py", "--cli", "--simulate", "--mode", "int8", "--quiet",
                                    "--duration", str(duration + interval)], cwd=APP_DIR, env=env,
                                   stdout=log, stderr=subprocess.STDOUT)
        while time.time() < deadline:
            s = parse_line(reader.stdout.readline())
            if s:
                samples.append(s)
            if app is not None and app.poll() is not None:
                raise RuntimeError(f"main.py dừng sớm với mã {app.returncode}")
    finally:
        keep_awake(False)
        reader.kill()
        if app is not None and app.poll() is None:
            app.terminate()
            app.wait(timeout=30)
        if log is not None:
            log.close()
    return samples


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Phase 07: đo mức xả pin khi chạy và không chạy EdgeGuard")
    ap.add_argument("--label", choices=("baseline", "edgeguard"))
    ap.add_argument("--recompute", action="store_true", help="chỉ tính lại phần so sánh từ các lượt đã lưu, không đo")
    ap.add_argument("--with-app", action="store_true", help="chạy main.py --cli --simulate --mode int8 trong lúc đo")
    ap.add_argument("--duration", type=int, default=3600, help="thời gian đo (giây)")
    ap.add_argument("--interval", type=int, default=10, help="khoảng lấy mẫu pin (giây)")
    ap.add_argument("--warmup", type=float, default=60.0, help="bỏ qua giai đoạn đầu (giây)")
    ap.add_argument("--allow-ac", action="store_true", help="cho phép chạy khi cắm sạc (chỉ để thử script)")
    ap.add_argument("--reset", action="store_true", help="xóa các lượt đã lưu trước khi ghi lượt này")
    ap.add_argument("--out-json", default=str(OUT_JSON))
    a = ap.parse_args(argv)
    out = Path(a.out_json)
    if a.recompute:
        data = json.loads(out.read_text(encoding="utf-8"))
    else:
        if a.label is None or (a.label == "edgeguard") != a.with_app:
            ap.error("cần --label; nhãn edgeguard phải đi với --with-app, nhãn baseline thì không")
        samples = record(a.duration, a.interval, a.with_app, a.allow_ac)
        run = {"command": "main.py --cli --simulate --mode int8 --quiet" if a.with_app else None,
               "duration_sec": a.duration, "interval_sec": a.interval, "warmup_sec": a.warmup,
               "platform": f"{platform.system()} {platform.release()}", "python": platform.python_version(),
               "started": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(samples[0]["t"])),
               **summarize(samples, a.warmup)}
        data = json.loads(out.read_text(encoding="utf-8")) if out.is_file() and not a.reset else {"runs": {}}
        data["runs"].setdefault(a.label, []).append(run)
        d = run["discharge_mw"]
        print(f"[OK] {a.label}: xả TB {d['mean']} mW (trung vị {d['median']}), dùng {run['capacity_used_mwh']} mWh "
              f"trong {run['measured_sec']} s")
    data["comparison"] = compare(data["runs"])
    data["note"] = ("Windows root/wmi:BatteryStatus; same reader process in both runs; on battery, constant brightness, "
                    "no other user activity")
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    c = data["comparison"]
    if c:
        for name, v in c["by_estimator"].items():
            print(f"[OK] {name}: EdgeGuard thêm {v['extra_power_mw']} mW ({v['extra_power_pct']}%), "
                  f"cao hơn ở {v['pairs_edgeguard_higher']} cặp lượt -> {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
