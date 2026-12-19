"""Faz G (Tez V3) — D17–D26 yöntemleri, STRUCT prompt koşulu, sızıntı/geçerlilik ve G0 istatistik yardımcıları.
Gerçek API çağrısı yok; DB yok (MemoryStore / doğrudan yöntem çağrıları)."""
import copy
import inspect
import json
import re

import pytest

from lab.enrich import Enricher
from lab.nlp import narrative_core as NC
from lab.nlp import registry
from lab.nlp.narrative_methods import BUDGETS, fit_lines
from lab.prompts import GUIDANCE, STRUCT_HEADER, build_prompt

G = registry.PHASEG_METHODS + registry.PHASEG_HYBRID

CASES = {
    "normal": "John wanted to become rich. He invested all his savings. However, he eventually lost everything.",
    "empty": "",
    "single": "The cat slept.",
    "multi_chars": "Anna gave Peter a map. Peter thanked Anna and Carl laughed at them both.",
    "pronoun_ambiguity": "Tom told Bill that he had won the prize. He was surprised.",
    "negation": "The fox did not eat the grapes.",
    "double_negation": "It was not true that nobody helped the old man.",
    "temporal_inversion": "John apologized after Mary left. Earlier, Mary had cried.",
    "conditional": "If the farmer sells the cow, he will buy seeds.",
    "hypothetical": "The boy imagined that he would fly to the moon.",
    "failed_goal": "Tom tried to climb the hill but failed.",
    "unexpected": "The fox expected that the grapes would be sweet, but they were sour.",
    "missing_outcome": "The king wanted to build a tower.",
    "no_structure": "Blue skies. Green fields. Quiet morning.",
    "long": " ".join(["The merchant travelled from town to town selling cloth."] * 40),
    "special": "“Hello!” said Zoë — the café’s owner — at 5:30 p.m. (really) #tag @user 100% ✓",
}


def _out(mid, text, choices=()):
    m = registry.get(mid)
    return m.enrich_pair(text, list(choices)) if getattr(m, "pairwise", False) else m.enrich(text)


def _strip(o):
    return json.dumps({k: v for k, v in o.items() if k != "processing_time_ms"}, sort_keys=True, default=str)


# ── şema, determinizm, kenar durumları ───────────────────────────────────────
@pytest.mark.parametrize("mid", G)
@pytest.mark.parametrize("case", list(CASES))
def test_all_cases_run_deterministic_and_schema(mid, case):
    t = CASES[case]
    a, b = _out(mid, t), _out(mid, t)
    assert _strip(a) == _strip(b)
    for k in ("method_id", "method_version", "original_text", "annotations", "annotation_block", "enriched_text",
              "warnings", "fallback", "extra_tokens"):
        assert k in a, k
    assert a["original_text"] == t
    assert a["enriched_text"].startswith(t)
    if a["fallback"]:
        assert a["annotation_block"] == "" and not a.get("replacement_text")
        assert any(w.startswith("fallback:") for w in a["warnings"])
    assert not any(w.startswith("nlp_error") for w in a["warnings"]), a["warnings"]


@pytest.mark.parametrize("mid", ["D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25"])
def test_empty_and_no_structure_fall_back(mid):
    for t in ("", CASES["single"]):
        assert _out(mid, t)["fallback"]


@pytest.mark.parametrize("mid", [m for m in G if m not in ("D17-sup",)])
def test_token_budget_respected(mid):
    """Standart hedef 80, genişletilmiş 120: hiçbir satır kesilmez; tek satır hedefi aşarsa kayda geçer."""
    for t in CASES.values():
        o = _out(mid, t)
        if o["annotation_block"]:
            limit = BUDGETS[registry.get(mid).config().get("budget", "standard")]
            assert o["extra_tokens"] <= limit or "over_budget_single_line" in o["warnings"]


def test_fit_lines_never_cuts_lines():
    lines = [(0, 0, "a " * 30), (1, 1, "b " * 30), (2, 2, "c " * 5)]
    kept, over = fit_lines(lines, "compact")
    assert all(k in [x[2] for x in lines] for k in kept)
    assert kept[0] == lines[0][2] and not over


# ── yönteme özgü davranış ────────────────────────────────────────────────────
def test_d17_consistent_ids_and_roles():
    o = _out("D17", "John gave Mary a book. Mary later returned it to John.")
    assert o["replacement_text"] == "PERSON_1 gave PERSON_2 a book. PERSON_2 later returned it to PERSON_1."
    assert o["original_text"].startswith("John gave Mary")


def test_d17_keeps_animal_characters_and_falls_back_on_option_names():
    assert _out("D17", "The Fox saw a Crow. The Fox flattered the Crow.")["fallback"]
    o = _out("D17", "John gave Mary a book.", ["Mary is kind.", "Books are good."])
    assert o["fallback"] and "fallback:name_in_options" in o["warnings"]


def test_d17_ner_span_overflow_is_trimmed():
    o = _out("D17", "John apologized after Mary left.")
    assert o["replacement_text"].startswith("PERSON_1 apologized")


def test_d18_failed_goal_and_unknown_status():
    a = _out("D18", CASES["failed_goal"])["annotations"][0]
    assert a["status"] == "NOT_ACHIEVED" and a["evidence_kind"] == "failure_verb"
    b = _out("D18", CASES["missing_outcome"])["annotations"][0]
    assert b["status"] == "UNKNOWN" and b["outcome"] is None


def test_d18_only_to_is_not_a_goal():
    o = _out("D18", "She worked all night, only to fail the exam.")
    assert o["fallback"] or all("fail the exam" not in (a["goal"] or {}).get("text", "") for a in o["annotations"])


def test_d19_last_sentence_not_automatic():
    assert _out("D19", "The boy walked to school. He sat down. He opened his book.")["fallback"]
    o = _out("D19", CASES["normal"])
    a = o["annotations"][0]
    assert "contrast_marker" in a["components"] and a["turn"]["text"].startswith("However")
    assert "debug_candidates" in o


def test_d20_temporal_inversion_and_partial_order():
    o = _out("D20", CASES["temporal_inversion"])
    a = o["annotations"][0]
    assert a["inversions"]
    assert "before" in o["annotation_block"]
    assert _out("D20", "He ate breakfast. Then he went to work.")["fallback"]   # sıra = anlatım sırası


def test_d20_conflict_detection():
    g = NC.temporal_graph([{"a": 1, "b": 2, "rel": "BEFORE"}, {"a": 2, "b": 1, "rel": "BEFORE"},
                           {"a": 2, "b": 3, "rel": "BEFORE"}])
    assert g["conflicts"] and (2, 3) in g["edges"]


def test_d21_reported_events_are_not_transitions():
    o = _out("D21", "She suspected that her coworker had been stealing from her.")
    assert o["fallback"]
    t = _out("D21", "The farmer had a goose. He lost the goose.")["annotations"][0]
    assert t["initial"] is not None and t["dimension"] == "POSSESSION"


def test_d22_negation_and_unrealized_marked():
    o = _out("D22", "The boy did not help the old woman.")
    assert o["annotation_block"].startswith("NOT HELP(")
    o2 = _out("D22", "The wolf wanted to deceive the sheep.")
    assert "[intended, not stated as done]" in o2["annotation_block"]
    o3 = _out("D22", "John gave Mary his bread.")
    assert "GIVE(PERSON_1, PERSON_2," in o3["annotation_block"]


def test_d23_requires_explicit_evidence():
    o = _out("D23", CASES["unexpected"])
    assert o["annotations"][0]["evidence"] == "antonym_state"
    assert _out("D23", "The fox expected sweet grapes.")["fallback"]


def test_d24_preserves_negation_and_original():
    o = _out("D24", "John didn't hit Mark. His friends were watching.")
    assert "didn't hit" in o["annotation_block"]
    assert o["original_text"].startswith("John didn't")


def test_d25_routing_is_logged_and_single_method():
    o = _out("D25", CASES["temporal_inversion"])
    r = o["routing"]
    assert r["selected_method"] == "D20" and r["applied_rule"] == "reliable_temporal_inversion"
    assert len(o["annotations"]) == 1 and r["features"] and r["trace"]
    assert _out("D25", CASES["no_structure"])["routing"]["selected_method"] == "B00"


def test_d25_rules_configurable():
    m = registry.get("D25")
    o = m.enrich_pair(CASES["temporal_inversion"], [], m.config({"rules": []}))
    assert o["fallback"] and o["routing"]["selected_method"] == "B00"


def test_d26_dedup_and_disabled_in_pilot():
    assert "D26" not in registry.PHASEG_PILOT and not registry.get("D26").pilot
    o = _out("D26", CASES["failed_goal"])
    quotes = re.findall(r'"([^"]+)"', o["annotation_block"])
    assert len(quotes) == len(set(quotes))
    assert registry.get("D26-x18").config()["components"] == ["D21", "D22"]


# ── prompt kuralları ─────────────────────────────────────────────────────────
DIRECTIVE = ["think step by step", "hidden moral", "ignore literal", "choose the abstract", "the correct answer is"]


@pytest.mark.parametrize("mid", G)
def test_struct_prompt_structure_and_no_directives(store, mid):
    for q in store.questions(dataset="morables")[:4] + store.questions(dataset="arn")[:4]:
        b00 = Enricher(None).build(q, "B00")["prompt"]
        p = Enricher(None).build(q, mid)
        assert GUIDANCE not in p["prompt"]
        low = p["prompt"].lower()
        assert not any(d in low for d in DIRECTIVE)
        # seçenek sırası ve cevap formatı B00 ile aynı
        opts_b = b00.split('"""', 2)[2]
        assert p["prompt"].rstrip().endswith("Answer: <letter>")
        if p["fallback"]:
            assert p["prompt"] == b00                       # fallback = B00 ile birebir aynı prompt
        elif registry.get(mid).prompt_mode == "struct" or not p["outputs"]["question"].get("replacement_text"):
            assert p["prompt"].startswith(b00.rsplit("Respond with only", 1)[0])
            assert STRUCT_HEADER.split("(")[0] in p["prompt"]
        else:                                               # D17 replace: yalnız anlatı metni değişir
            assert p["prompt"].split('"""', 2)[2] == opts_b


def test_struct_condition_empty_block_equals_b00():
    assert build_prompt("arn", "S.", ["a", "b"], "STRUCT", q_block="") == build_prompt("arn", "S.", ["a", "b"], "B00")


# ── sızıntı / geçerlilik ─────────────────────────────────────────────────────
@pytest.mark.parametrize("mid", G)
def test_gold_label_and_meta_isolation(store, mid):
    for q in store.questions(dataset="morables")[:3] + store.questions(dataset="analobench")[:3]:
        q2 = dict(q, correct_letter="A" if q["correct_letter"] != "A" else "B",
                  meta={"choice_classes": ["ground_truth"] * len(q["choices"]), "moral": "x"})
        assert Enricher(None).build(q, mid)["prompt"] == Enricher(None).build(q2, mid)["prompt"]


@pytest.mark.parametrize("mid", G)
def test_question_id_does_not_change_output(store, mid):
    q = store.questions(dataset="arn")[0]
    q2 = dict(q, question_id=987654)
    assert Enricher(None).build(q, mid)["prompt"] == Enricher(None).build(q2, mid)["prompt"]


def test_methods_take_only_text():
    for mid in G:
        m = registry.get(mid)
        assert list(inspect.signature(m.enrich).parameters) == ["text", "config"]
        if getattr(m, "pairwise", False):
            assert list(inspect.signature(m.enrich_pair).parameters) == ["text", "choices", "config"]


def test_history_results_do_not_change_nlp_output(store):
    """Geçmiş model sonuçları / baseline doğruluğu değişse de NLP çıktısı değişmez (yöntem bunları hiç görmez)."""
    q = store.questions(dataset="morables")[0]
    before = {mid: Enricher(None).build(q, mid)["prompt"] for mid in G}
    store._baseline = {k: 1 - v for k, v in store._baseline.items()}
    store.save_result({"request_key": "x", "question_id": q["question_id"], "model": "m", "method_id": "B00",
                       "is_correct": False, "predicted": "A", "error_kind": "ok"})
    after = {mid: Enricher(None).build(q, mid)["prompt"] for mid in G}
    assert before == after


def test_no_api_calls_during_enrichment(monkeypatch, store):
    import lab.provider as P

    def boom(*a, **k):
        raise AssertionError("API çağrısı yapılmamalı")
    for name in dir(P):
        obj = getattr(P, name)
        if inspect.isclass(obj) and hasattr(obj, "complete"):
            monkeypatch.setattr(obj, "complete", boom)
    for q in store.questions()[:12]:
        for mid in G:
            Enricher(None).build(q, mid)


def test_original_dataset_immutability(store):
    qs = copy.deepcopy(store.questions())
    for q in store.questions()[:20]:
        for mid in G:
            Enricher(store).build(q, mid)
    assert store.questions() == qs


def test_cache_correctness(store):
    """Önbellekten gelen çıktı yeniden hesaplananla aynı; anahtar yöntem sürümü + config + metne bağlı."""
    q = store.questions(dataset="arn")[1]
    e1 = Enricher(store)
    p1 = e1.build(q, "D18")["prompt"]
    p2 = Enricher(store).build(q, "D18")["prompt"]          # DB(Memory) önbelleğinden
    assert p1 == p2
    m = registry.get("D18")
    assert m.cache_key("a", m.config()) != m.cache_key("a", m.config({"budget": "compact"}))
    assert m.cache_key("a", m.config()) != m.cache_key("b", m.config())


def test_fallback_correctness_records_reason():
    o = _out("D20", "He ate breakfast. Then he went to work.")
    assert o["fallback"] and "fallback:no_temporal_inversion" in o["warnings"]


def test_analysis_cached_single_parse():
    NC.analyze.cache_clear()
    t = "The ant worked while the grasshopper sang. Later, the grasshopper starved."
    for mid in ("D18", "D19", "D20", "D21", "D22", "D23", "D24"):
        registry.get(mid).enrich(t)
    assert NC.analyze.cache_info().misses == 1


# ── G0 istatistik yardımcıları ──────────────────────────────────────────────
def test_g0_helpers():
    from lab.phaseg import g0
    assert g0.entropy({"A": 3, "B": 3}) == pytest.approx(1.0)
    assert g0.category(5, 1, 9) == "Statistically supported improvement"
    assert g0.category(-5, -9, -1) == "Statistically supported degradation"
    assert g0.category(2, -1, 5) == "Positive but inconclusive"
    assert g0.category(0, -1, 1) == "Inconclusive"
    assert abs(g0.fleiss([[6, 0], [0, 6], [6, 0]]) - 1.0) < 1e-9
    assert g0._rank_pct([0.1, 0.5, 0.9], 2) == 1.0
    st = g0._flip_stats([(1, "m", "A", True, "B", False), (2, "m", "A", False, "C", False),
                         (3, "m", "B", True, "B", True), (4, "m", "C", False, "A", True)])
    assert st["flip_rate_pct"] == 75.0 and st["correct_to_incorrect"] == 1 and st["incorrect_to_correct"] == 1
    assert st["incorrect_to_different_incorrect"] == 1 and st["acc_diff_pp"] == 0.0


# ── Faz G örnekleme ve plan kuralları (API yok) ──────────────────────────────
def test_g1_g2_sampling_rules(store):
    from lab import sampling
    qs, base = store.questions(), store.baseline_accuracy()
    g1 = sampling.select(qs, base, "G1")["items"]
    assert g1 and all(base[i["question_id"]]["accuracy"] <= sampling.DIAG_MAX_ACC for i in g1)
    excl = {i["question_id"] for i in g1}
    g2 = sampling.select(store.questions(), base, "G2", exclude=excl)
    ids = {i["question_id"] for i in g2["items"]}
    assert not ids & excl                                   # geliştirme soruları doğrulamaya girmez
    assert not any(str(i["stratum"]).startswith("fill:") for i in g2["items"])   # G2'de doldurma yok


def test_g_phase_plan_requires_pilot_methods(store, cfg):
    from lab.pipeline import PlanError, _resolve_methods
    cfg = dict(cfg, phaseg_models=["free/model"])
    with pytest.raises(PlanError):
        _resolve_methods(store, "G1", None, None, cfg)
    with pytest.raises(PlanError):
        _resolve_methods(store, "G1", ["D26"], None, cfg)
    m, models, _ = _resolve_methods(store, "G1", ["D25"], None, cfg)
    assert m == ["D25"] and models == ["free/model"]


def test_g_phase_plan_is_dry_run(store, cfg):
    from lab.pipeline import plan
    cfg = dict(cfg, phaseg_models=["free/model"])
    p = plan(store, cfg, "G1", methods=["D22"])
    assert p["conditions"] == ["B00", "D22"] and p["to_run"] > 0
    assert store.experiment(p["experiment_id"])["status"] == "planned"
    assert not store.res                                    # hiçbir sonuç / çağrı yok


def test_d22_light_verbs_and_particles_not_relations():
    for t in ("He paid attention to every aspect of the house.", "She found out the truth.",
              "Ruth was taking classes again.", "The gadget was getting quite a buzz."):
        o = _out("D22", t)
        assert o["fallback"], (t, o["annotation_block"])


def test_d18_no_action_from_other_actor():
    o = _out("D18", "Having decided to join the ravens, the jackdaw flew away. The ravens did not recognize him.")
    for a in o["annotations"]:
        assert not a["action"] or "ravens did not" not in a["action"]["text"]


def test_d22_subject_required_and_eat_semantics():
    assert _out("D22", "Gary told his children to eat their vegetables.")["fallback"]
    assert "HARM(ANIMAL_1, ANIMAL_2)" in _out("D22", "The wolf ate the lamb.")["annotation_block"]
    assert _out("D22", "He lost himself in the music.")["fallback"]


def test_d22_wordnet_morphy_and_wh_objects():
    b = _out("D22", "Tony gave the cookies to Joe. Joe accepted the cookies.")["annotation_block"]
    assert "cooky" not in b and "cookie" in b
    assert _out("D22", "They ate what they wanted.")["fallback"]


FROZEN_D25_RULES_SHA = "f4cc30699b77cd77"   # ön kayıt 2026-12-19


def test_d25_rules_frozen_before_paid_runs():
    import hashlib, json as _j
    from lab.nlp import narrative_methods as NM
    assert NM.AdaptiveRouting.default_config["rules_frozen"] is True
    h = hashlib.sha256(_j.dumps(NM.DEFAULT_RULES, sort_keys=True, default=str).encode()).hexdigest()[:16]
    assert h == FROZEN_D25_RULES_SHA, "D25 kuralları ön kayıttan sonra değişti: version artır + yeni değerlendirme kümesi"


def test_phaseg_results_compare_counts():
    from lab.phaseg.results import compare
    c = compare([("q1", True, False, 0.1), ("q2", False, True, 0.1), ("q3", False, True, 0.1), ("q4", True, True, 0.1)])
    assert (c["fixed"], c["broken"], c["net_corrected"]) == (2, 1, 1)
    assert c["delta_pp"] == 25.0 and abs(c["cost_per_net_correction_usd"] - 0.4) < 1e-9
    assert compare([]) is None


# ── Faz G3: lab_questions (005 migration) — API yok ─────────────────────────
def _g3_questions():
    return [{"question_id": 900000 + k, "dataset": "morables", "input": f"The fox gave the crow a gift number {k}.",
             "choices": ["Moral A", "Moral B", "Moral C", "Moral D", "Moral E"], "correct_letter": "B",
             "meta": {}, "source_id": str(k), "holdout_set": "G3"} for k in range(4)]


def test_g3_questions_hidden_from_listings_but_resolvable(store):
    from lab.store import MemoryStore
    st = MemoryStore(store.questions(), store.baseline_accuracy(), lab_questions=_g3_questions())
    assert not any(q["question_id"] >= 900000 for q in st.questions())          # örnekleme / G0 görmez
    assert len(st.questions(ids=[900001, 900002])) == 2                          # manifest çözümü görür
    assert len(st.lab_questions("G3")) == 4


def test_g3_manifest_and_plan_dry_run(store, cfg):
    from lab.store import MemoryStore
    from lab import sampling
    from lab.pipeline import plan
    st = MemoryStore(store.questions(), store.baseline_accuracy(), lab_questions=_g3_questions())
    st.save_prices([{"model_id": "free/model", "input_per_m": 0.0, "output_per_m": 0.0}])
    m = sampling.create_manifest(st, "G3")
    assert [i["question_id"] for i in m["items"]] == [900000, 900001, 900002, 900003]
    p = plan(st, dict(cfg, phaseg_models=["free/model"]), "G3", methods=["D22"])
    assert p["conditions"] == ["B00", "D22"] and p["to_run"] == 8 and not st.res


def test_g3_selection_file_is_independent():
    """g3_selected.json: mevcut 300 soruyla kimlik, sorgu/doğru seçenek metni ve gizli ders çakışması yok."""
    import json as _j
    import os as _o
    import re as _re
    base = _o.path.join(_o.path.dirname(__file__), "..")
    g3 = _j.load(open(_o.path.join(base, "g3_selected.json"), encoding="utf-8"))["questions"]
    norm = lambda t: _re.sub(r"\W+", " ", (t or "").lower()).strip()              # noqa: E731
    key = {"arn": "proverb", "morables": "moral", "analobench": "gist"}
    for ds, f in (("arn", "arn_selected_100.json"), ("morables", "morables_selected_100.json"),
                  ("analobench", "analobench_selected_100.json")):
        ex = _j.load(open(_o.path.join(base, f), encoding="utf-8"))["questions"]
        new = [q for q in g3 if q["dataset"] == ds]
        assert new
        ex_ids = {q["id"] for q in ex}
        ex_txt = {norm(q["input"]) for q in ex} | {norm(c) for q in ex for c in q["choices"]}
        ex_les = {norm(q["meta"][key[ds]]) for q in ex}
        for q in new:
            assert q["id"] not in ex_ids
            assert norm(q["input"]) not in ex_txt and norm(q["correct_answer"]) not in ex_txt
            assert norm(q["meta"][key[ds]]) not in ex_les
        assert len({norm(q["meta"][key[ds]]) for q in new}) == len(new)
