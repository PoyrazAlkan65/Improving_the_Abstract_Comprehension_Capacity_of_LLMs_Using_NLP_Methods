"""
D12 — Surface Overlap Marker (kural tabanlı, hikâye × seçenek).

Faz D bulgusu (literalizm): modeller hikâyede kelimesi/olayı geçen şıkkı seçiyor; MORABLES
yanlışlarını en çok çeken çeldiriciler 'based_on_adjectives' ve 'partial_story' (metinden
kelime taşıyan şıklar). Bu yöntem her seçeneğin hikâyeyle YÜZEYSEL (sözcük) örtüşmesini ölçer
ve en yüksek örtüşmeli seçeneği işaretler; örtüşmenin anlam benzerliği olmadığını not düşer.

Ölçüm (spaCy, deterministik):
  içerik lemmaları = NOUN/PROPN/VERB/ADJ/ADV, stop-word ve noktalama hariç, küçük harf
  overlap = |ortak| / min(|seçenek|, |hikâye|)     (örtüşme katsayısı; kısa ders şıklarında
                                                    = seçeneğin hikâyede geçen kelime oranı)
  ortak özel adlar (PROPN) ayrıca listelenir.
  'highest' işareti: en yüksek skor, ikinciden en az `margin` fazla ve ≥ `min_flag` ise.

Bu yöntem iki metin alır (hikâye + seçenekler). Doğru cevap, meta (ör. choice_classes)
veya model sonuçları verilmez — tests/test_prompts_leakage.py doğrular.
"""
import time

from ..common import approx_tokens
from .base import PromptEnrichmentMethod, nlp_model_id, parse
from ..common import sha256

CONTENT_POS = {"NOUN", "PROPN", "VERB", "ADJ", "ADV"}
GENERIC = {"be", "have", "do", "say", "get", "make", "go", "one", "thing", "way", "time", "people",
           "always", "never", "often", "even", "also", "much", "many", "more", "most", "well", "just"}

NOTE = ("Surface overlap counts shared content words between the {label} and each option. "
        "It reflects shared wording, not shared meaning: the best answer may have low overlap.")


def content_lemmas(doc) -> dict:
    """lemma → ilk görünen yüzey biçimi (deterministik sıra için)."""
    out = {}
    for t in doc:
        if t.pos_ in CONTENT_POS and not t.is_stop and not t.is_punct and t.is_alpha and len(t) > 1:
            lem = t.lemma_.lower()
            if lem in GENERIC:
                continue
            out.setdefault(lem, t.text.lower())
    return out


def proper_names(doc) -> set:
    return {t.text for t in doc if t.pos_ == "PROPN" and t.is_alpha and t.text[:1].isupper()}


class SurfaceOverlapMarker(PromptEnrichmentMethod):
    method_id = "D12"
    version = "1.0.0"
    name = "Surface Overlap Marker"
    description = ("Hikâye × seçenek içerik-kelime örtüşmesi (lemma örtüşme katsayısı), ortak özel adlar ve "
                   "en yüksek yüzeysel örtüşmeli seçeneğin işaretlenmesi; 'örtüşme ≠ anlam' notu.")
    default_config = {"max_shared_words": 6, "margin": 0.15, "min_flag": 0.3, "note": True}
    pairwise = True                 # enrich_pair(text, choices) ile çalışır
    fixed_target = "choices_only"   # annotation seçenek bloklarında gösterilir

    def cache_key(self, text: str, config: dict = None, choices=None) -> str:
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), text, list(choices or []))

    def enrich(self, text: str, config: dict = None) -> dict:
        """Tek metinle anlamsız: boş çıktı + uyarı (registry ortak testleri için şema korunur)."""
        n = approx_tokens(text)
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "annotations": [], "annotation_block": "", "enriched_text": text,
                "processing_time_ms": 0.0, "original_token_count": n, "enriched_token_count": n,
                "warnings": ["pairwise_method_needs_choices"]}

    def enrich_pair(self, text: str, choices: list, config: dict = None) -> dict:
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings, annotations, blocks = [], [], [""] * len(choices)
        try:
            sdoc = parse(text)
            s_lem = content_lemmas(sdoc)
            s_names = proper_names(sdoc)
            for k, c in enumerate(choices):
                cdoc = parse(c)
                c_lem = content_lemmas(cdoc)
                shared = [lem for lem in c_lem if lem in s_lem]
                denom = min(len(c_lem), len(s_lem))
                score = round(len(shared) / denom, 3) if denom else 0.0
                annotations.append({
                    "type": "SURFACE_OVERLAP", "option": k, "score": score,
                    "shared": [c_lem[lem] for lem in shared], "n_shared": len(shared),
                    "n_option": len(c_lem), "n_story": len(s_lem),
                    "shared_names": sorted(proper_names(cdoc) & s_names), "highest": False,
                })
            if annotations:
                ranked = sorted(annotations, key=lambda a: -a["score"])
                top = ranked[0]
                second = ranked[1]["score"] if len(ranked) > 1 else 0.0
                if top["score"] >= cfg["min_flag"] and top["score"] - second >= cfg["margin"]:
                    top["highest"] = True
            blocks = [self._render_one(a, cfg) for a in annotations]
        except Exception as e:  # NLP hatası prompt üretimini durdurmaz
            warnings.append(f"nlp_error: {type(e).__name__}: {e}")
            annotations, blocks = [], [""] * len(choices)
        ms = (time.perf_counter() - t0) * 1000
        n = approx_tokens(text) + sum(approx_tokens(c) for c in choices)
        block = "\n".join(f"[{i}] {b}" for i, b in enumerate(blocks))
        return {
            "method_id": self.method_id, "method_version": self.version,
            "original_text": text, "original_choices": list(choices),
            "annotations": annotations, "annotation_block": block, "choice_blocks": blocks,
            "note": cfg["note"],
            "enriched_text": text if not block else f"{text}\n\n[Annotations]\n{block}",
            "processing_time_ms": round(ms, 2), "original_token_count": n,
            "enriched_token_count": n + approx_tokens(block), "warnings": warnings,
        }

    @staticmethod
    def note_text(dataset: str) -> str:
        from ..prompts import TASKS
        return NOTE.format(label=TASKS[dataset]["text_label"].lower())

    def _render_one(self, a, cfg) -> str:
        pct = round(a["score"] * 100)
        line = f"- SURFACE_OVERLAP: {a['n_shared']}/{a['n_option']} content words shared ({pct}%)"
        if a["shared"]:
            line += "; shared: " + ", ".join(a["shared"][: cfg["max_shared_words"]])
        if a["shared_names"]:
            line += "; shared names: " + ", ".join(a["shared_names"])
        if a["highest"]:
            line += " [highest surface overlap]"
        return line

    def _render(self, annotations, cfg):
        return "\n".join(self._render_one(a, cfg) for a in annotations)
