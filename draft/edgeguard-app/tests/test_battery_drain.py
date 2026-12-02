"""Kiểm thử phần xử lý số liệu của scripts/measure_battery_drain.py (không cần pin thật)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import measure_battery_drain as mbd  # noqa: E402


def _s(t, rem, rate, ac=False):
    return {"t": float(t), "remaining_mwh": rem, "discharge_mw": rate, "on_ac": ac}


def test_parse_line_reads_wmi_row_and_rejects_garbage():
    assert mbd.parse_line("1700000000000,33830,12220,0\n") == _s(1700000000.0, 33830, 12220)
    assert mbd.parse_line("1700000000000,33830,12220,1")["on_ac"] is True
    assert mbd.parse_line("") is None
    assert mbd.parse_line("WARNING: something") is None
    assert mbd.parse_line("1,2,x,0") is None


def test_summarize_skips_warmup_and_ac_samples():
    samples = [_s(0, 40000, 99999), _s(30, 39900, 99999),                      # khởi động, bị bỏ
               _s(60, 39800, 10000), _s(70, 39770, 12000, ac=True),            # mẫu cắm sạc, bị bỏ
               _s(80, 39740, 11000), _s(3660, 28000, 12000)]
    r = mbd.summarize(samples, warmup_sec=60)
    assert r["samples"] == 3 and r["excluded_on_ac"] == 1
    assert r["discharge_mw"] == {"mean": 11000.0, "median": 11000.0, "min": 10000, "max": 12000}
    assert r["capacity_used_mwh"] == 11800
    assert r["average_power_mw_from_capacity"] == 11800.0  # 11800 mWh trong đúng 1 giờ


def test_summarize_needs_two_usable_samples():
    with pytest.raises(ValueError):
        mbd.summarize([], 0)
    with pytest.raises(ValueError):
        mbd.summarize([_s(0, 1, 1), _s(10, 1, 1, ac=True)], warmup_sec=0)


def _run(mean_mw, median_mw=None, cap_mw=None):
    return {"discharge_mw": {"mean": mean_mw, "median": median_mw if median_mw is not None else mean_mw},
            "average_power_mw_from_capacity": cap_mw if cap_mw is not None else mean_mw}


def test_compare_needs_both_labels():
    assert mbd.compare({"baseline": [_run(10000.0)]}) is None
    assert mbd.compare({"baseline": [_run(10000.0)], "edgeguard": []}) is None


def test_compare_averages_repeated_runs_and_reports_spread():
    runs = {"baseline": [_run(10000.0), _run(10400.0)], "edgeguard": [_run(10250.0), _run(10550.0)]}
    c = mbd.compare(runs)
    assert c["runs"] == {"baseline": 2, "edgeguard": 2}
    m = c["by_estimator"]["mean_discharge"]
    assert (m["baseline_mw"], m["edgeguard_mw"]) == (10200.0, 10400.0)
    assert m["range_mw"] == {"baseline": [10000.0, 10400.0], "edgeguard": [10250.0, 10550.0]}
    assert m["extra_power_mw"] == 200.0 and m["extra_power_pct"] == pytest.approx(1.96, abs=0.01)
    assert m["pairs_edgeguard_higher"] == "2/2"


def test_compare_keeps_estimators_separate_and_counts_pairs_in_run_order():
    # trung bình bị kéo bởi đỉnh nền, trung vị và theo dung lượng thì không: ba cách tính phải ra ba chênh lệch riêng
    runs = {"baseline": [_run(8000.0, 7800.0, 8500.0), _run(8100.0, 7700.0, 8600.0)],
            "edgeguard": [_run(8400.0, 7700.0, 8700.0), _run(8500.0, 7800.0, 8550.0)]}
    est = mbd.compare(runs)["by_estimator"]
    assert set(est) == {"mean_discharge", "median_discharge", "capacity"}
    assert est["mean_discharge"]["extra_power_mw"] == 400.0 and est["mean_discharge"]["pairs_edgeguard_higher"] == "2/2"
    assert est["median_discharge"]["extra_power_mw"] == 0.0 and est["median_discharge"]["pairs_edgeguard_higher"] == "1/2"
    assert est["capacity"]["extra_power_mw"] == 75.0 and est["capacity"]["pairs_edgeguard_higher"] == "1/2"
