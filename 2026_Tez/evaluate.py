import os
import json
import time
import re
import logging
from string import Template
from openai import OpenAI, RateLimitError, APIConnectionError, APIStatusError, AuthenticationError
from dotenv import load_dotenv
from db import save_response, is_done, accuracy_summary, PROMPT_TYPES

load_dotenv()

log = logging.getLogger("evaluate")


def setup_logging(log_file: str = "evaluate.log") -> None:
    """Konsol + dosya loglamasını açar (import edildiğinde değil, çalıştırılınca)."""
    log_dir = os.path.dirname(log_file)
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )

# ── Modeller (6 farklı firma) ────────────────────────────────────────────────
MODELS = [
    "openai/gpt-5.2",
    "anthropic/claude-opus-4-5",
    "google/gemini-2.5-pro",
    "meta-llama/llama-4-scout",
    "xai/grok-3",
    "deepseek/deepseek-r1",
]

QUESTIONS_FILE = "abstract_understanding_100.json"

# ── Rate limiting ayarları ───────────────────────────────────────────────────
RATE_NORMAL  = 1.0   # saniye — normal (≈60 sorgu/dk)
RATE_REDUCED = 20.0  # saniye — 1. hata sonrası (3 sorgu/dk)
RATE_MINIMAL = 60.0  # saniye — 2. hata sonrası (1 sorgu/dk)

WAIT_FIRST_FAIL  = 5 * 60   # 5 dakika
WAIT_SECOND_FAIL = 10 * 60  # 10 dakika

# ── Vercel AI istemcisi ──────────────────────────────────────────────────────
client = OpenAI(
    api_key=os.getenv("VERCEL_AI_API_KEY"),
    base_url=os.getenv("VERCEL_AI_BASE_URL"),
)

# ── API erişim hatası mı? ────────────────────────────────────────────────────
def is_access_error(exc: Exception) -> bool:
    """Rate limit, bağlantı veya sunucu hatası → True. İçerik hatası → False."""
    if isinstance(exc, (RateLimitError, APIConnectionError, AuthenticationError)):
        return True
    if isinstance(exc, APIStatusError) and exc.status_code in (429, 500, 502, 503, 504):
        return True
    return False


# ── Prompt üreteci ───────────────────────────────────────────────────────────
def question_generate(question, expected_output1, expected_output2,
                       expected_output3, expected_output4, expected_output5):
    abstract_narrative_prompt = """
### 🧠 Abstract Narrative Understanding Test

Below is an abstract narrative.
Please read it carefully and then choose the option from
the four multiple-choice answers
that best represents the underlying meaning of the narrative.
When providing your answer,
first indicate the correct choice (e.g., "Answer: B") and then explain
why you chose this answer.

---

#### 📜 Narrative
**"$question"**

---

#### ❓ Question
Which of the following interpretations
best represents the meaning of this narrative?

A) $expected_output1
B) $expected_output2
C) $expected_output3
D) $expected_output4
E) $expected_output5

---

#### ✅ Answer Format:
**Answer:** [A/B/C/D/E]
**Justification:** [Explain why the chosen option is correct in 2-3 sentences.]
"""
    return Template(abstract_narrative_prompt).substitute(
        question=question,
        expected_output1=expected_output1,
        expected_output2=expected_output2,
        expected_output3=expected_output3,
        expected_output4=expected_output4,
        expected_output5=expected_output5,
    )


# ── Cevaptan harf seç (A/B/C/D/E) ───────────────────────────────────────────
def parse_answer_letter(text: str) -> str:
    patterns = [
        r"\*{0,2}Answer\*{0,2}:?\*{0,2}\s*\**\[?([A-E])\]?\**",
        r"(?:^|\n)\s*([A-E])[)\.]",
    ]
    for pat in patterns:
        match = re.search(pat, text, re.IGNORECASE)
        if match:
            return match.group(1).upper()
    return "?"


# ── Tek sorgu — hata yakalama ile ────────────────────────────────────────────
def ask_model(model: str, prompt: str, extra_body: dict = None) -> dict:
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            extra_body=extra_body,
        )
        content = response.choices[0].message.content or ""
        return {"success": True, "content": content, "access_error": False}
    except Exception as e:
        return {
            "success": False,
            "content": "",
            "error": str(e),
            "access_error": is_access_error(e),
        }


# ── Rate-limit ile güvenli sorgu ─────────────────────────────────────────────
def ask_with_backoff(model: str, prompt: str, delay_state: dict) -> dict:
    """
    delay_state = {"delay": float, "fail_count": int}
    Erişim hatası → delay_state güncellenir, çağıran döngü bekler ve tekrar dener.
    """
    result = ask_model(model, prompt)

    if not result["success"] and result["access_error"]:
        delay_state["fail_count"] += 1
        if delay_state["fail_count"] == 1:
            log.warning("API erişim hatası! 5 dakika bekleniyor, ardından 3 sorgu/dk'ya düşülüyor.")
            time.sleep(WAIT_FIRST_FAIL)
            delay_state["delay"] = RATE_REDUCED
        else:
            log.warning("API hâlâ erişilemiyor! 10 dakika bekleniyor, ardından 1 sorgu/dk'ya düşülüyor.")
            time.sleep(WAIT_SECOND_FAIL)
            delay_state["delay"] = RATE_MINIMAL

    return result


# ── Ana değerlendirme fonksiyonu ─────────────────────────────────────────────
def evaluate(questions_file: str = QUESTIONS_FILE,
             models: list = MODELS,
             limit: int = None) -> None:
    from augment import ner_enrich, nerw2v_enrich

    with open(questions_file, encoding="utf-8") as f:
        data = json.load(f)
    questions = data["questions"]
    if limit:
        questions = questions[:limit]

    total = len(questions) * len(models) * len(PROMPT_TYPES)
    done  = 0

    delay_state = {"delay": RATE_NORMAL, "fail_count": 0}

    for q in questions:
        choices = q["choices"]
        correct_letter = "ABCDE"[choices.index(q["correct_answer"])]

        variants = {
            "original": q["input"],
            "ner":      ner_enrich(q["input"]),
            "nerw2v":   nerw2v_enrich(q["input"]),
        }

        for prompt_type in PROMPT_TYPES:
            prompt = question_generate(
                question=variants[prompt_type],
                expected_output1=choices[0],
                expected_output2=choices[1],
                expected_output3=choices[2],
                expected_output4=choices[3],
                expected_output5=choices[4],
            )

            for model in models:
                done += 1

                if is_done(q["id"], model, prompt_type):
                    log.info(f"[{done}/{total}] Q{q['id']:03d} | {prompt_type:<8} | {model} — atlandı (DB'de mevcut)")
                    continue

                log.info(f"[{done}/{total}] Q{q['id']:03d} | {prompt_type:<8} | {model} | gecikme={delay_state['delay']:.0f}s")

                # Erişim hatası olursa tekrar dene (backoff içinde bekleme yapılır)
                while True:
                    result = ask_with_backoff(model, prompt, delay_state)

                    if result["success"]:
                        # Başarılı yanıt — fail_count sıfırla, delay normale dön
                        if delay_state["fail_count"] > 0:
                            log.info("API erişimi yeniden sağlandı, normal hıza dönülüyor.")
                            delay_state["delay"] = RATE_NORMAL
                            delay_state["fail_count"] = 0
                        break

                    if result["access_error"]:
                        # Backoff bekledi, tekrar dene
                        log.info("Yeniden deneniyor...")
                        continue

                    # Erişim hatası değil (içerik/model hatası) — kaydet ve geç
                    log.warning(f"Model hatası (erişim değil): {result.get('error', '')}")
                    break

                predicted  = parse_answer_letter(result["content"]) if result["success"] else "?"
                is_correct = predicted == correct_letter

                save_response(
                    question_id=q["id"],
                    model=model,
                    prompt_type=prompt_type,
                    predicted=predicted,
                    is_correct=is_correct,
                    response=result["content"],
                    error=result.get("error", ""),
                )

                time.sleep(delay_state["delay"])

    log.info("\n" + "=" * 62)
    log.info("SONUÇLAR")
    log.info("=" * 62)
    accuracy_summary()


if __name__ == "__main__":
    setup_logging()
    evaluate()
