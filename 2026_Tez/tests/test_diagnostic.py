"""Faz D (teşhis): X01 düşünce zinciri koşulu, zor soru seçimi, son 'Answer:' ayrıştırması."""
from lab.common import classify_answer, parse_final_answer
from lab.pipeline import plan, run
from lab.prompts import build_prompt
from lab.provider import MockProvider

COT = ("1. Core message: greed loses what it has.\n"
       "2. Option analysis:\nA) shares the topic only.\nB) Answer is not B, it is about pride.\n"
       "C) matches the lesson.\n3. Decision: C beats A.\nAnswer: C")


def test_final_answer_uses_last_line():
    assert parse_final_answer(COT, "ABCDE") == "C"
    assert classify_answer(COT, "ABCDE", final=True) == ("C", "ok")
    assert parse_final_answer("**Answer:** D", "ABCD") == "D"
    assert parse_final_answer("no letter here", "AB") == "?"


def test_cot_prompt_keeps_text_and_asks_sections():
    p = build_prompt("arn", "Query text.", ["first", "second"], "COT")
    assert '"""\nQuery text.\n"""' in p
    assert "Core message" in p and "Option analysis" in p and "Decision" in p
    assert p.rstrip().endswith("Answer: <letter>")
    assert "Respond with only the letter" not in p


def test_phase_d_selects_only_hard_questions(store, cfg):
    cfg["strong_models"] = ["free/model", "paid/model"]
    p = plan(store, cfg, "D")
    # conftest: benchmark başına acc ≤ 0.20 olan 4 soru (0.2, 0.1, 0.05, 0.0)
    assert p["conditions"] == ["X01"]
    assert p["planned_requests"] == 4 * 4 * 2
    mock = MockProvider(lambda m, pr: COT)
    out = run(store, cfg, p["experiment_id"], mock)
    assert out["status"] == "completed" and mock.calls == 32
    rows = store.results(experiment_id=p["experiment_id"])
    assert all(r["predicted"] in ("C", "?") for r in rows)
    assert {r["predicted"] for r in rows if r["dataset"] == "arn"} == {"?"}     # ARN'de C yok


def test_bare_letter_answer_is_parsed():
    from lab.common import parse_answer
    for txt in ("A", " C\n", "**B**", "(D)", "E."):
        assert classify_answer(txt, "ABCDE") == (txt.strip(" \n*().")[0], "ok")
    assert parse_answer("F", "ABCDE") == "?"            # geçersiz harf
    assert parse_answer("A lesson about pride", "ABCDE") == "?"   # cümle başı 'A' cevap değil
    assert parse_answer("C", "AB") == "?"               # ARN: yalnız A/B
