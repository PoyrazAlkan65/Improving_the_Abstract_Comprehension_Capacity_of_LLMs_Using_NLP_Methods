"""
CDPE — Connective-Driven Prompt Enrichment (Bağlaç Tabanlı Prompt Zenginleştirme), CDPE_V1.

Tez kapsamında önerilen yöntem adıdır; literatürde hazır bir algoritma değildir. Söylem ilişkisi sınıflandırması
PDTB yaklaşımından esinlenir (docs/CDPE.md), ama eğitilmiş bir söylem ayrıştırıcısı DEĞİLDİR.

Akış (soru başına, deterministik, API/LLM yok, POS/W2V/bağımlılık çözümlemesi yok):
  1. Kaynak anlatı (soru metni) ve her seçenek AYRI AYRI connective_analyzer.scan() ile taranır.
  2. Süzgeçten geçen her bağlaç için sözlükteki BÜTÜN aday ilişkiler korunur (çok anlamlılık çözülmez).
  3. Kaynak × seçenek aday ilişki kümeleri karşılaştırılır (Jaccard, ortak/farklı/karşıt) — YALNIZ KAYIT içindir,
     prompt'a yazılmaz (modeli belirli bir seçeneğe yönlendirmemek için).
  4. Seçilen varyanta göre [DISCOURSE RELATION ANALYSIS] bölümü üretilir ve B00 prompt'una, cevap formatından
     önce eklenir. Bağlaç bulunmayan metin listelenmez; hiçbir metinde bağlaç yoksa prompt B00 ile aynıdır.

Varyantlar (aynı analiz, farklı ayrıntı düzeyi):
  CDPE_V1_MINIMAL   bağlaç + aday ilişki + ilişki ailesi
  CDPE_V1_SEMANTIC  + anlamsal işlev, mantıksal kalıp, çok anlamlılık bilgisi
  CDPE_V1_EXTENDED  + sentaktik özellik, benzer işlevli bağlaçlar, karşıt işlevli ilişkiler

Doğru cevap, meta veya model sonucu kullanılmaz: girdi yalnız metinlerdir.
"""
import time

from ..common import approx_tokens, letters_for, sha256
from . import connective_analyzer as CA
from .base import PromptEnrichmentMethod

# Rapor için ilişki kategorileri (kullanıcı spesifikasyonu §11); geri kalanı "Other"
CATEGORY = {"contrast": "Contrast", "concession": "Concession", "similarity": "Similarity", "cause": "Cause",
            "result": "Result", "condition": "Condition", "purpose": "Purpose", "addition": "Addition",
            "temporal_before": "Temporal", "temporal_after": "Temporal", "temporal_boundary": "Temporal",
            "temporal_overlap": "Temporal", "temporal_start": "Temporal"}
CATEGORIES = ["Contrast", "Concession", "Similarity", "Cause", "Result", "Condition", "Purpose", "Temporal",
              "Addition", "Other"]

SYNTAX_TEXT = {
    "noun_phrase_or_gerund": "takes a noun phrase or gerund",
    "finite_clause_typical": "typically introduces a finite clause",
    "base_verb_typical": "typically followed by a base verb",
    "discourse_adverbial": "discourse adverbial",
    "paired_construction": "paired construction",
    "wh_expression": "wh-expression",
}

HEADER = ("[DISCOURSE RELATION ANALYSIS]\n"
          "The following information was extracted using a deterministic rule-based NLP method (lexicon lookup "
          "of explicit connectives). Each connective is listed with all of its candidate relations; the method does "
          "not decide which one applies in context. Texts in which no connective was detected are not listed.")
FOOTER = ("These annotations represent possible lexical discourse relations, not verified conclusions.\n"
          "Consider these relationships when evaluating the abstract meaning of each text.\n"
          "Do not assume that matching discourse relations necessarily imply matching abstract meanings. "
          "Do not select an answer solely based on connective similarity.\n"
          "[END OF DISCOURSE RELATION ANALYSIS]")


def category(relation: str) -> str:
    return CATEGORY.get(relation, "Other")


def analyzer_id() -> str:
    return f"rule:connective_analyzer-{CA.ANALYZER_VERSION}+filter-{CA.FILTER_VERSION}"


# ── analiz (prompt'tan bağımsız; kayıt ve raporlama için tam çıktı) ───────────
def analyze_narrative(text: str, max_types: int = 12) -> dict:
    hits = CA.scan(text or "")
    kept = [h for h in hits if h["excluded"] is None]
    types = {}
    for h in kept:
        t = types.get(h["connective"])
        if t is None:
            types[h["connective"]] = t = {
                "connective": h["connective"], "surface": h["surface"], "count": 0, "spans": [],
                "relations": [r["relation"] for r in h["relations"]],
                "families": [r["family"] for r in h["relations"]],
                "ambiguous": bool(h.get("ambiguous")), "polysemous": len(h["relations"]) > 1,
                "high_ambiguity": h["connective"] in CA.HIGH_AMBIGUITY,
                "syntax_hints": h.get("syntax_hints", []),
            }
        t["count"] += 1
        t["spans"].append([h["start"], h["end"]])
    conns = list(types.values())                       # ilk geçiş sırası
    truncated = len(conns) > max_types
    shown = conns[:max_types]
    rels = sorted({r for c in conns for r in c["relations"]})
    return {
        "n_hits": len(kept), "n_types": len(conns),
        "n_ambiguous_hits": sum(c["count"] for c in conns if c["ambiguous"]),
        "n_polysemous_types": sum(1 for c in conns if c["polysemous"]),
        "connectives": conns, "shown": [c["connective"] for c in shown], "truncated": truncated,
        "relations": rels, "families": sorted({f for c in conns for f in c["families"]}),
        "categories": sorted({category(r) for r in rels}),
        "excluded": [{"connective": h["connective"], "surface": h["surface"], "start": h["start"], "end": h["end"],
                      "rule": h["excluded"]} for h in hits if h["excluded"] is not None],
    }


def analyze_item(text: str, choices: list, max_types: int = 12) -> dict:
    """Kaynak anlatı + her seçenek bağımsız analiz edilir; kaynak × seçenek ilişki kümesi karşılaştırması (kayıt)."""
    source = analyze_narrative(text, max_types)
    options = [analyze_narrative(c, max_types) for c in choices]
    comparisons = []
    for o in options:
        cmp = CA.compare_relation_sets(source["relations"], o["relations"])
        cmp.update({"source_connectives": source["n_hits"], "option_connectives": o["n_hits"],
                    "source_polysemous_types": source["n_polysemous_types"],
                    "option_polysemous_types": o["n_polysemous_types"]})
        comparisons.append(cmp)
    return {"source": source, "options": options, "comparisons": comparisons}


# ── prompt bölümü ─────────────────────────────────────────────────────────────
def _ambiguity(c: dict) -> str:
    if c["polysemous"]:
        return f"ambiguous: {len(c['relations'])} candidate relations, context decides"
    if c["high_ambiguity"]:
        return "this word often has non-connective uses; check the context"
    return ""


def _connective_line(c: dict, variant: str) -> str:
    rels = " | ".join(f"{r} ({f})" for r, f in zip(c["relations"], c["families"]))
    line = f'- "{c["connective"]}"' + (f" ×{c['count']}" if c["count"] > 1 else "") + f": {rels}"
    extra = []
    if variant in ("SEMANTIC", "EXTENDED"):
        a = _ambiguity(c)
        if a:
            extra.append(a)
    if variant == "EXTENDED" and c["syntax_hints"]:
        extra.append("syntax: " + ", ".join(SYNTAX_TEXT.get(s, s) for s in c["syntax_hints"]))
    return line + (f" [{'; '.join(extra)}]" if extra else "")


NOT_SUGGESTED = {"to"}       # süzgeçte yalın hali hiç sayılmayan biçim benzer bağlaç olarak önerilmez


def _glossary(relations: list, variant: str, max_similar: int, detected: set = frozenset()) -> list:
    out = []
    for r in relations:
        spec = CA.RELATIONS[r]
        line = f"- {r} ({spec.family}): {spec.interpretation} Logical pattern: {spec.pattern}."
        if variant == "EXTENDED":
            sim = [m for m in spec.markers.split("|")
                   if " ... " not in m and m not in detected and m not in NOT_SUGGESTED][:max_similar]
            if sim:
                line += " Similar-function connectives (not in the texts): " + ", ".join(sim) + "."
            if spec.contrasts:
                line += " Opposed-function relations: " + ", ".join(spec.contrasts) + "."
        out.append(line)
    return out


def render_section(analysis: dict, dataset: str, variant: str, max_similar: int = 4) -> str:
    """Varyant bölümü; hiçbir metinde bağlaç yoksa '' (prompt B00 ile aynı kalır)."""
    from ..prompts import TASKS
    letters = letters_for(dataset)
    blocks, used, detected = [], [], set()
    texts = [(TASKS[dataset]["text_label"], analysis["source"])] + \
            [(f"Option {L}", o) for L, o in zip(letters, analysis["options"])]
    for label, a in texts:
        shown = [c for c in a["connectives"] if c["connective"] in a["shown"]]
        if not shown:
            continue
        lines = [f"{label}:"] + [_connective_line(c, variant) for c in shown]
        if a["truncated"]:
            lines.append(f"- (+{a['n_types'] - len(shown)} more connective types not listed)")
        blocks.append("\n".join(lines))
        for c in shown:
            detected.add(c["connective"])
            for r in c["relations"]:
                if r not in used:
                    used.append(r)
    if not blocks:
        return ""
    parts = [HEADER, "\n\n".join(blocks)]
    if variant in ("SEMANTIC", "EXTENDED"):
        parts.append("Candidate relation functions:\n" + "\n".join(_glossary(used, variant, max_similar, detected)))
    parts.append(FOOTER)
    return "\n\n".join(parts)


class CDPEMethod(PromptEnrichmentMethod):
    """Ortak taban; varyant yalnız prompt bölümünün ayrıntı düzeyini belirler."""
    version = "1.0.0"
    variant = ""
    pairwise = True
    custom_section = True                    # Enricher.build: B00 + bölüm (rehber cümle / annotation başlığı yok)
    fixed_target = "question_and_choices"
    default_config = {"max_types": 12, "max_similar": 4}

    def nlp_id(self) -> str:
        return analyzer_id()

    def cache_key(self, text: str, config: dict = None, choices=None) -> str:
        return sha256(self.method_id, self.version, self.config(config), analyzer_id(), text, list(choices or []))

    def enrich(self, text: str, config: dict = None) -> dict:
        n = approx_tokens(text)
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "annotations": [], "annotation_block": "", "enriched_text": text,
                "processing_time_ms": 0.0, "original_token_count": n, "enriched_token_count": n,
                "warnings": ["pairwise_method_needs_choices"]}

    def enrich_pair(self, text: str, choices: list, config: dict = None) -> dict:
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings = []
        try:
            an = analyze_item(text, list(choices), cfg["max_types"])
            if not an["source"]["n_hits"]:
                warnings.append("no_connective_source")
            if not any(o["n_hits"] for o in an["options"]):
                warnings.append("no_connective_options")
            if an["source"]["truncated"] or any(o["truncated"] for o in an["options"]):
                warnings.append("connective_types_truncated")
        except Exception as e:  # NLP hatası prompt üretimini durdurmaz (bölüm boş kalır, uyarı kaydedilir)
            warnings.append(f"nlp_error: {type(e).__name__}: {e}")
            an = None
        ms = (time.perf_counter() - t0) * 1000
        n = approx_tokens(text) + sum(approx_tokens(c) for c in choices)
        return {
            "method_id": self.method_id, "method_version": self.version, "variant": self.variant,
            "analyzer": analyzer_id(), "config": cfg,
            "original_text": text, "original_choices": list(choices),
            "analysis": an,
            "annotations": ([an["source"]] + an["options"]) if an else [],
            "annotation_block": "", "choice_blocks": [""] * len(choices), "note": False,
            "enriched_text": text,
            "processing_time_ms": round(ms, 2), "original_token_count": n, "enriched_token_count": n,
            "warnings": warnings,
        }

    def section(self, dataset: str, out: dict, config: dict = None) -> str:
        cfg = self.config(config)
        if not out.get("analysis"):
            return ""
        return render_section(out["analysis"], dataset, self.variant, cfg["max_similar"])

    def _render(self, annotations, cfg):
        return ""


class CDPEMinimal(CDPEMethod):
    method_id = "CDPE_V1_MINIMAL"
    variant = "MINIMAL"
    name = "CDPE v1 — minimal"
    description = "Bağlaç + aday ilişki + ilişki ailesi (kaynak anlatı ve her seçenek ayrı); benzerlik skoru prompt'ta yok."


class CDPESemantic(CDPEMethod):
    method_id = "CDPE_V1_SEMANTIC"
    variant = "SEMANTIC"
    name = "CDPE v1 — semantic"
    description = "MINIMAL + anlamsal işlev, mantıksal kalıp ve çok anlamlılık bilgisi."


class CDPEExtended(CDPEMethod):
    method_id = "CDPE_V1_EXTENDED"
    variant = "EXTENDED"
    name = "CDPE v1 — extended"
    description = "SEMANTIC + sentaktik özellik, benzer işlevli bağlaçlar ve karşıt işlevli ilişkiler."


# ── geliştirme kümesi seçimi (Faz C1) ─────────────────────────────────────────
def select_devset(questions: list, seed: int = 42, size: int = 10, datasets: list = None) -> list:
    """
    Deterministik, yalnız NLP özelliklerine dayalı geliştirme kümesi (doğru cevap / model sonucu kullanılmaz).
    Benchmark'lar sırayla dolaşılır (round-robin); her adımda o benchmark'tan kazancı en yüksek soru alınır:
      kazanç = 2 · kümede henüz olmayan KAYNAK ilişki kategorisi sayısı
             + 1 · kümede henüz olmayan kategori sayısı (kaynak + seçenekler)
             + 100 · [kaynakta bağlaç yok ∧ böyle soru henüz yok]
             +   2 · [kaynakta çok anlamlı bağlaç var ∧ böyle soru < 3]
    Eşitlikte seed'li sabit sıra (sha256(seed, question_id)).
    Dönüş: [{question_id, dataset, position, info}] (seçim sırası korunur).
    """
    from ..common import DATASET_ORDER
    datasets = datasets or [d for d in DATASET_ORDER if any(q["dataset"] == d for q in questions)]
    feats = {}
    for q in questions:
        an = analyze_item(q["input"], q["choices"])
        cats = set(an["source"]["categories"]) | {c for o in an["options"] for c in o["categories"]}
        feats[q["question_id"]] = {"categories": sorted(cats), "source_categories": an["source"]["categories"],
                                   "no_source_connective": an["source"]["n_hits"] == 0,
                                   "polysemous": an["source"]["n_polysemous_types"] > 0,
                                   "source_relations": an["source"]["relations"],
                                   "option_connectives": sum(o["n_hits"] for o in an["options"])}
    order = {q["question_id"]: sha256("cdpe-dev", seed, q["question_id"]) for q in questions}
    pools = {d: sorted([q["question_id"] for q in questions if q["dataset"] == d], key=lambda i: order[i])
             for d in datasets}
    covered, covered_src, chosen, has_empty, n_poly = set(), set(), [], False, 0
    step = 0
    while len(chosen) < size and any(pools.values()):
        d = datasets[step % len(datasets)]
        step += 1
        if not pools[d]:
            continue

        def gain(qid):
            f = feats[qid]
            return (2 * len(set(f["source_categories"]) - covered_src) + len(set(f["categories"]) - covered)
                    + (100 if f["no_source_connective"] and not has_empty else 0)
                    + (2 if f["polysemous"] and n_poly < 3 else 0))
        best = max(pools[d], key=lambda i: (gain(i), -pools[d].index(i)))
        g = gain(best)
        pools[d].remove(best)
        f = feats[best]
        covered |= set(f["categories"])
        covered_src |= set(f["source_categories"])
        has_empty = has_empty or f["no_source_connective"]
        n_poly += int(f["polysemous"])
        chosen.append({"question_id": best, "dataset": d, "info": {**f, "gain": g, "pick": len(chosen) + 1}})
    return chosen
