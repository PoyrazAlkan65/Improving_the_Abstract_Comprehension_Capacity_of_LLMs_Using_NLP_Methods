"""
F01 — biçim kontrolü (PUM 02, 2026-12-20). Bilgi etkisini biçim etkisinden ayırmak için.

D27 adayının (varsayılan D27v11) bloğunu üretir, yalnız BİÇİM özelliklerini (aynı '[Structure]' konumu ve
başlığı, aynı satır sayısı, satır başına yaklaşık aynı token sayısı) alır ve içeriği numaralı boş alanlarla
değiştirir: "Field 1: ____ ____ ____". Hikâyeye dair iddia, gerçek ya da uydurma olay, seçenek ya da başka
sorudan metin İÇERMEZ. Kaynak yöntem fallback verirse F01 de boştur → prompt birebir B00 (aynı metin bağımsız
müdahale sayılmaz).

Token eşleştirmesi lab.common.approx_tokens ile yapılır (sağlayıcı tokenizer'ı ortamda yok → TAHMİN). Gerçek
tokenizer'larda '____' farklı sayıda parçaya bölünebilir; fark deney sonrasında API usage ile ölçülür.
Sınır: nötr blok da dikkat dağıtabilir / prompt uzunluğu etkisi taşır; F01 bilgi-dışı her şeyi sabitlemez.
"""
from ..common import approx_tokens, sha256
from .base import PromptEnrichmentMethod, nlp_model_id


def neutral_line(k, target_tokens, placeholder="____"):
    """approx_tokens('Field k: ' + n×placeholder) ≈ target_tokens (alt sınır 1 alan)."""
    head = f"Field {k}:"
    raw_target = max(1, round(target_tokens / 1.3))
    n = max(1, raw_target - 3)                     # 'Field', 'k', ':' = 3 ham parça; her '____' = 1 parça
    return head + " " + " ".join([placeholder] * n)


def neutralize(block, placeholder="____"):
    if not block:
        return ""
    lines = block.split("\n")
    return "\n".join(neutral_line(k, approx_tokens(ln), placeholder) for k, ln in enumerate(lines, 1))


class FormatControl(PromptEnrichmentMethod):
    method_id = "F01"
    version = "1.0.0"
    name = "Format-only control (neutral fields)"
    description = ("D27 aday bloğunun biçimi (konum, başlık, satır sayısı, ≈ token) korunur, içerik numaralı boş "
                   "alanlarla değiştirilir; kaynak fallback ise boş (B00).")
    prompt_mode = "struct"
    default_config = {"source": "D27v11", "placeholder": "____"}
    pilot = False

    def cache_key(self, text, config=None):
        """Kaynak yöntemin kimliği, sürümü ve config'i de anahtara girer (kaynak değişirse önbellek geçersiz)."""
        from . import registry
        cfg = self.config(config)
        src = registry.get(cfg["source"])
        return sha256(self.method_id, self.version, cfg, src.method_id, src.version, src.config(), nlp_model_id(), text)

    def enrich(self, text, config=None):
        from . import registry
        cfg = self.config(config)
        src = registry.get(cfg["source"]).enrich(text)
        block = neutralize(src["annotation_block"], cfg["placeholder"])
        enriched = text if not block else f"{text}\n\n[Structure]\n{block}"
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "annotations": [], "annotation_block": block, "enriched_text": enriched,
                "processing_time_ms": src.get("processing_time_ms", 0.0),
                "original_token_count": approx_tokens(text), "enriched_token_count": approx_tokens(enriched),
                "extra_tokens": approx_tokens(block), "fallback": not block,
                "source_method": cfg["source"], "source_extra_tokens": src["extra_tokens"],
                "source_lines": len(src["annotation_block"].split("\n")) if src["annotation_block"] else 0,
                "warnings": [w for w in src["warnings"] if w.startswith("fallback:")] if not block else []}
