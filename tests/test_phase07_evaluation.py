"""Phase 07 (phân hệ Edge AI): khoảng tin cậy Wilson, mốc so sánh đơn giản và báo cáo trên tập mở rộng.

Kiểm tra công thức thống kê độc lập với SciPy, tính lại kết quả trong `reports/phase07_extended_evaluation.json`
từ mô hình và dữ liệu thật (cả hai luật quyết định), và đối chiếu mục 6 của báo cáo benchmark với file JSON
bằng cách định dạng riêng của test, không đi qua hàm render.
Tác giả: Bùi Thị Mỷ Cẩm (25730013).
"""

import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy import stats

APP_DIR = Path(__file__).resolve().parents[1]
for _p in (str(APP_DIR), str(APP_DIR / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import evaluate_extended as ev  # noqa: E402
from int8_dataset import DEFAULT_CIC_CSV, load_extended, preprocess  # noqa: E402
from int8_runtime import make_session, predict  # noqa: E402
from phase07_metrics import fit_baselines, load_raw_split, mcnemar_exact, metrics_ci, wilson_ci  # noqa: E402
from src.engine.benchmark_reporter import EXTENDED_HEADING  # noqa: E402

DATA = APP_DIR / "data" / "processed" / "features_15_dim.csv"
MODELS = {"fp32_1dcnn": APP_DIR / "models" / "edgeguard_fp32.onnx", "int8_1dcnn": APP_DIR / "models" / "edgeguard_int8.onnx"}
RESULT_JSON = APP_DIR / "reports" / "phase07_extended_evaluation.json"
REPORT_MD = APP_DIR / "reports" / "empirical_benchmark_report.md"
LABELS = {"fp32_1dcnn": "1D-CNN FP32", "int8_1dcnn": "1D-CNN INT8 (dynamic QUInt8)",
          "decision_tree_depth3": "Decision tree, depth 3", "threshold_fwd_pkt_len_mean": "Single threshold on fwd_pkt_len_mean"}
needs_csv = pytest.mark.skipif(not DEFAULT_CIC_CSV.is_file(), reason="Không có CSV CIC-IDS2017 gốc (tmp/, không đưa vào Git)")


@pytest.fixture(scope="module")
def result():
    return json.loads(RESULT_JSON.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def split():
    return load_raw_split(DATA)


def cnn_predictions(raw, threshold, chunk=1):
    """{model: (nhãn argmax, nhãn theo ngưỡng)} cho hai mô hình 1D-CNN."""
    out = {}
    for name, path in MODELS.items():
        p = predict(make_session(path), preprocess(raw), chunk=chunk)
        out[name] = (p.argmax(axis=1), (p[:, 1] >= threshold).astype(int))
    return out


def check_split(result, raw_tr, y_tr, raw, y, split_name, chunk=1):
    thr = result["deployed_threshold"]["value"]
    cnn = cnn_predictions(raw, thr, chunk)
    preds = {name: fn(raw) for name, (_, fn) in fit_baselines(raw_tr, y_tr).items()}
    preds.update({name: arg for name, (arg, _) in cnn.items()})
    for name, pred in preds.items():
        assert metrics_ci(y, pred)["confusion"] == result["models"][name][split_name]["confusion"], name
    for name, (_, dep) in cnn.items():
        assert metrics_ci(y, dep)["confusion"] == result["deployed_threshold"]["models"][name][split_name]["confusion"], name
    paired = result["paired_tests"][split_name]
    assert mcnemar_exact(y, preds["fp32_1dcnn"], preds["decision_tree_depth3"]) == pytest.approx(paired["fp32_vs_tree"])
    assert mcnemar_exact(y, preds["fp32_1dcnn"], preds["int8_1dcnn"]) == pytest.approx(paired["fp32_vs_int8"])
    dep_pair = result["deployed_threshold"]["paired_tests"][split_name]["fp32_vs_int8"]
    assert mcnemar_exact(y, cnn["fp32_1dcnn"][1], cnn["int8_1dcnn"][1]) == pytest.approx(dep_pair)


@pytest.mark.parametrize("k,n", [(0, 10), (10, 10), (1, 3), (394, 400), (910, 922), (1113, 107689)])
def test_wilson_ci_matches_scipy(k, n):
    ci = stats.binomtest(k, n).proportion_ci(confidence_level=0.95, method="wilson")
    lo, hi = wilson_ci(k, n)
    assert lo == pytest.approx(ci.low, abs=1e-12) and hi == pytest.approx(ci.high, abs=1e-12)
    assert lo <= k / n <= hi


def test_wilson_ci_edge_and_invalid_inputs():
    assert wilson_ci(0, 0) == [None, None]
    for k, n in ((-1, 10), (11, 10), (0, -5)):
        with pytest.raises(ValueError):
            wilson_ci(k, n)


def test_metrics_ci_counts_and_validation():
    y, pred = np.array([1, 1, 1, 0, 0, 0, 0, 0]), np.array([1, 1, 0, 1, 0, 0, 0, 0])
    m = metrics_ci(y, pred)
    assert m["confusion"] == {"tn": 4, "fp": 1, "fn": 1, "tp": 2}
    assert [(m[k]["k"], m[k]["n"]) for k in ("accuracy", "precision", "recall", "false_positive_rate")] == [(6, 8), (2, 3), (2, 3), (1, 5)]
    assert m["f1"] == pytest.approx(2 / 3)
    assert metrics_ci(np.zeros(3, int), np.zeros(3, int))["f1"] is None
    with pytest.raises(ValueError):
        metrics_ci(np.array([1, 0]), np.array([0.9, 0.1]))


@pytest.mark.parametrize("a,b", [(3, 0), (6, 3), (16, 15), (10, 10), (1, 40), (200, 150)])
def test_mcnemar_exact_matches_scipy_binomtest(a, b):
    y = np.ones(a + b, dtype=int)
    pred_a = np.r_[np.ones(a), np.zeros(b)].astype(int)
    r = mcnemar_exact(y, pred_a, 1 - pred_a)
    assert (r["only_a_correct"], r["only_b_correct"]) == (a, b)
    assert r["p_value"] == pytest.approx(stats.binomtest(min(a, b), a + b, 0.5).pvalue, rel=1e-9)
    assert r["log10_p_value"] == pytest.approx(np.log10(r["p_value"]), abs=1e-9)


def test_mcnemar_log10_survives_underflow():
    y = np.ones(3838, dtype=int)
    pred_a = np.r_[np.ones(3224), np.zeros(614)].astype(int)
    r = mcnemar_exact(y, pred_a, 1 - pred_a)
    assert r["p_value"] == 0.0 and -430 < r["log10_p_value"] < -420


def test_fit_baselines_uses_only_given_train_rows(split):
    raw_tr, _, y_tr, _ = split
    models = fit_baselines(raw_tr, y_tr)
    assert len(y_tr) == 1600
    assert models["decision_tree_depth3"][0].tree_.n_node_samples[0] == 1600
    stump = models["threshold_fwd_pkt_len_mean"][0]
    assert stump.stump.tree_.n_node_samples[0] == 1600
    assert stump.rule() == "fwd_pkt_len_mean <= 5.25 -> PortScan"


def test_deployed_threshold_matches_inference_engine(result):
    from src.engine.inference_engine import InferenceEngine

    assert result["deployed_threshold"]["value"] == ev.deployed_threshold() == InferenceEngine(mode="int8").threshold


def test_json_rates_consistent_with_confusion(result):
    groups = [result["models"], result["deployed_threshold"]["models"]]
    for models in groups:
        for name, by_split in models.items():
            for split_name, m in by_split.items():
                c = m["confusion"]
                expect = {"accuracy": (c["tp"] + c["tn"], m["n"]), "precision": (c["tp"], c["tp"] + c["fp"]),
                          "recall": (c["tp"], c["tp"] + c["fn"]), "false_positive_rate": (c["fp"], c["fp"] + c["tn"])}
                for key, (k, n) in expect.items():
                    r = m[key]
                    assert (r["k"], r["n"]) == (k, n), (name, split_name, key)
                    assert r["value"] == pytest.approx(k / n) and r["ci95"] == pytest.approx(wilson_ci(k, n))
                assert m["f1"] == pytest.approx(2 * c["tp"] / (2 * c["tp"] + c["fp"] + c["fn"]))


def test_holdout_results_recomputed_from_models(split, result):
    raw_tr, raw_te, y_tr, y_te = split
    assert result["data"]["holdout"] == 400 and result["data"]["train"] == 1600
    check_split(result, raw_tr, y_tr, raw_te, y_te, "holdout")


@needs_csv
def test_extended_results_recomputed_from_raw_csv(split, result):
    raw_tr, _, y_tr, _ = split
    _, y_ext, raw_ext = load_extended(DEFAULT_CIC_CSV, DATA, return_raw=True)
    assert (len(y_ext), int((y_ext == 1).sum())) == (result["data"]["extended"], result["data"]["extended_portscan"])
    check_split(result, raw_tr, y_tr, raw_ext, y_ext, "extended")


def _cell(r):
    return f"{r['value'] * 100:.2f}% [{r['ci95'][0] * 100:.2f}, {r['ci95'][1] * 100:.2f}]"


def test_benchmark_report_tables_match_json(result):
    text = REPORT_MD.read_text(encoding="utf-8")
    assert text.count(EXTENDED_HEADING) == 1 and "## 5. Input Robustness" in text.split(EXTENDED_HEADING)[0]
    section = text.split(EXTENDED_HEADING)[1]
    main, deployed = section.split("At the deployed threshold P(PortScan) >=")
    for table, models in ((main, result["models"]), (deployed, result["deployed_threshold"]["models"])):
        rows = {r.split("|")[1].strip(): [c.strip() for c in r.split("|")[2:-1]] for r in table.splitlines() if r.startswith("| ")}
        for name, m in models.items():
            h, e = m["holdout"], m["extended"]
            want = [_cell(h["accuracy"]), _cell(e["accuracy"]), _cell(e["recall"]), _cell(e["precision"]),
                    _cell(e["false_positive_rate"]), f"{e['f1']:.4f}"]
            assert rows[LABELS[name]] == want, name


def test_refresh_report_section_replaces_only_section_6(tmp_path, result):
    report = tmp_path / "report.md"
    report.write_text(REPORT_MD.read_text(encoding="utf-8").rstrip() + "\n\n## 7. Sign-off\n- reviewed\n", encoding="utf-8")
    for _ in range(2):
        ev.refresh_report_section(report, result)
    text = report.read_text(encoding="utf-8")
    assert text.count(EXTENDED_HEADING) == 1 and text.rstrip().endswith("## 7. Sign-off\n- reviewed")
    assert text.replace("\n\n## 7. Sign-off\n- reviewed", "") == REPORT_MD.read_text(encoding="utf-8")


def test_main_rejects_missing_inputs_without_writing(tmp_path):
    out = tmp_path / "out.json"
    assert ev.main(["--cic-csv", str(tmp_path / "missing.csv"), "--out-json", str(out), "--no-report"]) == 1
    csv = tmp_path / "fake.csv"
    csv.write_text("x\n", encoding="utf-8")
    assert ev.main(["--cic-csv", str(csv), "--out-json", str(out), "--report-md", str(tmp_path / "none.md")]) == 1
    assert not out.exists()
