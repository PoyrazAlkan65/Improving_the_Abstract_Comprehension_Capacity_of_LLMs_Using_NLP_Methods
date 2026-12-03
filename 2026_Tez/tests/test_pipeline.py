import re

import pytest

from lab import pipeline
from lab.metrics import evaluate
from lab.pipeline import PlanError, plan, run
from lab.provider import MockProvider
from lab.report import phase_report

N_COND = 1 + 1 + 7      # B00 + C01 + 7 NLP yöntemi


def _correct_answer_fn(store):
    """Baseline/C01 'A' der; NLP koşulları doğru cevabı verir (deterministik sahte model)."""
    correct = {q["question_id"]: q["correct_letter"] for q in store.questions()}

    def fn(model, prompt):
        qid = int(re.search(r"for question (\d+)", prompt).group(1))
        if "Additional linguistic annotations" in prompt:
            return f"Answer: {correct[qid]}"
        return "Answer: A"
    return fn


def test_dry_run_plan_makes_no_calls(store, cfg):
    mock = MockProvider()
    p = plan(store, cfg, "1")
    assert p["planned_requests"] == 40 * N_COND * 2 == 720
    assert p["to_run"] == 720 and p["reused_results"] == 0
    assert mock.calls == 0
    assert p["budget"]["within_budget"]
    assert p["estimate_to_run"]["per_model"]["free/model"]["cost_usd"] == 0
    assert store.experiment(p["experiment_id"])["status"] == "planned"


def test_run_resume_and_dedup(store, cfg):
    p = plan(store, cfg, "1", methods=["D08"])
    exp = p["experiment_id"]
    mock = MockProvider(_correct_answer_fn(store))
    with pytest.raises(PlanError):
        run(store, cfg, exp, type("Paid", (MockProvider,), {"paid": True})())    # onaysız ücretli çağrı yok
    out = run(store, cfg, exp, mock)
    assert out["status"] == "completed" and mock.calls == 40 * 3 * 2
    again = run(store, cfg, exp, mock)                                             # tamamlandı → çağrı yok
    assert again["status"] == "completed" and mock.calls == 240
    p2 = plan(store, cfg, "1", methods=["D08"])                                    # aynı istekler yeniden kullanılır
    assert p2["to_run"] == 0 and p2["reused_results"] == 240
    p3 = plan(store, cfg, "1", methods=["D08", "D06"])                             # yalnız yeni yöntem çalışır
    assert p3["to_run"] == 40 * 2


def test_interrupted_run_resumes(store, cfg):
    p = plan(store, cfg, "1", methods=["D08"])
    exp = p["experiment_id"]
    mock = MockProvider(errors=[("auth", 1)])
    out = run(store, cfg, exp, mock)
    assert out["status"] == "failed"
    done_before = len(store.results())
    assert done_before < 240
    out = run(store, cfg, exp, MockProvider())
    assert out["status"] == "completed" and len(store.results()) == 240


def test_budget_enforced(store, cfg):
    cfg["budget"]["phase_1_max_usd"] = 0.0005
    p = plan(store, cfg, "1", models=["paid/model"], methods=["D08"])
    assert not p["budget"]["within_budget"]
    PaidMock = type("PaidMock", (MockProvider,), {"paid": True})
    mock = PaidMock(usage=(100, 100, 0))
    out = run(store, cfg, p["experiment_id"], mock, confirm_paid=True,
              catalog=[{"model_id": "paid/model", "input_per_m": 0.1, "output_per_m": 0.5}])
    assert out["status"] == "stopped_budget"
    assert store.spent_usd() <= 0.0005 + 1e-9


def test_no_paid_fallback_when_model_missing(store, cfg):
    p = plan(store, cfg, "1", models=["paid/model"], methods=["D08"])
    PaidMock = type("PaidMock", (MockProvider,), {"paid": True})
    mock = PaidMock()
    with pytest.raises(PlanError, match="Otomatik geçiş YAPILMAZ"):
        run(store, cfg, p["experiment_id"], mock, confirm_paid=True,
            catalog=[{"model_id": "other/expensive", "input_per_m": 10, "output_per_m": 30}])
    assert mock.calls == 0


def test_provider_errors(store, cfg, monkeypatch):
    monkeypatch.setattr(pipeline.time, "sleep", lambda s: None)
    p = plan(store, cfg, "1", models=["free/model"], methods=["D08"])
    mock = MockProvider(errors=[("rate_limit", 2), ("transient", 1), ("bad_request", 1)])
    out = run(store, cfg, p["experiment_id"], mock, workers=1, sleep=lambda s: None)
    rows = store.results()
    assert sum(r["error_kind"] == "api_error" for r in rows) == 1          # yalnız bad_request kaydı
    assert out["status"] == "paused"                                      # api_error kaldı → yeniden denenebilir
    ev = evaluate(rows, ["D08"])
    assert ev["methods"]["D08"]["pairs"] + ev["methods"]["D08"]["missing_pairs"] >= 39
    out = run(store, cfg, p["experiment_id"], MockProvider())             # resume: api_error yeniden denenir
    assert out["status"] == "completed"
    assert all(r["error_kind"] != "api_error" for r in store.results())


def test_baseline_shared_across_targets(store, cfg):
    a = plan(store, cfg, "1", methods=["D08"])
    run(store, cfg, a["experiment_id"], MockProvider())
    b = plan(store, cfg, "1", methods=["D08"], target="choices_only")
    # B00 ve C01 hedeften bağımsız → yeniden kullanılır; yalnız D08 choices_only yeni
    assert b["reused_results"] == 40 * 2 * 2 and b["to_run"] == 40 * 2


def test_phase2_requires_approval(store, cfg):
    plan(store, cfg, "1", methods=["D08"])
    with pytest.raises(PlanError, match="onay"):
        plan(store, cfg, "2")
    store.save_decision({"from_phase": "1", "to_phase": "2", "methods": ["D08"], "approved_by": "test"})
    p = plan(store, cfg, "2")
    assert p["methods"] == ["D08"]


def test_phase_report_recommends(store, cfg):
    p = plan(store, cfg, "1", methods=["D08", "D06"])
    run(store, cfg, p["experiment_id"], MockProvider(_correct_answer_fn(store)))
    rep = phase_report(store, cfg, p["experiment_id"])
    ev = rep["evaluation"]["methods"]
    assert ev["D08"]["accuracy"] == 1.0
    assert ev["C01"]["delta_pp"] == 0
    assert ev["D08"]["delta_vs_c01_pp"] == ev["D08"]["delta_pp"]
    assert set(rep["recommended"]) <= {"D08", "D06"}
    assert "approve" in rep["approve_command"]
