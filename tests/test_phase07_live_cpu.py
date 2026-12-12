"""Phase 07: đo CPU ứng dụng khi chạy pipeline (scripts/measure_live_cpu.py) và các sửa đổi báo cáo benchmark.
CE340 - Bùi Thị Mỷ Cẩm (25730013)
"""

import json
import sys
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_DIR / "scripts"))

from measure_live_cpu import load_comparison, measure, parse_summary, summarize  # noqa: E402
from src.engine.benchmark_reporter import BenchmarkReporter, render_live_cpu_line  # noqa: E402

REPORTS = APP_DIR / "reports"
SUMMARY_OUT = """
  * Thời gian hoạt động   : 30.00 s
  * Gói tin đã bắt       : 2336
  * Số luồng đã phân loại : 392
"""


def _live(tmp_path, mean):
    data = {"command": "main.py --cli --simulate --mode int8", "duration_sec": 60, "packets_per_sec": 78.0,
            "logical_cpus": 12, "platform": "Windows 11", "rss_mb_max": 86.3,
            "cpu_one_core_pct": {"mean": mean, "median": mean, "p95": 3.0, "max": 4.7},
            "cpu_machine_pct": {"mean": mean / 12, "max": 4.7 / 12}}
    p = tmp_path / "live.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def test_summarize_one_core_and_machine():
    s = summarize([0.0, 1.0, 2.0, 3.0, 4.0], logical_cpus=4)
    assert s["cpu_one_core_pct"] == {"mean": 2.0, "median": 2.0, "p95": 3.8, "max": 4.0}
    assert s["cpu_machine_pct"] == {"mean": 0.5, "max": 1.0}
    with pytest.raises(ValueError):
        summarize([], logical_cpus=4)


def test_parse_summary_reads_main_py_totals():
    assert parse_summary(SUMMARY_OUT) == {"elapsed_sec": 30.0, "packets": 2336, "flows_classified": 392}
    assert parse_summary("no summary") == {"elapsed_sec": None, "packets": None, "flows_classified": None}


def test_live_cpu_line_verdict_and_missing(tmp_path):
    assert "not measured" in render_live_cpu_line(tmp_path / "missing.json")
    assert "not measured" in render_live_cpu_line(None)
    ok = render_live_cpu_line(_live(tmp_path, 1.2))
    assert ok.startswith("- Live CPU criterion (< 1.5%, mean, % of one core): Verified") and "86.3 MB" in ok
    assert ": FAILED" in render_live_cpu_line(_live(tmp_path, 1.6))


def test_committed_report_regenerates_from_json(tmp_path):
    """Báo cáo đã commit phải dựng lại được nguyên văn từ ba file JSON, không còn số viết cứng."""
    out = tmp_path / "report.md"
    BenchmarkReporter.export_markdown(load_comparison(REPORTS / "empirical_benchmark_metrics.json"), out,
                                      live_cpu_json=REPORTS / "phase07_live_cpu.json")
    text = out.read_text(encoding="utf-8")
    assert text == (REPORTS / "empirical_benchmark_report.md").read_text(encoding="utf-8")
    assert "~95" not in text and "Sub-millisecond" not in text
    assert "| Dynamic RAM Delta | 6.12 MB | 6.50 MB | +0.38 MB |" in text
    assert "- Mean latency criterion (< 2.0 ms): Verified" in text and "1.86x slower" in text
    assert "ONNX File Size Reduction: 50.69%" in text and "not the capture loop" in text


def test_measure_follows_real_python_process():
    """Đo ngắn trên main.py thật: RSS phải là của tiến trình Python chạy pipeline, không phải trình khởi chạy (~4 MB)."""
    raw = measure(duration=6, warmup=2.0, mode="int8")
    assert raw["samples"] and all(s >= 0.0 for s in raw["samples"])
    assert max(raw["rss"]) > 30.0
    assert raw["summary"]["packets"] and raw["summary"]["flows_classified"] is not None
