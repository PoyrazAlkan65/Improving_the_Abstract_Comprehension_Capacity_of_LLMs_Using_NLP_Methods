"""
ARN (Analogical Reasoning on Narratives) değerlendirmesi.

Seçilmiş 100 ARN sorusunu (arn_selected_100.json) soru soru, 3 prompt türünde
(original / ner / nerw2v) ve 6 modelde çalıştırır; cevapları model_responses
tablosuna dataset='arn' ve run_tag ile yazar. Yarıda kalırsa kaldığı yerden
devam eder (o run_tag'de DB'de olanı atlar).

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
import argparse
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from string import Template

from db import (seed_arn_questions, enrich_choices, save_response, is_done,
                accuracy_summary, PROMPT_TYPES)
from evaluate import ask_model, setup_logging, log

QUESTIONS_FILE = "arn_selected_100.json"
DATASET = "arn"
RUN_TAGS = {
    "question": "arn_v1_2026-12-02",          # sorgu hikâyesi zenginleştirildi
    "choices":  "arn_v2_choices_2026-12-02",  # seçenekler zenginleştirildi
}
DEFAULT_ENRICH = "choices"

RATE_PER_SEC = 2.0            # en fazla saniyede 2 istek başlatılır
MAX_WORKERS  = 48             # aynı anda açık istek; ort. ~20 sn gecikmede 2/sn için ≥40 gerekir
PAUSE_STEPS  = (60, 300, 600) # erişim hatasında tüm isteklerin ortak duraklaması (sn)

# Gateway sağlayıcı yönlendirmesi: Bedrock, Meta Llama'yı sunucunun bölgesinden
# reddediyor ("not allowed from unsupported countries") → yalnızca DeepInfra.
PROVIDER_OPTIONS = {
    "meta/llama-4-scout": {"providerOptions": {"gateway": {"only": ["deepinfra"]}}},
}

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


class RateLimiter:
    """
    Thread-safe hız sınırlayıcı: istek BAŞLATMALARI arasında en az 1/rate saniye.
    pause(sn) çağrısı tüm işçileri birlikte durdurur (429 / erişim hatası).
    """
    def __init__(self, rate_per_sec: float):
        self.interval = 1.0 / rate_per_sec
        self.lock = threading.Lock()
        self.next_slot = time.monotonic()

    def acquire(self) -> None:
        with self.lock:
            now = time.monotonic()
            slot = max(now, self.next_slot)
            self.next_slot = slot + self.interval
        wait = slot - time.monotonic()
        if wait > 0:
            time.sleep(wait)

    def pause(self, seconds: float) -> None:
        with self.lock:
            self.next_slot = max(self.next_slot, time.monotonic() + seconds)


class BudgetExhausted(Exception):
    pass


def ask_rate_limited(model: str, prompt: str, limiter: RateLimiter, stop: threading.Event) -> dict:
    """Erişim hatalarında (429/5xx/bağlantı) ortak duraklama ile yeniden dener; 402'de durur."""
    attempt = 0
    while not stop.is_set():
        limiter.acquire()
        if stop.is_set():
            break
        result = ask_model(model, prompt, PROVIDER_OPTIONS.get(model))
        if result["success"]:
            return result
        err = result.get("error", "")
        if "Error code: 402" in err or "quota_for_entity_exceeded" in err:
            raise BudgetExhausted(err)
        if not result["access_error"]:
            return result                       # içerik/model hatası: kaydedilir
        attempt += 1
        wait = PAUSE_STEPS[min(attempt, len(PAUSE_STEPS)) - 1]
        log.warning(f"Erişim hatası ({model}, deneme {attempt}): {err[:160]} → tüm istekler {wait}s duraklatılıyor")
        limiter.pause(wait)
    return {"success": False, "content": "", "error": "durduruldu", "access_error": True}


def build_variants(enrich: str, text, text_ner, text_nerw2v, choices, choices_ner, choices_nerw2v) -> dict:
    """prompt_type → (sorgu metni, seçenekler)"""
    if enrich == "choices":
        return {"original": (text, choices), "ner": (text, choices_ner), "nerw2v": (text, choices_nerw2v)}
    return {"original": (text, choices), "ner": (text_ner, choices), "nerw2v": (text_nerw2v, choices)}


def evaluate_arn(models: list, limit: int = None, rate: float = RATE_PER_SEC,
                 workers: int = MAX_WORKERS, enrich: str = DEFAULT_ENRICH) -> None:
    run_tag = RUN_TAGS[enrich]
    seed_arn_questions(QUESTIONS_FILE, RUN_TAGS["question"])
    if enrich == "choices":
        enrich_choices(DATASET)

    from db import get_conn
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT question_id, input, input_ner, input_nerw2v, choice_a, choice_b,
                   choices_ner, choices_nerw2v, correct_letter
              FROM questions WHERE dataset = %s ORDER BY question_id
        """, (DATASET,))
        questions = cur.fetchall()
    if limit:
        questions = questions[:limit]

    # Görev listesi: soru soru, prompt türü, model sırasıyla; DB'de olanlar atlanır
    tasks, skipped = [], 0
    for qid, text, text_ner, text_nerw2v, choice_a, choice_b, ch_ner, ch_nerw2v, correct_letter in questions:
        variants = build_variants(enrich, text, text_ner, text_nerw2v, [choice_a, choice_b], ch_ner, ch_nerw2v)
        for prompt_type in PROMPT_TYPES:
            q_text, q_choices = variants[prompt_type]
            prompt = build_prompt(q_text, q_choices)
            for model in models:
                if is_done(qid, model, prompt_type, run_tag):
                    skipped += 1
                    continue
                tasks.append((qid, prompt_type, model, prompt, correct_letter.strip()))

    total = len(tasks)
    log.info(f"ARN değerlendirmesi: {len(questions)} soru × {len(PROMPT_TYPES)} prompt × {len(models)} model | "
             f"DB'de mevcut {skipped}, yapılacak {total} | hız ≤{rate}/sn, eşzamanlı ≤{workers} | "
             f"zenginleştirme={enrich} run_tag={run_tag}")
    if not total:
        accuracy_summary(DATASET, run_tag)
        return

    limiter = RateLimiter(rate)
    stop = threading.Event()
    counter = {"done": 0}
    counter_lock = threading.Lock()
    run_start = time.monotonic()

    def run_task(task):
        qid, prompt_type, model, prompt, correct_letter = task
        t0 = time.monotonic()
        result = ask_rate_limited(model, prompt, limiter, stop)
        if stop.is_set() and not result["success"]:
            return
        predicted = parse_answer_ab(result["content"]) if result["success"] else "?"
        is_correct = predicted == correct_letter
        if not result["success"]:
            log.warning(f"Model hatası (erişim değil) {model}: {result.get('error', '')[:200]}")
        save_response(
            question_id=qid, model=model, prompt_type=prompt_type,
            predicted=predicted, is_correct=is_correct,
            response=result["content"], error=result.get("error", ""),
            dataset=DATASET, run_tag=run_tag,
            enrich_target=enrich, prompt_text=prompt,
        )
        with counter_lock:
            counter["done"] += 1
            n = counter["done"]
        el = time.monotonic() - run_start
        log.info(f"[{n}/{total}] ARN-{qid - 100000:04d} | {prompt_type:<8} | {model} → tahmin={predicted} "
                 f"doğru={correct_letter} {'✓' if is_correct else '✗'} | süre={time.monotonic() - t0:.1f}s | "
                 f"toplam={el / 60:.1f}dk | hız={n / el * 60:.0f}/dk")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(run_task, t) for t in tasks]
        try:
            for f in as_completed(futures):
                f.result()
        except BudgetExhausted as e:
            stop.set()
            log.error(f"Bütçe/kredi tükendi (402), çalıştırma durduruluyor: {e}")
            for f in futures:
                f.cancel()

    log.info("=" * 62)
    log.info("ARN SONUÇLARI")
    log.info("=" * 62)
    accuracy_summary(DATASET, run_tag)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None, help="İlk N soru (test için)")
    ap.add_argument("--models", nargs="+", default=MODELS)
    ap.add_argument("--rate", type=float, default=RATE_PER_SEC, help="Saniyede en fazla istek")
    ap.add_argument("--workers", type=int, default=MAX_WORKERS, help="Eşzamanlı istek sayısı")
    ap.add_argument("--enrich", choices=sorted(RUN_TAGS), default=DEFAULT_ENRICH,
                    help="NER/W2V neye uygulansın: choices (seçenekler) | question (sorgu metni)")
    args = ap.parse_args()

    setup_logging("logs/evaluate_arn.log")
    evaluate_arn(args.models, args.limit, args.rate, args.workers, args.enrich)
