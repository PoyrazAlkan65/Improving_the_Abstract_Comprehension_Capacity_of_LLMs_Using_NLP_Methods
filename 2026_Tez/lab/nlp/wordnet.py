"""
D04 — WordNet Hypernym Enrichment
D05 — WSD (Simplified / Extended Lesk) + WordNet Hypernym

D04: Uygun isim/fiil başına (lemma bazında tekil) WordNet'in en sık anlamının
     (ilk synset, MFS) 1. seviye hypernym'i. Rastgele seçim yoktur.
D05: Anlam, cümle bağlamına göre Lesk ile seçilir. En yüksek örtüşme 0 ise veya
     ilk iki aday eşitse kelime ZENGİNLEŞTİRİLMEZ (abstain) ve uyarı yazılır.

Orijinal metin korunur; hypernym'ler ayrı annotation bloğunda verilir
(ör. 'apple → edible fruit'). enriched_text'te satır içi biçim de gösterilir.
"""
import functools
import re

from .base import PromptEnrichmentMethod, sent_index, token_ref

LIGHT_VERBS = {"be", "have", "do", "get", "make", "go", "say", "come", "take", "let", "become",
               "seem", "can", "will", "would", "should", "may", "might", "must", "could", "shall"}
# fazla genel üst kavramlar: bilgi taşımaz → atlanır
TOO_GENERAL = {"entity", "physical_entity", "abstraction", "object", "whole", "thing", "matter",
               "psychological_feature", "attribute", "relation", "group", "measure", "act",
               "event", "abstract_entity", "unit", "causal_agent", "physical_object", "part", "be", "have", "do", "make", "get", "change"}
POS_MAP = {"NOUN": "n", "VERB": "v"}
_WORD_RE = re.compile(r"[a-z]+")


@functools.lru_cache(maxsize=1)
def _wn():
    from nltk.corpus import wordnet as wn
    wn.ensure_loaded()
    return wn


@functools.lru_cache(maxsize=1)
def _stop():
    try:
        from nltk.corpus import stopwords
        return frozenset(stopwords.words("english"))
    except LookupError:
        from spacy.lang.en.stop_words import STOP_WORDS
        return frozenset(STOP_WORDS)


def _candidates(doc):
    seen = set()
    for t in doc:
        if t.pos_ not in POS_MAP or not t.is_alpha or len(t.text) < 3 or t.is_stop:
            continue
        lemma = t.lemma_.lower()
        if t.pos_ == "VERB" and lemma in LIGHT_VERBS:
            continue
        if t.ent_type_ in ("PERSON", "GPE", "ORG", "NORP", "LOC", "FAC"):
            continue
        key = (lemma, t.pos_)
        if key in seen:
            continue
        seen.add(key)
        yield t, lemma, POS_MAP[t.pos_]


def _hypernym(synset):
    hyps = synset.hypernyms() or synset.instance_hypernyms()
    if not hyps:
        return None
    h = hyps[0]
    name = h.lemmas()[0].name()
    if h.name().split(".")[0] in TOO_GENERAL or name in TOO_GENERAL:
        return None
    return h, name.replace("_", " ")


def _signature(synset, extended: bool) -> set:
    text = synset.definition() + " " + " ".join(synset.examples())
    if extended:
        for rel in synset.hypernyms() + synset.hyponyms()[:5]:
            text += " " + rel.definition()
    return {w for w in _WORD_RE.findall(text.lower()) if w not in _stop()}


def lesk(context: set, lemma: str, pos: str, extended: bool = False):
    """(synset, overlap, ambiguous). Örtüşme 0 veya ilk iki eşitse synset=None."""
    synsets = _wn().synsets(lemma, pos=pos)
    if not synsets:
        return None, 0, False
    if len(synsets) == 1:
        return synsets[0], -1, False          # tek anlam: belirsizlik yok
    scored = [(len(context & _signature(s, extended)), i, s) for i, s in enumerate(synsets)]
    scored.sort(key=lambda x: (-x[0], x[1]))
    best = scored[0]
    if best[0] == 0:
        return None, 0, True
    if len(scored) > 1 and scored[1][0] == best[0]:
        return None, best[0], True
    return best[2], best[0], False


class _HypernymBase(PromptEnrichmentMethod):
    def _choose(self, t, lemma, pos, cfg, warnings):
        raise NotImplementedError

    def _annotate(self, doc, cfg, warnings):
        out = []
        for t, lemma, pos in _candidates(doc):
            syn = self._choose(t, lemma, pos, cfg, warnings)
            if syn is None:
                continue
            h = _hypernym(syn)
            if h is None or h[1].lower() == lemma:
                continue
            out.append({"type": "HYPERNYM", "word": token_ref(t), "lemma": lemma, "pos": pos,
                        "synset": syn.name(), "hypernym": h[1], "hypernym_synset": h[0].name(),
                        "sent": sent_index(t)})
            if cfg.get("max_items") and len(out) >= cfg["max_items"]:
                break
        return out

    def _render(self, annotations, cfg):
        return "\n".join(f'- {a["word"]["text"]} → {a["hypernym"]}' for a in annotations)

    def enrich(self, text, config=None):
        res = super().enrich(text, config)
        # satır içi biçim (yalnızca inceleme için; prompt'ta orijinal metin + blok kullanılır)
        inline, last = [], 0
        for a in sorted(res["annotations"], key=lambda a: a["word"]["start"]):
            e = a["word"]["end"]
            inline.append(text[last:e] + f" [{a['hypernym']}]")
            last = e
        res["inline_text"] = "".join(inline) + text[last:] if inline else text
        return res


class WordNetHypernym(_HypernymBase):
    method_id = "D04"
    version = "1.0.0"
    name = "WordNet Hypernym Enrichment"
    description = "Uygun isim/fiillere en sık anlamın (MFS) 1. seviye WordNet hypernym'i."
    default_config = {"max_items": None}

    def _choose(self, t, lemma, pos, cfg, warnings):
        syns = _wn().synsets(lemma, pos=pos)
        return syns[0] if syns else None


class WSDWordNetHypernym(_HypernymBase):
    method_id = "D05"
    version = "1.0.0"
    name = "WSD (Lesk) + WordNet Hypernym"
    description = "Anlam cümle bağlamına göre Simplified Lesk ile seçilir; belirsizse zenginleştirme yapılmaz."
    default_config = {"max_items": None, "extended": False}

    def _choose(self, t, lemma, pos, cfg, warnings):
        sent = t.sent
        context = {w.lemma_.lower() for w in sent if w.is_alpha and not w.is_stop and w.i != t.i}
        context |= {w.lower_ for w in sent if w.is_alpha and not w.is_stop and w.i != t.i}
        syn, overlap, ambiguous = lesk(context, lemma, pos, cfg.get("extended", False))
        if syn is None and ambiguous:
            warnings.append(f"wsd_abstain:{lemma}.{pos}")
        return syn
