"""
D11 — Narrative Turning-Point Extraction (kural tabanlı).

Faz D bulgusu (S1, öz yanlış çıkarımı): modeller hikâyenin SON KIVRIMINI (coda, ironi, sondaki
söz) atlayıp dersi ana olay örgüsünden çıkarıyor. Bu yöntem metindeki dönüm noktası adaylarını
ayrı bir blokta gösterir; yorum veya ders üretmez, yalnızca metinden alıntı yapar.

Etiketler:
  ENDING          Son cümle (kısa ise son iki cümle). Her metinde vardır.
  TURN            Karşıtlık/dönüş bağlacından sonraki yan cümle: but, however, yet, instead,
                  nevertheless, still (cümle başı), suddenly, unfortunately, ... ; hikâyenin
                  son yarısındakiler öncelikli, en fazla `max_turns`.
  RESOLUTION      Hikâyenin ikinci yarısında sonuç/kapanış işaretiyle başlayan cümle: finally, in the end, at last,
                  eventually, from then on, ever since, never again.
  CLOSING_SPEECH  Son iki cümlede ya da metnin son çeyreğinde doğrudan konuşma ("...") — fabllarda ders çoğu zaman
                  bir karakterin son sözündedir.

Konum bilgisi (cümle no / toplam) verilir; hangi kısmın "önemli" olduğu iddia edilmez.
Doğru cevap bilgisi kullanılmaz: girdi yalnızca metindir.
"""
import re

from .base import PromptEnrichmentMethod, tokens_span

TURN_CUES = {
    ("but",), ("however",), ("yet",), ("instead",), ("nevertheless",), ("nonetheless",),
    ("still",), ("suddenly",), ("unfortunately",), ("ironically",), ("unexpectedly",),
    ("to", "his", "surprise"), ("to", "her", "surprise"), ("to", "their", "surprise"),
    ("only", "to"), ("in", "fact"), ("on", "the", "contrary"),
}
RESOLUTION_CUES = {
    ("finally",), ("eventually",), ("in", "the", "end"), ("at", "last"), ("at", "the", "end"),
    ("from", "then", "on"), ("ever", "since"), ("never", "again"), ("in", "the", "long", "run"),
    ("from", "that", "day"), ("after", "that"),
}
# yalnız cümle başında / yan cümle başında anlamlı olanlar (aksi halde çok gürültülü)
SENT_INITIAL_ONLY = {("still",), ("yet",), ("in", "fact"), ("after", "that")}
_ALL = sorted([(c, "TURN") for c in TURN_CUES] + [(c, "RESOLUTION") for c in RESOLUTION_CUES],
              key=lambda x: len(x[0]), reverse=True)
QUOTE_RE = re.compile(r'["“]([^"”]{3,400})["”]')
# tek tırnak: açılış boşluk/başlangıç/iki nokta/virgül sonrası ve büyük harfle; kapanış noktalama + tırnak
# (içerideki kesme işaretleri — I'm, don't — kapanış sayılmaz)
SQUOTE_RE = re.compile(r"(?:^|(?<=[\s:,]))['‘]([A-Z][^\n]{2,400}?[.,!?])['’](?=\s|$|[)\]])")


def _clause_after(cue_toks, sent):
    """Bağlaçtan sonraki yan cümle: cümle sonuna ya da bir sonraki koordinasyon/noktalı virgüle kadar."""
    last = cue_toks[-1].i
    toks = []
    for t in sent:
        if t.i <= last:
            continue
        if t.text in (";",) and toks:
            break
        toks.append(t)
    return toks


class TurningPointExtractor(PromptEnrichmentMethod):
    method_id = "D11"
    version = "1.0.0"
    name = "Narrative Turning-Point Extraction"
    description = ("Kural tabanlı dönüm noktası adayları: son cümle (ENDING), karşıtlık bağlacı sonrası "
                   "(TURN), kapanış işareti (RESOLUTION), sondaki doğrudan konuşma (CLOSING_SPEECH).")
    default_config = {"max_turns": 3, "max_span_tokens": 40, "short_ending_tokens": 8,
                      "closing_speech_fraction": 0.25, "closing_speech_sents": 2, "min_resolution_position": 0.5, "min_turn_position": 0.0}

    def _annotate(self, doc, cfg, warnings):
        sents = [s for s in doc.sents if s.text.strip()]
        n = len(sents)
        if n == 0:
            return []
        text = doc.text
        out = []
        maxtok = cfg["max_span_tokens"]

        # ENDING: son cümle; çok kısaysa ("He was right.") son iki cümle
        last = sents[-1]
        end_toks = list(last)
        first_idx = n - 1
        if len([t for t in last if not t.is_punct]) < cfg["short_ending_tokens"] and n >= 2:
            end_toks = list(sents[-2]) + end_toks
            first_idx = n - 2
        span = tokens_span(end_toks, maxtok)
        if span:
            out.append({"type": "ENDING", "span": span, "sent": first_idx, "n_sents": n})

        # TURN / RESOLUTION
        cands = []
        lows = [t.lower_ for t in doc]
        used = set()
        for i in range(len(doc)):
            if i in used:
                continue
            for cue, kind in _ALL:
                k = len(cue)
                if tuple(lows[i:i + k]) != cue:
                    continue
                toks = [doc[j] for j in range(i, i + k)]
                sent = toks[0].sent
                if any(t.sent != sent for t in toks):
                    continue
                prev = doc[i - 1] if i > 0 else None
                at_clause_start = i == sent.start or (prev is not None and (prev.is_punct or prev.pos_ == "CCONJ"))
                if cue in SENT_INITIAL_ONLY and not at_clause_start:
                    continue
                if cue == ("but",) and toks[0].dep_ not in ("cc",) and i != sent.start:
                    continue                                  # "nothing but", "all but"
                if cue == ("still",) and toks[0].pos_ != "ADV":
                    continue
                if cue == ("only", "to") and not (i + k < len(doc) and doc[i + k].pos_ == "VERB"):
                    continue
                clause = _clause_after(toks, sent)
                if len([t for t in clause if not t.is_punct]) < 2:
                    continue
                sp = tokens_span(clause, maxtok)
                if not sp:
                    continue
                s_idx = next(j for j, s in enumerate(sents) if s.start <= i < s.end) if any(
                    s.start <= i < s.end for s in sents) else -1
                cands.append({"type": kind, "cue": {"text": " ".join(t.text for t in toks),
                                                    "start": toks[0].idx,
                                                    "end": toks[-1].idx + len(toks[-1].text)},
                              "span": sp, "sent": s_idx, "n_sents": n})
                used |= set(range(i, i + k))
                break
        pos_min = cfg["min_turn_position"]
        turns = [c for c in cands if c["type"] == "TURN" and (n <= 1 or c["sent"] / max(n - 1, 1) >= pos_min)]
        turns = sorted(turns, key=lambda c: -c["cue"]["start"])[: cfg["max_turns"]]   # sondakiler öncelikli
        rpos = cfg["min_resolution_position"]          # "Friday finally arrived" (açılış) kapanış değildir
        res = [c for c in cands if c["type"] == "RESOLUTION" and (n <= 1 or c["sent"] / (n - 1) >= rpos)][-2:]
        out += sorted(turns + res, key=lambda c: c["cue"]["start"])

        # CLOSING_SPEECH: son çeyrekteki tırnak içi konuşma (en fazla 2, sondan)
        cutoff = int(len(text) * (1 - cfg["closing_speech_fraction"]))
        k = min(cfg["closing_speech_sents"], n)
        cutoff = min(cutoff, sents[n - k].start_char)          # son iki cümle ya da son çeyrek
        speech = []
        matches = sorted(list(QUOTE_RE.finditer(text)) + list(SQUOTE_RE.finditer(text)), key=lambda m: m.start())
        for m in matches:
            if m.end() > cutoff:                      # alıntı kapanış penceresinde bitiyor (çok cümleli olabilir)
                inner = m.group(1).strip()
                if len(inner.split()) >= 3:
                    speech.append({"type": "CLOSING_SPEECH",
                                   "span": {"text": inner, "start": m.start(1), "end": m.end(1)}})
        out += speech[-2:]
        if not cands:
            warnings.append("no_turn_cue")
        return out

    def _render(self, annotations, cfg):
        lines = []
        for a in annotations:
            t = a["type"]
            if t == "ENDING":
                lines.append(f'- ENDING (sentence {a["sent"] + 1}/{a["n_sents"]}): "{a["span"]["text"]}"')
            elif t in ("TURN", "RESOLUTION"):
                lines.append(f'- {t} ("{a["cue"]["text"]}", sentence {a["sent"] + 1}/{a["n_sents"]}): '
                             f'"{a["span"]["text"]}"')
            elif t == "CLOSING_SPEECH":
                lines.append(f'- CLOSING_SPEECH: "{a["span"]["text"]}"')
        return "\n".join(lines)
