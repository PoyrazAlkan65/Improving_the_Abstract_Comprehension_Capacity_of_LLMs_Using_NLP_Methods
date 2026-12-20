"""PUM 02 testleri: D27 1.1.0 adayları, F01 biçim kontrolü, değerlendirme katmanı, deney hazırlığı.
Gerçek API çağrısı yok; DB yok (MockProvider / MemoryStore). Minimal çiftler bağımsız sentetik cümlelerdir:
hiçbir kural soru numarasına ya da G3 hikâyesine bağlı değildir."""
import ast
import inspect
import json
import os

import pytest

from lab.nlp import registry
from lab.prompts import build_prompt
from lab.pum import format_experiment as FX
from lab.pum import pum02
from lab.pum import writers as W

SR = {"salience_filter": False}          # anlam/rol kurallarını önemden yalıtmak için


def _trace(text, mid="D27v11", cfg=None):
    return registry.get(mid).enrich(text, cfg)


def _cands(text, verb, mid="D27v11", cfg=SR):
    o = _trace(text, mid, cfg)
    return [t for t in o.get("trace", []) if t["verb"] == verb]


def _reasons(ts):
    return " ".join(r for t in ts for r in t["reasons"])


def _kept(ts):
    return [t for t in ts if t["decision"] != "reject"]


# ── 1.0.0 değişmedi ─────────────────────────────────────────────────────────────
NARR = [
    "The fox flattered the crow. The crow trusted the fox and lost her cheese.",
    "The wolf attacked the lamb. The shepherd protected the flock and the wolf failed to escape.",
    "After the project failed, I found out that my manager had lied to everyone about his experience.",
    "The boy gave his sister a book. She thanked him and helped him with his homework.",
]


def test_d27_v100_unchanged_and_equal_to_cara11_off():
    from lab.nlp.cara11 import CARA11
    m = registry.get("D27")
    assert m.version == "1.0.0"
    assert m.default_config == {"budget": "standard", "max_relations": 6, "legend": True, "sense_filter": True,
                                "role_check": True, "salience_filter": True, "use_lesk": True,
                                "min_reliability": "medium", "min_salience": "secondary", "min_relations": 1}
    off = CARA11("X", sal_fix=False, sr_fix=False)
    for t in NARR:
        assert off.enrich(t)["annotation_block"] == m.enrich(t)["annotation_block"]


def test_d27_v100_matches_pum01_preview():
    root = os.path.join(os.path.dirname(__file__), "..", "..", "Data_export", "pum", pum02.PUM01_RUN)
    if not os.path.isdir(root):
        pytest.skip("PUM 01 koşusu yok")
    qs = {q["question_id"]: q for q in W.read_jsonl_parts(root, "questions")}
    prev = W.read_jsonl_parts(root, "d27_preview")[:12]
    for r in prev:
        assert registry.get("D27").enrich(qs[r["question_id"]]["narrative"])["annotation_block"] == r["D27"]["block"]


def test_registry_versions_and_cache_keys():
    ids = ["D27", "D27v11", "D27v11-sal", "D27v11-sr", "F01"]
    for mid in registry.PHASEG_CARA11:
        assert registry.get(mid).version == "1.1.0"
    keys = {mid: registry.get(mid).cache_key("The fox fooled the crow.") for mid in ids}
    assert len(set(keys.values())) == len(ids)
    f = registry.get("F01")
    assert f.cache_key("x", {"source": "D27v11"}) != f.cache_key("x", {"source": "D27v11-sr"})
    m = registry.get("D27v11")
    assert m.cache_key("x") != m.cache_key("x", {"peripheral_policy": "order"})
    assert registry.get("D27v11").config()["sal_fix"] and registry.get("D27v11").config()["sr_fix"]
    assert registry.get("D27v11-sal").config()["sr_fix"] is False
    assert registry.get("D27v11-sr").config()["sal_fix"] is False


def test_enrich_signature_and_no_leakage():
    import lab.nlp.cara11 as c11
    import lab.nlp.format_control as fc
    for mid in ("D27v11", "D27v11-sal", "D27v11-sr", "F01"):
        assert list(inspect.signature(registry.get(mid).enrich).parameters) == ["text", "config"]
    banned = {"correct_letter", "correct_answer", "question_id", "choices", "is_correct", "predicted", "dataset",
              "benchmark", "human_semantic", "qual_semantic", "gold"}
    for mod in (c11, fc):
        tree = ast.parse(inspect.getsource(mod))
        found = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                found.add(node.id)
            elif isinstance(node, ast.Attribute):
                found.add(node.attr)
            elif isinstance(node, ast.arg):
                found.add(node.arg)
        assert not (found & banned), (mod.__name__, found & banned)
    assert list(inspect.signature(pum02.run_variants).parameters) == ["texts"]


# ── minimal çiftler (anlam / rol / kip) ─────────────────────────────────────────
def test_lie_minimal_pair():
    assert not _kept(_cands("The old dog was lying on the porch all day.", "lie"))
    assert _kept(_cands("The boy lied to his mother about the broken vase.", "lie"))


def test_manage_minimal_pair():
    assert not _kept(_cands("The farmer managed the village funds for years.", "manage"))
    assert _kept(_cands("The farmer managed to escape the flood.", "manage"))


def test_find_minimal_pairs():
    assert not _kept(_cands("The hunter found a lion in the forest.", "find"))
    g = _cands("The young man acquired property in the city.", "acquire")
    assert _kept(g) and g[0]["checks"]["sense"]["status"] == "confirmed"
    coin = _cands("The traveller found a coin on the road.", "find")
    assert coin and all(t["decision"] != "accept" or t["relation"]["predicate"] != "GAIN" for t in coin)
    if _kept(coin):
        assert _kept(coin)[0]["relation"]["predicate"] == "FIND"


def test_lose_minimal_pair():
    assert not _kept(_cands("The climber lost his footing on the ice.", "lose"))
    assert _kept(_cands("The merchant lost his money at sea.", "lose"))


def test_neg_imperative_minimal_pair():
    bad = _cands("Don't let his fine clothes fool you.", "fool")
    assert bad and not _kept(bad) and "negative_imperative" in _reasons(bad)
    good = _cands("The fox fooled the crow with sweet words.", "fool")
    assert "negative_imperative" not in _reasons(good)


def test_neg_implicative_minimal_pair():
    bad = _cands("Everyone denied lending me money.", "lend")
    good = _cands("Everyone lent me money.", "lend")
    assert bad and not _kept(bad) and "neg_implicative_governor" in _reasons(bad)
    assert "neg_implicative_governor" not in _reasons(good)


def test_litotes_minimal_pair():
    bad = _cands("He couldn't ignore the change in her behavior.", "ignore")
    good = _cands("He ignored her advice and left.", "ignore")
    assert bad and not _kept(bad) and "litotes" in _reasons(bad)
    assert "litotes" not in _reasons(good)


def test_inanimate_agent_minimal_pair():
    bad = _cands("Rumour soon betrayed the ambassadors.", "betray")
    good = _cands("The fox betrayed the ambassadors.", "betray")
    assert bad and not _kept(bad) and "inanimate_agent" in _reasons(bad)
    assert "inanimate_agent" not in _reasons(good)
    from lab.nlp.cara11 import _noun_lexes
    assert "noun.animal" in _noun_lexes("kite")          # canlı anlamı olan ad cansız sayılmaz


def test_light_verb_give_minimal_pair():
    bite = _cands("The dog gave the man a nasty bite.", "give")
    assert bite and bite[0]["decision"] in ("correct", "reject")
    if bite[0]["decision"] == "correct":
        assert bite[0]["relation"]["predicate"] == "HARM"
    book = _cands("The man gave the boy a book.", "give")
    assert _kept(book) and _kept(book)[0]["relation"]["predicate"] == "GIVE"


def test_gather_minimal_pair():
    bad = _cands("The rabbit gathered all the rabbits together.", "gather")
    good = _cands("The mother gathered some fruit for her child.", "gather")
    assert bad and not _kept(bad)
    assert "assemble" not in _reasons(good)


def test_give_recipient_from_pp():
    o = _cands("Ginny shared half her sandwich with Mark.", "share")
    assert o and _kept(o)
    t = _kept(o)[0]
    assert t["decision"] == "correct" and len(t["relation"]["args"]) == 3
    assert not _cands("She shared the bread.", "share")[0]["reasons"]          # alıcı yok → eklenmez


def test_passive_participle_direction():
    ts = _cands("In the morning the father saw his son lying dead, killed by a lion.", "kill")
    assert ts and _kept(ts) and _kept(ts)[0]["relation"]["args"][0] == "lion"


def test_dream_context():
    from lab.nlp.base import parse
    from lab.nlp.cara11 import dream_context
    doc = parse("In a dream the farmer saw the wolf kill his sheep.")
    v = next(t for t in doc if t.lemma_ == "kill")
    assert dream_context(v)
    doc2 = parse("In the morning the farmer saw the wolf kill his sheep.")
    v2 = next(t for t in doc2 if t.lemma_ == "kill")
    assert dream_context(v2) is None


def test_commitment_modality():
    from lab.nlp.base import parse
    from lab.nlp.cara11 import commitment_context
    doc = parse("The crane agreed that it would defend the crow.")
    assert commitment_context(next(t for t in doc if t.lemma_ == "defend"))
    doc2 = parse("The crane defended the crow from the hawk.")
    assert commitment_context(next(t for t in doc2 if t.lemma_ == "defend")) is None


def test_controller_ambiguous():
    from lab.nlp.base import parse
    from lab.nlp.cara11 import role_check_v11
    from lab.nlp import narrative_core as NC
    txt = "The criminal made a friend of the Devil to help him out of his troubles."
    A_ = NC.analyze(txt)
    doc = parse(txt)
    for r in A_["relations"]:
        if r["verb"] == "help":
            _, notes, pen, _, _ = role_check_v11(doc, doc[r["i"]], r, A_["persons"], {}, [], A_["arg_ids"])
            assert any(n.startswith("controller_ambiguous") for n in notes) and pen >= 1


def test_discourse_formula_subject():
    from lab.nlp.base import parse
    from lab.nlp.cara11 import discourse_formula_arg
    doc = parse("Long story short, lost the fishing rod and reel.")
    story = next(t for t in doc if t.lower_ == "story")
    assert discourse_formula_arg(doc, story) == "long story short"
    doc2 = parse("The story ended well.")
    assert discourse_formula_arg(doc2, next(t for t in doc2 if t.lower_ == "story")) is None


def test_identical_arguments():
    from lab.nlp.cara11 import FIRST_SECOND
    assert FIRST_SECOND["i"] == FIRST_SECOND["me"] and FIRST_SECOND["i"] != FIRST_SECOND["you"]


def test_negative_quantifier_argument():
    from lab.nlp.cara11 import NEG_QUANT
    assert {"nothing", "nobody", "which"} <= NEG_QUANT and "someone" not in NEG_QUANT


# ── önem ───────────────────────────────────────────────────────────────────────
def test_salience_soft_keeps_reliable_single_relation():
    t = "After the project failed, I found out that his background was all in data processing."
    assert registry.get("D27").enrich(t)["annotation_block"] == ""            # 1.0.0: tek ilişki → önemsiz → B00
    o = registry.get("D27v11-sal").enrich(t)
    assert o["annotation_block"].startswith("FAIL(")
    k = [x for x in o["trace"] if x["decision"] != "reject"][0]
    assert k["salience"]["used_for"].startswith("ordering_only")
    for key in ("main_event_link", "actor_continuity", "goal_outcome", "repetition", "narrative_turn",
                "final_sentence_only_recorded"):
        assert key in k["salience"]["components"]


def test_salience_never_overrides_sense_or_role():
    t = "The old dog was lying on the porch all day. The dog was lying there again the next day."
    for mid in ("D27v11", "D27v11-sal"):
        assert not _kept(_cands(t, "lie", mid=mid, cfg=None))


def test_final_sentence_not_auto_central():
    from lab.nlp import narrative_core as NC
    from lab.nlp.cara11 import salience_v11
    a = NC.analyze("The sun was warm that day. The wolf attacked the lamb.")
    lab, score, comp = salience_v11(a, a["relations"], 0)
    assert comp["final_sentence_only_recorded"] == 1 and comp["final_sentence_with_other_evidence"] == 0
    b = NC.analyze("The wolf attacked the lamb. The sun was warm that day.")
    assert salience_v11(b, b["relations"], 0)[1] == score


def test_variant_isolation():
    t = "Don't let his fine clothes fool you."
    assert "negative_imperative" not in _reasons(_cands(t, "fool", mid="D27v11-sal"))
    assert "negative_imperative" in _reasons(_cands(t, "fool", mid="D27v11-sr"))
    single = "After the project failed, I found out that his background was all in data processing."
    assert registry.get("D27v11-sr").enrich(single)["annotation_block"] == ""   # sr: önem düzeltmesi yok


# ── F01 ve prompt yapısı ────────────────────────────────────────────────────────
def test_control_format_and_fallback_equality():
    from lab.common import approx_tokens
    t = NARR[1]
    d = registry.get("D27v11").enrich(t)["annotation_block"]
    f = registry.get("F01").enrich(t)
    assert d, "D27v11 blok üretmeli"
    dl, fl = d.split("\n"), f["annotation_block"].split("\n")
    assert len(dl) == len(fl)
    words = {w.lower().strip(".,") for w in t.split()}
    for k, (a, b) in enumerate(zip(dl, fl), 1):
        assert b.startswith(f"Field {k}:") and set(b.split()[2:]) == {"____"}
        assert abs(approx_tokens(a) - approx_tokens(b)) <= 2
        assert not ({w.lower() for w in b.split()} & words - {"____"})
    s = "The sky was blue."
    assert registry.get("F01").enrich(s)["annotation_block"] == ""
    ch = ["a", "b", "c", "d", "e"]
    assert build_prompt("morables", s, ch, "STRUCT", q_block="") == build_prompt("morables", s, ch, "B00")


def test_option_order_and_sections():
    q = {"dataset": "morables", "input": NARR[1], "choices": ["e1", "d2", "c3", "b4", "a5"]}
    blocks = {"F01": registry.get("F01").enrich(q["input"])["annotation_block"],
              "D27C": registry.get("D27v11").enrich(q["input"])["annotation_block"]}
    P = FX.arm_prompts(q, blocks)
    b = P["B00"].split("\n\n")
    for arm in ("F01", "D27C"):
        o = P[arm].split("\n\n")
        assert o[:len(b) - 1] == b[:-1] and o[-1] == b[-1] and len(o) == len(b) + 1
        pos = [P[arm].index(f"{L}) {c}") for L, c in zip("ABCDE", q["choices"])]
        assert pos == sorted(pos)


# ── değerlendirme katmanı ───────────────────────────────────────────────────────
def _toy():
    audit = {"G3-1-R00": {"qual_semantic": "doğru", "qual_importance": "merkezi"},
             "G3-1-R01": {"qual_semantic": "yanlış", "qual_importance": "ikincil"},
             "G3-2-R00": {"qual_semantic": "doğru", "qual_importance": "merkezi"},
             "G3-2-R01": {"qual_semantic": "belirsiz", "qual_importance": "ikincil"}}
    D = {"G3-1-R00": {"decision": "accept", "final": "sent", "changed": False},
         "G3-1-R01": {"decision": "reject", "final": "rejected", "changed": False},
         "G3-2-R00": {"decision": "correct", "final": "sent", "changed": True},
         "G3-2-R01": {"decision": "accept", "final": "sent", "changed": False}}
    runs = {1: {"annotation_block": "X", "warnings": [], "extra_tokens": 5, "_wall_ms": 1.0},
            2: {"annotation_block": "Y", "warnings": [], "extra_tokens": 7, "_wall_ms": 1.0}}
    return audit, D, runs


def test_overfilter_cards_regression():
    audit, D, runs = _toy()
    m = pum02.evaluate_variant("toy", D, runs, sorted(audit), audit, boot=False)
    assert m["cc_kept_unchanged"] == 1 and m["cc_kept_corrected_pending"] == 1
    assert m["cc_retention_unchanged"] == 0.5 and m["cc_retention_any"] == 1.0
    assert m["wrong_rejected"] == 1 and m["wrong_rejection"] == 1.0 and m["pending_review"] == 1
    assert m["uncertain_kept"] == 1 and m["accuracy"] is None and m["accuracy_status"] == "not_run"
    assert m["independent_acceptance"] is None


def test_eval_empty_denominators_are_null():
    audit = {"G3-1-R00": {"qual_semantic": "belirsiz", "qual_importance": "ikincil"}}
    D = {"G3-1-R00": {"decision": "accept", "final": "sent", "changed": False}}
    runs = {1: {"annotation_block": "X", "warnings": [], "extra_tokens": 1, "_wall_ms": 0.0}}
    m = pum02.evaluate_variant("toy", D, runs, ["G3-1-R00"], audit)
    assert m["cc_retention_unchanged"] is None and m["wrong_rejection"] is None
    assert m["cc_retention_unchanged_ci95"] is None


def test_underfilter_open_cases_documented():
    names = {n for n, _ in inspect.getmembers(__import__(__name__), inspect.isfunction)}
    for key, (rule, counter, test) in pum02.RULE_DOC.items():
        assert rule and counter and test in names | {"test_lie_minimal_pair"}, (key, test)


# ── JSONL, insan kararları, örtüşme, seçim ──────────────────────────────────────
def test_jsonl_integrity(tmp_path):
    recs = [{"id": i, "text": "x" * 300} for i in range(2000)]
    parts = W.write_jsonl_parts(str(tmp_path), "t", recs, "id")
    assert len(parts) >= 2 and all(p["bytes"] <= W.PART_BYTES + 400 for p in parts)
    assert W.read_jsonl_parts(str(tmp_path), "t") == recs
    assert parts[0]["first_id"] == 0 and parts[-1]["last_id"] == 1999


def test_merge_human_items_preserves(tmp_path):
    p = str(tmp_path / "h.csv")
    W.write_csv(p, ["item_id", "human_semantic", "human_error_code", "human_importance", "human_note",
                    "human_reviewer", "human_reviewed_at"],
                [{"item_id": "A", "human_semantic": "doğru", "human_reviewer": "x"}, {"item_id": "OLD"}])
    rows, info = pum02.merge_human_items(p, ["A", "B"])
    assert rows["A"]["human_semantic"] == "doğru" and rows["B"]["human_semantic"] == ""
    assert info["orphans"] == ["OLD"] and info["filled"] == 1


def test_select_sets_disjoint_and_no_overlap():
    used = [{"question_id": 1, "input": "The fox and the crow.", "choices": ["Flattery.", "Pride."],
             "correct_answer": "Flattery.", "meta": {}}]
    pool = [{"id": 200000 + i, "dataset": "morables", "input": f"Story number {i} about a cat.",
             "choices": [f"Moral {i}.", f"Other {i}."], "lesson": f"Moral {i}.", "gold": f"Moral {i}."}
            for i in range(30)] + [{"id": 200099, "dataset": "morables", "input": "The fox and the crow.",
                                     "choices": ["x", "y"], "lesson": "z", "gold": "x"}]
    ev, au, info = pum02.select_sets({"morables": pool, "arn": [], "analobench": []}, used,
                                     per_dataset={"morables": 10}, audit_per_dataset=5)
    e, a = {q["id"] for q in ev["morables"]}, {q["id"] for q in au["morables"]}
    assert len(e) == 10 and len(a) == 5 and not (e & a) and 200099 not in e | a
    ov = pum02.overlap_rows({"eval": ev["morables"], "audit": au["morables"]},
                            [dict(u, _label="main400") for u in used])
    assert all(r["n_matches"] == 0 for r in ov if r["against"] in ("main400", "G3"))
    ev2, au2, _ = pum02.select_sets({"morables": pool, "arn": [], "analobench": []}, used,
                                    per_dataset={"morables": 10}, audit_per_dataset=5)
    assert [q["id"] for q in ev2["morables"]] == [q["id"] for q in ev["morables"]]


def test_response_conflict_detection():
    Q = {1: {"dataset": "analobench"}}
    base = {"experiment_id": "PG3-x", "question_id": 1, "model": "m", "method_id": "B00", "is_correct": False,
            "correct_letter": "A"}
    rs = [dict(base, id=1, predicted="C", response="## 1\nStory A is about x.\n\n## 2\nCandidate story A fits the "
                                                  "message best.\n\nThe best answer is C."),
          dict(base, id=2, predicted="B", response="Answer: B\nWait, reconsider.\nAnswer: A"),
          dict(base, id=3, predicted="A", response="Candidate story A fits.\n\nAnswer: A")]
    rows, _ = pum02.response_conflicts(rs, Q)
    kinds = {r["result_id"]: r["kind"] for r in rows}
    assert kinds[1].startswith("reasoning_final_conflict") and kinds[2].startswith("parse_mismatch")
    assert 3 not in kinds and all(r["official_answer_changed"] is False for r in rows)


# ── deney hazırlığı (MockProvider + MemoryStore; ücretli çağrı yok) ─────────────
def _qs():
    out = []
    for i, t in enumerate([NARR[1], "The sky was blue."]):
        q = {"question_id": i + 1, "dataset": "morables", "input": t, "choices": ["a", "b", "c", "d", "e"],
             "correct_letter": "A"}
        blocks = {"F01": registry.get("F01").enrich(t)["annotation_block"],
                  "D27C": registry.get("D27v11").enrich(t)["annotation_block"]}
        q["prompts"] = FX.arm_prompts(q, blocks)
        q["applicable"] = bool(blocks["D27C"])
        out.append(q)
    return out


def test_mock_simulation_one_call_per_unique_prompt_no_db(store):
    from lab.provider import MockProvider
    before = len(store.results())
    qs = _qs()
    mock = MockProvider()
    rows = FX.simulate(qs, ["m1", "m2"], mock)
    assert mock.calls == 2 * (3 + 1)            # uygulanabilir soru 3 farklı prompt, fallback sorusu 1
    assert len(rows) == 2 * 2 * 3 and sum(r["reused"] for r in rows) == 2 * 2
    assert len(store.results()) == before       # DB'ye yazım yok
    with pytest.raises(PermissionError):
        FX.simulate(qs, ["m1"], type("Paid", (MockProvider,), {"paid": True})())


def test_call_plan_balanced_and_deterministic():
    qs = [dict(q, question_id=i) for i, q in enumerate(_qs() * 6)]
    p1, p2 = FX.call_plan(qs, ["m"]), FX.call_plan(qs, ["m"])
    assert p1 == p2
    firsts = [c["arm"] for k, c in enumerate(p1) if k % 3 == 0]
    cnt = {a: firsts.count(a) for a in FX.ARMS}
    assert max(cnt.values()) - min(cnt.values()) <= 1


def test_analysis_reproducible_and_null_when_empty():
    e = FX.analyze([])
    assert e["status"] == "not_run"
    assert all(c["delta_pp"] is None and c["ci95"] is None and c["mcnemar_p"] is None
               for c in e["comparisons"].values())
    rows = []
    for q in range(20):
        for m in ("m1", "m2"):
            for arm, ok in (("B00", q % 2 == 0), ("F01", q % 2 == 0), ("D27C", q % 3 != 0)):
                rows.append({"question_id": q, "model": m, "arm": arm, "is_correct": ok, "applicable": q < 15})
    a1, a2 = FX.analyze(rows), FX.analyze(rows)
    assert json.dumps(a1, sort_keys=True) == json.dumps(a2, sort_keys=True)
    c = a1["comparisons"]["D27C-F01:total"]
    assert c["n_pairs"] == 40 and c["status"] == "computed" and c["mcnemar_p_holm"] is not None
    assert set(c["per_model"]) == {"m1", "m2"}
    assert FX.mde_pp(400, 0.05) and FX.mde_pp(0, 0.05) is None
