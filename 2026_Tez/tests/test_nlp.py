import pytest

from lab.nlp import registry
from lab.prompts import build_prompt

from conftest import TEXTS

ALL = registry.NLP_METHODS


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
