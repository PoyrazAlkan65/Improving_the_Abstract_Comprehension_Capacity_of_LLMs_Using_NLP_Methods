"""
AnaloBench (T1, Subset-S10) değerlendirmesi.

Seçilmiş 100 soruyu (analobench_selected_100.json; select_analobench.py)
3 prompt türünde ve 6 modelde çalıştırır; dataset='analobench'. Altyapı: runner.py.
Prompt, ARN şablonunun 4 adaylı halidir; hikâyenin özü (gist) modele gösterilmez.

Zenginleştirme hedefi (--enrich):
  choices  (v1) → sorgu hikâyesi düz, A–D aday hikâyeler NER / NER+W2V
  question (v2) → sorgu hikâyesi NER / NER+W2V, adaylar düz

Kullanım:
  python evaluate_analobench.py --enrich choices
  python evaluate_analobench.py --enrich question
  python evaluate_analobench.py --limit 1      # test
"""
from string import Template

from runner import DatasetConfig, run_cli

ANALOBENCH_PROMPT = Template("""
### 🧠 Analogical Reasoning on Stories Test

Below is a query story followed by four candidate stories.
Exactly one of the candidates is analogous to the query story:
it conveys the same underlying message or lesson,
even though its surface details (characters, setting, events) may differ.
Please read all stories carefully and choose the candidate
that is analogous to the query story.
When providing your answer,
first indicate the correct choice (e.g., "Answer: A") and then explain
why you chose this answer.

---

#### 📜 Query Story
**"$question"**

---

#### ❓ Question
Which of the following candidate stories
is analogous to the query story?

A) $choice_a

B) $choice_b

C) $choice_c

D) $choice_d

---

#### ✅ Answer Format:
**Answer:** [A/B/C/D]
**Justification:** [Explain why the chosen option is correct in 2-3 sentences.]
""")


def build_prompt(question: str, choices: list) -> str:
    assert len(choices) == 4, f"AnaloBench T1 4 seçenek bekler, gelen: {len(choices)}"
    return ANALOBENCH_PROMPT.substitute(
        question=question, **{f"choice_{l}": c for l, c in zip("abcd", choices)},
    )


CONFIG = DatasetConfig(
    dataset="analobench",
    questions_file="analobench_selected_100.json",
    run_tags={
        "choices":  "analobench_v1_choices_2026-12-02",   # v1: adaylar zenginleştirildi
        "question": "analobench_v2_question_2026-12-02",  # v2: sorgu hikâyesi zenginleştirildi
    },
    default_enrich="choices",
    build_prompt=build_prompt,
    letters="ABCD",
    label=lambda qid: f"ANB-{qid - 300000:04d}",
)


if __name__ == "__main__":
    run_cli(CONFIG, "logs/evaluate_analobench.log")
