"""
ARN (Analogical Reasoning on Narratives) değerlendirmesi.

Seçilmiş 100 ARN sorusunu (arn_selected_100.json) soru soru, 3 prompt türünde
(original / ner / nerw2v) ve 6 modelde çalıştırır; cevapları model_responses
tablosuna dataset='arn' ve run_tag ile yazar. Yarıda kalırsa kaldığı yerden
devam eder (DB'de olanı atlar).

Kullanım:
  python evaluate_arn.py                 # tam çalıştırma
  python evaluate_arn.py --limit 1       # ilk 1 soru (test)
  python evaluate_arn.py --models openai/gpt-5.2
"""
import argparse
import re
import time
from string import Template

from db import seed_arn_questions, save_response, is_done, accuracy_summary, PROMPT_TYPES
from evaluate import ask_with_backoff, setup_logging, log, RATE_NORMAL

QUESTIONS_FILE = "arn_selected_100.json"
DATASET = "arn"
RUN_TAG = "arn_v1_2026-12-02"

# Önceki çalıştırmanın (BIG-bench, 2026-04) modelleri; gateway'de değişenler:
#   anthropic/claude-opus-4-5 → anthropic/claude-opus-4.5 (aynı model, yeni ad)
#   meta-llama/llama-4-scout  → meta/llama-4-scout        (aynı model, yeni ad)
#   xai/grok-3                → spacexai/grok-4.7         (grok-3 gateway'den kaldırıldı)
MODELS = [
    "openai/gpt-5.2",
    "anthropic/claude-opus-4.5",
    "google/gemini-2.5-pro",
    "meta/llama-4-scout",
    "spacexai/grok-4.7",
    "deepseek/deepseek-r1",
]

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
    """
    Cevaptan A/B harfini çıkarır. Harf büyük olmak zorunda ve ardından harf
    gelmemeli ("Answer: because" → B sayılmasın).
    """
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)  # DeepSeek-R1 düşünce bloğu
    patterns = [
        r"(?i:answer)(?:\s+(?i:is))?[\s\*:_\-]*\[?\(?\**([AB])(?![A-Za-z])",
        r"(?:^|\n)\s*\**\(?([AB])[)\.:]",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            return m.group(1)
    return "?"


def evaluate_arn(models: list, limit: int = None) -> None:
    seed_arn_questions(QUESTIONS_FILE, RUN_TAG)

    from db import get_conn
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT question_id, input, input_ner, input_nerw2v, choice_a, choice_b, correct_letter
              FROM questions WHERE dataset = %s ORDER BY question_id
        """, (DATASET,))
        questions = cur.fetchall()
    if limit:
        questions = questions[:limit]

    total = len(questions) * len(models) * len(PROMPT_TYPES)
    done = 0
    delay_state = {"delay": RATE_NORMAL, "fail_count": 0}
    run_start = time.monotonic()
    log.info(f"ARN değerlendirmesi: {len(questions)} soru × {len(PROMPT_TYPES)} prompt × {len(models)} model = {total} sorgu | run_tag={RUN_TAG}")

    for qid, text, text_ner, text_nerw2v, choice_a, choice_b, correct_letter in questions:
        variants = {"original": text, "ner": text_ner, "nerw2v": text_nerw2v}

        for prompt_type in PROMPT_TYPES:
            prompt = build_prompt(variants[prompt_type], [choice_a, choice_b])

            for model in models:
                done += 1
                tag = f"[{done}/{total}] ARN-{qid - 100000:04d} | {prompt_type:<8} | {model}"

                if is_done(qid, model, prompt_type):
                    log.info(f"{tag} — atlandı (DB'de mevcut)")
                    continue

                log.info(f"{tag} | gecikme={delay_state['delay']:.0f}s")
                t0 = time.monotonic()
                while True:
                    result = ask_with_backoff(model, prompt, delay_state)
                    if result["success"]:
                        if delay_state["fail_count"] > 0:
                            log.info("API erişimi yeniden sağlandı, normal hıza dönülüyor.")
                            delay_state["delay"] = RATE_NORMAL
                            delay_state["fail_count"] = 0
                        break
                    if result["access_error"]:
                        log.info("Yeniden deneniyor...")
                        continue
                    log.warning(f"Model hatası (erişim değil): {result.get('error', '')}")
                    break

                predicted = parse_answer_ab(result["content"]) if result["success"] else "?"
                is_correct = predicted == correct_letter.strip()
                elapsed = time.monotonic() - t0
                elapsed_total = time.monotonic() - run_start
                log.info(f"{tag} → tahmin={predicted} doğru={correct_letter} {'✓' if is_correct else '✗'} "
                         f"| süre={elapsed:.1f}s | toplam={elapsed_total / 60:.1f}dk")

                save_response(
                    question_id=qid, model=model, prompt_type=prompt_type,
                    predicted=predicted, is_correct=is_correct,
                    response=result["content"], error=result.get("error", ""),
                    dataset=DATASET, run_tag=RUN_TAG,
                )
                time.sleep(delay_state["delay"])

    log.info("=" * 62)
    log.info("ARN SONUÇLARI")
    log.info("=" * 62)
    accuracy_summary(DATASET)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None, help="İlk N soru (test için)")
    ap.add_argument("--models", nargs="+", default=MODELS)
    args = ap.parse_args()

    setup_logging("logs/evaluate_arn.log")
    evaluate_arn(args.models, args.limit)
