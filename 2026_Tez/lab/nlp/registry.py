"""
Yöntem kayıt defteri ve kontrol koşulları.

Kimlik eşlemesi (mevcut deneyler, değişmez):
  D01 = original   D02 = ner   D03 = nerw2v      (model_responses.prompt_type)
Yeni koşullar:
  B00     Baseline V2: aynı şablon, rehber cümle ve annotation yok
  C01     Instruction-only kontrol: rehber cümle var, annotation yok
  D04     WordNet hypernym (MFS)
  D05     WSD (Lesk) + WordNet hypernym
  D06     Dependency relations
  D07-rb  Kural tabanlı anlamsal rol çıkarımı (gerçek SRL modeli değil)
  D08     Discourse relation tagging
  D09     SRPE (seçici D07-rb + D08)
  D10     Dense annotation kontrolü (filtresiz D07-rb + D08)
"""
from ..common import approx_tokens
from .base import PromptEnrichmentMethod
from .dependency import DependencyRelations
from .discourse import DiscourseRelationTagger
from .srl import RuleBasedRoleExtractor
from .srpe import SRPE, DenseRelational
from .wordnet import WordNetHypernym, WSDWordNetHypernym

LEGACY_IDS = {"D01": "original", "D02": "ner", "D03": "nerw2v"}


class _Control(PromptEnrichmentMethod):
    is_control = True

    def enrich(self, text, config=None):
        n = approx_tokens(text)
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "annotations": [], "annotation_block": "", "enriched_text": text,
                "processing_time_ms": 0.0, "original_token_count": n, "enriched_token_count": n,
                "warnings": []}


class Baseline(_Control):
    method_id = "B00"
    version = "1.0.0"
    name = "Baseline (V2 template)"
    description = "V2 şablonu; rehber cümle ve annotation yok."


class InstructionOnly(_Control):
    method_id = "C01"
    version = "1.0.0"
    name = "Instruction-only control"
    description = "Annotation'lı koşullarla aynı rehber cümleyi içerir, NLP annotation içermez."


METHODS = {m.method_id: m for m in (
    Baseline(), InstructionOnly(),
    WordNetHypernym(), WSDWordNetHypernym(), DependencyRelations(),
    RuleBasedRoleExtractor(), DiscourseRelationTagger(), SRPE(), DenseRelational(),
)}
NLP_METHODS = ["D08", "D07-rb", "D06", "D04", "D05", "D09", "D10"]   # geliştirme / test önceliği
CONTROLS = ["B00", "C01"]


def get(method_id: str) -> PromptEnrichmentMethod:
    if method_id == "D07":
        method_id = "D07-rb"        # gerçek SRL modeli yok → kural tabanlı sürüm (adıyla raporlanır)
    if method_id not in METHODS:
        raise KeyError(f"Bilinmeyen yöntem: {method_id}. Mevcut: {', '.join(METHODS)}")
    return METHODS[method_id]


def describe() -> list:
    return [{"method_id": m.method_id, "version": m.version, "name": m.name,
             "description": m.description, "is_control": m.is_control,
             "config": m.default_config} for m in METHODS.values()]
