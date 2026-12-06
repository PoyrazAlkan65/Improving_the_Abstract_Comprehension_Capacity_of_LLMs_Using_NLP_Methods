import pytest
import inspect
import os

from lab.common import parse_answer
from lab.enrich import Enricher
from lab.nlp import registry
from lab.nlp.base import PromptEnrichmentMethod
from lab.prompts import build_prompt


def test_enrich_signature_takes_only_text():
    params = list(inspect.signature(PromptEnrichmentMethod.enrich).parameters)
    assert params == ["self", "text", "config"]


def test_no_answer_leakage(store, monkeypatch):
    """NLP yöntemine yalnızca soru/seçenek metni gider; doğru cevap ve meta hiçbir zaman gitmez."""
    seen = []
    m = registry.get("D08")
    orig = type(m).enrich

    def spy(self, text, config=None):
        seen.append(text)
        return orig(self, text, config)
    monkeypatch.setattr(type(m), "enrich", spy)
    q = store.questions(dataset="morables")[0]
    enr = Enricher(None)
    for target in ("question_only", "choices_only", "question_and_choices"):
        enr._mem.clear()
        enr.build(q, "D08", target)
    allowed = {q["input"], *q["choices"]}
    assert seen and set(seen) <= allowed
    # doğru cevap değiştirildiğinde prompt değişmez
    q2 = dict(q, correct_letter="E", meta={"choice_classes": ["x"] * 5})
    assert Enricher(None).build(q, "D08")["prompt"] == Enricher(None).build(q2, "D08")["prompt"]
    p = Enricher(None).build(q, "D08")["prompt"]
    assert "ground_truth" not in p and "target_stratum" not in p and "baseline_accuracy" not in p


def test_condition_structure():
    choices = ["a", "b"]
    b00 = build_prompt("arn", "Story.", choices, "B00")
    c01 = build_prompt("arn", "Story.", choices, "C01")
    nlp = build_prompt("arn", "Story.", choices, "NLP", "question_only", "- CAUSE ...")
    assert "Before answering" not in b00 and "Before answering" in c01 and "Before answering" in nlp
    assert "Additional linguistic annotations" in nlp and "Additional linguistic annotations" not in c01
    for p in (b00, c01, nlp):
        assert p.rstrip().endswith("Answer: <letter>")
        assert "A) a" in p and "B) b" in p


def test_parse_answer_matches_legacy_runner():
    os.environ.setdefault("VERCEL_AI_API_KEY", "test-dummy")
    os.environ.setdefault("OPENAI_API_KEY", "test-dummy")
    import runner
    cases = ["Answer: A", "**Answer:** B\nbecause", "answer is (C)", "Answer: because", "D) is right",
             "<think>Answer: A</think>Answer: B", "nothing here", "The answer: e"]
    for c in cases:
        for letters in ("AB", "ABCD", "ABCDE"):
            assert parse_answer(c, letters) == runner.parse_answer(c, letters)


def test_no_guidance_variant(store):
    """Dxx-ng = B00 + annotation bölümü: rehber cümle yok, annotation temel yöntemle aynı, önbellek paylaşılır."""
    from lab.prompts import GUIDANCE
    q = store.questions(dataset="arn")[0]
    enr = Enricher(store)
    for base in ("D04", "D05", "D07-rb"):
        full = enr.build(q, base)
        ng = enr.build(q, base + "-ng")
        b00 = enr.build(q, "B00")["prompt"]
        assert GUIDANCE in full["prompt"] and GUIDANCE not in ng["prompt"]
        assert ng["prompt"] == full["prompt"].replace(GUIDANCE + "\n\n", "")
        assert ng["outputs"]["question"] == full["outputs"]["question"]
        assert ng["method_id"] == base + "-ng" and ng["prompt_hash"] != full["prompt_hash"]
        # B00'dan tek fark annotation bölümü
        head = b00.rsplit("Respond with only", 1)[0]
        assert ng["prompt"].startswith(head)


@pytest.mark.parametrize("mid", ["D12", "D16", "CDPE_V1_MINIMAL", "CDPE_V1_SEMANTIC", "CDPE_V1_EXTENDED"])
def test_no_answer_leakage_pairwise(store, monkeypatch, mid):
    """D12/D16/CDPE hikâye + seçenekleri alır; altın, meta veya choice_classes hiçbir zaman gitmez."""
    seen = []
    m = registry.get(mid)
    orig = type(m).enrich_pair

    def spy(self, text, choices, config=None):
        seen.append((text, tuple(choices)))
        return orig(self, text, choices, config)
    monkeypatch.setattr(type(m), "enrich_pair", spy)
    params = list(inspect.signature(orig).parameters)
    assert params == ["self", "text", "choices", "config"]
    q = store.questions(dataset="morables")[0]
    Enricher(None).build(q, mid)
    assert seen == [(q["input"], tuple(q["choices"]))]
    q2 = dict(q, correct_letter="E", meta={"choice_classes": ["x"] * 5})
    assert Enricher(None).build(q, mid)["prompt"] == Enricher(None).build(q2, mid)["prompt"]
