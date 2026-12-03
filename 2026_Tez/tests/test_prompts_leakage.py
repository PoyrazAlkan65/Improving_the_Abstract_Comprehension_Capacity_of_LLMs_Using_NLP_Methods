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
