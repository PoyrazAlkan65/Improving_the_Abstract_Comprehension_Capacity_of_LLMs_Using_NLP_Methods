"""
D09 — SRPE: Selective Relational Prompt Enrichment  (D07-rb + D08, seçici)
D10 — Dense Annotation Control                     (D07-rb + D08, filtre kapalı)

Ortak altyapı: aynı spaCy parse, aynı rol (srl.extract_frames) ve söylem
(discourse.DiscourseRelationTagger) çıkarımı. Fark yalnızca seçici filtrededir;
D09 ile D10 karşılaştırması seçiciliğin etkisini ölçer.

D09 seçim kuralları (öğrenilmiş ağırlık / grafik / ML yok):
  * Söylem ilişkileri tutulur; argümanlar ≤ rel_arg_tokens tokena kısaltılır; ≤ max_relations.
  * Olay çerçevesi tutulur, eğer: bir söylem argümanının içinde yer alıyorsa VEYA cümle kökü ise
    VEYA ≥2 rolü varsa; tüm rolleri yalnızca zamir olan ve ilişkide yer almayan çerçeve atılır.
  * Aynı yüklem+rol metinli tekrar çerçeveler atılır; puana göre ≤ max_frames çerçeve, metin sırasıyla.
  * Olumsuzluk, tutulan bir çerçevede Negation rolü olarak zaten görünüyorsa ayrıca yazılmaz.
"""
from .base import PromptEnrichmentMethod
from .discourse import DiscourseRelationTagger
from .srl import extract_frames, render_frame

PRONOUNS = {"i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
            "this", "that", "these", "those", "one", "someone", "something", "who", "which", "what"}

_D08 = DiscourseRelationTagger()


def _rel_line(a):
    return (f'- {a["type"]} ("{a["cue"]["text"]}"): Arg1: "{a["arg1"]["text"]}" | '
            f'Arg2: "{a["arg2"]["text"]}"')


def _render_sections(frames, rels, negs):
    out = []
    if frames:
        out.append("Events (who did what to whom):")
        out += [render_frame(f) for f in frames]
    if rels:
        out.append("Relations between events:")
        out += [_rel_line(a) for a in rels]
    if negs:
        out.append("Negations:")
        out += [f'- "{n["cue"]["text"]}" → {n["predicate"]["text"]}' for n in negs]
    return "\n".join(out)


def _split(annotations):
    frames = [a for a in annotations if a["type"] == "FRAME"]
    negs = [a for a in annotations if a["type"] == "NEGATION"]
    rels = [a for a in annotations if a["type"] not in ("FRAME", "NEGATION")]
    return frames, rels, negs


class _RelationalBase(PromptEnrichmentMethod):
    def _extract(self, doc, cfg, warnings):
        d08_cfg = {"max_arg_tokens": cfg.get("rel_arg_tokens"), "include_negation": True}
        rel_ann = _D08._annotate(doc, _D08.config(d08_cfg), warnings)
        frames = extract_frames(doc, cfg.get("max_arg_tokens", 8))
        rels = [a for a in rel_ann if a["type"] != "NEGATION"]
        negs = [a for a in rel_ann if a["type"] == "NEGATION"]
        return frames, rels, negs

    def _render(self, annotations, cfg):
        return _render_sections(*_split(annotations))


class SRPE(_RelationalBase):
    method_id = "D09"
    version = "1.1.0"
    name = "SRPE — Selective Relational Prompt Enrichment"
    description = "Rol çerçeveleri (D07-rb) + söylem ilişkileri (D08), kural tabanlı seçici filtre ile kısa annotation."
    default_config = {"max_arg_tokens": 6, "rel_arg_tokens": 15, "max_frames": 8, "max_relations": 8}

    def _annotate(self, doc, cfg, warnings):
        frames, rels, negs = self._extract(doc, cfg, warnings)
        rels = rels[: cfg["max_relations"]]
        spans = [(a[k]["start"], a[k]["end"]) for a in rels for k in ("arg1", "arg2")]

        def in_rel(f):
            p = f["predicate"]["start"]
            return any(s <= p < e for s, e in spans)

        kept, seen = [], set()
        for f in frames:
            roles = f["roles"]
            core_texts = [roles[r]["text"].lower() for r in roles if r != "Negation"]
            pron_only = all(t in PRONOUNS for t in core_texts)
            rel = in_rel(f)
            if pron_only and not rel:
                continue
            if not (rel or f["is_root"] or len(roles) >= 2):
                continue
            key = (f["predicate"]["lemma"], tuple(sorted((r, roles[r]["text"]) for r in roles)))
            if key in seen:
                continue
            seen.add(key)
            score = 3 * rel + 2 * f["is_root"] + ("Negation" in roles) + min(len(roles) - 1, 3)
            kept.append((score, f))
        kept.sort(key=lambda x: (-x[0], x[1]["predicate"]["start"]))
        kept = [f for _, f in kept[: cfg["max_frames"]]]
        dropped = len(frames) - len(kept)
        kept.sort(key=lambda f: f["predicate"]["start"])
        neg_preds = {f["predicate"]["start"] for f in kept if "Negation" in f["roles"]}
        negs = [n for n in negs if n["predicate"]["start"] not in neg_preds]
        if dropped:
            warnings.append(f"info:dropped_frames={dropped}")
        return kept + rels + negs


class DenseRelational(_RelationalBase):
    method_id = "D10"
    version = "1.1.0"
    name = "Dense Annotation Control"
    description = "D09 ile aynı çıkarım; seçici filtre, kısaltma ve üst sınırlar kapalı (yoğun annotation)."
    default_config = {"max_arg_tokens": 8, "rel_arg_tokens": 30}

    def _annotate(self, doc, cfg, warnings):
        frames, rels, negs = self._extract(doc, cfg, warnings)
        return frames + rels + negs
