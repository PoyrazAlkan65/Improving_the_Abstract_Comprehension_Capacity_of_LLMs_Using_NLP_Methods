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
  D11     Anlatı dönüm noktası çıkarımı (ENDING/TURN/RESOLUTION/CLOSING_SPEECH) — Faz D S1 hatası
  D12     Yüzeysel örtüşme işareti (hikâye × seçenek, choices_only sabit) — Faz D literalizm
  D13     Bağlaç kapsamlı NER: D08 bağlaçlarının Arg1/Arg2 yan cümlelerine yalnızca NER/POS etiketi (bağlaç lab'ı)
  D14     Bağlaç kapsamlı NER+W2V: D13 + GloVe komşu sözcükler (eski D03'ün bağlaçla sınırlı hali)
  D15     Bağlaç eş anlamlıları: hikâyedeki bağlaçlar + aynı anlam sınıfından eş anlamlıları (danışman önerisi)
  D16     Bağlaç eşleşmesi: D15 + şıklardaki aynı/eş anlamlı bağlaç sınıfları, en çok paylaşan işaretli, 'öncelik ver' notu
  CDPE_V1_MINIMAL / _SEMANTIC / _EXTENDED
          Bağlaç Tabanlı Prompt Zenginleştirme (CDPE, docs/CDPE.md): kullanıcının connective_analyzer'ı (1.1.0,
          süzgeçli), kaynak anlatı + her seçenek; B00 + [DISCOURSE RELATION ANALYSIS] bölümü (rehber cümle yok).
          Fazlar C1 (10 soruluk geliştirme kümesi, tek ucuz model) → onay → C3 (kalan sorular).
  D17     Narrative Delexicalization (replacement) · D17-sup: aynı eşleme, ek bölüm olarak   (Faz G, Tez V3)
  D18     Goal–Outcome Extraction        D19  Narrative Pivot Detection     D20  Temporal Event Reconstruction
  D21     State Transition Analysis      D22  Relational Abstraction        D23  Counter-Expectation Detection
  D24     Narrative Structural Compression
  D25     Adaptive NLP Routing (kural tabanlı, soru başına en fazla bir yöntem)
  D26     Hybrid Relational Abstraction (D18+D21+D22; ablation D26-x18/-x21/-x22) — pilotta KAPALI
          Faz G yöntemleri 'STRUCT' koşulunu kullanır: B00 + "Additional linguistic structure" bölümü, rehber
          cümle yok; çıkarım güvenilir değilse bölüm boş → prompt B00 ile birebir aynı (fallback kaydı).
  D27     Context-Aware Relational Abstraction (CARA, 2026-12-20): D22 adayları + anlam / rol-kip / önem süzgeçleri,
          aday başına karar izi; ablation D27-xsense / -xrole / -xsal. Yalnız önizleme: ücretli koşu YAPILMADI.
  D27v11  D27 1.1.0 adayı (PUM 02): önem yumuşatma + anlam/rol düzeltmesi; -sal / -sr tek bileşenli adaylar.
  F01     Biçim kontrolü (PUM 02): D27v11 bloğunun yalnız biçimi (başlık, satır sayısı, yaklaşık token) — içerik
          yok, numaralı boş alanlar. D27v11 fallback ise F01 de boş → B00.
  X01     Teşhis (Faz D): B00 + yapılandırılmış düşünce zinciri (öz → seçenek analizi → karar)
  Dxx-ng  Aynı yöntem, rehber cümle (GUIDANCE) OLMADAN: B00 + annotation bölümü + not.
          Faz 1 bulgusu (C01 < B00) üzerine eklendi; annotation etkisini rehber cümleden ayırır.
"""
from ..common import approx_tokens
from .base import PromptEnrichmentMethod
from .cdpe import CDPEExtended, CDPEMinimal, CDPESemantic
from .cara import CARAAblation, ContextAwareRelationalAbstraction
from .cara11 import CARA11
from .format_control import FormatControl
from .connective import ConnectiveScopedNER, ConnectiveScopedNERW2V
from .connective_syn import ConnectiveMatch, ConnectiveSynonyms
from .dependency import DependencyRelations
from .discourse import DiscourseRelationTagger
from .narrative_methods import (AdaptiveRouting, CounterExpectation, Delexicalization, DelexicalizationSupplementary,
                                GoalOutcome, HybridAblation, HybridRelational, NarrativePivot, RelationalAbstraction,
                                StateTransition, StructuralCompression, TemporalReconstruction)
from .overlap import SurfaceOverlapMarker
from .srl import RuleBasedRoleExtractor
from .srpe import SRPE, DenseRelational
from .turning import TurningPointExtractor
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


class CoTDiagnostic(_Control):
    method_id = "X01"
    version = "1.0.0"
    name = "Structured chain-of-thought diagnostic"
    description = "Teşhis: öz → seçenek analizi → karar; hata adımını görmek için (yöntem değil)."


class NoGuidance(PromptEnrichmentMethod):
    """Bir NLP yönteminin rehber cümlesiz prompt varyantı. NLP çıktısı ve önbellek temel yöntemle aynıdır."""
    guidance = False

    def __init__(self, base: PromptEnrichmentMethod):
        self.base = base
        self.method_id = base.method_id + "-ng"
        self.version = base.version
        self.name = base.name + " (no guidance)"
        self.description = f"{base.method_id} annotation'ı, rehber cümle olmadan (B00 + annotation)."
        self.default_config = base.default_config

    def config(self, overrides=None):
        return self.base.config(overrides)

    def cache_key(self, text, config):
        return self.base.cache_key(text, config)

    def enrich(self, text, config=None):
        return self.base.enrich(text, config)


METHODS = {m.method_id: m for m in (
    Baseline(), InstructionOnly(), CoTDiagnostic(),
    WordNetHypernym(), WSDWordNetHypernym(), DependencyRelations(),
    RuleBasedRoleExtractor(), DiscourseRelationTagger(), SRPE(), DenseRelational(),
    TurningPointExtractor(), SurfaceOverlapMarker(),
    ConnectiveScopedNER(), ConnectiveScopedNERW2V(), ConnectiveSynonyms(), ConnectiveMatch(),
    CDPEMinimal(), CDPESemantic(), CDPEExtended(),
    Delexicalization(), DelexicalizationSupplementary(), GoalOutcome(), NarrativePivot(), TemporalReconstruction(),
    StateTransition(), RelationalAbstraction(), CounterExpectation(), StructuralCompression(), AdaptiveRouting(),
    HybridRelational(), HybridAblation("D18"), HybridAblation("D21"), HybridAblation("D22"),
    ContextAwareRelationalAbstraction(), CARAAblation("xsense"), CARAAblation("xrole"), CARAAblation("xsal"),
    CARA11("D27v11", True, True), CARA11("D27v11-sal", True, False), CARA11("D27v11-sr", False, True),
    FormatControl(),
)}
for _b in ("D04", "D05", "D07-rb", "D06", "D08", "D09", "D10", "D11", "D12", "D13", "D14", "D15", "D16"):
    _v = NoGuidance(METHODS[_b])
    METHODS[_v.method_id] = _v

NLP_METHODS = ["D08", "D07-rb", "D06", "D04", "D05", "D09", "D10"]   # Faz 1 varsayılanı (değişmez)
PHASE_D_METHODS = ["D11", "D12"]                                  # Faz D hata analizinden türeyen yöntemler
CONNECTIVE_METHODS = ["D08", "D13", "D14"]                         # bağlaç lab'ı (Faz E): ilişki / NER / NER+W2V
CONNECTIVE_SYN_METHODS = ["D15", "D16"]                           # danışman önerisi: bağlaç eş anlamlıları / şık eşleşmesi
ALL_NLP_METHODS = NLP_METHODS + PHASE_D_METHODS + ["D13", "D14", "D15", "D16"]
CDPE_METHODS = ["CDPE_V1_MINIMAL", "CDPE_V1_SEMANTIC", "CDPE_V1_EXTENDED"]   # bağımsız deney (Faz C1/C3)
CONTROLS = ["B00", "C01"]
# Faz G (Tez V3): hata mekanizmasını hedefleyen yöntemler. D26 ve ablation'ları pilotta kapalı.
PHASEG_METHODS = ["D17", "D17-sup", "D18", "D19", "D20", "D21", "D22", "D23", "D24", "D25"]
PHASEG_HYBRID = ["D26", "D26-x18", "D26-x21", "D26-x22"]
PHASEG_PILOT = [m for m in PHASEG_METHODS]
PHASEG_CARA = ["D27", "D27-xsense", "D27-xrole", "D27-xsal"]   # önizleme; ücretli koşu yok (pum 01)
# PUM 02: D27 1.1.0 adayları (ayrı kimlik; 1.0.0 değişmedi) ve F01 biçim kontrolü. Üretim varsayılanı DEĞİŞMEDİ.
PHASEG_CARA11 = ["D27v11", "D27v11-sal", "D27v11-sr"]
FORMAT_CONTROLS = ["F01"]
DIAGNOSTICS = ["X01"]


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
