"""
ARN (Analogical Reasoning on Narratives) değerlendirmesi.

Seçilmiş 100 ARN sorusunu (arn_selected_100.json) soru soru, 3 prompt türünde
(original / ner / nerw2v) ve 6 modelde çalıştırır; cevapları model_responses
tablosuna dataset='arn' ve run_tag ile yazar. Yarıda kalırsa kaldığı yerden
devam eder (o run_tag'de DB'de olanı atlar). Altyapı: runner.py.

Zenginleştirme hedefi (--enrich):
  choices  (varsayılan, v2) → sorgu hikâyesi düz, A/B seçenekleri NER / NER+W2V
  question (v1)             → sorgu hikâyesi NER / NER+W2V, seçenekler düz
Her hedef ayrı run_tag ile saklanır; biri diğerinin üstüne yazmaz.

Kullanım:
  python evaluate_arn.py                 # tam çalıştırma (seçenek zenginleştirme)
  python evaluate_arn.py --enrich question   # v1 düzeni
  python evaluate_arn.py --limit 1       # ilk 1 soru (test)
  python evaluate_arn.py --models openai/gpt-5.2
  python evaluate_arn.py --rate 2 --workers 48   # varsayılan: ≤2 istek/sn, 48 eşzamanlı
"""
from string import Template

from runner import DatasetConfig, parse_answer, run_cli

ARN_PROMPT = Template("""
### 🧠 Analogical Reasoning on Narratives Test

Below is a query narrative followed by two candidate narratives.
Exactly one of the candidates is analogous to the query narrative:
it conveys the same underlying message or lesson,
even though its surface details (characters, setting, events) may differ.
Please read all narratives carefully and choose the candidate
that is analogous to the query narrative.
When providing your answer,
first indicate the correct choice (e.g., "Answer: A") and then explain
why you chose this answer.

---

#### 📜 Query Narrative
**"$question"**

---

#### ❓ Question
Which of the following candidate narratives
is analogous to the query narrative?

A) $choice_a

B) $choice_b

---

#### ✅ Answer Format:
**Answer:** [A/B]
**Justification:** [Explain why the chosen option is correct in 2-3 sentences.]
""")


def build_prompt(question: str, choices: list) -> str:
    return ARN_PROMPT.substitute(question=question, choice_a=choices[0], choice_b=choices[1])


def parse_answer_ab(text: str) -> str:
    return parse_answer(text, "AB")


CONFIG = DatasetConfig(
    dataset="arn",
    questions_file="arn_selected_100.json",
    run_tags={
        "question": "arn_v1_2026-12-02",          # sorgu hikâyesi zenginleştirildi
        "choices":  "arn_v2_choices_2026-12-02",  # seçenekler zenginleştirildi
    },
    build_prompt=build_prompt,
    letters="AB",
    label=lambda qid: f"ARN-{qid - 100000:04d}",
)


if __name__ == "__main__":
    run_cli(CONFIG, "logs/evaluate_arn.log")
