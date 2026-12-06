"""
Ortak NLP arayüzü.

Her yöntem PromptEnrichmentMethod'dan türer ve yalnızca `_annotate(doc, config)`
ile `_render(annotations, config)` uygular. enrich() ortak çıktı sözlüğünü üretir:

{
  "method_id", "method_version", "original_text", "annotations": [...],
  "annotation_block": "...",   # prompt'taki 'Additional linguistic annotations' bölümü
  "enriched_text": "...",      # orijinal metin + annotation (inceleme/raporlama için)
  "processing_time_ms", "original_token_count", "enriched_token_count", "warnings": [...]
}

Kurallar:
  * Orijinal metin asla değiştirilmez; annotation'lar ayrı bir blokta verilir.
  * Doğru cevap bilgisi yöntemlere hiç verilmez: enrich() yalnızca metin ve config alır.
  * Deterministik: aynı metin + yöntem sürümü + config + spaCy modeli → aynı çıktı.
"""
import functools
import time

from ..common import approx_tokens, sha256

SPACY_MODEL = "en_core_web_sm"


@functools.lru_cache(maxsize=1)
def get_nlp():
    import spacy
    return spacy.load(SPACY_MODEL)


def nlp_model_id() -> str:
    nlp = get_nlp()
    return f"{nlp.meta.get('lang')}_{nlp.meta.get('name')}-{nlp.meta.get('version')}"


@functools.lru_cache(maxsize=4096)
def parse(text: str):
    return get_nlp()(text)


# ── span yardımcıları ─────────────────────────────────────────────────────────
PUNCT_EDGE = {"PUNCT", "CCONJ", "SPACE"}


def tokens_span(tokens, max_tokens: int = None) -> dict:
    """
    Token kümesinden (sıralı) metin parçası üretir. Kenardaki noktalama/bağlaç kırpılır.
    Dönüş: {"text", "start", "end"} — start/end orijinal metindeki karakter ofsetleri.
    Küme kesintiliyse text, aradaki tokenlar çıkarılmış olarak birleştirilir (start/end kapsar).
    """
    toks = sorted(set(tokens), key=lambda t: t.i)
    while toks and toks[0].pos_ in PUNCT_EDGE:
        toks.pop(0)
    while toks and toks[-1].pos_ in PUNCT_EDGE:
        toks.pop()
    if not toks:
        return None
    truncated = False
    if max_tokens and len(toks) > max_tokens:
        toks = toks[:max_tokens]
        truncated = True
    parts = []
    for i, t in enumerate(toks):
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        ws = t.whitespace_ if (nxt is not None and nxt.i == t.i + 1) else (" " if nxt is not None else "")
        parts.append(t.text + ws)
    text = "".join(parts).strip() + ("…" if truncated else "")
    return {"text": text, "start": toks[0].idx, "end": toks[-1].idx + len(toks[-1].text)}


def token_ref(t) -> dict:
    return {"text": t.text, "start": t.idx, "end": t.idx + len(t.text)}


def compact_phrase(head, max_tokens: int = 8) -> dict:
    """Bir argüman başı için kısa ifade: subtree ≤ max_tokens ise subtree, değilse noun chunk / baş."""
    sub = list(head.subtree)
    if len(sub) <= max_tokens:
        return tokens_span(sub)
    if head.pos_ in ("VERB", "AUX"):                 # yan cümle: kısaltılmış subtree
        return tokens_span(sub, max_tokens)
    for chunk in head.doc.noun_chunks:
        if chunk.root == head:
            return tokens_span(list(chunk))
    left = [t for t in head.lefts if t.dep_ in ("det", "amod", "compound", "poss", "nummod")]
    return tokens_span(left + [head])


NEGATION_WORDS = {"not", "n't", "never", "no", "nobody", "nothing", "neither", "nor", "none", "without"}


def _governing_verb(t):
    """Token'ı yöneten en yakın fiil/yardımcı fiil; yoksa cümle kökü."""
    cur = t
    while cur.head.i != cur.i:
        cur = cur.head
        if cur.pos_ in ("VERB", "AUX"):
            return cur
    return cur


def negations(doc) -> list:
    """
    Açık olumsuzluk işaretleri ve kapsadıkları yüklem.
      * neg bağımlılığı (not, n't, never)      → başı
      * never (advmod)                          → başı
      * no/nothing/nobody/none (det/özne/nesne) → yöneten fiil
      * without (prep)                          → nesnesi (pobj)
    """
    out = []
    for t in doc:
        low = t.lower_
        pred = None
        if t.dep_ == "neg" or (low == "never" and t.dep_ == "advmod"):
            pred = t.head
        elif low in ("no", "nothing", "nobody", "none", "neither", "nor") and t.dep_ in (
                "det", "nsubj", "nsubjpass", "dobj", "pobj", "attr", "preconj", "cc"):
            pred = _governing_verb(t)
        elif low == "without" and t.dep_ == "prep":
            objs = [c for c in t.children if c.dep_ in ("pobj", "pcomp")]
            pred = objs[0] if objs else t.head
        if pred is not None:
            out.append({"cue": token_ref(t), "predicate": token_ref(pred), "sent": _sent_index(t)})
    return out


def _sent_index(t) -> int:
    for i, s in enumerate(t.doc.sents):
        if s.start <= t.i < s.end:
            return i
    return -1


def sent_index(t) -> int:
    return _sent_index(t)


# ── yöntem tabanı ─────────────────────────────────────────────────────────────
class PromptEnrichmentMethod:
    method_id: str = ""
    version: str = "1.0.0"
    name: str = ""
    description: str = ""
    is_control: bool = False
    default_config: dict = {}

    def config(self, overrides: dict = None) -> dict:
        cfg = dict(self.default_config)
        cfg.update(overrides or {})
        return cfg

    def cache_key(self, text: str, config: dict = None) -> str:
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), text)

    def nlp_id(self) -> str:
        """Önbellek kaydındaki NLP modeli kimliği (spaCy kullanmayan yöntemler kendi kimliğini verir, ör. CDPE)."""
        return nlp_model_id()

    def enrich(self, text: str, config: dict = None) -> dict:
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings = []
        annotations = []
        block = ""
        try:
            doc = parse(text)
            annotations = self._annotate(doc, cfg, warnings)
            block = self._render(annotations, cfg)
        except Exception as e:  # NLP hatası prompt üretimini durdurmaz; raporlanır
            warnings.append(f"nlp_error: {type(e).__name__}: {e}")
            annotations, block = [], ""
        ms = (time.perf_counter() - t0) * 1000
        enriched = text if not block else f"{text}\n\n[Annotations]\n{block}"
        if not annotations and not self.is_control:
            warnings.append("empty_annotation")
        return {
            "method_id": self.method_id,
            "method_version": self.version,
            "original_text": text,
            "annotations": annotations,
            "annotation_block": block,
            "enriched_text": enriched,
            "processing_time_ms": round(ms, 2),
            "original_token_count": approx_tokens(text),
            "enriched_token_count": approx_tokens(enriched),
            "warnings": warnings,
        }

    # alt sınıflar uygular
    def _annotate(self, doc, cfg: dict, warnings: list) -> list:
        raise NotImplementedError

    def _render(self, annotations: list, cfg: dict) -> str:
        raise NotImplementedError
