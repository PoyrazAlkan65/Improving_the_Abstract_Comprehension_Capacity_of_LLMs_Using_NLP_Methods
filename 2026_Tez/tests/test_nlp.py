import pytest

from lab.nlp import registry
from lab.prompts import build_prompt

from conftest import TEXTS

ALL = registry.ALL_NLP_METHODS


def _strip_time(out):
    return {k: v for k, v in out.items() if k != "processing_time_ms"}


@pytest.mark.parametrize("mid", ALL)
def test_original_text_preserved_and_deterministic(mid):
    m = registry.get(mid)
    for t in TEXTS:
        a, b = m.enrich(t), m.enrich(t)
        assert a["original_text"] == t
        assert a["enriched_text"].startswith(t)
        assert _strip_time(a) == _strip_time(b)
        p = build_prompt("arn", t, ["x", "y"], "NLP", "question_only", a["annotation_block"])
        assert f'"""\n{t}\n"""' in p


@pytest.mark.parametrize("mid", ALL)
def test_output_schema(mid):
    out = registry.get(mid).enrich(TEXTS[0])
    for k in ("method_id", "method_version", "original_text", "annotations", "enriched_text",
              "processing_time_ms", "original_token_count", "enriched_token_count", "warnings"):
        assert k in out
    assert out["enriched_token_count"] >= out["original_token_count"]


@pytest.mark.parametrize("mid", ALL)
def test_span_offsets_match_text(mid):
    for t in TEXTS:
        for a in registry.get(mid).enrich(t)["annotations"]:
            for k in ("word", "predicate"):
                if k in a:
                    assert t[a[k]["start"]:a[k]["end"]] == a[k]["text"]
            if "cue" in a and " " not in a["cue"]["text"]:
                assert t[a["cue"]["start"]:a["cue"]["end"]] == a["cue"]["text"]
            for k in ("arg1", "arg2"):
                if k in a:
                    assert 0 <= a[k]["start"] < a[k]["end"] <= len(t)


def _types(out):
    return [a["type"] for a in out["annotations"]]


def test_d08_relations():
    m = registry.get("D08")
    out = m.enrich("John worked hard, but he spent everything.")
    rel = [a for a in out["annotations"] if a["type"] == "CONTRAST"][0]
    assert rel["arg1"]["text"] == "John worked hard"
    assert rel["arg2"]["text"] == "he spent everything"
    assert "CAUSE" in _types(m.enrich("She stayed home because she was sick."))
    assert "PURPOSE" in _types(m.enrich("He saved money in order to buy a house."))
    assert "CONCESSION" in _types(m.enrich("Despite the storm, the ship sailed."))
    assert "CONDITION" in _types(m.enrich("If you help me, I will help you."))
    assert "NEGATION" in _types(m.enrich("He did not come."))


def test_d08_no_spurious_relations():
    m = registry.get("D08")
    assert "RESULT" not in _types(m.enrich("The so-called expert was wrong."))       # bileşik sözcük
    assert "RESULT" not in _types(m.enrich("She was so tired."))                     # yoğunlaştırıcı
    out = m.enrich("While cats are lazy, dogs are active.")                          # belirsiz 'while'
    assert "TEMPORAL" not in _types(out) and any("ambiguous_connective" in w for w in out["warnings"])
    assert _types(m.enrich("The cat sat on the mat.")) == []                         # bağlaç yok → ilişki yok


def test_d07_roles():
    out = registry.get("D07-rb").enrich("John gave Mary a book.")
    f = out["annotations"][0]
    assert f["predicate"]["text"] == "gave"
    assert f["roles"]["Agent"]["text"] == "John"
    assert f["roles"]["Recipient"]["text"] == "Mary"
    assert f["roles"]["Theme"]["text"] == "a book"
    neg = registry.get("D07-rb").enrich("The villagers did not believe him.")["annotations"][0]
    assert "Negation" in neg["roles"]
    assert registry.get("D07").method_id == "D07-rb"   # gerçek SRL yok → kural tabanlı ad


def test_d06_relations():
    out = registry.get("D06").enrich("The boy who cried wolf did not learn his lesson.")
    preds = {c["predicate"]["text"]: c for c in out["annotations"]}
    assert preds["learn"]["relations"]["subj"]["text"].startswith("The boy")
    assert "neg" in preds["learn"]["relations"]
    assert preds["cried"]["modifies"]["text"] == "boy"


def test_d04_d05_hypernyms():
    d4 = registry.get("D04").enrich("John bought an apple.")
    words = {a["word"]["text"]: a["hypernym"] for a in d4["annotations"]}
    assert "apple" in words and words["apple"]
    assert d4["inline_text"].startswith("John bought") and "apple [" in d4["inline_text"]
    d5 = registry.get("D05").enrich("Xyzzy plugh frobnicates the bank.")
    # bağlam örtüşmesi yoksa 'bank' için anlam seçilmez (rastgele synset yok)
    assert "bank" not in {a["word"]["text"] for a in d5["annotations"]}
    assert any(w.startswith("wsd_abstain") for w in d5["warnings"])


def test_d09_is_selective_vs_d10():
    for t in TEXTS:
        n9 = len(registry.get("D09").enrich(t)["annotations"])
        n10 = len(registry.get("D10").enrich(t)["annotations"])
        assert n9 <= n10


def test_controls_have_no_annotations():
    for mid in ("B00", "C01"):
        out = registry.get(mid).enrich(TEXTS[0])
        assert out["annotations"] == [] and out["annotation_block"] == ""


# ── D11 dönüm noktası / D12 yüzeysel örtüşme (Faz D sonrası) ──────────────────
FABLE = ('A Fox saw some grapes hanging high on a vine. He jumped again and again, but he could not reach them. '
         'Finally he walked away. "I am sure they are sour," he said to himself.')


def test_d11_turning_points():
    out = registry.get("D11").enrich(FABLE)
    types = _types(out)
    assert types[0] == "ENDING" and "TURN" in types and "RESOLUTION" in types and "CLOSING_SPEECH" in types
    turn = [a for a in out["annotations"] if a["type"] == "TURN"][0]
    assert turn["cue"]["text"] == "but" and "could not reach them" in turn["span"]["text"]
    speech = [a for a in out["annotations"] if a["type"] == "CLOSING_SPEECH"][0]
    assert "sour" in speech["span"]["text"]
    for a in out["annotations"]:
        s = a["span"]
        assert 0 <= s["start"] < s["end"] <= len(FABLE)
    assert "ENDING (sentence" in out["annotation_block"]


def test_d11_short_ending_and_noise_cues():
    m = registry.get("D11")
    out = m.enrich("The ant worked all summer. The grasshopper sang. Winter came. He starved.")
    end = [a for a in out["annotations"] if a["type"] == "ENDING"][0]
    assert "Winter came" in end["span"]["text"] and "He starved" in end["span"]["text"]
    # 'nothing but' ve sıfat 'still' dönüş sayılmaz
    out2 = m.enrich("He ate nothing but bread every day of his long life. The water was still and quiet there.")
    assert "TURN" not in _types(out2)


def _pair(text, choices, **cfg):
    return registry.get("D12").enrich_pair(text, choices, cfg or None)


def test_d12_overlap_scores_and_flag():
    choices = ["It is easy to despise what you cannot get.",
               "The fox thought the grapes hanging on the vine were sour.",
               "Slow and steady wins the race."]
    out = _pair(FABLE, choices)
    sc = [a["score"] for a in out["annotations"]]
    assert sc[1] > sc[0] and sc[1] > sc[2]
    assert out["annotations"][1]["highest"] and not out["annotations"][0]["highest"]
    assert "grapes" in out["annotations"][1]["shared"]
    assert "[highest surface overlap]" in out["choice_blocks"][1]
    assert len(out["choice_blocks"]) == 3


def test_d12_no_flag_when_close():
    out = _pair("Tom lost the race.", ["Tom won.", "Tom lost."], margin=0.99)
    assert not any(a["highest"] for a in out["annotations"])


def test_d12_single_text_enrich_is_empty():
    out = registry.get("D12").enrich(FABLE)
    assert out["annotations"] == [] and "pairwise_method_needs_choices" in out["warnings"]


def test_d12_prompt_and_target(store):
    from lab.enrich import Enricher
    from lab.nlp.overlap import NOTE
    q = store.questions(dataset="morables")[0]
    enr = Enricher(store)
    for target in ("question_only", "choices_only", "question_and_choices"):
        b = enr.build(q, "D12", target)
        assert b["target"] == "choices_only"
        p = b["prompt"]
        assert "[Option A]" in p and "SURFACE_OVERLAP" in p and "not shared meaning" in p
        assert f'"""\n{q["input"]}\n"""' in p and all(c in p for c in q["choices"])
    ng = enr.build(q, "D12-ng")
    assert ng["target"] == "choices_only" and "Before answering" not in ng["prompt"]
    assert "Before answering" in enr.build(q, "D12")["prompt"]
    # deterministik ve önbellekli
    assert Enricher(None).build(q, "D12")["prompt"] == enr.build(q, "D12")["prompt"]


def test_pipeline_records_d12_target(store):
    from lab import config as C
    from lab.pipeline import build_requests
    items = [{"question_id": q["question_id"]} for q in store.questions(dataset="arn")[:2]]
    reqs = build_requests(store, C.load(), items, ["m/x"], ["B00", "D11", "D12"], "question_only")
    tg = {r["method_id"]: r["target"] for r in reqs}
    assert tg["D11"] == "question_only" and tg["D12"] == "choices_only"


def test_d11_single_quotes_and_early_resolution():
    m = registry.get("D11")
    t = ("Friday finally arrived and the Wolf was hungry. He met a Lamb by the stream. "
         "The Lamb begged for mercy, but the Wolf would not listen. "
         "He said, 'If it was not you, it was your father. I'm hungry anyway.' Then he ate the Lamb.")
    out = m.enrich(t)
    sp = [a["span"]["text"] for a in out["annotations"] if a["type"] == "CLOSING_SPEECH"]
    assert sp and sp[0].startswith("If it was not you") and sp[0].endswith("anyway.")
    assert "RESOLUTION" not in _types(out)          # 'finally' ilk cümlede: kapanış değil
    for a in out["annotations"]:
        assert t[a["span"]["start"]:a["span"]["end"]] == a["span"]["text"] or a["type"] != "CLOSING_SPEECH"
