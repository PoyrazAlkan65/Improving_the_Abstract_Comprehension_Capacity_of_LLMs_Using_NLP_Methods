"""
Faz G (Tez V3) — hata mekanizmasını hedefleyen anlatı yöntemleri D17–D26.

Ortak kurallar (docs/reports/phaseG_nlp_methods_TR.md):
  * Girdi yalnız metin (D17/D25'te ayrıca seçenek METİNLERİ, yalnız ad bütünlüğü denetimi için). Doğru cevap,
    meta, model cevabı, soru kimliği, geçmiş başarı hiçbir yoldan girmez.
  * Prompt koşulu 'STRUCT': B00 + "Additional linguistic structure" bölümü. Rehber/yönlendirici cümle yok
    ("think step by step", "find the moral", "ignore literal meaning" vb. eklenmez). Bölüm boşsa (fallback)
    prompt B00 ile BİREBİR aynıdır ve fallback nedeni 'warnings' içinde 'fallback:<neden>' olarak kaydedilir.
  * D17 (yerine koyma) için 'REPLACE': B00 şablonu, anlatı metni anonimleştirilmiş sürümle; orijinal metin
    enrichment kaydında (original_text) korunur.
  * Token hedefi: compact 40 / standard 80 / extended 120 (approx_tokens). Satırlar bütün olarak eklenir,
    hiçbir ilişki/cümle yarıda kesilmez; hedef aşılacaksa düşük öncelikli satır atlanır.
"""
import re
import time

from ..common import approx_tokens, sha256
from .base import PromptEnrichmentMethod, nlp_model_id, parse
from . import narrative_core as NC

BUDGETS = {"compact": 40, "standard": 80, "extended": 120}


def fit_lines(lines, budget_name, min_lines=1):
    """lines: [(öncelik, sıra, metin)] → bütçeye sığan satırlar (sıra korunur). Hiçbir satır kesilmez.
    min_lines kadar en öncelikli satır, tek başına bütçeyi aşsa bile korunur (kayıt: over_budget)."""
    limit = BUDGETS.get(budget_name, budget_name if isinstance(budget_name, int) else 80)
    chosen, used = [], 0
    for pr, order, text in sorted(lines, key=lambda x: (x[0], x[1])):
        n = approx_tokens(text)
        if used + n <= limit or len(chosen) < min_lines:
            chosen.append((order, text))
            used += n
    chosen.sort()
    return [t for _, t in chosen], used > limit


def _q(span):
    return f'"{span["text"]}"' if span else "(not stated)"


class StructMethod(PromptEnrichmentMethod):
    """Faz G yöntemlerinin tabanı: analyze() önbelleğini kullanır, satır bütçesi ve fallback kaydı."""
    prompt_mode = "struct"
    version = "1.0.0"
    default_config = {"budget": "standard"}
    pilot = True

    def enrich(self, text, config=None):
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings, annotations, block, extra = [], [], "", {}
        try:
            A = NC.analyze(text)
            annotations, extra = self._extract(A, cfg, warnings)
            if annotations:
                lines = self._lines(A, annotations, cfg)
                kept, over = fit_lines(lines, cfg["budget"], cfg.get("min_lines", 1))
                if over:
                    warnings.append("over_budget_single_line")
                if len(kept) < len(lines):
                    warnings.append(f"budget_dropped_lines:{len(lines) - len(kept)}")
                block = "\n".join(kept)
        except Exception as e:  # noqa: BLE001 — NLP hatası prompt'u durdurmaz; B00'a döner
            warnings.append(f"nlp_error: {type(e).__name__}: {e}")
            annotations, block = [], ""
        if not block:
            if not any(w.startswith("fallback:") for w in warnings):
                warnings.append("fallback:no_reliable_structure")
        ms = (time.perf_counter() - t0) * 1000
        enriched = text if not block else f"{text}\n\n[Structure]\n{block}"
        out = {"method_id": self.method_id, "method_version": self.version, "original_text": text,
               "annotations": annotations, "annotation_block": block, "enriched_text": enriched,
               "processing_time_ms": round(ms, 2), "original_token_count": approx_tokens(text),
               "enriched_token_count": approx_tokens(enriched), "extra_tokens": approx_tokens(block),
               "fallback": not block, "warnings": warnings}
        out.update(extra)
        return out

    def _extract(self, A, cfg, warnings):
        raise NotImplementedError

    def _lines(self, A, annotations, cfg):
        raise NotImplementedError


# ── D18 ───────────────────────────────────────────────────────────────────────
class GoalOutcome(StructMethod):
    method_id = "D18"
    name = "Goal–Outcome Extraction"
    description = ("Bağımlılık tabanlı amaç (want/try/plan + xcomp, 'to/in order to' amaç yan cümlesi), eylem, açık "
                   "sonuç ve yalnız açık dilsel kanıtla amaç gerçekleşme durumu (yoksa UNKNOWN).")
    default_config = {"budget": "standard", "max_goals": 2}

    def _extract(self, A, cfg, warnings):
        doc, events = A["doc"], A["events"]
        out = []
        for g in A["goals"]:
            # eylem: amaç yan cümlesinde baş olay; amaç fiilinde aynı öznenin sonraki ilk gerçek olayı
            if g["kind"] == "purpose":
                head_tok = doc[g["goal_i"]].head
                action = NC.core_clause(doc, {"i": head_tok.i})
            else:
                actor = (g.get("actor") or {}).get("lemma")
                # eylem yalnız aynı aktörün (ya da zamirin) sonraki gerçek olayı; aktör bilinmiyorsa eylem yazılmaz
                nxt = [] if actor is None else [
                    e for e in events if e["i"] > g["goal_i"] and e["modality"] == "real" and not e["in_quote"]
                    and e["lemma"] not in NC.GOAL_VERBS and e["subject"] is not None
                    and (e["subject"]["lemma"] == actor or e["subject"]["lemma"] in NC.PERSON_PRONOUNS)]
                action = NC.core_clause(doc, nxt[0]) if nxt else None
            if g["status"] != "UNKNOWN":
                outcome = g["evidence"]["span"]
            else:
                ev, cue = NC.explicit_outcome(doc, events, A["cues"]["result"], after_i=g["goal_i"])
                outcome = NC.core_clause(doc, ev) if ev else None
            if action and outcome and action["start"] == outcome["start"]:
                action = None
            out.append({"type": "GOAL_OUTCOME", "actor": (g.get("actor") or {}).get("phrase"),
                        "goal": g["goal_span"], "goal_trigger": g["trigger"], "goal_kind": g["kind"],
                        "action": action, "outcome": outcome, "status": g["status"],
                        "evidence_kind": g["evidence_kind"], "sent": g["sent"]})
        if not out:
            warnings.append("fallback:no_goal")
            return [], {}
        known = [a for a in out if a["status"] != "UNKNOWN"]
        rest = [a for a in out if a["status"] == "UNKNOWN"]
        sel = (known + rest[::-1])[: cfg["max_goals"]]
        return sorted(sel, key=lambda a: a["goal"]["start"] if a["goal"] else 0), {}

    def _lines(self, A, anns, cfg):
        lines = []
        for k, a in enumerate(anns):
            pr = 0 if a["status"] != "UNKNOWN" else 1
            who = f' ({a["actor"]["text"]})' if a.get("actor") else ""
            lines.append((pr, k * 10, f"Goal{who}: {_q(a['goal'])}"))
            if a["action"]:
                lines.append((pr + 1, k * 10 + 1, f"Action: {_q(a['action'])}"))
            lines.append((pr, k * 10 + 2, f"Outcome: {_q(a['outcome'])}"))
            st = a["status"] if a["status"] == "UNKNOWN" else f'{a["status"]} (evidence: {a["evidence_kind"].replace("_", " ")})'
            lines.append((pr, k * 10 + 3, f"Goal status: {st}"))
        return lines


# ── D19 ───────────────────────────────────────────────────────────────────────
class NarrativePivot(StructMethod):
    method_id = "D19"
    name = "Narrative Pivot Detection"
    description = ("Ağırlıklı kanıt skoru (karşıtlık, karşıtlık yan cümlesi, konum, sonuç yüklemi, olumsuzluk değişimi, "
                   "amaç-sonuç uyumsuzluğu, durum değişimi, zaman geçişi) ile TEK kırılma noktası; en az bir güçlü kanıt "
                   "şart (son cümle tek başına seçilmez). Önceki olay / kırılma / sonraki sonuç metinden alıntıdır.")
    default_config = {"budget": "standard", "min_score": 2.5, "max_span_tokens": 30, "weights": None}

    def _extract(self, A, cfg, warnings):
        pv, cands = NC.select_pivot(A["doc"], A, cfg)
        if pv is None:
            warnings.append("fallback:no_pivot")
            return [], {"debug_candidates": cands}
        return [dict(pv, type="PIVOT")], {"debug_candidates": cands}

    def _lines(self, A, anns, cfg):
        a = anns[0]
        L = []
        if a["prior"]:
            L.append((1, 0, f"Prior event: {_q(a['prior'])}"))
        L.append((0, 1, f"Potential turning point (sentence {a['sent'] + 1}/{a['n_sents']}): {_q(a['turn'])}"))
        if a["after"]:
            L.append((2, 2, f"Subsequent outcome: {_q(a['after'])}"))
        return L


# ── D20 ───────────────────────────────────────────────────────────────────────
class TemporalReconstruction(StructMethod):
    method_id = "D20"
    name = "Temporal Event Reconstruction"
    description = ("Açık zaman işaretleri (after/before/until/while/as soon as, cümle başı later/earlier/then…, "
                   "geçmiş-mükemmel) ile BEFORE/SIMULTANEOUS ilişkileri; yalnız doğrulanmış kenarlarla kısmi topolojik "
                   "sıra, çelişki (döngü) kaydı. Varsayılan: yalnız anlatım sırası ≠ olay sırası (ters çevrilme) varsa yazılır.")
    default_config = {"budget": "standard", "render": "inversions", "max_events": 5}

    def _extract(self, A, cfg, warnings):
        doc, events = A["doc"], A["events"]
        g = A["tgraph"]
        ev = {e["i"]: e for e in events}
        if g["conflicts"]:
            warnings.append(f"temporal_conflicts:{len(g['conflicts'])}")
        if not g["edges"]:
            warnings.append("fallback:no_temporal_relation")
            return [], {}
        if cfg["render"] == "inversions" and not g["inversions"]:
            warnings.append("fallback:no_temporal_inversion")
            return [], {}
        nodes = sorted({x for e in g["edges"] for x in e})
        sims = [r for r in A["temporal"] if r["rel"] == "SIMULTANEOUS"]
        ann = {"type": "TEMPORAL", "text_order": nodes, "temporal_order": g["order"],
               "edges": [{"a": a, "b": b} for a, b in g["edges"]], "inversions": g["inversions"],
               "conflicts": g["conflicts"], "simultaneous": [(r["a"], r["b"]) for r in sims],
               "cues": [r["cue"] for r in A["temporal"]],
               "spans": {i: NC.core_clause(doc, ev[i], 12) for i in nodes if i in ev},
               "total_order": _is_total(g)}
        return [ann], {}

    def _lines(self, A, anns, cfg):
        a = anns[0]
        sp = a["spans"]
        nodes = a["text_order"][: cfg["max_events"]]
        order = [i for i in a["temporal_order"] if i in nodes]
        lab = {i: k + 1 for k, i in enumerate(nodes)}
        L = [(0, 0, "Text order: " + "; ".join(f"{lab[i]}. {_q(sp.get(i))}" for i in nodes))]
        if a["total_order"]:
            L.append((0, 1, "Temporal order: " + " → ".join(str(lab[i]) for i in order)))
        else:                                   # kısmi sıra: yalnız doğrulanmış 'önce' ilişkileri, zorla sıralanmaz
            pairs = [f"{lab[e['a']]} before {lab[e['b']]}" for e in a["edges"] if e["a"] in lab and e["b"] in lab]
            L.append((0, 1, "Temporal order (partial): " + "; ".join(pairs)))
        if a["simultaneous"]:
            pairs = [f"{lab[x]} ~ {lab[y]}" for x, y in a["simultaneous"] if x in lab and y in lab]
            if pairs:
                L.append((1, 2, "Simultaneous: " + ", ".join(pairs)))
        return L


def _is_total(g):
    order = g["order"]
    eset = set(g["edges"])
    return all((order[k], order[k + 1]) in eset for k in range(len(order) - 1)) if len(order) > 1 else True


# ── D21 ───────────────────────────────────────────────────────────────────────
class StateTransition(StructMethod):
    method_id = "D21"
    name = "State Transition Analysis"
    description = ("Durum değişimi fiil sözlüğü (Levin/VerbNet sınıflarına göre: sahiplik, bilgi, güven, sosyal ilişki, "
                   "fiziksel durum, erişilebilirlik, başarı/başarısızlık) + 'be/become + sıfat' açık durumları; varlık, "
                   "başlangıç (yalnız metinde açıksa), eylem, sonuç, boyut, geçiş türü.")
    default_config = {"budget": "standard", "max_transitions": 3}

    def _extract(self, A, cfg, warnings):
        tr = A["transitions"]
        if not tr:
            warnings.append("fallback:no_state_transition")
            return [], {}
        both = [t for t in tr if t["initial"] is not None]
        rest = [t for t in tr if t["initial"] is None]
        sel = (both + rest[::-1])[: cfg["max_transitions"]]
        return [dict(t, type="STATE_TRANSITION") for t in sorted(sel, key=lambda t: t["i"])], {}

    def _lines(self, A, anns, cfg):
        L = []
        for k, t in enumerate(anns):
            pr = 0 if t["initial"] else 1
            parts = [f"Entity: {t['entity']}", f"{t['dimension']}: {t['transition']}"]
            if t["initial"]:
                parts.append(f"initial: {_q(t['initial'])}")
            if t["action"]:
                parts.append(f"action: {_q(t['action'])}")
            if t["final"]:
                parts.append(f"final: {_q(t['final'])}")
            L.append((pr, k, " | ".join(parts)))
        return L


# ── D22 ───────────────────────────────────────────────────────────────────────
class RelationalAbstraction(StructMethod):
    method_id = "D22"
    name = "Relational Abstraction"
    description = ("Yüklem-argüman soyutlaması: ilişki sözlüğü (GIVE, HELP, HARM, DECEIVE, …; Levin/VerbNet sınıfları) "
                   "ile PRED(ARG...) ; tutarlı argüman kimlikleri (PERSON_k / ANIMAL_k / RESOURCE_k …, WordNet "
                   "sözlükbilim sınıfı), olumsuzluk / koşul / gerçekleşmemiş amaç işaretli. Yalnız anlatı; seçeneklere dokunmaz.")
    default_config = {"budget": "standard", "max_relations": 6, "legend": True, "min_relations": 1}

    def _extract(self, A, cfg, warnings):
        rels = A["relations"]
        if len(rels) < cfg["min_relations"]:
            warnings.append("fallback:no_relation")
            return [], {}
        return [dict(r, type="RELATION") for r in rels], {"arg_ids": A["arg_ids"]}

    @staticmethod
    def fmt(r):
        s = f"{r['predicate']}({', '.join(r['args'])})"
        if r["negated"]:
            s = "NOT " + s
        tag = {"conditional": " [conditional]", "unrealized_goal": " [intended, not stated as done]",
               "modal": " [modal]", "reported": " [reported, not asserted]"}.get(r["modality"], "")
        return s + tag

    def _lines(self, A, anns, cfg):
        L = []
        # gerçekleşmiş, olumsuz olmayan ilişkiler önce; aynı biçimli tekrarlar atılır
        seen = set()
        for k, r in enumerate(anns[: cfg["max_relations"] * 2]):
            s = self.fmt(r)
            if s in seen:
                continue
            seen.add(s)
            pr = 0 if r["modality"] == "real" else 1
            L.append((pr, k, s))
        L = sorted(L, key=lambda x: (x[0], x[1]))[: cfg["max_relations"]]
        if cfg["legend"]:
            used = {a for _, _, s in L for a in re.findall(r"\b[A-Z]+_\d+\b", s)}
            persons = A["persons"]["ids"]
            inv = {v: k for k, v in persons.items()}
            inv.update({v: k for k, v in A["arg_ids"].items()})
            leg = [f"{i} = {inv[i]}" for i in sorted(used, key=lambda x: (x.split('_')[0], int(x.split('_')[1])))
                   if i in inv]
            if leg:
                L.append((2, 99, "Arguments: " + "; ".join(leg)))
        return L


# ── D23 ───────────────────────────────────────────────────────────────────────
class CounterExpectation(StructMethod):
    method_id = "D23"
    name = "Counter-Expectation Detection"
    description = ("Açık beklenti (expect/think/believe/sure + yan cümle) veya amaç/girişim (D18 ortak altyapı) ile "
                   "sonraki gerçek olay arasındaki açık uyumsuzluk: olumsuzlanmış beklenen yüklem, WordNet zıt anlamlısı, "
                   "başarısızlık fiili. Dünya bilgisi gerektiren beklenti üretilmez.")
    default_config = {"budget": "standard", "max_items": 2}

    def _extract(self, A, cfg, warnings):
        c = A["counter"]
        if not c:
            warnings.append("fallback:no_explicit_counter_expectation")
            return [], {}
        return [dict(x, type="COUNTER_EXPECTATION") for x in c[: cfg["max_items"]]], {}

    def _lines(self, A, anns, cfg):
        L = []
        for k, a in enumerate(anns):
            x = a["expected"]
            lab = {"expectation": "Expected", "intention": "Intended", "attempt": "Attempted"}[x["kind"]]
            L.append((0, k * 10, f"{lab} (sentence {x['sent'] + 1}): {_q(x['span'])}"))
            L.append((0, k * 10 + 1, f"Actual (sentence {a['actual_sent'] + 1}): {_q(a['actual'])}"))
            ev = a["evidence"].replace("_", " ") + ("; contrast marker" if a["contrast"] else "")
            L.append((1, k * 10 + 2, f"Mismatch evidence: {ev}"))
        return L


# ── D24 ───────────────────────────────────────────────────────────────────────
class StructuralCompression(StructMethod):
    method_id = "D24"
    name = "Narrative Structural Compression"
    description = ("Ekstraktif, deterministik olay iskeleti: her ana yüklem için metinden alınmış çekirdek yan cümle "
                   "(özne + yardımcı/olumsuzluk + fiil + nesne); koşul/amaç işaretli; orijinal metin korunur, iskelet eklenir.")
    default_config = {"budget": "standard", "include_quotes": False, "min_events": 2}

    def _extract(self, A, cfg, warnings):
        doc = A["doc"]
        out = []
        seen = set()
        for e in A["events"]:
            if e["in_quote"] and not cfg["include_quotes"]:
                continue
            if e["dep"] in ("xcomp", "acl", "relcl", "pcomp") or e["modality"] == "unrealized_goal" and e["dep"] != "ROOT":
                continue                        # amaç/xcomp içerik baş olayın yan cümlesinde zaten var
            sp = NC.core_clause(doc, e, 14)
            if not sp or len(sp["text"].split()) < 2 or any(sp["text"] in x for x in seen):
                continue                        # önceki olayın çekirdeğinde zaten var (ccomp/xcomp tekrarı)
            seen.add(sp["text"])
            out.append({"type": "EVENT", "i": e["i"], "span": sp, "dep": e["dep"], "modality": e["modality"],
                        "negated": e["negated"], "sent": e["sent"]})
        if len(out) < cfg["min_events"]:
            warnings.append("fallback:too_few_events")
            return [], {}
        n_orig = approx_tokens(A["doc"].text)
        n_skel = sum(approx_tokens(a["span"]["text"]) for a in out)
        return out, {"compression_ratio": round(n_skel / n_orig, 3) if n_orig else None}

    def _lines(self, A, anns, cfg):
        L = []
        for k, a in enumerate(anns):
            pr = 0 if a["dep"] in ("ROOT", "conj") else 1
            tag = {"conditional": " [conditional]", "modal": " [modal]"}.get(a["modality"], "")
            L.append((pr, k, f"Event: {a['span']['text']}{tag}"))
        # 'Event k' numarası bütçe seçiminden SONRA verilir
        return L

    def enrich(self, text, config=None):
        out = super().enrich(text, config)
        if out["annotation_block"]:
            lines = out["annotation_block"].split("\n")
            out["annotation_block"] = "\n".join(f"Event {k + 1}:{l[len('Event:'):]}" for k, l in enumerate(lines))
            out["enriched_text"] = f"{text}\n\n[Structure]\n{out['annotation_block']}"
            out["extra_tokens"] = approx_tokens(out["annotation_block"])
            out["enriched_token_count"] = approx_tokens(out["enriched_text"])
        return out


# ── D17 ───────────────────────────────────────────────────────────────────────
class Delexicalization(PromptEnrichmentMethod):
    """Kişi özel adlarını tutarlı yer tutucularla değiştirir. Yalnız güvenilir adlar: spaCy PERSON + her geçişte büyük
    harf + önünde belirleyici yok ('the Fox' gibi hayvan karakterleri ve anlam taşıyan unvanlar korunur).
    Belirsiz kısa ad (birden çok tam ada uyan) veya seçeneklerde geçen ad varsa dönüşüm YAPILMAZ (fallback)."""
    method_id = "D17"
    version = "1.0.0"
    name = "Narrative Delexicalization (replacement)"
    description = ("Güvenilir kişi adlarını PERSON_k ile tutarlı değiştirir (NER eklemez); prompt'ta anlatı "
                   "anonimleştirilmiş sürümle yer değiştirir, orijinal veri katmanında korunur. Belirsiz eşleşme / "
                   "seçeneklerle ad çakışmasında B00'a döner.")
    default_config = {"mode": "replace"}
    pairwise = True
    prompt_mode = "replace"
    pilot = True

    def cache_key(self, text, config=None, choices=None):
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), text, list(choices or []))

    def delexicalize(self, text, choices=None):
        doc = parse(text)
        P = NC.person_entities(doc)
        warnings = []
        if not P["ids"]:
            return None, P, ["fallback:no_person_name"]
        if P["ambiguous"]:
            return None, P, [f"fallback:ambiguous_name:{','.join(P['ambiguous'])}"]
        # güvenilirlik: her geçiş büyük harfle ve belirleyicisiz
        forms = {}
        for canon, pid in P["ids"].items():
            forms[canon] = pid
            for short, c in P["canon"].items():
                if c == canon and short != canon:
                    forms[short] = pid
        for f in list(forms):
            if re.search(rf"\b(?:the|a|an|The|A|An)\s+{re.escape(f)}\b", text) or \
                    re.search(rf"\b{re.escape(f.lower())}\b", text) or \
                    re.search(rf"\b(?:in|at|from|near|into|of)\s+{re.escape(f)}\b", text):   # yer adı olasılığı
                warnings.append(f"skip_unreliable_name:{f}")
                pid = forms.pop(f)
                # aynı kişinin başka biçimi kalırsa bütünlük bozulur → tamamen geri dön
                if any(v == pid for v in forms.values()):
                    return None, P, warnings + ["fallback:partial_name_reliability"]
        if not forms:
            return None, P, warnings + ["fallback:no_reliable_person_name"]
        for c in choices or []:
            for f in forms:
                if re.search(rf"\b{re.escape(f)}\b", c):
                    return None, P, warnings + ["fallback:name_in_options"]
        pat = re.compile(r"\b(" + "|".join(sorted(map(re.escape, forms), key=len, reverse=True)) + r")\b")
        mentions = [{"text": m.group(1), "start": m.start(1), "end": m.end(1), "id": forms[m.group(1)]}
                    for m in pat.finditer(text)]
        new = pat.sub(lambda m: forms[m.group(1)], text)
        return {"text": new, "mapping": {f: forms[f] for f in forms}, "mentions": mentions}, P, warnings

    def enrich(self, text, config=None):
        return self.enrich_pair(text, [], config)

    def enrich_pair(self, text, choices, config=None):
        cfg = self.config(config)
        t0 = time.perf_counter()
        try:
            res, P, warnings = self.delexicalize(text, choices)
        except Exception as e:  # noqa: BLE001
            res, warnings = None, [f"nlp_error: {type(e).__name__}: {e}", "fallback:nlp_error"]
        ann = [] if res is None else [{"type": "DELEX", "name": k, "id": v} for k, v in res["mapping"].items()]
        block = ""
        if res is not None and cfg["mode"] == "supplementary":
            block = "Narrative with person names replaced by consistent placeholders:\n" + res["text"]
        ms = (time.perf_counter() - t0) * 1000
        rep = None if res is None else res["text"]
        enriched = text if not block else f"{text}\n\n[Structure]\n{block}"
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "original_choices": list(choices), "annotations": ann, "annotation_block": block,
                "replacement_text": rep if cfg["mode"] == "replace" else None,
                "mentions": [] if res is None else res["mentions"],
                "enriched_text": enriched, "processing_time_ms": round(ms, 2),
                "original_token_count": approx_tokens(text), "enriched_token_count": approx_tokens(enriched),
                "extra_tokens": approx_tokens(block) if block else (
                    0 if rep is None else approx_tokens(rep) - approx_tokens(text)),
                "fallback": res is None, "warnings": warnings}


class DelexicalizationSupplementary(Delexicalization):
    method_id = "D17-sup"
    name = "Narrative Delexicalization (supplementary)"
    description = "D17 ile aynı eşleme; anlatı korunur, anonimleştirilmiş sürüm ek bölüm olarak verilir."
    default_config = {"mode": "supplementary"}
    prompt_mode = "struct"


# ── D25 ───────────────────────────────────────────────────────────────────────
DEFAULT_RULES = [
    {"rule": "reliable_temporal_inversion", "method": "D20", "when": {"temporal_inversions": 1}},
    {"rule": "explicit_goal_and_outcome", "method": "D18", "when": {"goals_with_status": 1}},
    {"rule": "reliable_state_transition", "method": "D21", "when": {"state_transitions_both": 1}},
    {"rule": "reliable_narrative_pivot", "method": "D19", "when": {}},
    {"rule": "high_entity_density", "method": "D17", "when": {"person_count": 2}},
    {"rule": "reliable_relational_structure", "method": "D22", "when": {"relation_count": 2}},
]


class AdaptiveRouting(PromptEnrichmentMethod):
    """Metnin dilsel özniteliklerine göre EN FAZLA BİR yöntem seçer; kurallar sıralı ve yapılandırılabilir.
    Karar girdisi yalnız narrative_core.features(text) + aday yöntemin fallback durumu. Doğru cevap, model cevabı,
    geçmiş doğruluk, soru kimliği, benchmark cevap dağılımı, insan etiket kararı, S1/S4 etiketi KULLANILMAZ.
    Seçenek metinleri yalnız D17'nin ad bütünlüğü denetimine gider."""
    method_id = "D25"
    version = "1.0.0"
    name = "Adaptive NLP Routing"
    description = ("Deterministik, açıklanabilir kural sırası (zaman ters çevrilmesi→D20, açık amaç+sonuç→D18, iki "
                   "durumlu geçiş→D21, güvenilir kırılma→D19, çok kişi→D17, ilişki yoğunluğu→D22, aksi B00). "
                   "Kurallar config ile değiştirilir; nihai değerlendirmeden önce dondurulur (rules_frozen).")
    # 2026-12-19: Faz G ücretli koşularından ÖNCE donduruldu (ön kayıt: docs/reports/phaseG_preregistration_TR.md).
    # Kurallar değişirse version artırılmalı ve yeni (bağımsız) bir değerlendirme kümesi kullanılmalı.
    default_config = {"rules": DEFAULT_RULES, "rules_frozen": True, "budget": "standard"}
    pairwise = True
    prompt_mode = "route"
    pilot = True

    def cache_key(self, text, config=None, choices=None):
        return sha256(self.method_id, self.version, self.config(config), nlp_model_id(), text, list(choices or []))

    def enrich(self, text, config=None):
        return self.enrich_pair(text, [], config)

    def enrich_pair(self, text, choices, config=None):
        from . import registry
        cfg = self.config(config)
        t0 = time.perf_counter()
        warnings, route = [], None
        try:
            feats = NC.features(text)
        except Exception as e:  # noqa: BLE001
            feats, warnings = {}, [f"nlp_error: {type(e).__name__}: {e}"]
        tried = []
        for r in cfg["rules"] if feats else []:
            if not all(feats.get(k, 0) >= v for k, v in r["when"].items()):
                tried.append({"rule": r["rule"], "result": "condition_false"})
                continue
            m = registry.get(r["method"])
            sub = {"budget": cfg["budget"]} if isinstance(m, StructMethod) else {}
            out = m.enrich_pair(text, choices, m.config(sub)) if getattr(m, "pairwise", False) \
                else m.enrich(text, m.config(sub))
            if out.get("fallback"):
                tried.append({"rule": r["rule"], "result": "method_fallback",
                              "why": [w for w in out["warnings"] if w.startswith("fallback:")]})
                continue
            route = {"rule": r["rule"], "method": r["method"], "out": out}
            tried.append({"rule": r["rule"], "result": "selected"})
            break
        ms = (time.perf_counter() - t0) * 1000
        block = rep = None
        if route:
            block = route["out"]["annotation_block"] or ""
            rep = route["out"].get("replacement_text")
            reason = f"{route['rule']} → {route['method']}"
        else:
            block, reason = "", "no rule fired → B00"
            warnings.append("fallback:no_rule_fired")
        enriched = text if not block else f"{text}\n\n[Structure]\n{block}"
        return {"method_id": self.method_id, "method_version": self.version, "original_text": text,
                "original_choices": list(choices),
                "annotations": [] if not route else [{"type": "ROUTE", "selected_method": route["method"],
                                                      "rule": route["rule"]}],
                "annotation_block": block, "replacement_text": rep,
                "routing": {"features": feats, "selected_method": route["method"] if route else "B00",
                            "applied_rule": route["rule"] if route else None, "reason": reason, "trace": tried,
                            "rules_frozen": cfg["rules_frozen"]},
                "enriched_text": enriched, "processing_time_ms": round(ms, 2),
                "original_token_count": approx_tokens(text), "enriched_token_count": approx_tokens(enriched),
                "extra_tokens": (approx_tokens(block) if block else
                                 (0 if not rep else approx_tokens(rep) - approx_tokens(text))),
                "fallback": route is None, "warnings": warnings}


# ── D26 ───────────────────────────────────────────────────────────────────────
class HybridRelational(StructMethod):
    """Yapılandırılabilir bileşen kombinasyonu. Pilotta ETKİN DEĞİL: bireysel yöntemlerin önizleme/pilot sonuçlarından
    sonra kullanıcı onayıyla açılır (registry.PHASEG_PILOT dışında). Tekrar eden bilgi (aynı kaynak aralık) atılır."""
    method_id = "D26"
    name = "Hybrid Relational Abstraction"
    description = ("Seçilmiş bileşenlerin (varsayılan D18 + D21 + D22) tekilleştirilmiş tek yapı bölümü; ablation için "
                   "D26-x18 / -x21 / -x22 (birer bileşen çıkarılmış) varyantları. Pilotta kapalı.")
    default_config = {"budget": "extended", "components": ["D18", "D21", "D22"]}
    pilot = False
    SECTION = {"D18": "Goal and outcome", "D19": "Turning point", "D20": "Temporal order",
               "D21": "State transition", "D22": "Relational structure"}

    def _extract(self, A, cfg, warnings):
        from . import registry
        anns = []
        for c in cfg["components"]:
            m = registry.get(c)
            out = m.enrich(A["doc"].text, m.config({"budget": "extended"}))
            if out.get("fallback"):
                warnings.append(f"component_fallback:{c}")
                continue
            anns.append({"type": "COMPONENT", "component": c, "block": out["annotation_block"]})
        if not anns:
            warnings.append("fallback:all_components_empty")
        return anns, {}

    def _lines(self, A, anns, cfg):
        L, seen = [], set()
        for k, a in enumerate(anns):
            body = []
            for line in a["block"].split("\n"):
                quoted = tuple(re.findall(r'"([^"]+)"', line)) or (line,)
                if any(q in seen for q in quoted):
                    continue                        # aynı alıntı başka bileşende verildi
                seen.update(quoted)
                body.append(line)
            if body:
                L.append((k, k, f"{self.SECTION[a['component']]}:\n" + "\n".join(body)))
        return L


class HybridAblation(HybridRelational):
    def __init__(self, drop):
        self.drop = drop
        self.method_id = f"D26-x{drop[1:]}"
        self.name = f"Hybrid Relational Abstraction without {drop}"
        self.description = f"D26 ablation: {drop} bileşeni çıkarılmış."
        self.default_config = {"budget": "extended",
                               "components": [c for c in HybridRelational.default_config["components"] if c != drop]}
