"""
D15 / D16 — Bağlaç eş anlamlıları ve şıklarda bağlaç eşleşmesi (danışman önerisi, 2026-12-06).

Öneri: "Metindeki bağlaçları bul, onların eş anlamlılarını yaz (her kelimenin değil, daha verimli).
Şıklarda eş anlamlı bağlaç olan şıklara öncelik ver."

Bağlaç tespiti D08 ile aynıdır (sözlük + bağlam kuralları; çok anlamlı bağlaçlar yalnız kural sağlanınca).
Eş anlamlılar D08 sözlüğünün anlam sınıflarından türetilir: bir bağlacın eş anlamlıları = aynı sınıftaki
diğer bağlaçlar (ör. but → however, yet, nevertheless ...). Kelime vektörü / LLM kullanılmaz.

  D15  question_only        Hikâyedeki her farklı bağlaç: "but" ≈ however, yet, nevertheless, ...
  D16  question_and_choices (hikâye × seçenek, enrich_pair)
       Hikâye bloğu = D15. Her seçenekte bağlaçlar bulunur, sınıfa çevrilir; hikâyeyle ortak sınıflar
       (aynı ya da eş anlamlı bağlaç) yazılır. Ortak sınıf sayısı tek başına en yüksek olan seçenek
       '[shares the most connective types]' ile işaretlenir ve prompt'a "öncelik ver" notu eklenir.

Eşleşme sınıfları: CONCESSION, CONTRAST ile aynı aileye alınır (ikisi de karşıtlık/zıtlık); CAUSE ve RESULT
ayrı tutulur (yön farklı). Doğru cevap, meta veya model sonucu kullanılmaz: girdi yalnız metinlerdir.
"""
import time

from ..common import approx_tokens, sha256
from .base import PromptEnrichmentMethod, nlp_model_id, parse
from .discourse import LEXICON, DiscourseRelationTagger, _match_phrases

FAMILY = {"CONCESSION": "CONTRAST"}
# eş anlamlı listesinde gösterilecek sıra: sözlükteki sıra (tek kelimeliler önce)
_BY_SENSE = {}
for _ph, _sense in LEXICON.items():
    _BY_SENSE.setdefault(FAMILY.get(_sense, _sense), []).append(" ".join(_ph))
for _s in _BY_SENSE:
    _BY_SENSE[_s].sort(key=lambda w: (len(w.split()), list(LEXICON).index(tuple(w.split()))))

_D08 = DiscourseRelationTagger()

NOTE = ("Connective synonyms list words that express the same relation (contrast, cause, result, time, "
        "condition, purpose) as the connectives in the {label}. Options that use the same or synonymous "
        "connectives share the {label}'s discourse structure: give them priority, but choose the option whose "
        "underlying message matches.")


def family(sense: str) -> str:
    return FAMILY.get(sense, sense)


def synonyms(cue: str, sense: str, k: int) -> list:
    cue = cue.lower()
    return [w for w in _BY_SENSE[family(sense)] if w != cue][:k]


def detect(doc, warnings: list) -> list:
    """[{cue, sense, start, end}] — D08'in bağlam kurallarıyla; argüman çıkarımı gerekmez (kısa şıklar için)."""
    out = []
    for ph, ptoks in _match_phrases(doc):
        sense = _D08._relation_for(ph, ptoks, warnings)
        if sense is None:
            continue
        out.append({"cue": " ".join(t.text for t in ptoks), "sense": sense, "family": family(sense),
                    "start": ptoks[0].idx, "end": ptoks[-1].idx + len(ptoks[-1].text)})
    return out


def _unique_cues(conns: list) -> list:
    seen, out = set(), []
    for c in conns:
        key = (c["cue"].lower(), c["family"])
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def render_story(conns: list, k: int) -> str:
    return "\n".join(f'- "{c["cue"]}" ≈ {", ".join(synonyms(c["cue"], c["sense"], k))}'
                     for c in _unique_cues(conns))


class ConnectiveSynonyms(PromptEnrichmentMethod):
    method_id = "D15"
    version = "1.0.0"
    name = "Connective synonyms"
    description = ("Hikâyedeki açık bağlaçlar (D08 tespiti) ve yalnız bu bağlaçların eş anlamlıları "
                   "(D08 sözlüğünde aynı anlam sınıfı); diğer kelimelere dokunulmaz.")
    default_config = {"max_synonyms": 4}

    def _annotate(self, doc, cfg, warnings):
        conns = detect(doc, warnings)
        if not conns:
            warnings.append("no_connective")
        return [{"type": "CONNECTIVE_SYNONYMS", "sense": c["sense"], "family": c["family"],
                 "cue": {"text": c["cue"], "start": c["start"], "end": c["end"]},
                 "synonyms": synonyms(c["cue"], c["sense"], cfg["max_synonyms"])} for c in conns]

    def _render(self, annotations, cfg):
        flat = [{"cue": a["cue"]["text"], "sense": a["sense"], "family": a["family"]} for a in annotations]
        return render_story(flat, cfg["max_synonyms"])


class ConnectiveMatch(PromptEnrichmentMethod):
    method_id = "D16"
    version = "1.0.0"
    name = "Connective match (story × options)"
    description = ("D15 + her seçenekte bağlaç tespiti; hikâyeyle aynı/eş anlamlı bağlaç sınıflarını paylaşan "
                   "seçenekler yazılır, en çok paylaşan işaretlenir ve 'öncelik ver' notu eklenir.")
    default_config = {"max_synonyms": 4, "note": True}
    pairwise = True
    fixed_target = "question_and_choices"

    def cache_key(self, text: str, config: dict = None, choices=None) -> str:
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), text, list(choices or []))

    def enrich(self, text: str, config: dict = None) -> dict:
        n = approx_tokens(text)
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "annotations": [], "annotation_block": "", "enriched_text": text,
                "processing_time_ms": 0.0, "original_token_count": n, "enriched_token_count": n,
                "warnings": ["pairwise_method_needs_choices"]}

    def score(self, text: str, choices: list, warnings: list = None) -> dict:
        """Ön kontrol ve enrich_pair ortak çekirdeği: hikâye bağlaçları + seçenek başına ortak aileler."""
        warnings = [] if warnings is None else warnings
        s_conns = detect(parse(text), warnings)
        s_fam = {c["family"] for c in s_conns}
        opts = []
        for c in choices:
            conns = detect(parse(c), warnings)
            fams = {x["family"] for x in conns}
            shared = sorted(fams & s_fam)
            opts.append({"type": "CONNECTIVE_MATCH", "cues": [x["cue"] for x in _unique_cues(conns)],
                         "families": sorted(fams), "shared": shared, "n_shared": len(shared),
                         "shared_cues": [x["cue"] for x in _unique_cues(conns) if x["family"] in s_fam],
                         "highest": False})
        if opts:
            best = max(o["n_shared"] for o in opts)
            tops = [o for o in opts if o["n_shared"] == best]
            if best > 0 and len(tops) == 1:
                tops[0]["highest"] = True
        return {"story": s_conns, "options": opts}

    def enrich_pair(self, text: str, choices: list, config: dict = None) -> dict:
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings = []
        try:
            sc = self.score(text, choices, warnings)
            q_block = render_story(sc["story"], cfg["max_synonyms"])
            blocks = [self._render_one(o) for o in sc["options"]]
            annotations = [{"type": "STORY_CONNECTIVES", "connectives": sc["story"]}] + sc["options"]
            if not sc["story"]:
                warnings.append("no_connective")
        except Exception as e:  # NLP hatası prompt üretimini durdurmaz
            warnings.append(f"nlp_error: {type(e).__name__}: {e}")
            q_block, blocks, annotations = "", [""] * len(choices), []
        ms = (time.perf_counter() - t0) * 1000
        n = approx_tokens(text) + sum(approx_tokens(c) for c in choices)
        block = q_block + "\n" + "\n".join(f"[{i}] {b}" for i, b in enumerate(blocks))
        return {
            "method_id": self.method_id, "method_version": self.version,
            "original_text": text, "original_choices": list(choices),
            "annotations": annotations, "annotation_block": block, "question_block": q_block,
            "choice_blocks": blocks, "note": cfg["note"],
            "enriched_text": f"{text}\n\n[Annotations]\n{block}",
            "processing_time_ms": round(ms, 2), "original_token_count": n,
            "enriched_token_count": n + approx_tokens(block), "warnings": warnings,
        }

    @staticmethod
    def note_text(dataset: str) -> str:
        from ..prompts import TASKS
        return NOTE.format(label=TASKS[dataset]["text_label"].lower())

    @staticmethod
    def _render_one(o) -> str:
        if not o["cues"]:
            return "- connectives: none"
        line = "- connectives: " + ", ".join(f'"{c}"' for c in o["cues"])
        if o["shared"]:
            line += "; same/synonymous connective type as the story: " + ", ".join(o["shared"])
        if o["highest"]:
            line += " [shares the most connective types]"
        return line

    def _render(self, annotations, cfg):
        return ""
