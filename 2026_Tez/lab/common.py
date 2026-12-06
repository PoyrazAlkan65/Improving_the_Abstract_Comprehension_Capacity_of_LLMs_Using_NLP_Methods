"""
Ortak yardımcılar: hash, token sayımı, veri seti tanımları, cevap ayrıştırma.

parse_answer, runner.parse_answer ile birebir aynı mantıktır. runner'ı import etmek
evaluate.py üzerinden OpenAI istemcisini (API anahtarı ister) yüklediği için burada
kopyalandı; eşdeğerlik tests/test_common.py içinde doğrulanır.
"""
import hashlib
import json
import re

DATASETS = {
    # dataset: (harfler, etiket öneki, question_id ofseti)
    "bigbench_abstract_narrative": ("ABCDE", "BB", 0),
    "arn": ("AB", "ARN", 100000),
    "morables": ("ABCDE", "MOR", 200000),
    "analobench": ("ABCD", "ANB", 300000),
}
DATASET_ORDER = ["bigbench_abstract_narrative", "arn", "morables", "analobench"]


def letters_for(dataset: str) -> str:
    return DATASETS[dataset][0]


def label(dataset: str, qid: int) -> str:
    _, prefix, off = DATASETS[dataset]
    return f"{prefix}-{qid - off:04d}" if off else f"{prefix}-{qid:03d}"


def sha256(*parts) -> str:
    h = hashlib.sha256()
    for p in parts:
        if not isinstance(p, str):
            p = json.dumps(p, sort_keys=True, ensure_ascii=False, default=str)
        h.update(p.encode("utf-8"))
        h.update(b"\x1f")
    return h.hexdigest()


_TOKEN_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)


def approx_tokens(text: str) -> int:
    """
    Sağlayıcıdan bağımsız yaklaşık token sayısı (kelime + noktalama parçaları × 1.3).
    Yalnızca ön tahmin ve göreli karşılaştırma içindir; gerçek değerler API usage'dan alınır.
    """
    if not text:
        return 0
    return int(round(len(_TOKEN_RE.findall(text)) * 1.3))


def parse_answer(text: str, letters: str) -> str:
    """runner.parse_answer ile aynı (+ yalnız-harf cevabı): büyük harf, ardından harf gelmemeli; bulunamazsa '?'."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    L = f"[{letters}]"
    patterns = [
        rf"(?i:answer)(?:\s+(?i:is))?[\s\*:_\-]*\[?\(?\**({L})(?![A-Za-z])",
        rf"(?:^|\n)\s*\**\(?({L})[)\.:]",
        # 2026-12-06: cevabın tamamı yalnız harf ("A", "**A**", "(A)") — Opus-4.5 yalnız-cevap modunda
        # 'Answer:' önekini bazen atlıyor. runner.parse_answer'dan tek fark; önceden '?' olanlar dışında etkisiz.
        rf"^\s*\**\(?({L})\)?\**\.?\s*$",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            return m.group(1)
    return "?"


def parse_final_answer(text: str, letters: str) -> str:
    """Düşünce zinciri cevapları için: SON 'Answer: X' eşleşmesi (gerekçedeki 'A)' satırları yanıltmasın)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    hits = re.findall(rf"(?i:answer)\s*[\*:_\-]+\s*\**\[?\(?({'[' + letters + ']'})(?![A-Za-z])", text)
    return hits[-1] if hits else "?"


_REFUSAL_RE = re.compile(
    r"\b(I can(?:no|')t|I am unable|I'm unable|I won't|cannot (?:determine|answer)|"
    r"none of the (?:options|candidates)|neither)\b", re.I)


def classify_answer(content: str, letters: str, finish_reason: str = None, final: bool = False) -> tuple:
    """(predicted, error_kind). error_kind: ok | refusal | parse_error | length.
    final=True: düşünce zinciri cevabı, son 'Answer:' satırı esas alınır."""
    pred = parse_final_answer(content, letters) if final else parse_answer(content, letters)
    if pred != "?":
        return pred, "ok"
    if finish_reason == "length" and not (content or "").strip():
        return "?", "length"
    if _REFUSAL_RE.search(content or ""):
        return "?", "refusal"
    return "?", "parse_error"
