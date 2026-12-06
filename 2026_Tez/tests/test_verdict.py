"""Yöntem deneyi kararları: her (koşu, yöntem) ayrı değerlendirilir; dashboard karşılaştırması salt-okunur veriden."""
import re

from lab import verdict as V
from lab.pipeline import plan, run
from lab.provider import MockProvider


def _answer_fn(store, good=("D08",)):
    correct = {q["question_id"]: q["correct_letter"] for q in store.questions()}

    def fn(model, prompt):
        qid = int(re.search(r"for question (\d+)", prompt).group(1))
        if "Arg1:" in prompt or "- NEGATION:" in prompt:
            return f"Answer: {correct[qid]}"           # yalnız D08 (söylem ilişkisi bloğu) doğru cevaplar
        return "Answer: A"
    return fn


def test_decide_rules():
    assert V.decide({"pairs": 10, "delta_pp": 5, "delta_ci": [1, 9]})[0] == "İŞE YARADI"
    assert V.decide({"pairs": 10, "delta_pp": -5, "delta_ci": [-9, -1]})[0] == "ZARAR VERDİ"
    assert V.decide({"pairs": 10, "delta_pp": 1.9, "delta_ci": [0.0, 4.8]}) == ("İŞE YARAMADI", "pozitif eğilim")
    assert V.decide({"pairs": 0})[0] == "ÖLÇÜLEMEDİ"


def test_norm_model_matches_dashboard_names():
    assert V.norm_model("anthropic/claude-opus-4-5") == V.norm_model("anthropic/claude-opus-4.5") == "claude-opus-4.5"
    assert V.norm_model("xai/grok-3") == V.norm_model("spacexai/grok-4.7") == "grok"
    assert V.norm_model("meta-llama/llama-4-scout") == V.norm_model("meta/llama-4-scout")


def test_each_method_is_a_separate_entry_with_verdict_and_dashboard(store, cfg):
    qids = [q["question_id"] for q in store.questions()]
    store.dashboard = ([{"question_id": q, "model": "openai/gpt-5.2", "prompt_type": "original", "accuracy": 0.5, "n": 1}
                        for q in qids] +
                       [{"question_id": q, "model": "openai/gpt-5.2", "prompt_type": "ner", "accuracy": 0.25, "n": 1}
                        for q in qids])
    p = plan(store, cfg, "1", models=["free/model"], methods=["D08", "D06"])
    run(store, cfg, p["experiment_id"], MockProvider(_answer_fn(store)))
    entries = V.run_all(store, cfg)
    ids = [x["id"] for x in entries]
    assert f"{p['experiment_id']}/D08" in ids and f"{p['experiment_id']}/D06" in ids and f"{p['experiment_id']}/C01" in ids
    d08 = next(x for x in entries if x["method_id"] == "D08")
    d06 = next(x for x in entries if x["method_id"] == "D06")
    assert d08["verdict"] == "İŞE YARADI" and d08["fixed"] > 0
    assert d06["verdict"] == "İŞE YARAMADI" and d06["agreement_with_b00"] == 1.0
    assert any("B00 ile aynı şık" in r for r in d06["reasons"])
    dash = d08["dashboard"]                                   # free/model dashboard'da yok → bütün modeller
    assert dash["matched_models"] == [] and abs(dash["ner_delta_pp"] + 25) < 1e-9
    assert any(r.startswith("Dashboard (") for r in d08["reasons"])
    assert d08["note"]["neden"]                               # araştırmacı yorumu (günlükten)
    assert store.reports[-1]["report_type"] == "method_verdict"


def test_reused_results_not_duplicated_across_runs(store, cfg):
    a = plan(store, cfg, "1", models=["free/model"], methods=["D08"])
    run(store, cfg, a["experiment_id"], MockProvider())
    b = plan(store, cfg, "1", models=["free/model"], methods=["D08", "D06"])    # D08 yeniden kullanılır
    run(store, cfg, b["experiment_id"], MockProvider())
    entries = V.run_all(store, cfg)
    assert [x["experiment_id"] for x in entries if x["method_id"] == "D08"] == [a["experiment_id"]]
    assert [x["experiment_id"] for x in entries if x["method_id"] == "D06"] == [b["experiment_id"]]


def test_planned_cdpe_shown_as_not_run(store, cfg):
    cfg["cdpe_models"] = ["free/model"]
    p = plan(store, cfg, "C1")
    entries = V.run_all(store, cfg)
    cd = [x for x in entries if x["method_id"].startswith("CDPE")]
    assert len(cd) == 3 and {x["verdict"] for x in cd} == {"ÇALIŞTIRILMADI"}
    assert all(x["experiment_id"] == p["experiment_id"] for x in cd)
    assert "ÇALIŞTIRILMADI" in V.markdown(entries)


def test_verdict_must_hold_against_both_b00_draws(store, cfg):
    """B00 #1 şanslı (hepsi doğru), B00 #2 hepsi yanlış: yöntemin 'zararı' yalnız ilk çekilişe göredir → sınırda."""
    correct = {q["question_id"]: q["correct_letter"] for q in store.questions()}
    wrong = {k: ("B" if v == "A" else "A") for k, v in correct.items()}
    calls = {"n": 0}

    def fn(model, prompt):
        qid = int(re.search(r"for question (\d+)", prompt).group(1))
        return f"Answer: {correct[qid] if calls['phase'] == 'first' else wrong[qid]}"

    calls["phase"] = "first"
    p0 = plan(store, cfg, "1", models=["free/model"], methods=[], include_control=False)          # B00 #1: hepsi doğru
    run(store, cfg, p0["experiment_id"], MockProvider(fn))
    calls["phase"] = "second"
    p1 = plan(store, cfg, "1", models=["free/model"], methods=[], include_control=False, repeat_id=1)  # B00 #2: hepsi yanlış
    run(store, cfg, p1["experiment_id"], MockProvider(fn))
    p = plan(store, cfg, "1", models=["free/model"], methods=["D06"], include_control=False)     # D06: hepsi yanlış
    run(store, cfg, p["experiment_id"], MockProvider(fn))
    d06 = next(x for x in V.run_all(store, cfg) if x["method_id"] == "D06")
    assert d06["robust"]["verdict"] == "İŞE YARAMADI"            # B00 #2'ye göre fark yok
    assert d06["verdict"] == "İŞE YARAMADI" and d06["trend"].startswith("sınırda")
    assert any("Karar iki çekilişte farklı" in r for r in d06["reasons"])


def test_unsolved_questions_counted(store, cfg):
    """Hiçbir modelin çözemediği soru: B00'da hepsi yanlış, D08'de hepsi doğru → hepsi kurtarılır."""
    p = plan(store, cfg, "1", models=["free/model"], methods=["D08"], include_control=False)
    run(store, cfg, p["experiment_id"], MockProvider(_answer_fn(store)))
    d08 = next(x for x in V.run_all(store, cfg) if x["method_id"] == "D08")
    u = d08["unsolved"]
    assert u["n"] > 0 and u["method"] <= u["b00"] and u["rescued"] == u["b00"] - u["method"] + u["lost"]
    assert any(r.startswith("Hiçbir modelin çözemediği soru") for r in d08["reasons"])
