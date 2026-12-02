"""
MORABLES (Moral Fables) değerlendirmesi.

Seçilmiş 100 MORABLES MCQA sorusunu (morables_selected_100.json; select_morables.py)
soru soru, 3 prompt türünde (original / ner / nerw2v) ve 6 modelde çalıştırır;
cevapları model_responses tablosuna dataset='morables' ve run_tag ile yazar.
Yarıda kalırsa kaldığı yerden devam eder. Altyapı: runner.py.

Prompt, BIG-bench Abstract Narrative şablonunun (evaluate.py) yapısını korur:
fabl + 5 ders seçeneği (A–E). Hikâye başlığı ve seçenek türleri modele gösterilmez.

Zenginleştirme hedefi (--enrich):
  choices  (varsayılan) → fabl düz, A–E ders seçenekleri NER / NER+W2V
  question              → fabl NER / NER+W2V, seçenekler düz

Kullanım:
  python evaluate_morables.py              # tam çalıştırma
  python evaluate_morables.py --limit 1    # ilk 1 soru (test)
"""
from string import Template

from runner import DatasetConfig, run_cli

MORABLES_PROMPT = Template("""
### 🧠 Fable Moral Understanding Test

Below is a fable.
Please read it carefully and then choose the option from
the five multiple-choice answers
that best represents the moral (underlying lesson) of the fable.
When providing your answer,
first indicate the correct choice (e.g., "Answer: B") and then explain
why you chose this answer.

---

#### 📜 Fable
**"$question"**

---

#### ❓ Question
Which of the following morals
best represents the lesson of this fable?

A) $choice_a
B) $choice_b
C) $choice_c
D) $choice_d
E) $choice_e

---

#### ✅ Answer Format:
**Answer:** [A/B/C/D/E]
**Justification:** [Explain why the chosen option is correct in 2-3 sentences.]
""")


def build_prompt(question: str, choices: list) -> str:
    assert len(choices) == 5, f"MORABLES 5 seçenek bekler, gelen: {len(choices)}"
    return MORABLES_PROMPT.substitute(
        question=question,
        **{f"choice_{l}": c for l, c in zip("abcde", choices)},
    )


CONFIG = DatasetConfig(
    dataset="morables",
    questions_file="morables_selected_100.json",
    run_tags={
        "question": "morables_v1q_2026-12-02",          # fabl zenginleştirildi
        "choices":  "morables_v2_choices_2026-12-02",   # seçenekler zenginleştirildi
    },
    build_prompt=build_prompt,
    letters="ABCDE",
    label=lambda qid: f"MOR-{qid - 200000:04d}",
)


if __name__ == "__main__":
    run_cli(CONFIG, "logs/evaluate_morables.log")
