"""CDPE (Connective-Driven Prompt Enrichment) — modül denetimi, prompt yapısı, geliştirme kümesi, C1/C3 hattı."""
import copy
import json

import pytest

from lab.enrich import Enricher
from lab.nlp import connective_analyzer as CA
from lab.nlp import registry
from lab.nlp.cdpe import (HEADER, analyze_item, analyze_narrative, analyzer_id, render_section,
                          select_devset)
from lab.pipeline import PlanError, plan, run
from lab.prompts import GUIDANCE, build_prompt
from lab.provider import MockProvider

CDPE = registry.CDPE_METHODS


def kept(text):
    return [h["connective"] for h in CA.analyze_text(text)]


def excluded(text):
    return {(h["surface"].lower(), h["excluded"]) for h in CA.scan(text) if h["excluded"]}


# ── §13 modül denetimi ──────────────────────────────────────────────────────
def test_case_insensitive_and_word_boundaries():
    assert kept("HOWEVER, he left.") == ["however"]
    assert kept("The butler hesitated near the forest; sofas and formats.") == []   # kelime içi eşleşme yok
    assert "so" not in kept("He was a so-called hero.")                             # F1: tire sınırı


def test_punctuation_and_multiword():
    assert kept("He waited (because it rained).") == ["because"]
    assert kept("Even\nthough he was tired, he ran.") == ["even though"]
    assert kept("As soon as he arrived, they ate.") == ["as soon as"]
    assert kept("He replied as soon as possible.") == []                           # sabit ifade


def test_nested_expressions_longest_match():
    assert kept("He saved in order to buy a house.") == ["in order to"]
    assert kept("Even though it rained, he went.") == ["even though"]
    assert kept("As a result of the storm, the crops failed.") == ["as a result of"]


def test_paired_connectives():
    h = CA.analyze_text("Not only did he win, but also he smiled.")
    assert [x["connective"] for x in h] == ["not only ... but also"]         # 1.0.0: 'but' karşıtlık sanılıyordu
    assert [r["relation"] for r in h[0]["relations"]] == ["addition"]
    assert ("but", "X-PAIRED") in excluded("Not only did he win, but also he smiled.")
    assert kept("Neither the fox nor the crow got the cheese.") == ["neither ... nor"]   # 1.0.0: hiç bulunmuyordu
    assert kept("Either you pay or you leave.") == ["either ... or"]
    assert kept("The more you learn, the more you earn.") == ["the more ... the more"]


def test_polysemous_keeps_all_candidate_relations():
    h = CA.analyze_text("But he went home.")[0]
    assert [r["relation"] for r in h["relations"]] == ["contrast", "concession", "exception"] and h["ambiguous"]
    s = CA.analyze_text("Since the war ended, he lived alone.")[0]
    assert {r["relation"] for r in s["relations"]} == {"cause", "temporal_start"}


def test_repetition_counted_once_per_type():
    a = analyze_narrative("He ran, but he fell. He rose, but he fell again.")
    assert a["n_hits"] == 2 and a["n_types"] == 1 and a["connectives"][0]["count"] == 2


@pytest.mark.parametrize("text,word,rule", [
    ("She was as tall as her father.", "as", "X-AS-COMPARATIVE"),
    ("Animals such as foxes are clever.", "as", "X-IDIOM"),
    ("He did not know what to do.", "to", "X-TO"),
    ("He bought bread and milk.", "and", "X-AND"),
    ("He looked for the key.", "for", "X-FOR"),
    ("It was so cold.", "so", "X-POSITION"),
    ("He is still here.", "still", "X-POSITION"),
    ("It is not yet ready.", "yet", "X-IDIOM"),
    ("Once upon a time there lived a king.", "once", "X-IDIOM"),
    ("The second son was lazy.", "the second", "X-NO-CLAUSE"),
    ("It was nothing but a dream.", "but", "X-IDIOM"),
    ("After a while, he slept.", "while", "X-IDIOM"),
])
def test_non_connective_uses_filtered(text, word, rule):
    assert (word, rule) in excluded(text)


@pytest.mark.parametrize("text,word", [
    ("He was hungry, for he had not eaten.", "for"),
    ("He was tired, so he slept.", "so"),
    ("She sang while he danced.", "while"),
    ("Before he left, he paid.", "before"),
    ("After the war ended, he returned.", "after"),
    ("He trembled as he spoke.", "as"),
    ("He waited, and the rain stopped.", "and"),
    ("Yet he did not give up.", "yet"),
    ("Still, he went on.", "still"),
    ("Once he arrived, they ate.", "once"),
    ("Since he was poor, he walked.", "since"),
    ("The moment he saw her, he ran.", "the moment"),
    ("But he went home.", "but"),
])
def test_connective_uses_kept(text, word):
    assert word in kept(text)


def test_relation_set_jaccard():
    assert CA.compare_relation_sets(["concession"], ["concession"])["jaccard"] == 1.0
    empty = CA.compare_relation_sets([], [])
    assert empty["status"] == "not_measurable" and empty["jaccard"] is None      # 1 kabul edilmez
    one = CA.compare_relation_sets(["cause"], [])
    assert one["status"] == "one_side_empty" and one["jaccard"] == 0.0
    r = CA.compare_relation_sets(["contrast", "cause"], ["similarity", "cause"])
    assert abs(r["jaccard"] - 1 / 3) < 1e-9 and r["shared"] == ["cause"]
    assert ("contrast", "similarity") in r["opposed_pairs"]


def test_original_api_preserved():
    a = CA.analyze_connective("Although")
    assert a["status"] == "candidate_lookup" and a["relations"][0]["relation"] == "concession"
    assert CA.analyze_connective("whatever")["status"] == "unknown"
    assert CA.compare_connectives("although", "despite")["relation_jaccard"] == 1.0
    p = CA.enrich_prompt("PROMPT", "Although he lost, he won.")
    assert p.startswith("PROMPT") and "concession" in p
    assert CA.enrich_prompt("PROMPT", "He won.") == "PROMPT"


def test_spec_example_shared_relation_is_not_a_verdict():
    an = analyze_item("Although the farmer lost his crops, he continued working and eventually rebuilt his farm.",
                      ["Despite failing his first experiment, the scientist continued his research and eventually "
                       "succeeded.", "Because it rained, the match was cancelled."])
    assert an["source"]["relations"] == ["concession"] and an["options"][0]["relations"] == ["concession"]
    assert an["comparisons"][0]["jaccard"] == 1.0
    assert ("concession", "cause") in an["comparisons"][1]["opposed_pairs"]
    sec = render_section(an, "arn", "MINIMAL")
    assert "jaccard" not in sec.lower() and "1.0" not in sec                   # benzerlik skoru prompt'ta yok
    assert "Do not select an answer solely based on connective similarity." in sec


# ── CDPE prompt yapısı ──────────────────────────────────────────────────────
def test_cdpe_prompt_structure(store):
    q = store.questions(dataset="arn")[2]          # "Although she was tired, ... because ... before dark."
    enr = Enricher(store)
    b00 = enr.build(q, "B00")["prompt"]
    head, tail = b00.rsplit("Respond with only", 1)
    sizes = []
    for mid in CDPE:
        b = enr.build(q, mid)
        p = b["prompt"]
        assert p.startswith(head) and p.endswith("Respond with only" + tail)   # B00 aynen + yalnız bölüm eklenir
        assert p.count("[DISCOURSE RELATION ANALYSIS]") == 1 and "[END OF DISCOURSE RELATION ANALYSIS]" in p
        assert GUIDANCE not in p and "Additional linguistic annotations" not in p
        assert f'"""\n{q["input"]}\n"""' in p
        assert "Option A:" not in p                     # conftest seçeneklerinde bağlaç yok → listelenmez
        assert b["target"] == "question_and_choices"
        sizes.append(len(b["section"]))
    assert sizes[0] < sizes[1] < sizes[2]              # MINIMAL < SEMANTIC < EXTENDED


def test_cdpe_no_connective_prompt_equals_b00(store):
    q = store.questions(dataset="morables")[5]         # "John gave Mary a book. She read it in Paris yesterday."
    enr = Enricher(store)
    for mid in CDPE:
        b = enr.build(q, mid)
        assert b["section"] == "" and b["prompt"] == enr.build(q, "B00")["prompt"]
        assert "no_connective_source" in b["outputs"]["pair"]["warnings"]


def test_cdpe_variant_contents():
    an = analyze_item("Although he was tired, he kept walking because he wanted to reach home.",
                      ["Because the road was long, he stopped.", "He rested.", "She sang while he danced.",
                       "If you help, I help.", "Nobody came."])
    mini, sem, ext = (render_section(an, "morables", v) for v in ("MINIMAL", "SEMANTIC", "EXTENDED"))
    assert mini.startswith(HEADER)
    assert '- "although": concession (Comparison)' in mini
    assert "Option B:" not in mini and "Option E:" not in mini           # bağlaçsız seçenekler listelenmez
    assert "Logical pattern" not in mini and "Logical pattern: A holds despite B." in sem
    assert "ambiguous: 2 candidate relations" in sem                     # while: contrast | temporal_overlap
    assert "Similar-function connectives" not in sem and "Similar-function connectives" in ext
    assert "Opposed-function relations: cause." in ext and "syntax:" in ext
    assert '"because"' in ext and "Similar-function connectives (not in the texts): because" not in ext


def test_cdpe_deterministic_cached_and_spacy_free(store):
    q = store.questions(dataset="analobench")[0]
    a, b = Enricher(store).build(q, CDPE[0]), Enricher(store).build(q, CDPE[0])
    assert a["prompt"] == b["prompt"] and a["prompt_hash"] == b["prompt_hash"]
    assert registry.get(CDPE[0]).nlp_id() == analyzer_id() and "spacy" not in analyzer_id().lower()
    out = a["outputs"]["pair"]
    assert out["analyzer"] == analyzer_id() and out["analysis"]["source"]["n_hits"] >= 1


# ── geliştirme kümesi (Faz C1) ──────────────────────────────────────────────
def test_devset_deterministic_nlp_only(store):
    qs = store.questions()
    a = select_devset(qs, 42)
    b = select_devset(copy.deepcopy(qs), 42)
    assert [x["question_id"] for x in a] == [x["question_id"] for x in b] and len(a) == 10
    shuffled = [dict(q, correct_letter="A", meta={}) for q in reversed(qs)]   # altın/meta/sıra etkisiz
    assert {x["question_id"] for x in select_devset(shuffled, 42)} == {x["question_id"] for x in a}
    assert any(x["info"]["no_source_connective"] for x in a)                 # bağlaçsız anlatı kapsanır
    assert sum(x["info"]["polysemous"] for x in a) >= 2
    counts = {}
    for x in a:
        counts[x["dataset"]] = counts.get(x["dataset"], 0) + 1
    assert min(counts.values()) >= 2 and len(counts) == 4


# ── C1 / C3 hattı ───────────────────────────────────────────────────────────
def _cfg(cfg):
    cfg["cdpe_models"] = ["free/model"]
    return cfg


def test_phase_c1_plan_run_report(store, cfg):
    from lab.cdpe_cli import experiment_report, report_markdown
    cfg = _cfg(cfg)
    p = plan(store, cfg, "C1")
    assert p["conditions"] == ["B00"] + CDPE and p["planned_requests"] == 10 * 4 and p["to_run"] == 40
    items = store.manifest(p["manifest_id"])
    assert len(items) == 10 and {i["stratum"] for i in items} == {"cdpe_dev"}
    mock = MockProvider(lambda model, prompt: "Answer: B" if "DISCOURSE RELATION" in prompt else "Answer: A")
    out = run(store, cfg, p["experiment_id"], mock)
    assert out["status"] == "completed" and mock.calls == 40
    full = store.results
    store.results = lambda *x, **k: [{c: v for c, v in r.items() if c not in ("method_version", "error")}
                                     for r in full(*x, **k)]      # PgStore'un eski sütun kümesi (regresyon)
    rep = experiment_report(store, cfg, p["experiment_id"])
    store.results = full
    assert set(rep["ranking"]) == set(CDPE) and len(rep["export"]) == 40
    assert all(r["method_version"] for r in rep["export"])
    row = next(r for r in rep["export"] if r["experiment_type"] == CDPE[0])
    for k in ("question_id", "dataset", "model", "original_prompt", "enriched_prompt", "detected_connectives",
              "discourse_relations", "relation_similarity", "ground_truth", "baseline_prediction",
              "experiment_prediction", "is_correct", "input_tokens", "cost_usd", "nlp_ms", "llm_ms", "configuration"):
        assert k in row
    c = rep["cdpe"][CDPE[0]]
    assert "prompt_identical_to_B00" in c["subsets"]                         # bağlaçsız soru gürültü kontrolüdür
    assert c["subsets"]["prompt_identical_to_B00"]["n"] >= 1
    md = report_markdown(rep)
    assert "approve --phase C3" in md and "I→C" in md
    again = plan(store, cfg, "C1")
    assert again["to_run"] == 0 and again["reused_results"] == 40


def test_phase_c3_requires_approval_and_excludes_devset(store, cfg):
    cfg = _cfg(cfg)
    dev = {i["question_id"] for i in store.manifest(plan(store, cfg, "C1")["manifest_id"])}
    with pytest.raises(PlanError, match="onay"):
        plan(store, cfg, "C3")
    store.save_decision({"from_phase": "C1", "to_phase": "C3", "methods": ["CDPE_V1_MINIMAL"], "approved_by": "test"})
    p = plan(store, cfg, "C3")
    items = store.manifest(p["manifest_id"])
    assert len(items) == len(store.questions()) - 10 and not dev & {i["question_id"] for i in items}
    assert p["conditions"] == ["B00", "CDPE_V1_MINIMAL"] and p["models"] == ["free/model"]


def test_c1_reuses_existing_baseline(store, cfg):
    cfg = _cfg(cfg)
    p1 = plan(store, cfg, "1", models=["free/model"], methods=[])           # Faz 1: B00 (+C01)
    run(store, cfg, p1["experiment_id"], MockProvider())
    phase1 = {i["question_id"] for i in store.manifest(p1["manifest_id"])}
    c1 = plan(store, cfg, "C1")
    dev = {i["question_id"] for i in store.manifest(c1["manifest_id"])}
    assert c1["reused_results"] == len(dev & phase1)                        # aynı koşuldaki B00 tekrar çağrılmaz


def test_c0_corpus_analysis_offline(store):
    from lab.cdpe_cli import _csv_rows, _to_csv, analysis_markdown, corpus_analysis
    qs = store.questions()
    res = corpus_analysis(qs)
    assert len(res["rows"]) == len(qs)
    r0 = next(r for r in res["rows"] if r["analysis"]["source"]["n_hits"] == 0)
    assert r0["added_tokens"] == {"MINIMAL": 0, "SEMANTIC": 0, "EXTENDED": 0}
    dev = select_devset(qs)
    md = analysis_markdown(qs, res, [("then", 3)], {"error": "test"}, dev)
    assert "Faz C0" in md and "X-TO" in md and "then (3)" in md
    csv_text = _to_csv(_csv_rows(res, {d["question_id"] for d in dev}))
    assert csv_text.splitlines()[0].startswith("question_id,label,dataset,in_devset")
    json.dumps(res, ensure_ascii=False)                                       # dışa aktarılabilir
