import pytest

from lab.common import classify_answer
from lab.metrics import evaluate
from lab.pricing import cost_usd
from lab.stats import cluster_bootstrap, holm, mcnemar_exact, wilson


def _r(method, qid, correct, kind="ok", ds="arn", model="m"):
    return {"method_id": method, "question_id": qid, "model": model, "repeat_id": 0, "dataset": ds,
            "is_correct": correct, "error_kind": kind, "cost_usd": 0.0, "input_tokens": 10, "output_tokens": 2,
            "reasoning_tokens": 0}


def test_worked_example_from_protocol():
    # 40 soru: baseline 28 doğru; yöntem 6 düzeltir, 2 bozar → 32 doğru, net +10 puan
    rows = []
    for i in range(40):
        b = i < 28
        m = b
        if i < 2:
            m = False             # bozulan
        if 28 <= i < 34:
            m = True              # düzeltilen
        rows += [_r("B00", i, b), _r("DX", i, m)]
    ev = evaluate(rows, ["DX"])["methods"]["DX"]
    assert ev["baseline_accuracy"] == pytest.approx(0.70)
    assert ev["accuracy"] == pytest.approx(0.80)
    assert (ev["fixed"], ev["broken"]) == (6, 2)
    assert ev["net_gain"] == pytest.approx(0.10)
    assert ev["delta_pp"] == pytest.approx(10.0)
    assert ev["repair_rate"] == pytest.approx(6 / 12)
    assert ev["damage_rate"] == pytest.approx(2 / 28)
    assert ev["correct_to_correct"] == 26 and ev["wrong_to_wrong"] == 6


def test_null_denominators_and_api_errors():
    rows = [_r("B00", 1, True), _r("DX", 1, True), _r("B00", 2, True), _r("DX", 2, None, "api_error")]
    ev = evaluate(rows, ["DX"], expected={(1, "m"), (2, "m")})["methods"]["DX"]
    assert ev["pairs"] == 1 and ev["missing_pairs"] == 1
    assert ev["repair_rate"] is None                    # baseline_wrong = 0
    assert ev["api_errors"] == 1 and ev["api_error_rate"] == 0.5


def test_parse_error_counts_as_wrong_but_reported():
    rows = [_r("B00", 1, True), _r("DX", 1, False, "parse_error")]
    ev = evaluate(rows, ["DX"])["methods"]["DX"]
    assert ev["broken"] == 1 and ev["parse_error_rate"] == 1.0


def test_macro_average_over_benchmarks():
    rows = []
    for i in range(10):
        rows += [_r("B00", i, False, ds="arn"), _r("DX", i, True, ds="arn")]          # +100
        rows += [_r("B00", 100 + i, True, ds="morables"), _r("DX", 100 + i, True, ds="morables")]  # 0
        rows += [_r("B00", 200 + i, True, ds="morables"), _r("DX", 200 + i, True, ds="morables")]
    ev = evaluate(rows, ["DX"])["methods"]["DX"]
    assert ev["macro_delta_pp"] == pytest.approx(50.0)
    assert ev["delta_pp"] == pytest.approx(100 * 10 / 30)


def test_stats():
    assert mcnemar_exact(0, 6) == pytest.approx(0.03125)
    assert mcnemar_exact(3, 3) == 1.0
    lo, hi = wilson(8, 10)
    assert 0.49 < lo < 0.5 and 0.94 < hi < 0.95
    adj = holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj == {"a": 0.03, "c": 0.06, "b": 0.06}
    b = cluster_bootstrap([(i, 0, 1) for i in range(20)])
    assert b["delta_pp"] == 100 and b["ci_low"] == 100


def test_cost_formula():
    p = {"input_per_m": 0.10, "output_per_m": 0.50, "cache_read_per_m": 0.01}
    assert cost_usd(p, 1_000_000, 0) == pytest.approx(0.10)
    assert cost_usd(p, 1_000_000, 1_000_000, cached_tokens=500_000) == pytest.approx(0.05 + 0.005 + 0.5)
    with pytest.raises(ValueError):
        cost_usd(None, 1, 1)


def test_classify_answer():
    assert classify_answer("Answer: B", "AB") == ("B", "ok")
    assert classify_answer("I cannot determine this.", "AB") == ("?", "refusal")
    assert classify_answer("", "AB", "length") == ("?", "length")
    assert classify_answer("hmm", "AB") == ("?", "parse_error")
