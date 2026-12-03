"""
D08 — Discourse Relation Tagging (kural tabanlı, açık bağlaçlar).

Yöntem: bağlaç sözlüğü (connective lexicon) + spaCy dependency parse.
Yalnızca metinde AÇIKÇA bulunan bağlaçlar etiketlenir (örtük ilişki üretilmez).
Arg2 bağlacın sözdizimsel olarak bağlı olduğu argümandır (PDTB geleneği), Arg1 diğeri.

İlişki türleri: CAUSE, RESULT, CONTRAST, CONCESSION, TEMPORAL, CONDITION, PURPOSE
Ayrı dilsel özellik: NEGATION (base.negations)

Çok anlamlı bağlaçlar (since, while, so, if, when, as, yet, once, after/before)
yalnızca bağlam kuralı sağlandığında etiketlenir; aksi halde 'ambiguous_connective'
uyarısı yazılır ve etiketlenmez.
"""
from .base import (PromptEnrichmentMethod, negations, sent_index, tokens_span, token_ref)

# ifade (küçük harf token dizisi) → ilişki. Çok kelimeli ifadeler önce denenir.
LEXICON = {
    ("because", "of"): "CAUSE", ("due", "to"): "CAUSE", ("owing", "to"): "CAUSE",
    ("because",): "CAUSE",
    ("as", "a", "result"): "RESULT", ("as", "a", "consequence"): "RESULT",
    ("therefore",): "RESULT", ("thus",): "RESULT", ("hence",): "RESULT",
    ("consequently",): "RESULT", ("so",): "RESULT",
    ("on", "the", "other", "hand"): "CONTRAST",
    ("but",): "CONTRAST", ("however",): "CONTRAST", ("whereas",): "CONTRAST",
    ("yet",): "CONTRAST", ("instead",): "CONTRAST", ("nevertheless",): "CONTRAST",
    ("nonetheless",): "CONTRAST",
    ("even", "though"): "CONCESSION", ("in", "spite", "of"): "CONCESSION",
    ("although",): "CONCESSION", ("though",): "CONCESSION", ("despite",): "CONCESSION",
    ("as", "soon", "as"): "TEMPORAL",
    ("before",): "TEMPORAL", ("after",): "TEMPORAL", ("until",): "TEMPORAL",
    ("when",): "TEMPORAL", ("whenever",): "TEMPORAL", ("once",): "TEMPORAL",
    ("then",): "TEMPORAL", ("afterwards",): "TEMPORAL", ("later",): "TEMPORAL",
    ("meanwhile",): "TEMPORAL", ("while",): "TEMPORAL", ("since",): "CAUSE",
    ("as", "long", "as"): "CONDITION", ("provided", "that"): "CONDITION", ("even", "if"): "CONDITION",
    ("if",): "CONDITION", ("unless",): "CONDITION",
    ("in", "order", "to"): "PURPOSE", ("in", "order", "that"): "PURPOSE",
    ("so", "that"): "PURPOSE", ("so", "as", "to"): "PURPOSE",
}
_PHRASES = sorted(LEXICON, key=len, reverse=True)

# cümle düzeyi zarf bağlaçlar: Arg1 önceki cümle/yan cümle
ADVERBIAL = {("however",), ("therefore",), ("thus",), ("hence",), ("consequently",),
             ("nevertheless",), ("nonetheless",), ("instead",), ("then",), ("afterwards",),
             ("later",), ("meanwhile",), ("as", "a", "result"), ("as", "a", "consequence"),
             ("on", "the", "other", "hand"), ("though",)}
# her zaman yan cümle başlatan çok kelimeli ifadeler
CLAUSAL = {("in", "order", "to"), ("in", "order", "that"), ("so", "that"), ("so", "as", "to"),
           ("even", "though"), ("as", "soon", "as"), ("as", "long", "as"), ("provided", "that"),
           ("even", "if")}

VERBAL = ("VERB", "AUX")


def _match_phrases(doc):
    """Soldan sağa, en uzun eşleşme; çakışan eşleşmeler atlanır."""
    used, out = set(), []
    lows = [t.lower_ for t in doc]
    for i in range(len(doc)):
        if i in used:
            continue
        for ph in _PHRASES:
            n = len(ph)
            if tuple(lows[i:i + n]) == ph and doc[i:i + n].sent == doc[i].sent:
                rng = set(range(i, i + n))
                if rng & used:
                    continue
                used |= rng
                out.append((ph, [doc[j] for j in range(i, i + n)]))
                break
    return out


def _subtree(t):
    return set(t.subtree)


def _first_verb_after(phrase_toks, sent):
    last = phrase_toks[-1].i
    for t in sent:
        if t.i > last and t.pos_ in VERBAL and t.dep_ != "aux" and t.dep_ != "auxpass":
            return t
    return None


def _governing_verb(t):
    cur = t
    while cur.head.i != cur.i:
        cur = cur.head
        if cur.pos_ in VERBAL:
            return cur
    return cur if cur.pos_ in VERBAL else None


def _prev_sentence(sent):
    doc = sent.doc
    prev = None
    for s in doc.sents:
        if s.start >= sent.start:
            break
        prev = s
    return prev


def _is_perfect(verb) -> bool:
    return verb is not None and verb.tag_ == "VBN" and any(
        c.dep_ == "aux" and c.lemma_ == "have" for c in verb.children)


def _is_progressive(verb) -> bool:
    return verb is not None and verb.tag_ == "VBG" and any(
        c.dep_ == "aux" and c.lemma_ == "be" for c in verb.children)


class DiscourseRelationTagger(PromptEnrichmentMethod):
    method_id = "D08"
    version = "1.0.0"
    name = "Discourse Relation Tagging"
    description = "Açık söylem bağlaçları (connective lexicon + dependency) ile CAUSE/RESULT/CONTRAST/CONCESSION/TEMPORAL/CONDITION/PURPOSE ilişkileri ve NEGATION."
    default_config = {"max_arg_tokens": 30, "include_negation": True}

    # ── çıkarım ──────────────────────────────────────────────────────────────
    def _annotate(self, doc, cfg, warnings):
        rels = []
        seen = set()
        for ph, ptoks in _match_phrases(doc):
            rel = self._relation_for(ph, ptoks, warnings)
            if rel is None:
                continue
            args = self._arguments(ph, ptoks, rel)
            if args is None:
                warnings.append(f"no_args:{' '.join(ph)}@{ptoks[0].idx}")
                continue
            a1, a2 = (tokens_span(a, cfg.get("max_arg_tokens")) for a in args)
            if not a1 or not a2:
                continue
            key = (rel, a1["start"], a1["end"], a2["start"], a2["end"])
            if key in seen:
                continue
            seen.add(key)
            rels.append({
                "type": rel,
                "cue": {"text": " ".join(t.text for t in ptoks), "start": ptoks[0].idx,
                        "end": ptoks[-1].idx + len(ptoks[-1].text)},
                "arg1": a1, "arg2": a2,
                "sent": sent_index(ptoks[0]),
            })
        if cfg.get("include_negation", True):
            for n in negations(doc):
                rels.append({"type": "NEGATION", **n})
        rels.sort(key=lambda r: r["cue"]["start"])
        return rels

    def _relation_for(self, ph, ptoks, warnings):
        rel = LEXICON[ph]
        c = ptoks[0]
        word = " ".join(ph)
        if len(ph) > 1:
            return rel
        dep, head = c.dep_, c.head
        nxt = c.nbor(1) if c.i + 1 < len(c.doc) else None
        if nxt is not None and nxt.text in ("-", "–") :
            return None                                  # bileşik sözcük: "so-called", "after-school"
        if word == "so":
            if dep == "advmod" and head.pos_ in ("ADJ", "ADV"):
                return None                              # yoğunlaştırıcı: "so tired"
            if dep in ("cc", "advmod", "mark"):
                return "RESULT"
            return None
        if word == "since":
            if dep == "prep":
                return "TEMPORAL"                        # "since 1990", "since the war"
            if dep == "mark":
                main = _governing_verb(head) if head.dep_ != "ROOT" else None
                return "TEMPORAL" if _is_perfect(main) or _is_perfect(head.head) else "CAUSE"
            warnings.append(f"ambiguous_connective:since@{c.idx}")
            return None
        if word == "while":
            if dep == "mark" and _is_progressive(head):
                return "TEMPORAL"
            warnings.append(f"ambiguous_connective:while@{c.idx}")
            return None
        if word in ("if", "when", "whenever", "unless", "once", "until", "because",
                    "although", "whereas"):
            if dep == "mark" and head.dep_ in ("advcl", "ROOT", "conj"):
                return rel
            if word == "until" and dep == "prep":
                return rel
            if word in ("because", "although", "whereas", "unless") and dep in ("mark", "advmod"):
                return rel
            warnings.append(f"ambiguous_connective:{word}@{c.idx}")
            return None
        if word in ("before", "after"):
            if dep == "mark":
                return rel
            if dep == "prep" and any(ch.dep_ in ("pcomp", "pobj") for ch in c.children):
                return rel
            return None                                  # "the day before" vb. zarf kullanımı
        if word == "yet":
            return rel if dep == "cc" else None          # "not yet" hariç
        if word == "but":
            return rel if dep == "cc" or c.i == c.sent.start else None
        if word in ("then", "later", "afterwards", "meanwhile", "instead"):
            return rel if dep == "advmod" and head.pos_ in VERBAL else None
        if word == "despite":
            return rel if dep == "prep" else None
        return rel

    def _arguments(self, ph, ptoks, rel):
        """(arg1_tokens, arg2_tokens) veya None."""
        c = ptoks[0]
        sent = c.sent
        pset = set(ptoks)
        dep = c.dep_

        # 1) Zarf bağlaçlar / cümle başı 'But': Arg2 bulunduğu yan cümle, Arg1 önceki yan cümle/cümle
        if ph in ADVERBIAL or (ph == ("but",) and c.i == sent.start and dep != "cc") \
                or (ph == ("so",) and dep == "advmod"):
            clause = c.head if c.head.pos_ in VERBAL else sent.root
            if clause.dep_ == "conj":
                arg2 = _subtree(clause) - pset
                arg1 = _subtree(clause.head) - _subtree(clause) - pset
                return arg1, arg2
            # cümle ortası ("..., so he said ..."): Arg1 bağlaçtan önceki, Arg2 sonraki kısım
            before = [t for t in sent if t.i < c.i and t.pos_ not in ("PUNCT", "SPACE", "CCONJ")]
            after = [t for t in sent if t.i > ptoks[-1].i]
            if any(t.pos_ in VERBAL for t in before) and any(t.pos_ in VERBAL for t in after):
                return set(before), set(after)
            prev = _prev_sentence(sent)
            if prev is None:
                return None
            return set(prev), set(sent) - pset

        # 2) Sıralama bağlacı (cc): but / so / yet
        if dep == "cc":
            if c.i == sent.start:
                prev = _prev_sentence(sent)
                return (set(prev), set(sent) - pset) if prev is not None else None
            head = c.head
            conjs = [t for t in head.children if t.dep_ == "conj" and t.i > c.i and t.pos_ in VERBAL]
            if head.pos_ not in VERBAL or not conjs:
                return None                              # yan cümle düzeyinde değil ("small but strong")
            conj = conjs[0]
            arg2 = _subtree(conj) - pset
            arg1 = _subtree(head) - _subtree(conj) - pset
            return arg1, arg2

        # 3) Edat bağlaçlar: despite X, because of X, due to X, after/before X
        if dep == "prep" and ph not in CLAUSAL:
            arg2 = set()
            for t in ptoks:
                for ch in t.children:
                    if ch not in pset:
                        arg2 |= _subtree(ch)
            if not arg2:
                return None
            gov = _governing_verb(c)
            if gov is None:
                return None
            arg1 = _subtree(gov) - arg2 - pset - _subtree(c)
            return arg1, arg2

        # 4) Yan cümle bağlaçları (mark) ve çok kelimeli amaç/koşul ifadeleri
        sub = c.head if (c.head.pos_ in VERBAL and c.head.i > ptoks[-1].i) else _first_verb_after(ptoks, sent)
        if sub is None:
            return None
        arg2 = _subtree(sub) - pset
        main = _governing_verb(sub) if sub.dep_ != "ROOT" else None
        if main is None or main in arg2:
            # yan cümle kök: "Because he was late." → Arg1 önceki cümle, ya da cümlenin geri kalanı
            rest = set(sent) - arg2 - pset
            if any(t.pos_ in VERBAL for t in rest):
                return rest, arg2
            prev = _prev_sentence(sent)
            return (set(prev), arg2) if prev is not None else None
        arg1 = _subtree(main) - arg2 - pset
        return arg1, arg2

    # ── çıktı ────────────────────────────────────────────────────────────────
    def _render(self, annotations, cfg):
        lines = []
        for a in annotations:
            if a["type"] == "NEGATION":
                lines.append(f'- NEGATION: "{a["cue"]["text"]}" → {a["predicate"]["text"]}')
            else:
                lines.append(f'- {a["type"]} ("{a["cue"]["text"]}"): Arg1: "{a["arg1"]["text"]}" | '
                             f'Arg2: "{a["arg2"]["text"]}"')
        return "\n".join(lines)
