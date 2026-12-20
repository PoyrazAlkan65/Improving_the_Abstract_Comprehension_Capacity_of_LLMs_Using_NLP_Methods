"""PUM 02 — D27 filtre denetimi (aşırı / eksik süzme), D27 1.1.0 adayları, F01 biçim kontrolü ve deney hazırlığı.

    cd 2026_Tez
    python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum \
        --start-sha <kısa SHA> --code-sha <kısa SHA> [--run-id <id>] [--sources-root ..]

Yeni model çağrısı, ücretli koşu, canlı DB ve faz onayı YOK. Girdiler: Data_export Excel dökümü (salt-okunur,
başta/sonda SHA-256), PUM 01 koşusu (salt-okunur, manifest hash'leriyle doğrulanır), kayıtlı kör denetim CSV'si,
kaynak benchmark dosyaları (yalnız aday havuzu için). Etiketlere yalnız değerlendirme katmanı (bu dosyadaki
`evaluate_*` fonksiyonları) erişir; yöntemler yalnız enrich(text, config) ile çalışır.
"""
import csv
import datetime as dt
import json
import os
import platform
import random
import re
import sys
import time
from collections import Counter, defaultdict

from ..common import approx_tokens, parse_answer, parse_final_answer, sha256
from ..prompts import STRUCT_HEADER, TASKS, build_prompt, letters_for, prompt_hash
from . import SCHEMA_VERSION
from . import blind as B
from . import d22_audit as A
from . import d27_preview as P
from . import format_experiment as FX
from . import writers as W
from . import xlsx_io

PUM01_RUN = "20261220T001555Z-6c00905"
HUMAN_D27 = "human_decisions/d27_relations_v1.csv"
N_BOOT = 10000
SEED = 42
COMBOS = [(s, r, a) for s in (1, 0) for r in (1, 0) for a in (1, 0)]
# referans denetimleri (pum_prompt/02 §0) — yalnız integrity.json'da beklenen/gözlenen karşılaştırması için
REF = {"g3_questions": 152, "g3_pairs": 456, "d22_applied": 82, "d27_applied": 45, "d27_xsal_applied": 65,
       "sent_relations": 154, "audit_correct": 75, "audit_wrong": 65, "audit_uncertain": 14,
       "d27_correct_kept": 36, "d27_wrong_rejected": 45, "d27_cc_rejected": 23, "d27_wrong_kept": 20,
       "net_gain_excl_300007": 0}
TEST_IDS = "tests/test_pum02.py"


def combo(ver, s, r, a):
    return f"{ver}[s{s}r{r}a{a}]"


def variant_specs():
    """ad → (registry kimliği, config üstü, aile). 'D27' = D27 1.0.0 [s1r1a1]; 'D27v11' = birleşik aday."""
    V = {"D22": ("D22", None, "reference")}
    for ver, mid in (("D27", "D27"), ("D27v11", "D27v11")):
        for s, r, a in COMBOS:
            V[combo(ver, s, r, a)] = (mid, {"sense_filter": bool(s), "role_check": bool(r), "salience_filter": bool(a)},
                                      f"ablation:{ver}")
    V["D27v11-sal"] = ("D27v11-sal", None, "candidate")
    V["D27v11-sr"] = ("D27v11-sr", None, "candidate")
    V["D27v11[order]"] = ("D27v11", {"peripheral_policy": "order"}, "sensitivity")
    V["F01"] = ("F01", None, "control")
    return V


ALIASES = {"D27": combo("D27", 1, 1, 1), "D27v11": combo("D27v11", 1, 1, 1)}
MAIN = ["D22", "D27", "D27v11-sal", "D27v11-sr", "D27v11", "D27v11[order]"]


def vkey(name):
    return ALIASES.get(name, name)


# ── 1. yöntem çalıştırma (etiketsiz) ────────────────────────────────────────────
def run_variants(texts):
    """texts: {qid: anlatı}. Dönüş: {varyant: {qid: çıktı}}, {varyant: config}. Etiket/soru bilgisi GİRMEZ."""
    from ..nlp import registry
    from ..nlp.cara11 import CARA11
    specs = variant_specs()
    out, cfgs = {}, {}
    for name, (mid, over, _) in specs.items():
        m = registry.get(mid)
        cfgs[name] = {"method_id": mid, "version": m.version, "config": m.config(over)}
        out[name] = {}
        for qid, text in texts.items():
            t0 = time.perf_counter()
            o = m.enrich(text, over)
            o["_wall_ms"] = (time.perf_counter() - t0) * 1000
            out[name][qid] = o
    # 1.0.0 mantığı + 'triggered' kaydı (her denetim, ilk elemeden sonra da) ve hepsi sağken önem
    diag = CARA11("D27diag", sal_fix=False, sr_fix=False)
    out["_diag_v10"] = {q: diag.enrich(t) for q, t in texts.items()}
    out["_diag_v10_allalive"] = {q: diag.enrich(t, {"sense_filter": False, "role_check": False,
                                                     "salience_filter": False}) for q, t in texts.items()}
    return out, cfgs


def final_status(o, max_rel):
    """Aday → rejected | sent | not_sent_duplicate | not_sent_max_relations | not_sent_budget."""
    lines = set(o["annotation_block"].split("\n")) if o["annotation_block"] else set()
    seen, uniq, st = set(), 0, {}
    kept = [t for t in o.get("trace", []) if t["decision"] != "reject"]
    n_unique = len({t["line"] for t in kept})
    for t in o.get("trace", []):
        k = t["candidate_index"]
        if t["decision"] == "reject":
            st[k] = "rejected"
        elif t["line"] in seen:
            st[k] = "not_sent_duplicate"
        else:
            seen.add(t["line"])
            uniq += 1
            st[k] = "sent" if t["line"] in lines else (
                "not_sent_max_relations" if n_unique > max_rel else "not_sent_budget")
    return st


def decisions(runs, cfgs, rels_by_q):
    """{varyant: {relation_id: {...}}}; D22 = PUM 01 envanterindeki gönderim durumu."""
    D = {}
    for name in runs:
        if name.startswith("_"):
            continue
        D[name] = {}
        if name == "D22":
            for q, rs in rels_by_q.items():
                for r in rs:
                    D[name][r["relation_id"]] = {"decision": "accept" if r["send_status"] == "sent" else "reject",
                                                 "first_reason": None if r["send_status"] == "sent" else r["send_status"],
                                                 "final": r["send_status"], "line": r["line_text"],
                                                 "changed": False, "reasons": []}
            continue
        if name == "F01":
            continue
        max_rel = cfgs[name]["config"].get("max_relations", 6)
        for qid, o in runs[name].items():
            st = final_status(o, max_rel)
            for t in o.get("trace", []):
                rid = f"G3-{qid}-R{t['candidate_index']:02d}"
                D[name][rid] = {"decision": t["decision"], "first_reason": (t["reasons"] or [None])[0],
                                "reasons": t["reasons"], "final": st[t["candidate_index"]], "line": t["line"],
                                "changed": t["decision"] == "correct", "reliability": t["reliability"],
                                "salience": t["salience"]}
    return D


# ── 2. değerlendirme katmanı (etiketler YALNIZ burada) ──────────────────────────
def _lab(audit, rid):
    a = audit.get(rid, {})
    sem, imp = a.get("qual_semantic") or "unaudited", a.get("qual_importance") or None
    return sem, imp, sem == "doğru" and imp == "merkezi"


def _boot_ratio(groups, n_boot=N_BOOT, seed=SEED):
    """groups: {qid: (pay, payda)} → oran ve soru kümeli %95 bootstrap GA. Boş payda → None."""
    ids = sorted(q for q, (_, d) in groups.items() if d)
    if not ids:
        return None, None
    num = sum(groups[q][0] for q in ids)
    den = sum(groups[q][1] for q in ids)
    rng = random.Random(seed)
    vals = [groups[q] for q in ids]
    k = len(vals)
    bs = []
    for _ in range(n_boot):
        sn = sd = 0
        for _ in range(k):
            x = vals[rng.randrange(k)]
            sn += x[0]
            sd += x[1]
        bs.append(sn / sd if sd else 0.0)
    bs.sort()
    return round(num / den, 3), [round(bs[int(0.025 * n_boot)], 3), round(bs[min(n_boot - 1, int(0.975 * n_boot))], 3)]


def evaluate_variant(name, Dn, runs_n, base_ids, audit, ref=None, boot=True):
    """Bir varyantın ilişki ve soru düzeyi ölçüleri. base_ids = D22'nin gönderdiği (etiketli) ilişkiler."""
    c = Counter()
    groups_cc, groups_w = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])
    q_cc_block, q_wrong_block, q_pending_block = set(), set(), set()
    recovered, new_wrong, new_unc, new_lost = [], [], [], []
    for rid in base_ids:
        qid = int(rid.split("-")[1])
        d = Dn.get(rid) or {"decision": "reject", "final": "rejected", "changed": False}
        sem, imp, cc = _lab(audit, rid)
        kept = d["decision"] != "reject"
        unchanged = kept and not d["changed"]
        sent = d["final"] == "sent"
        c[f"total_{sem}"] += 1
        c["total_cc"] += cc
        if kept:
            c[f"kept_{sem}_{'corrected' if d['changed'] else 'unchanged'}"] += 1
            c["pending_review"] += d["changed"]
        else:
            c[f"rejected_{sem}"] += 1
        if cc:
            c["cc_kept_unchanged"] += unchanged
            c["cc_kept_corrected"] += kept and d["changed"]
            c["cc_rejected"] += not kept
            groups_cc[qid][0] += unchanged
            groups_cc[qid][1] += 1
        if sem == "yanlış":
            groups_w[qid][0] += not kept
            groups_w[qid][1] += 1
        if sent and unchanged and cc:
            q_cc_block.add(qid)
        if sent and unchanged and sem == "yanlış":
            q_wrong_block.add(qid)
        if sent and d["changed"]:
            q_pending_block.add(qid)
        if ref is not None:
            r0 = ref.get(rid) or {"decision": "reject"}
            k0 = r0["decision"] != "reject"
            if cc and not k0 and kept:
                recovered.append(rid)
            if sem == "yanlış" and not k0 and unchanged:
                new_wrong.append(rid)
            if sem == "belirsiz" and not k0 and unchanged:
                new_unc.append(rid)
            if sem == "doğru" and k0 and not kept:
                new_lost.append(rid)
    applied = [q for q, o in runs_n.items() if o["annotation_block"]]
    fb = Counter(next((w.split(":", 1)[1] for w in o["warnings"] if w.startswith("fallback:")), "?")
                 for o in runs_n.values() if not o["annotation_block"])
    cc_ret, cc_ci = _boot_ratio(groups_cc) if boot else (None, None)
    w_rej, w_ci = _boot_ratio(groups_w) if boot else (None, None)
    tot_cc, tot_w = c["total_cc"], c["total_yanlış"]
    row = {"variant": name, "relations_base": len(base_ids), "correct": c["total_doğru"], "correct_central": tot_cc,
           "wrong": tot_w, "uncertain": c["total_belirsiz"], "unaudited": c["total_unaudited"],
           "correct_kept_any": c["kept_doğru_unchanged"] + c["kept_doğru_corrected"],
           "correct_kept_unchanged": c["kept_doğru_unchanged"], "correct_rejected": c["rejected_doğru"],
           "cc_kept_unchanged": c["cc_kept_unchanged"], "cc_kept_corrected_pending": c["cc_kept_corrected"],
           "cc_rejected": c["cc_rejected"],
           "cc_retention_unchanged": round(c["cc_kept_unchanged"] / tot_cc, 3) if tot_cc else None,
           "cc_retention_any": round((c["cc_kept_unchanged"] + c["cc_kept_corrected"]) / tot_cc, 3) if tot_cc else None,
           "wrong_rejected": c["rejected_yanlış"], "wrong_kept_unchanged": c["kept_yanlış_unchanged"],
           "wrong_corrected_pending": c["kept_yanlış_corrected"],
           "wrong_rejection": round(c["rejected_yanlış"] / tot_w, 3) if tot_w else None,
           "uncertain_kept": c["kept_belirsiz_unchanged"] + c["kept_belirsiz_corrected"],
           "pending_review": c["pending_review"],
           "questions": len(runs_n), "applied": len(applied), "fallback": len(runs_n) - len(applied),
           "coverage_pct": round(100 * len(applied) / len(runs_n), 1) if runs_n else None,
           "fallback_reasons": dict(fb),
           "questions_cc_in_block": len(q_cc_block), "questions_wrong_in_block": len(q_wrong_block),
           "questions_pending_in_block": len(q_pending_block),
           "mean_extra_tokens_applied": round(sum(runs_n[q]["extra_tokens"] for q in applied) / len(applied), 1)
           if applied else None,
           "total_extra_tokens": sum(o["extra_tokens"] for o in runs_n.values()),
           "mean_ms_per_question": round(sum(o["_wall_ms"] for o in runs_n.values()) / len(runs_n), 1)
           if runs_n else None,
           "cc_retention_unchanged_ci95": cc_ci, "wrong_rejection_ci95": w_ci,
           "dev_g3_meets_targets(cc>=0.80&wrong>=0.70)": (None if cc_ret is None or w_rej is None else
                                                          bool(c["cc_kept_unchanged"] / tot_cc >= 0.8 and
                                                               c["rejected_yanlış"] / tot_w >= 0.7)),
           "independent_acceptance": None, "independent_acceptance_status": "pending_human_labels(non-G3)",
           "accuracy": None, "accuracy_status": "not_run"}
    if ref is not None:
        row.update({"vs_D27_recovered_cc": len(recovered), "vs_D27_newly_kept_wrong": len(new_wrong),
                    "vs_D27_newly_kept_uncertain": len(new_unc), "vs_D27_newly_lost_correct": len(new_lost),
                    "vs_D27_wrong_per_recovered_cc": round(len(new_wrong) / len(recovered), 2) if recovered else None,
                    "_recovered_ids": recovered, "_new_wrong_ids": new_wrong, "_new_lost_ids": new_lost})
    return row


def first_category(reason):
    if not reason:
        return None
    return reason.split(":", 1)[0]


def ablation_rows(D, runs, base_ids, audit):
    """16 kombinasyon (1.0.0 ve 1.1.0 × anlam/rol/önem açık-kapalı). Her ilişki tek kez, ilk eleme nedeniyle."""
    rows = []
    diag = {}
    for qid, o in runs["_diag_v10"].items():
        for t in o.get("trace", []):
            diag[f"G3-{qid}-R{t['candidate_index']:02d}"] = t
    for ver in ("D27", "D27v11"):
        for s, r, a in COMBOS:
            name = combo(ver, s, r, a)
            m = evaluate_variant(name, D[name], runs[name], base_ids, audit, ref=D[vkey("D27")], boot=False)
            first = Counter()
            multi = 0
            for rid in base_ids:
                d = D[name].get(rid)
                if d and d["decision"] == "reject":
                    first[first_category(d["first_reason"])] += 1
                    cats = {first_category(x) for x in (diag.get(rid) or {}).get("triggered", [])}
                    multi += len(cats) >= 2
            rows.append({"variant": name, "version": "1.0.0" if ver == "D27" else "1.1.0", "sense_filter": s,
                         "role_check": r, "salience_filter": a,
                         **{k: m[k] for k in ("applied", "coverage_pct", "cc_kept_unchanged", "cc_kept_corrected_pending",
                                              "cc_rejected", "cc_retention_unchanged", "wrong_rejected",
                                              "wrong_kept_unchanged", "wrong_corrected_pending", "wrong_rejection",
                                              "uncertain_kept", "pending_review", "questions_cc_in_block",
                                              "questions_wrong_in_block", "mean_extra_tokens_applied",
                                              "vs_D27_recovered_cc", "vs_D27_newly_kept_wrong")},
                         "rejected_by_first_reason": dict(first),
                         "rejected_with_>=2_rule_categories_triggered(v1.0 diag)": multi})
    return rows


# ── 3. vaka kartları ────────────────────────────────────────────────────────────
RULE_DOC = {
    "negative_imperative": ("Olumsuz emir/uyarı kapsamındaki olay gerçekleşmiş sayılmaz (ELE).",
                            "'His clothes fooled everyone.' → DECEIVE korunur.", "test_neg_imperative_minimal_pair"),
    "neg_implicative_governor": ("deny/refuse/avoid/fail/stop + iç olay: iç olay gerçekleşmemiş (ELE).",
                                 "'Everyone lent me money.' → GIVE korunur.", "test_neg_implicative_minimal_pair"),
    "litotes": ("Olumsuz kip + ignore/deny/help/resist (couldn't ignore = fark etti) ilişki değil (ELE).",
                "'He ignored her advice.' → REFUSE korunur.", "test_litotes_minimal_pair"),
    "inanimate_agent": ("Aracılık gerektiren yüklemde (GIVE/DECEIVE/HELP/PROTECT/REFUSE/ATTEMPT) hiçbir anlamı canlı "
                        "olmayan özne (ELE).", "'The fox fooled the crow.' → DECEIVE korunur.",
                        "test_inanimate_agent_minimal_pair"),
    "subject_in_discourse_formula": ("Söylem kalıbındaki ad ('Long story short') özne olamaz (ELE).",
                                     "'The story ended well.' → özne 'story' geçerli.", "test_discourse_formula_subject"),
    "identical_arguments": ("İki argüman aynı katılımcı ve dönüşlü değil (ELE).", "'I helped him.' → korunur.",
                            "test_identical_arguments"),
    "negative_or_wh_quantifier_argument": ("Argüman 'nothing/nobody/which…' → olay olumsuz ya da çözümsüz (ELE).",
                                           "'Somebody harmed me.' → korunur.", "test_negative_quantifier_argument"),
    "preposition_as_argument": ("Edat argüman olmuş ve tümleç yok (ELE).", "—", "test_give_recipient_from_pp"),
    "preposition_argument_replaced_by_pobj": ("Edat argüman → tümlecin adı (DÜZELT, pending_review).",
                                              "'He gave the book to Mary.' zaten doğru.", "test_give_recipient_from_pp"),
    "recipient_completed_from_pp": ("GIVE alıcısı 'to/with' tümlecinde → eklenir (DÜZELT).",
                                    "'She shared the bread.' → alıcı yok, eklenmez.", "test_give_recipient_from_pp"),
    "give:light_verb": ("give + olay/durum adı: türev fiil varsa o ilişki (bite→HARM), yoksa ELE.",
                        "'The man gave the boy a book.' → GIVE korunur.", "test_light_verb_give_minimal_pair"),
    "find:idiom": ("find + öznenin iyeliği (find their tune/way/voice) deyim (ELE).",
                   "'The birds found a nest.' → deyim değil.", "test_find_minimal_pairs"),
    "find:discover≠acquire": ("find + cansız ad = bulmak/rastlamak; ardından edinme fiili yoksa GAIN değil FIND "
                              "(DÜZELT).", "'He found a coin and kept it.' → GAIN korunur.", "test_find_minimal_pairs"),
    "find:encounter": ("find + canlı nesne = karşılaşma (ELE; 1.0.0).", "'acquire a resource' → GAIN.",
                       "test_find_minimal_pairs"),
    "gather:assemble": ("gather/collect + canlı nesne = bir araya toplama, edinme değil (ELE).",
                        "'She gathered some fruit.' → GAIN korunur.", "test_gather_minimal_pair"),
    "passive_participle": ("Edilgen sıfat-fiil + by-tümleci: eden = by-tümleci (DÜZELT).",
                           "'The lion killed his son.' → yön zaten doğru.", "test_passive_participle_direction"),
    "dream": ("Rüya/hayal bağlamı → [belief, not asserted] (DÜZELT).", "'He woke and saw his son.' → gerçek.",
              "test_dream_context"),
    "commitment": ("Söz/anlaşma bağlamı → [intended, not stated as done] (DÜZELT).",
                   "'The crane defended the crow.' → gerçek.", "test_commitment_modality"),
    "request": ("İstek/emir bağlamı → [intended …] (DÜZELT).", "'He gave me a stone.' → gerçek.",
                "test_commitment_modality"),
    "modal_would": ("'would' kipi → [intended …] (DÜZELT).", "'He gave half to Hermes.' → gerçek.",
                    "test_commitment_modality"),
    "was_to": ("'was to + mastar' yükümlülük → [intended …] (DÜZELT).", "'The crane defended the crow.' → gerçek.",
               "test_commitment_modality"),
    "controller_ambiguous": ("Mastar amaç cümleciğinde örtük özne + yönetici cümlede başka canlı katılımcı → ceza.",
                             "'He worked hard to help his mother.' → tek aday, ceza yok.", "test_controller_ambiguous"),
    "lie:posture": ("lie + yer edatı/duruş = uzanmak (ELE; 1.0.0).", "'He lied to the king.' → DECEIVE.",
                    "test_lie_minimal_pair"),
    "manage:+object=administer": ("manage + nesne = yönetmek (ELE; 1.0.0).", "'She managed to escape.' → SUCCEED.",
                                  "test_manage_minimal_pair"),
    "lose:idiom": ("lose + deyim nesnesi (footing/temper…) (ELE; 1.0.0).", "'He lost his purse.' → LOSE.",
                   "test_lose_minimal_pair"),
}
CODE_PATH = {"sense": "lab/nlp/cara11.py:sense_check_v11 (1.0.0: lab/nlp/cara.py:sense_check)",
             "role": "lab/nlp/cara11.py:role_check_v11 (1.0.0: lab/nlp/cara.py:role_check)",
             "reliability": "lab/nlp/cara.py:ContextAwareRelationalAbstraction._extract (min_reliability)",
             "salience": "lab/nlp/cara11.py:salience_v11 + CARA11._extract (1.0.0: lab/nlp/cara.py:salience)"}
MISSED_BY_CODE = {
    "çok_anlamlı_fiil": ("sense_check", "fiil anlamı nesne/özne sınıfıyla ayrıştırılmalı (WordNet sınıfı + bağımlılık)"),
    "rol_yön": ("role_check", "edilgen/ilgi cümleciği/kontrol yapısında eden-etkilenen yönü"),
    "kip_inanç": ("role_check", "söz, istek, koşul, rüya ve uyarı kapsamı kip etiketiyle gösterilmeli"),
    "deyim": ("sense_check", "hafif fiil/deyim sözlüğü ve iyelik kalıpları"),
    "kapsam_olumsuzluk": ("role_check", "olumsuz içerimli yönetici fiil ve olumsuz niceleyici kapsamı"),
    "eksik_argüman": ("role_check", "edat tümlecindeki alıcı/hedef argümana eklenmeli ya da ilişki elenmeli"),
    "zamir": ("role_check", "zamir öncülü sayı/cinsiyet/yakınlık ile çözülmeli"),
}


def _rule_key(reason):
    if not reason:
        return None
    body = reason.split(":", 1)[1] if ":" in reason else reason
    for k in sorted(RULE_DOC, key=len, reverse=True):
        if body.startswith(k) or k in body.split("(")[0]:
            return k
    return None


def _outcome(d):
    if d is None or d["decision"] == "reject":
        return "silindi (eleme)"
    if d["changed"]:
        return "düzeltildi → pending_review (eski etiket aktarılmaz)"
    return "olduğu gibi tutuldu"


def render_overfilter(cases, other_lost, rels, D, diag, allalive, run_id, cost_rows):
    L = [f"# D27-OVERFILTER — doğru ve merkezi ilişkilerin elenmesi (`{run_id}`)", "",
         "Kaynak: PUM 01 kör denetim **ön etiketleri** (LLM alt ajanı, tek denetçi; insan doğrulaması YOK). Kapsam: "
         "D22'nin G3'te gönderdiği ilişkiler. G3, D27 için geliştirme verisidir: buradaki iyileşme bağımsız kanıt "
         "DEĞİLDİR. Düzeltilen satırların eski etiketi aktarılmaz (`pending_review`).", "",
         f"- D27 1.0.0'ın elediği doğru+merkezi ilişki: **{len(cases)}** (hepsi aşağıda kart olarak).",
         f"- Diğer doğru (merkezi olmayan) kayıplar: **{other_lost['n']}** — ilk eleme nedeni: {other_lost['by_reason']}.",
         "", "## Kurtarma maliyeti (D27 1.0.0'a göre)", "",
         "| Varyant | Kurtarılan doğru+merkezi | Yeni tutulan yanlış | Yeni tutulan belirsiz | Yeni kaybedilen doğru | "
         "Yanlış / kurtarılan |", "|---|---|---|---|---|---|"]
    for r in cost_rows:
        L.append(f"| {r['variant']} | {r['vs_D27_recovered_cc']} | {r['vs_D27_newly_kept_wrong']} | "
                 f"{r['vs_D27_newly_kept_uncertain']} | {r['vs_D27_newly_lost_correct']} | "
                 f"{r['vs_D27_wrong_per_recovered_cc']} |")
    L += ["", "Kapsama artışı tek başına başarı sayılmaz: yeni tutulan yanlış ilişkiler modele gönderilen bloğa girer.",
          "", "| # | İlişki | D22 satırı | İlk eleme (1.0.0) | D27v11 sonucu |", "|---|---|---|---|---|"]
    for i, rid in enumerate(cases, 1):
        L.append(f"| {i} | [{rid}](#{rid.lower()}) | `{rels[rid]['line_text']}` | "
                 f"{D[vkey('D27')][rid]['first_reason']} | {_outcome(D[vkey('D27v11')].get(rid))} |")
    for rid in cases:
        r = rels[rid]
        t = diag.get(rid, {})
        aa = allalive.get(rid, {})
        L += ["", f"## {rid}", "",
              f"- **Kaynak cümle** (karakter {r['sentence_char']}): \"{r['sentence_text'].strip()}\"",
              f"- **Kaynak ifade** (karakter {r['source_char']}): \"{r['source_text']}\" · fiil `{r['verb_text']}` "
              f"{r['verb_char']}",
              f"- **Gönderilen D22 satırı:** `{r['sent_line']}` · ön etiket: anlam **{r['qual_semantic']}**, önem "
              f"**{r['qual_importance']}** (insan: yok)",
              f"- **1.0.0 kararı:** {D[vkey('D27')][rid]['decision']} · ilk neden `{D[vkey('D27')][rid]['first_reason']}`",
              f"- **Tetiklenen bütün kurallar (1.0.0 mantığı, ilk elemeden sonra da):** "
              f"{', '.join('`' + x + '`' for x in t.get('triggered', [])) or 'yok'}",
              f"- **Ayrı izler:** anlam `{(t.get('checks', {}).get('sense') or {}).get('status')}` "
              f"({(t.get('checks', {}).get('sense') or {}).get('rule')}) · rol notları "
              f"{(t.get('checks', {}).get('role') or {}).get('notes')} · güvenilirlik `{t.get('reliability')}` · "
              f"önem (diğer adaylar sağken) `{(aa.get('salience') or {}).get('label')}` "
              f"{(aa.get('salience') or {}).get('components')} · tekilleştirme/bütçe: "
              f"`{D[vkey('D27')][rid]['final']}`", "",
              "| Varyant | Karar | Satır | Nedenler | Son durum |", "|---|---|---|---|---|"]
        for v in ("D27v11-sal", "D27v11-sr", "D27v11", "D27v11[order]"):
            d = D[vkey(v)].get(rid) or {}
            L.append(f"| {v} | {_outcome(d)} | `{d.get('line')}` | {'; '.join(d.get('reasons') or []) or '—'} | "
                     f"{d.get('final')} |")
        fr = D[vkey("D27")][rid]["first_reason"] or ""
        L += ["", f"- **Kod yolu:** {CODE_PATH.get(first_category(fr), '—')}",
              f"- **Regresyon testi:** `{TEST_IDS}::test_overfilter_cards_regression` (karar tablosu) · "
              f"`{TEST_IDS}::test_salience_soft_keeps_reliable_single_relation`"]
    return "\n".join(L) + "\n"


def render_underfilter(cases, rels, D, run_id):
    L = [f"# D27-UNDERFILTER — yanlış ilişkilerin tutulması (`{run_id}`)", "",
         "D27 1.0.0'ın tuttuğu ve kör denetim **ön etiketinde** 'yanlış' olan ilişkiler (G3, geliştirme verisi; insan "
         "doğrulaması YOK). Her kart: kaynak, mevcut çıktı, hata türü, kaçıran fonksiyon, önerilen genel kural, karşı "
         "örnek, test kimliği ve 1.1.0 sonucu. 'Düzeltildi' sonucu doğruluk iddiası değildir → `pending_review`.", "",
         "| # | İlişki | 1.0.0 çıktısı | Hata türü (ön etiket) | D27v11-sr | D27v11 |", "|---|---|---|---|---|---|"]
    for i, rid in enumerate(cases, 1):
        L.append(f"| {i} | [{rid}](#{rid.lower()}) | `{D[vkey('D27')][rid]['line']}` | {rels[rid]['qual_error_code']} | "
                 f"{_outcome(D['D27v11-sr'].get(rid))} | {_outcome(D[vkey('D27v11')].get(rid))} |")
    out_counts = Counter(_outcome(D[vkey("D27v11")].get(rid)) for rid in cases)
    L += ["", f"D27v11 sonuç dağılımı: {dict(out_counts)}."]
    for rid in cases:
        r = rels[rid]
        d = D[vkey("D27v11")].get(rid) or {}
        fired = [x for x in (d.get("reasons") or []) if _rule_key(x)]
        key = _rule_key(fired[0]) if fired else None
        doc = RULE_DOC.get(key)
        fn, prop = MISSED_BY_CODE.get(r["qual_error_code"], ("—", "—"))
        L += ["", f"## {rid}", "",
              f"- **Kaynak cümle:** \"{r['sentence_text'].strip()}\" · ifade \"{r['source_text']}\" {r['source_char']}",
              f"- **Mevcut çıktı (1.0.0):** `{D[vkey('D27')][rid]['line']}` · D22: `{r['sent_line']}`",
              f"- **Hata türü (ön etiket):** `{r['qual_error_code']}` — {r['qual_rationale']}",
              f"- **Kaçıran fonksiyon (1.0.0):** `{fn}` · {CODE_PATH.get('sense' if fn == 'sense_check' else 'role')}",
              f"- **1.1.0 sonucu:** D27v11-sr {_outcome(D['D27v11-sr'].get(rid))} · D27v11 {_outcome(d)} · "
              f"satır `{d.get('line')}` · nedenler {d.get('reasons')}"]
        if doc:
            L += [f"- **Uygulanan genel kural:** {doc[0]}", f"- **Karşı örnek (kural tetiklenmemeli):** {doc[1]}",
                  f"- **Test:** `{TEST_IDS}::{doc[2]}`"]
        else:
            L += [f"- **Önerilen genel kural (uygulanmadı — yeterli genel kanıt yok, çekimser):** {prop}",
                  "- **Karşı örnek:** —", f"- **Test:** `{TEST_IDS}::test_underfilter_open_cases_documented`"]
    return "\n".join(L) + "\n"


# ── 4. bağımsız havuzlar, örtüşme, denetim seti, değerlendirme seti ─────────────
def _norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def load_pools(root):
    pools = {}
    p = os.path.join(root, "ARN", "Analogical Reasoning on Narratives (ARN) dataset.xlsx - Sheet1.csv")
    try:
        with open(p, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        pools["arn"] = [{"id": 100000 + int(r["id"]), "dataset": "arn", "input": r["query_narrative"].strip(),
                         "choices": [r["first_choice"].strip(), r["second_choice"].strip()], "lesson": r["proverb"],
                         "gold_index": int(r["correct_answer"]) - 1} for r in rows]
    except (OSError, ValueError) as e:
        pools["arn"] = e
    try:
        rows = json.load(open(os.path.join(root, "morables", "MCQA", "MCQAMorables_Shuffled.json"), encoding="utf-8"))
        pools["morables"] = [{"id": 200000 + i, "dataset": "morables", "input": r["story"].strip(),
                              "choices": [c.strip() for c in r["choices"]], "lesson": r["moral"],
                              "gold_index": int(r["correct_moral_label"])} for i, r in enumerate(rows)]
    except (OSError, ValueError) as e:
        pools["morables"] = e
    try:
        pools["analobench"] = [dict(q, dataset="analobench", gold_index=None) for q in P._anb(root)]
    except OSError as e:
        pools["analobench"] = e
    for ds, pool in pools.items():
        if isinstance(pool, list):
            for q in pool:
                gi = q.get("gold_index")
                q["gold"] = q["choices"][gi] if gi is not None and 0 <= gi < len(q["choices"]) else None
    return pools


def select_sets(pools, used, per_dataset=None, seed=2027, audit_per_dataset=60, audit_seed=2029):
    """Değerlendirme seti: PUM 01 dry_run_plan ile AYNI seçim (aynı seed/sıra; sha ile doğrulanır).
    Denetim seti: kalan uygun adaylardan, anlatısı değerlendirme setinde olmayan, ayrı seed."""
    per_dataset = per_dataset or {"arn": 60, "morables": 120, "analobench": 40}
    used_text, used_lesson, used_ids = set(), set(), {q["question_id"] for q in used}
    for q in used:
        used_text.add(_norm(q["input"]))
        used_text |= {_norm(c) for c in q["choices"]}
        meta = q.get("meta") or {}
        for k in ("proverb", "moral", "gist", "story_title"):
            if meta.get(k):
                used_lesson.add(_norm(meta[k]))
    rng = random.Random(seed)
    picked_texts, ev, rest, info = set(), {}, {}, {}
    for ds in ("arn", "morables", "analobench"):
        pool = pools.get(ds)
        if not isinstance(pool, list):
            info[ds] = {"error": str(pool)}
            ev[ds], rest[ds] = [], []
            continue
        reasons, cand = Counter(), []
        for q in pool:
            texts = {_norm(q["input"])} | {_norm(c) for c in q["choices"]}
            if q["id"] in used_ids:
                reasons["same_question_id"] += 1
            elif texts & used_text:
                reasons["any_text_seen_in_400_or_G3(cross_benchmark)"] += 1
            elif q["lesson"] and _norm(q["lesson"]) in used_lesson:
                reasons["same_hidden_lesson"] += 1
            else:
                cand.append(q)
        rng.shuffle(cand)
        sel, left = [], []
        for q in cand:
            if len(sel) >= per_dataset.get(ds, 0):
                left.append(q)
                continue
            texts = {_norm(q["input"])} | {_norm(c) for c in q["choices"]}
            if texts & picked_texts:
                reasons["dup_within_new_set"] += 1
                left.append(q)
                continue
            sel.append(q)
            picked_texts |= texts
        ev[ds], rest[ds] = sel, left
        info[ds] = {"pool": len(pool), "eligible": len(cand), "excluded": dict(reasons), "eval_selected": len(sel),
                    "eval_ids_sha256": sha256(sorted(q["id"] for q in sel))}
    arng = random.Random(audit_seed)
    ev_narr = {_norm(t) for s_ in ev.values() for q in s_ for t in [q["input"]] + q["choices"]}
    au = {}
    for ds, left in rest.items():
        cand = sorted([q for q in left if _norm(q["input"]) not in ev_narr], key=lambda q: q["id"])
        arng.shuffle(cand)
        seen, sel = set(), []
        for q in cand:
            if _norm(q["input"]) in seen:
                continue
            seen.add(_norm(q["input"]))
            sel.append(q)
            if len(sel) >= audit_per_dataset:
                break
        au[ds] = sel
        info.setdefault(ds, {})["audit_selected"] = len(sel)
    return ev, au, info


def overlap_rows(sets, used):
    """Her set × alan (sorgu / seçenek / altın) × karşı küme × eşleşme (tam / normalize) → sayım + örnekler."""
    idx_exact, idx_norm = defaultdict(list), defaultdict(list)

    def add(label, qid, field, text):
        if text:
            idx_exact[text.strip()].append((label, qid, field))
            idx_norm[_norm(text)].append((label, qid, field))
    for q in used:
        lab = "main400" if q["question_id"] < 100000 or q.get("_main") else "G3"
        lab = q.get("_label", lab)
        add(lab, q["question_id"], "query", q["input"])
        for c in q["choices"]:
            add(lab, q["question_id"], "choice", c)
        add(lab, q["question_id"], "gold", q.get("correct_answer"))
    for name, qs in sets.items():
        for q in qs:
            add(name, q["id"], "query", q["input"])
            for c in q["choices"]:
                add(name, q["id"], "choice", c)
            add(name, q["id"], "gold", q.get("gold"))
    rows = []
    for name, qs in sets.items():
        for field in ("query", "choice", "gold"):
            for against in ("main400", "G3") + tuple(x for x in sets if x != name) + (name + "(self)",):
                for mt, idx in (("exact", idx_exact), ("normalized", idx_norm)):
                    hits = []
                    for q in qs:
                        texts = [q["input"]] if field == "query" else (q["choices"] if field == "choice" else [q.get("gold")])
                        for t in texts:
                            if not t:
                                continue
                            key = t.strip() if mt == "exact" else _norm(t)
                            for lab, oq, of in idx[key]:
                                if against.endswith("(self)"):
                                    if lab == name and oq != q["id"]:
                                        hits.append((q["id"], oq, of))
                                elif lab == against:
                                    hits.append((q["id"], oq, of))
                    rows.append({"set": name, "field": field, "against": against, "match_type": mt,
                                 "n_matches": len(hits), "n_questions": len({h[0] for h in hits}),
                                 "examples": hits[:5]})
    return rows


# ── 5. ham yanıtlarda gerekçe ↔ son şık çelişkisi ──────────────────────────────
CONCL = [
    r"(?:the\s+)?(?:correct|best|right|most\s+(?:appropriate|fitting|suitable|accurate))\s+(?:answer|option|choice)"
    r"(?:\s+here)?\s+(?:is|would\s+be|seems\s+to\s+be|appears\s+to\s+be)\s*[:\-]?\s*\**\(?(?:option\s+)?([A-E])\b",
    r"\b(?:option|choice|answer)\s+\(?([A-E])\)?\s+(?:is|seems|appears)\s+(?:to\s+be\s+)?(?:the\s+)?"
    r"(?:correct|best|most|right)",
    r"\bI\s+(?:would|will|'ll)?\s*(?:choose|pick|select|go\s+with)\s*(?:option\s+)?\**\(?([A-E])\b",
    r"\b(?:option|choice)\s+\(?([A-E])\)?\s+(?:best|most\s+closely|correctly)\s+(?:captures|matches|reflects|fits)",
]


FINAL_RE = r"(?i)(?:\banswer\s*[\*:_\-]+|\b(?:best|correct|final)\s+answer\s+is)\s*\**\[?\(?(?:option\s+)?([{L}])(?![A-Za-z])"
MENTION_RE = r"\b(?:candidate\s+story|story|option|choice|candidate)\s+\(?([{L}])\b"


def response_conflicts(results, Q):
    """Gerekçe ↔ son şık. (1) parse_mismatch: resmi şık ≠ son açık cevap ifadesi ('Answer: X' / 'best answer is X')
    → ayrıştırma farkı. (2) reasoning_final_conflict: son cevap = resmi şık ama gerekçenin açık sonuç cümlesi ya da
    son gerekçe paragrafında anılan TEK aday başka şık → modelin kendi çelişkisi. Sezgiseldir; resmi şık değişmez."""
    rows, stats = [], Counter()
    for r in sorted(results, key=lambda x: x["id"]):
        q = Q.get(r["question_id"])
        if q is None:
            continue
        letters = letters_for(q["dataset"])
        txt = re.sub(r"<think>.*?</think>", "", r["response"] or "", flags=re.S).replace("\r\n", "\n")
        finals = list(re.finditer(FINAL_RE.replace("{L}", letters), txt))
        final = finals[-1].group(1).upper() if finals else "?"
        first = parse_answer(txt, letters)
        if finals:                                   # son cevap satırının tamamı gövdeden çıkarılır
            ls = txt.rfind("\n", 0, finals[-1].start())
            body = txt[:ls] if ls > 0 else txt[:finals[-1].start()]
        else:
            body = txt
        concl = []
        for pat in CONCL:
            for m in re.finditer(pat, body, flags=re.I):
                if m.group(1).upper() in letters:
                    concl.append((m.start(), m.group(1).upper(), body[max(0, m.start() - 120): m.end() + 60]))
        concl.sort()
        paras = [x for x in re.split(r"\n\s*\n", body) if x.strip()]
        last_par = paras[-1] if paras else ""
        ment = sorted({m.group(1).upper() for m in re.finditer(MENTION_RE.replace("{L}", letters), last_par)})
        official = r["predicted"]
        kind, evidence = None, ""
        if final != "?" and official != final:
            kind = "parse_mismatch(official≠last explicit answer)"
        elif official not in ("?", None) and concl and concl[-1][1] != official:
            kind, evidence = "reasoning_final_conflict(explicit conclusion)", concl[-1][2]
        elif official not in ("?", None) and len(ment) == 1 and ment[0] != official and len(paras) >= 2:
            kind, evidence = "reasoning_final_conflict(last reasoning paragraph names one other option)", last_par[-300:]
        stats[(r["experiment_id"][:3], kind.split("(")[0] if kind else "none")] += 1
        if kind:
            rows.append({"result_id": r["id"], "experiment_id": r["experiment_id"], "question_id": r["question_id"],
                         "dataset": q["dataset"], "model": r["model"], "method_id": r["method_id"],
                         "official_predicted": official, "last_answer_line": final, "first_match_parse": first,
                         "reasoning_conclusions": [c[1] for c in concl] or ment, "kind": kind,
                         "is_correct_official": r["is_correct"], "correct_letter": r["correct_letter"],
                         "reasoning_snippet": evidence.replace("\n", " "),
                         "final_snippet": txt[finals[-1].start(): finals[-1].start() + 80].replace("\n", " ")
                         if finals else "", "official_answer_changed": False})
    return rows, {f"{a}|{b}": n for (a, b), n in sorted(stats.items())}


# ── 6. ana koşu ─────────────────────────────────────────────────────────────────
def cmd_run02(args):  # noqa: C901
    from . import cli as C1
    from ..nlp import registry
    t0 = dt.datetime.now(dt.timezone.utc)
    run_id = args.run_id or f"{t0:%Y%m%dT%H%M%SZ}-{args.start_sha[:7]}"
    out = os.path.join(args.pum_root, run_id)
    os.makedirs(out, exist_ok=True)
    integ = []
    in_hash_start = xlsx_io.input_hashes(args.input)

    # 0. referans: PUM 01 koşusu hash'leri, girdi Excel'leri, denetim dosyası
    p1 = os.path.join(args.pum_root, args.pum01)
    m1 = json.load(open(os.path.join(p1, "manifest.json"), encoding="utf-8"))
    bad = [f for f, h in m1["files"].items() if W.sha256_file(os.path.join(p1, f)) != h["sha256"]]
    integ.append(A.check("pum01.manifest_hashes_verified", not bad, f"{len(m1['files'])} dosya", bad))
    integ.append(A.check("inputs.excel_sha256 == pum01 manifest", in_hash_start == m1["inputs"]["sha256"], "",
                         [k for k in in_hash_start if in_hash_start[k] != m1["inputs"]["sha256"].get(k)]))
    audit_sha = W.sha256_file(args.audit)
    integ.append(A.check("audit_file_sha256 == pum01 manifest", audit_sha == m1["audit_file"]["sha256"], audit_sha))

    cfg22, data, links, integ1, qinv, rels = C1._prep(args)
    integ += [dict(c, check="pum01_linking:" + c["check"]) for c in integ1]
    Q = links["Q"]
    g3_ids = sorted(q["question_id"] for q in data["lab_questions"])
    q1 = {q["question_id"]: q for q in W.read_jsonl_parts(p1, "questions")}
    mism = [q for q in g3_ids if A.sha256(Q[q]["input"]) != q1[q]["narrative_sha256"]]
    integ.append(A.check("g3_narrative_sha256 == pum01 questions", not mism, "CR onarımı dahil", mism))
    audit = {r["relation_id"]: r for r in W.read_csv(args.audit)}
    rels_by_q = defaultdict(list)
    for r in rels:
        r.update({k: (audit.get(r["relation_id"], {}).get(k) or None) for k in B.QUAL_COLS})
        rels_by_q[r["question_id"]].append(r)
    R = {r["relation_id"]: r for r in rels}
    base_ids = sorted(r["relation_id"] for r in rels if r["send_status"] == "sent")

    # 1. yöntemler (yalnız metin)
    runs, cfgs = run_variants({q: Q[q]["input"] for q in g3_ids})
    D = decisions(runs, cfgs, rels_by_q)
    # 1.0.0 değişmedi: (a) CARA11(off,off) ≡ D27, (b) D27 blokları PUM 01 d27_preview ile aynı
    eq_diag = [q for q in g3_ids if runs["_diag_v10"][q]["annotation_block"] != runs[vkey("D27")][q]["annotation_block"]]
    integ.append(A.check("cara11(sal_fix=off, sr_fix=off) == D27 1.0.0 blokları", not eq_diag, "152 soru", eq_diag))
    prev1 = {r["question_id"]: r for r in W.read_jsonl_parts(p1, "d27_preview")}
    chg = [q for q in g3_ids for v in ("D22", "D27", "D27-xsense", "D27-xrole", "D27-xsal")
           if prev1[q][v]["block"] != runs[{"D22": "D22", "D27": vkey("D27"), "D27-xsense": combo("D27", 0, 1, 1),
                                            "D27-xrole": combo("D27", 1, 0, 1), "D27-xsal": combo("D27", 1, 1, 0)}[v]][q][
               "annotation_block"]]
    integ.append(A.check("D22/D27 1.0.0 ve ablation blokları PUM 01 önizlemesiyle birebir", not chg, "", chg))
    vmis = [rid for rid, d in D[vkey("D27")].items() if rid in R and R[rid]["verb_char"] != next(
        t["verb_char"] for t in runs[vkey("D27")][int(rid.split("-")[1])]["trace"]
        if t["candidate_index"] == int(rid.split("R")[-1]))]
    integ.append(A.check("relation_id ↔ D27 aday eşlemesi (fiil karakter aralığı)", not vmis, "", vmis))

    # 2. değerlendirme (etiket yalnız burada)
    ref = D[vkey("D27")]
    metrics = []
    for v in MAIN:
        metrics.append(evaluate_variant(v, D[vkey(v)], runs[vkey(v)] if v != "D22" else runs["D22"], base_ids,
                                        audit, ref=ref if v != "D27" else None))
    f01 = runs["F01"]
    metrics.append({"variant": "F01", "questions": len(f01), "applied": sum(1 for o in f01.values()
                                                                            if o["annotation_block"]),
                    "coverage_pct": round(100 * sum(1 for o in f01.values() if o["annotation_block"]) / len(f01), 1),
                    "mean_extra_tokens_applied": round(sum(o["extra_tokens"] for o in f01.values()
                                                           if o["annotation_block"]) /
                                                       max(1, sum(1 for o in f01.values() if o["annotation_block"])), 1),
                    "total_extra_tokens": sum(o["extra_tokens"] for o in f01.values()),
                    "accuracy": None, "accuracy_status": "not_run",
                    "note": "içerik yok (biçim kontrolü); ilişki ölçüleri uygulanmaz"})
    M = {m["variant"]: m for m in metrics}
    abl = ablation_rows(D, runs, base_ids, audit)
    # referans denetimleri
    d27m = M["D27"]
    obs = {"g3_questions": len(g3_ids), "d22_applied": sum(1 for q in qinv if q["applied"]),
           "d27_applied": d27m["applied"], "d27_xsal_applied": sum(1 for o in runs[combo("D27", 1, 1, 0)].values()
                                                                    if o["annotation_block"]),
           "sent_relations": len(base_ids), "audit_correct": d27m["correct"], "audit_wrong": d27m["wrong"],
           "audit_uncertain": d27m["uncertain"], "d27_correct_kept": d27m["correct_kept_any"],
           "d27_wrong_rejected": d27m["wrong_rejected"], "d27_cc_rejected": d27m["cc_rejected"],
           "d27_wrong_kept": d27m["wrong_kept_unchanged"] + d27m["wrong_corrected_pending"]}
    pairs1 = W.read_jsonl_parts(p1, "pairs")
    obs["g3_pairs"] = len(pairs1)
    ex = [p for p in pairs1 if p["question_id"] != 300007]
    obs["net_gain_excl_300007"] = sum(p["transition"] == "fixed" for p in ex) - sum(p["transition"] == "broken" for p in ex)
    fbp = [p for p in pairs1 if not p["applied"]]
    noise = round(100 * sum(p["answer_changed"] for p in fbp) / len(fbp), 1) if fbp else None
    refmis = {k: {"expected": v, "observed": obs.get(k)} for k, v in REF.items() if obs.get(k) != v}
    integ.append(A.check("pum_prompt/02 §0 referans denetimleri", not refmis, json.dumps(refmis, ensure_ascii=False),
                         list(refmis)))

    # xsal ile geri gelen sorular
    app = lambda name: {q for q, o in runs[name].items() if o["annotation_block"]}  # noqa: E731
    back = sorted(app(combo("D27", 1, 1, 0)) - app(vkey("D27")))
    xs = D[combo("D27", 1, 1, 0)]
    back_rows = []
    for q in back:
        sent = [rid for rid in base_ids if rid.startswith(f"G3-{q}-") and xs.get(rid, {}).get("final") == "sent"]
        labs = [_lab(audit, rid) for rid in sent]
        changed = [rid for rid in sent if xs[rid]["changed"]]
        back_rows.append({"question_id": q, "sent_relations": sent,
                          "cc_unchanged_sent": sum(1 for rid, l in zip(sent, labs) if l[2] and not xs[rid]["changed"]),
                          "wrong_unchanged_sent": sum(1 for rid, l in zip(sent, labs) if l[0] == "yanlış"
                                                      and not xs[rid]["changed"]),
                          "pending_sent": len(changed)})
    xsal_back = {"questions_returned": len(back), "with_correct_central": sum(r["cc_unchanged_sent"] > 0 for r in back_rows),
                 "with_wrong": sum(r["wrong_unchanged_sent"] > 0 for r in back_rows),
                 "only_wrong_or_pending": sum(r["cc_unchanged_sent"] == 0 for r in back_rows), "detail": back_rows}

    # 3. vaka kartları
    diag = {f"G3-{q}-R{t['candidate_index']:02d}": t for q, o in runs["_diag_v10"].items() for t in o.get("trace", [])}
    allalive = {f"G3-{q}-R{t['candidate_index']:02d}": t for q, o in runs["_diag_v10_allalive"].items()
                for t in o.get("trace", [])}
    over = [rid for rid in base_ids if _lab(audit, rid)[2] and ref[rid]["decision"] == "reject"]
    other = [rid for rid in base_ids if _lab(audit, rid)[0] == "doğru" and not _lab(audit, rid)[2]
             and ref[rid]["decision"] == "reject"]
    other_lost = {"n": len(other), "by_reason": dict(Counter(first_category(ref[r]["first_reason"]) for r in other))}
    under = [rid for rid in base_ids if _lab(audit, rid)[0] == "yanlış" and ref[rid]["decision"] != "reject"]
    cost_rows = [M[v] for v in ("D27v11-sal", "D27v11-sr", "D27v11", "D27v11[order]")]
    W.write_text(os.path.join(out, "overfilter_cases.md"),
                 render_overfilter(over, other_lost, R, D, diag, allalive, run_id, cost_rows))
    W.write_text(os.path.join(out, "underfilter_cases.md"), render_underfilter(under, R, D, run_id))

    # filter_trace.jsonl: her G3 aday ilişki × varyant
    tr = []
    for r in rels:
        rid = r["relation_id"]
        t = diag.get(rid, {})
        rec = {"relation_id": rid, "question_id": r["question_id"], "dataset": r["dataset"],
               "sentence_index": r["sentence_index"], "sentence_char": r["sentence_char"],
               "source_char": r["source_char"], "source_text": r["source_text"], "verb_char": r["verb_char"],
               "d22_line": r["line_text"], "d22_send_status": r["send_status"], "d22_sent_line": r["sent_line"],
               "pre_label": {"semantic": r["qual_semantic"], "importance": r["qual_importance"],
                             "error_code": r["qual_error_code"], "status": "ön etiket (LLM, tek denetçi; insan yok)"},
               "v100_triggered_all": t.get("triggered", []),
               "v100_checks": {"sense": (t.get("checks") or {}).get("sense"), "role": (t.get("checks") or {}).get("role"),
                               "reliability": t.get("reliability"),
                               "salience_all_alive": (allalive.get(rid) or {}).get("salience")},
               "decisions": {}}
        for v in [x for x in variant_specs() if x != "F01"]:
            d = D[v].get(rid)
            if d:
                rec["decisions"][v] = {"decision": d["decision"], "first_reason": d["first_reason"],
                                       "final": d["final"], "line": d["line"],
                                       "eval_status": ("pending_review" if d["changed"] else
                                                       ("pre_label_applies" if d["decision"] != "reject" else "removed"))}
        tr.append(rec)
    parts = {"filter_trace": W.write_jsonl_parts(out, "filter_trace", tr, "relation_id")}

    # d27_preview.jsonl (G3; etiketsiz bloklar + prompt hash)
    prev = []
    for q in g3_ids:
        qq = Q[q]
        rec = {"question_id": q, "dataset": qq["dataset"], "narrative_sha256": A.sha256(qq["input"]),
               "accuracy": None, "status": "not_run", "variants": {}}
        for v in MAIN + ["F01"]:
            o = runs[vkey(v)][q]
            p = build_prompt(qq["dataset"], qq["input"], qq["choices"], "STRUCT", q_block=o["annotation_block"])
            rec["variants"][v] = {"method_id": cfgs[vkey(v)]["method_id"], "version": cfgs[vkey(v)]["version"],
                                  "block": o["annotation_block"], "fallback": o["fallback"],
                                  "extra_tokens": o["extra_tokens"], "prompt_hash": prompt_hash(p),
                                  "equals_b00": not o["annotation_block"],
                                  "warnings": [w for w in o["warnings"] if w.startswith(("fallback", "budget"))]}
        prev.append(rec)
    parts["d27_preview"] = W.write_jsonl_parts(out, "d27_preview", prev, "question_id")

    # 4. havuzlar, değerlendirme ve denetim setleri, örtüşme
    pools = load_pools(args.sources_root)
    used = [dict(q, choices=A.choices_of(q), _label="main400") for q in data["questions"]] + \
           [dict(q, choices=A.choices_of(q), _label="G3") for q in data["lab_questions"]]
    ev, au, sel_info = select_sets(pools, used)
    plan1 = json.load(open(os.path.join(p1, "dry_run_plan.json"), encoding="utf-8"))
    same = {ds: sel_info[ds].get("eval_ids_sha256") == plan1["datasets"][ds].get("selected_ids_sha256")
            for ds in ("arn", "morables", "analobench") if ds in plan1["datasets"]}
    integ.append(A.check("eval set == PUM 01 dry-run seçimi (sha)", all(same.values()), json.dumps(same)))
    eval_qs = [q for ds in ("arn", "morables", "analobench") for q in ev[ds]]
    audit_qs = [q for ds in ("arn", "morables", "analobench") for q in au[ds]]
    ov = overlap_rows({"eval": eval_qs, "audit": audit_qs}, used)
    # yasak: eval × (ana 400, G3) her alan; audit anlatısı × her şey. İzinli (raporlanır): set içi ortak seçenek/altın
    # metni (MORABLES dersleri, ARN çeldiricileri) ve audit seçenekleri × eval — denetim formu yalnız anlatıyı gösterir.
    def forbidden(r):
        if not r["n_matches"]:
            return False
        if r["set"] == "eval":
            return r["against"] in ("main400", "G3") or (r["against"] == "eval(self)" and r["field"] == "query")
        return r["field"] == "query"
    ovh = [r for r in ov if forbidden(r)]
    allowed = [r for r in ov if r["n_matches"] and not forbidden(r)]
    integ.append(A.check("örtüşme: eval × (ana 400 ∪ G3) her alan ve audit anlatısı × her küme — tam + normalize = 0",
                         not ovh, f"{len(ov)} denetim satırı; izinli (raporlanan) eşleşme satırı {len(allowed)}",
                         [f"{r['set']}:{r['field']}:{r['against']}:{r['match_type']}" for r in ovh]))

    # bağımsız denetim seti: D22 adayları + 1.1.0 düzeltilmiş satırlar (yöntem adı gizli)
    cand_variants = ["D27", "D27v11-sal", "D27v11-sr", "D27v11"]
    blind_rows = []
    narr = []
    from ..nlp import narrative_core as NC
    for q in audit_qs:
        text = q["input"]
        narr.append({"question_id": q["id"], "narrative": text, "narrative_sha256": sha256(text)})
        An = NC.analyze(text)
        inv = {v: k for k, v in An["arg_ids"].items()}
        inv.update({v: k for k, v in An["persons"]["ids"].items()})
        outs = {v: registry.get(v).enrich(text) for v in cand_variants}
        base_tr = outs["D27v11"].get("trace", [])
        for t in base_tr:
            iid = f"AUD2-{q['id']}-R{t['candidate_index']:02d}"
            r = An["relations"][t["candidate_index"]]
            sent = list(An["doc"].sents)[r["sent"]]
            lines = [t["d22_line"]] + sorted({tt["line"] for v in cand_variants for tt in outs[v].get("trace", [])
                                              if tt["candidate_index"] == t["candidate_index"] and tt["line"]
                                              and tt["line"] != t["d22_line"]})
            for j, ln in enumerate(lines):
                args_ = re.findall(r"\b[A-Z]+_\d+\b", ln)
                blind_rows.append({"item_id": iid if j == 0 else f"{iid}-C{j}", "set": "independent_audit",
                                   "question_id": q["id"], "narrative_sha256": sha256(text),
                                   "sentence_text": sent.text.replace("\r\n", "\n").strip(),
                                   "source_text": (t["source"] or {}).get("text") if isinstance(t["source"], dict)
                                   else t["source"],
                                   "source_char": [(t["source"] or {}).get("start"), (t["source"] or {}).get("end")]
                                   if isinstance(t["source"], dict) else None,
                                   "relation_line": ln, "argument_meaning": {a: inv.get(a) for a in args_}})
    # G3: düzeltilmiş (pending_review) satırlar
    for r in rels:
        rid = r["relation_id"]
        lines = sorted({D[vkey(v)][rid]["line"] for v in cand_variants
                        if D[vkey(v)].get(rid, {}).get("changed") and D[vkey(v)][rid]["line"]})
        for j, ln in enumerate(lines, 1):
            blind_rows.append({"item_id": f"{rid}-C{j}", "set": "g3_dev_pending_review", "question_id": r["question_id"],
                               "narrative_sha256": r["narrative_sha256"], "sentence_text": r["sentence_text"].strip(),
                               "source_text": r["source_text"], "source_char": r["source_char"], "relation_line": ln,
                               "argument_meaning": dict(zip(r["args"], r["args_surface"]))})
    human_path = os.path.join(args.pum_root, HUMAN_D27)
    human, hinfo = merge_human_items(human_path, [b["item_id"] for b in blind_rows])
    for b in blind_rows:
        b.update({k: human[b["item_id"]].get(k) or None for k in B.HUMAN_COLS})
    bcols = ["item_id", "set", "question_id", "narrative_sha256", "sentence_text", "source_text", "source_char",
             "relation_line", "argument_meaning"] + B.HUMAN_COLS
    W.write_csv(os.path.join(out, "blind_review.csv"), bcols, blind_rows)
    parts["audit_narratives"] = W.write_jsonl_parts(out, "audit_narratives", narr, "question_id")
    W.write_csv(os.path.join(out, "overlaps.csv"), ["set", "field", "against", "match_type", "n_matches",
                                                    "n_questions", "examples"], ov)

    # 5. F01 kontrol prompt'ları, ön kayıt taslağı, dry-run planı
    ctrl, eval_prev = [], []
    struct_ok = []

    def add_prompts(setname, qid, ds, text, choices, blocks):
        P_ = FX.arm_prompts({"dataset": ds, "input": text, "choices": choices}, blocks)
        for arm, ptxt in P_.items():
            blk = blocks.get(arm, "")
            ctrl.append({"prompt_id": f"{setname}-{qid}-{arm}", "set": setname, "question_id": qid, "dataset": ds,
                         "arm": arm, "method_id": {"B00": "B00", "F01": "F01", "D27C": "D27v11", "D22": "D22"}[arm],
                         "block": blk, "approx_extra_tokens": approx_tokens(blk), "prompt_hash": prompt_hash(ptxt),
                         "equals_b00": ptxt == P_["B00"], "prompt_text": ptxt})
        b = P_["B00"].split("\n\n")
        for arm in ("F01", "D27C"):
            o = P_[arm].split("\n\n")
            ok = (o == b) if not blocks.get(arm) else (o[:len(b) - 1] == b[:-1] and o[-1] == b[-1]
                                                        and len(o) == len(b) + 1)
            if not ok:
                struct_ok.append(f"{setname}-{qid}-{arm}")
        return P_
    for q in g3_ids:
        qq = Q[q]
        add_prompts("g3_preview", q, qq["dataset"], qq["input"], qq["choices"],
                    {"F01": runs["F01"][q]["annotation_block"], "D27C": runs[vkey("D27v11")][q]["annotation_block"]})
    m27, m22, mf = registry.get("D27v11"), registry.get("D22"), registry.get("F01")
    for q in eval_qs:
        b27, b22, bf = (m27.enrich(q["input"])["annotation_block"], m22.enrich(q["input"])["annotation_block"],
                        mf.enrich(q["input"])["annotation_block"])
        add_prompts("eval", q["id"], q["dataset"], q["input"], q["choices"], {"F01": bf, "D27C": b27, "D22": b22})
        eval_prev.append({"question_id": q["id"], "dataset": q["dataset"], "applicable": bool(b27),
                          "d22_applied": bool(b22), "d27_tokens": approx_tokens(b27), "f01_tokens": approx_tokens(bf),
                          "lines_d27": len(b27.split("\n")) if b27 else 0, "lines_f01": len(bf.split("\n")) if bf else 0})
    integ.append(A.check("kontrol prompt'ları: seçenek sırası/sistem/talimat/cevap biçimi korunuyor, blok yalnız "
                         "eklenen bölüm", not struct_ok, f"{len(ctrl)} prompt", struct_ok))
    fl = [e for e in eval_prev if e["lines_d27"] != e["lines_f01"]]
    integ.append(A.check("F01 satır sayısı == D27v11 satır sayısı ve fallback eşitliği", not fl, "", fl))
    parts["control_prompts"] = W.write_jsonl_parts(out, "control_prompts", ctrl, "prompt_id")
    plan = dry_run(data, links, eval_prev, Q, runs, g3_ids, pairs1, sel_info, args)
    W.write_json(os.path.join(out, "dry_run_plan.json"), plan)

    # 6. yanıt çelişkileri (G1, G2, G3 ham yanıtları)
    Qall = dict(Q)
    for q in data["questions"]:
        Qall.setdefault(q["question_id"], q)
    conf_rows, conf_stats = response_conflicts(data["results_all"], Qall)
    W.write_csv(os.path.join(out, "response_conflicts.csv"),
                ["result_id", "experiment_id", "question_id", "dataset", "model", "method_id", "official_predicted",
                 "last_answer_line", "first_match_parse", "reasoning_conclusions", "kind", "is_correct_official",
                 "correct_letter", "official_answer_changed", "reasoning_snippet", "final_snippet"], conf_rows)

    # 7. CSV'ler, ön kayıt, sorunlar, özet
    vm_cols = [k for k in metrics[0] if not k.startswith("_")]
    W.write_csv(os.path.join(out, "variant_metrics.csv"), vm_cols + ["note"], metrics)
    W.write_csv(os.path.join(out, "ablation.csv"), list(abl[0].keys()), abl)
    W.write_text(os.path.join(out, "preregistration_draft.md"), render_prereg(plan, run_id, args, cfgs))
    prev_actions = json.load(open(os.path.join(p1, "next_actions.json"), encoding="utf-8"))
    actions = build_actions02(run_id, prev_actions, M, xsal_back, plan, conf_rows, hinfo, sel_info, refmis, integ)
    W.write_json(os.path.join(out, "next_actions.json"), actions)
    in_hash_end = xlsx_io.input_hashes(args.input)
    integ.append(A.check("input_excel_hashes_unchanged(start==end)", in_hash_start == in_hash_end))
    W.write_json(os.path.join(out, "integrity.json"), integ)
    summary = {
        "schema_version": SCHEMA_VERSION, "run_id": run_id, "pum01_run": args.pum01, "new_model_calls": 0,
        "paid_runs": 0, "db_access": "none (Excel dökümü)", "db_writes": 0,
        "reference_observed": obs, "reference_mismatch": refmis, "same_prompt_repeat_change_pct_g3_fallback": noise,
        "crlf_restoration": {k: (len(v) if isinstance(v, list) else v) for k, v in links["crlf"].items()},
        "variant_metrics": [{k: v for k, v in m.items() if not k.startswith("_")} for m in metrics],
        "xsal_returned_questions": {k: v for k, v in xsal_back.items() if k != "detail"},
        "overfilter": {"cases": len(over), "other_correct_lost": other_lost},
        "underfilter": {"cases": len(under), "v11_outcomes": dict(Counter(_outcome(D[vkey("D27v11")].get(r))
                                                                          for r in under))},
        "independent_audit_set": {"questions": len(audit_qs), "items": sum(b["set"] == "independent_audit"
                                                                           for b in blind_rows),
                                  "g3_pending_items": sum(b["set"] == "g3_dev_pending_review" for b in blind_rows),
                                  "human_decisions": hinfo, "acceptance": None,
                                  "acceptance_status": "pending_human_labels"},
        "selection": sel_info, "overlap_hits": len(ovh),
        "format_experiment": {"status": "not_run", "analysis": FX.analyze([]),
                              "eval_questions": len(eval_qs),
                              "applicable": sum(e["applicable"] for e in eval_prev)},
        "dry_run": {k: plan[k] for k in ("calls", "cost_usd", "status")},
        "response_conflicts": {"rows": len(conf_rows), "by_kind": dict(Counter(r["kind"] for r in conf_rows)),
                               "stats": conf_stats,
                               "focus_300007": [r for r in conf_rows if r["question_id"] == 300007]},
        "integrity": {s: sum(c["status"] == s for c in integ) for s in ("ok", "warn", "fail")},
        "tests": args.tests_status,
    }
    W.write_json(os.path.join(out, "summary.json"), summary)
    W.write_text(os.path.join(out, "README.md"), render_readme02(summary, run_id, parts, args, M))
    manifest = {
        "schema_version": SCHEMA_VERSION, "run_id": run_id, "generated_at_utc": t0.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "start_commit": args.start_sha, "code_commit": args.code_sha, "reference_commit": args.ref_sha,
        "pum01_run": {"dir": f"../{args.pum01}", "manifest_sha256": W.sha256_file(os.path.join(p1, "manifest.json"))},
        "inputs": {"dir": "Data_export", "sha256": in_hash_start, "unchanged_during_run": in_hash_start == in_hash_end},
        "audit_file": {"path": os.path.relpath(args.audit, args.repo_root).replace("\\", "/"), "sha256": audit_sha},
        "variants": cfgs, "config_sha256": {k: sha256(v) for k, v in cfgs.items()},
        "bootstrap": {"n_boot": N_BOOT, "seed": SEED, "cluster": "question"},
        "tokenizer": "lab.common.approx_tokens (sağlayıcı tokenizer'ı yok → tahmin)",
        "dependencies": C1._deps(), "platform": platform.platform(), "python": sys.version.split()[0],
        "row_counts": {k: sum(p["rows"] for p in v) for k, v in parts.items()}, "jsonl_parts": parts,
        "files": W.file_hashes(out), "note": "manifest.json kendi hash listesinde yer almaz; süre alanları "
                                            "(mean_ms_per_question) deterministik değildir.",
    }
    W.write_json(os.path.join(out, "manifest.json"), manifest)
    print(json.dumps({"run_id": run_id, "integrity": summary["integrity"], "refmis": refmis}, ensure_ascii=False))


def merge_human_items(path, ids):
    existing = {}
    if os.path.exists(path):
        existing = {r["item_id"]: r for r in W.read_csv(path)}
    rows = [{k: (existing.get(i) or {}).get(k, "") for k in B.HUMAN_COLS} | {"item_id": i} for i in ids]
    orphan = sorted(set(existing) - set(ids))
    rows += [{k: existing[i].get(k, "") for k in B.HUMAN_COLS} | {"item_id": i} for i in orphan]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    W.write_csv(path, ["item_id"] + B.HUMAN_COLS, rows)
    return {r["item_id"]: r for r in rows}, {"rows": len(rows), "filled": sum(1 for r in rows if any(
        r[c] for c in B.HUMAN_COLS)), "orphans": orphan, "file": "Data_export/pum/" + HUMAN_D27}


def dry_run(data, links, eval_prev, Q, runs, g3_ids, pairs1, sel_info, args):
    """Maliyetsiz plan: kayıtlı fiyat snapshot'ı × G3'te gözlenen token ortalamaları (+ blok token tahmini)."""
    prices = xlsx_io.read_table(args.input, "lab_model_prices")
    latest = {}
    for p in prices:
        if p["model_id"] not in latest or str(p["fetched_at"]) > str(latest[p["model_id"]]["fetched_at"]):
            latest[p["model_id"]] = p
    res = data["results"]
    models = sorted({r["model"] for r in res})
    tok = {}
    for m in models:
        b = [r for r in res if r["model"] == m and r["method_id"] == "B00"]
        tok[m] = {"input_b00_mean": sum(r["input_tokens"] or 0 for r in b) / len(b),
                  "output_mean": sum((r["output_tokens"] or 0) for r in res if r["model"] == m) /
                  len([r for r in res if r["model"] == m]),
                  "observed_cost_per_call": sum(float(r["cost_usd"] or 0) for r in res if r["model"] == m) /
                  len([r for r in res if r["model"] == m])}
        # gerçek / yaklaşık token oranı: D22 − B00 giriş farkı ÷ approx(başlık + blok)
        num = den = 0
        byq = defaultdict(dict)
        for r in res:
            if r["model"] == m:
                byq[r["question_id"]][r["method_id"]] = r
        for q, d in byq.items():
            blk = runs["D22"][q]["annotation_block"] if q in runs["D22"] else ""
            if blk and "B00" in d and "D22" in d:
                num += (d["D22"]["input_tokens"] or 0) - (d["B00"]["input_tokens"] or 0)
                hdr = STRUCT_HEADER.format(label=TASKS[Q[q]["dataset"]]["text_label"].lower())
                den += approx_tokens(hdr + "\n" + blk)
        tok[m]["real_per_approx_token"] = round(num / den, 3) if den else None
        pr = latest.get(m, {})
        tok[m]["price_input_per_m"] = pr.get("input_per_m")
        tok[m]["price_output_per_m"] = pr.get("output_per_m")
        tok[m]["price_fetched_at"] = str(pr.get("fetched_at"))
    n = len(eval_prev)
    n_app = sum(e["applicable"] for e in eval_prev)
    n_app22 = sum(e["d22_applied"] for e in eval_prev)
    mean27 = sum(e["d27_tokens"] for e in eval_prev if e["applicable"]) / n_app if n_app else 0
    mean01 = sum(e["f01_tokens"] for e in eval_prev if e["applicable"]) / n_app if n_app else 0

    def cost(m, calls, extra_approx=0.0):
        t = tok[m]
        if t["price_input_per_m"] is None:
            return None
        inp = t["input_b00_mean"] + extra_approx * (t["real_per_approx_token"] or 1.3)
        return calls * (inp * t["price_input_per_m"] + t["output_mean"] * t["price_output_per_m"]) / 1e6
    arms = {"B00": (n, 0.0), "F01": (n_app, mean01 + 12), "D27C": (n_app, mean27 + 12),
            "D22(optional)": (n_app22, mean27 + 12), "B00-repeat(noise, optional)": (n, 0.0)}
    calls, costs = {}, {}
    for arm, (nq, extra) in arms.items():
        calls[arm] = nq * len(models)
        cs = [cost(m, nq, extra) for m in models]
        costs[arm] = round(sum(c for c in cs if c is not None), 3) if all(c is not None for c in cs) else None
    primary = ["B00", "F01", "D27C"]
    app_pairs = [p for p in pairs1 if p["applied"]]
    p_disc = (sum(p["transition"] in ("fixed", "broken") for p in app_pairs) / len(app_pairs)) if app_pairs else None
    return {
        "status": "dry_run_only: API çağrısı yok, DB yazımı yok, onay gerekli",
        "eval_set": {"questions": n, "by_dataset": dict(Counter(e["dataset"] for e in eval_prev)),
                     "applicable_d27v11": n_app, "d22_applied": n_app22, "selection": sel_info},
        "models": models, "model_versions_observed_g3": sorted({f"{r['model']}={r['model_version']}" for r in res}),
        "token_basis": tok, "mean_extra_tokens_approx": {"D27C": round(mean27, 1), "F01": round(mean01, 1),
                                                         "header_approx": 12},
        "calls": {"per_arm": calls, "primary_total": sum(calls[a] for a in primary),
                  "rule": "fallback sorularında F01 = D27C = B00 metni → ayrı çağrı yok (B00 yanıtı kullanılır)"},
        "cost_usd": {"per_arm": costs, "primary_total": round(sum(costs[a] or 0 for a in primary), 3),
                     "with_optional": round(sum(v or 0 for v in costs.values()), 3),
                     "basis": "11_lab_model_prices (son snapshot) × G3 gözlenen ortalama token; blok tokenı approx × "
                              "G3'te ölçülen gerçek/approx oranı (tahmin)"},
        "power": {"p_discordant_g3_applied_b00_vs_d22": round(p_disc, 4) if p_disc else None,
                  "mde_pp_total(n pairs)": FX.mde_pp(n * len(models), p_disc),
                  "mde_pp_applicable(n pairs)": FX.mde_pp(n_app * len(models), p_disc),
                  "note": "kümelenme yok sayıldı (iyimser). G3'te gözlenen etkiler (~0–2 puan) bu MDE'nin altında → "
                          "örnek büyük olasılıkla YETERSİZ; sonuç 'sonuçsuz' çıkabilir."},
        "call_order": {"seed": 2028, "rule": "model başına sorular karıştırılır, kol sırası soru başına döngüsel"},
        "accuracy": None, "delta": None, "p": None, "ci95": None,
    }


def render_prereg(plan, run_id, args, cfgs):
    c = plan["calls"]
    return "\n".join([
        f"# Ön kayıt TASLAĞI — bilgi etkisi × biçim etkisi (PUM 02, `{run_id}`)", "",
        "> Durum: **taslak**, dondurulmadı, onaylanmadı. Ücretli çağrı yapılmadı. Bütün doğruluk/fark/p/GA alanları "
        "null, durum `not_run`.", "",
        "## 1. Soru", "D27 adayının eklediği ilişki bilgisi, aynı biçimdeki içeriksiz bloğa (F01) göre doğruluğu "
        "değiştiriyor mu? (Bilgi etkisi = D27C − F01; biçim etkisi = F01 − B00.)", "",
        "## 2. Kollar (aynı soru, aynı model, eşleştirilmiş)",
        "- **B00** — orijinal prompt.",
        "- **F01** — `lab/nlp/format_control.py` (1.0.0): D27C bloğunun konumu, başlığı, satır sayısı ve ≈ token "
        "uzunluğu; içerik `Field k: ____ …` (hikâyeye dair iddia yok). D27C fallback ise F01 = B00.",
        f"- **D27C** — dondurulacak D27 adayı. Öneri: `D27v11` ({cfgs['D27v11[s1r1a1]']['version']}, config sha "
        f"`{sha256(cfgs['D27v11[s1r1a1]'])[:16]}`). Seçim, bağımsız insan denetimi kabul ölçütleri (doğru-merkezi "
        "koruma ≥ %80 ve yanlış eleme ≥ %70, aynı aday) sağlanmadan kesinleşmez.",
        "- **D22** (isteğe bağlı, ayrı maliyet) — tarihsel yöntemle eş zamanlı karşılaştırma.",
        "- **B00 tekrarı** (isteğe bağlı) — aynı prompt gürültü kontrolü; ayrı rapor.", "",
        "## 3. Örneklem",
        f"- Değerlendirme seti: {plan['eval_set']['questions']} soru {plan['eval_set']['by_dataset']} — daha önce "
        "kullanılmamış; ana 400 + G3'ün bütün sorgu, seçenek ve altın metinleriyle (tam + normalize) ve gizli derslerle "
        "örtüşmez (`overlaps.csv`). AnaloBench S10 havuzunda uygun soru yok (açık).",
        f"- Uygulanabilir alt küme (önceden belirlenen): D27C fallback DEĞİL → {plan['eval_set']['applicable_d27v11']} "
        "soru (dondurulan kodla yeniden hesaplanır).",
        f"- Güç: MDE ≈ {plan['power']['mde_pp_total(n pairs)']} puan (toplam), "
        f"{plan['power']['mde_pp_applicable(n pairs)']} puan (uygulanabilir); kümelenme yok sayıldı. "
        "**Örnek yetersiz olabilir.**", "",
        "## 4. Modeller ve çağrılar",
        f"- Modeller: {', '.join(plan['models'])}; sürümler G3'te gözlenen: {plan['model_versions_observed_g3']}. "
        "Çalıştırma anında model sürümü kaydedilir; sürüm değişirse rapor edilir.",
        "- Model başına soru × yöntem başına **tek çağrı**; fallback'te aynı metin tek çağrı (B00 yanıtı üç kol için).",
        f"- Çağrı sayısı (birincil kollar): {c['primary_total']}; isteğe bağlı: {c['per_arm']}.",
        f"- Tahmini maliyet: birincil ${plan['cost_usd']['primary_total']}, isteğe bağlılarla "
        f"${plan['cost_usd']['with_optional']} ({plan['cost_usd']['basis']}).",
        "- Çağrı sırası dengeli: model başına sorular seed 2028 ile karıştırılır; kol sırası soru başına döngüsel "
        "kaydırılır (`format_experiment.call_plan`). Sıcaklık/üretim ayarları G3 ile aynı.", "",
        "## 5. Analiz (kod: `lab/pum/format_experiment.py:analyze`)",
        "- **Birincil aile (Holm):** D27C−F01 toplam; D27C−F01 uygulanabilir alt küme.",
        "- **İkincil aile (Holm):** D27C−B00 ve F01−B00 (toplam ve uygulanabilir).",
        "- Etki: doğruluk farkı (puan); belirsizlik: soru kümeli eşleştirilmiş bootstrap (10000, seed 42); test: "
        "kesin McNemar (havuzlanmış) + model bazında McNemar (betimsel).",
        "- Ayrıştırılamayan cevap yanlış sayılır; resmi şık değiştirilmez; gerekçe metni karar süreci kanıtı sayılmaz.",
        "- Karar: Holm p < 0,05 ve GA sıfırı dışlıyorsa 'doğrulandı'; aksi 'sonuçsuz'. Yan bulgular keşifseldir.", "",
        "## 6. Sınırlar",
        "- F01 nötr blok da dikkat dağıtabilir / uzunluk etkisi taşıyabilir; F01 bilgi dışı her şeyi sabitlemez.",
        "- Token eşleştirmesi yaklaşık tokenizer'la yapıldı (gerçek fark API usage ile ölçülecek).",
        "- D27 kuralları G3'te geliştirildi; G3 sonuçları bu deneyin kanıtı değildir.", "",
        "## 7. Ön koşullar (hepsi sağlanmadan çalıştırılmaz)",
        "1. Bağımsız insan denetimi (`blind_review.csv`, set=independent_audit) ve kabul ölçütleri.",
        "2. D27C kod commit'i + config sha dondurulur; bu taslak kesinleştirilip commit edilir.",
        "3. Kullanıcı onayı (`--confirm-paid`)."]) + "\n"


def build_actions02(run_id, prev, M, xsal_back, plan, conf_rows, hinfo, sel_info, refmis, integ):
    issues = []
    m27, m11 = M["D27"], M["D27v11"]
    upd = {
        "D27-OVERFILTER": ("improved_on_dev_pending_independent_eval",
                           {"cc_retention_unchanged": {"D27": m27["cc_retention_unchanged"],
                                                       "D27v11": m11["cc_retention_unchanged"]},
                            "cc_retention_any": {"D27": m27["cc_retention_any"], "D27v11": m11["cc_retention_any"]},
                            "D27v11_pending_review": m11["pending_review"], "xsal_returned": {
                                k: v for k, v in xsal_back.items() if k != "detail"},
                            "files": ["overfilter_cases.md", "variant_metrics.csv", "ablation.csv"]}),
        "D27-UNDERFILTER": ("improved_on_dev_pending_independent_eval",
                            {"wrong_rejection": {"D27": m27["wrong_rejection"], "D27v11": m11["wrong_rejection"]},
                             "wrong_kept_unchanged": {"D27": m27["wrong_kept_unchanged"],
                                                      "D27v11": m11["wrong_kept_unchanged"]},
                             "wrong_corrected_pending": m11["wrong_corrected_pending"],
                             "files": ["underfilter_cases.md"]}),
        "D27-NOT-RUN": ("open", {"preregistration_draft": "preregistration_draft.md", "dry_run": plan["calls"],
                                 "cost_usd": plan["cost_usd"]["primary_total"]}),
        "AUDIT-HUMAN-PENDING": ("open", {"d22_g3_file_filled": "değişmedi (0)", "d27_items": hinfo}),
        "DATA-EXPORT-CRLF": ("fixed_in_code_pending_reexport", {"note": "yeni DB kaydı yok → ham Excel yenilenmedi "
                                                                       "(pum_prompt/02 §4)"}),
    }
    for i in prev["issues"]:
        j = dict(i)
        old = i["status"]
        if i["issue_id"] in upd:
            j["status"], ev = upd[i["issue_id"]]
            j["evidence_pum02"] = ev
        j["previous_status"] = old
        j["delta_vs_previous_run"] = "status_changed" if j["status"] != old else "still_open"
        issues.append(j)

    def add(iid, pr, title, ev, fix, accept, status="open"):
        issues.append({"issue_id": iid, "priority": pr, "title": title, "evidence": ev, "proposed_fix": fix,
                       "acceptance_criteria": accept, "status": status, "delta_vs_previous_run": "new",
                       "previous_status": None})
    add("D27V11-DEV-OVERFIT", "P1", "D27 1.1.0 kuralları G3 (geliştirme) ön etiketlerine bakılarak geliştirildi",
        {"g3_dev_metrics": {"cc_retention_unchanged": m11["cc_retention_unchanged"],
                            "wrong_rejection": m11["wrong_rejection"]}},
        "Bağımsız (G3 dışı) insan etiketli sette aynı aday üzerinde ölç.",
        "Bağımsız sette doğru-merkezi koruma ≥ 0,80 ve yanlış eleme ≥ 0,70 (aynı aday).")
    add("FORMAT-CONTROL-NOT-RUN", "P1", "Bilgi × biçim deneyi (B00/F01/D27C) yalnız hazırlandı",
        {"calls": plan["calls"]["primary_total"], "cost_usd": plan["cost_usd"]["primary_total"]},
        "Ön kayıt kesinleşince, onayla çalıştır.", "Ön kayıtlı birincil karşılaştırma raporlandı.")
    add("EVAL-SET-POWER", "P1", "Değerlendirme seti küçük; MDE gözlenen etkilerin üstünde", plan["power"],
        "Daha büyük havuz (ARN uygun adaylar, yeni MORABLES/BIG-bench kaynakları) ya da daha az kol.",
        "MDE ≤ beklenen etki ya da sonuç 'sonuçsuz' olarak önceden kabul edildi.")
    if not sel_info.get("analobench", {}).get("eval_selected"):
        add("ANALOBENCH-NO-POOL", "P2", "AnaloBench S10 havuzunda kullanılmamış soru yok", sel_info.get("analobench"),
            "Tam AnaloBench T1 kaynağı repoya eklenmeli.", "≥ 30 örtüşmesiz AnaloBench sorusu.")
    add("RESPONSE-REASONING-CONFLICT", "P2", "Bazı ham yanıtlarda gerekçe ile son şık çelişiyor (sezgisel tarama)",
        {"rows": len(conf_rows), "by_kind": dict(Counter(r["kind"] for r in conf_rows)),
         "includes_300007": any(r["question_id"] == 300007 for r in conf_rows)},
        "Resmi şık değişmez; ön kayıtta çelişkili yanıtlar için duyarlılık analizi tanımla.",
        "Sezgisel tarama insanla örneklenip kesinliği raporlandı.")
    add("TOKENIZER-ESTIMATE", "P3", "F01/D27 token eşleştirmesi yaklaşık tokenizer ile",
        {"basis": "approx_tokens; gerçek/approx oranı G3 D22−B00 giriş farkından"},
        "Deneyde API usage ile gerçek farkı ölç ve raporla.", "Gerçek token farkı raporlandı.")
    if refmis:
        add("REFERENCE-MISMATCH", "P1", "Referans denetimlerinde fark", refmis, "İncele.", "Fark açıklandı.")
    for c in integ:
        if c["status"] == "fail":
            add(f"INTEGRITY-{c['check'][:40]}", "P1", f"Bütünlük denetimi başarısız: {c['check']}", c, "İncele",
                "Denetim ok.")
    return {"run_id": run_id, "previous_run": prev["run_id"], "issues": issues,
            "carried_issue_ids": [i["issue_id"] for i in prev["issues"]]}


def render_readme02(s, run_id, parts, args, M):
    def row(v):
        m = M[v]
        return (f"| {v} | {m['applied']}/{m['questions']} | {m['cc_kept_unchanged']}/{m['correct_central']} "
                f"(+{m['cc_kept_corrected_pending']} pend.) | {m['cc_retention_unchanged']} {m['cc_retention_unchanged_ci95']} | "
                f"{m['wrong_rejected']}/{m['wrong']} | {m['wrong_rejection']} {m['wrong_rejection_ci95']} | "
                f"{m['wrong_kept_unchanged']} | {m['pending_review']} | {m['mean_extra_tokens_applied']} |")
    plink = lambda n: ", ".join(f"[{p['file']}]({p['file']})" for p in parts[n])  # noqa: E731
    d = s["dry_run"]
    L = [f"# PUM 02 koşusu `{run_id}` — D27 filtre denetimi, 1.1.0 adayları, F01 biçim kontrolü", "",
         f"**Yeni model çağrısı: 0** · ücretli koşu: 0 · DB yazımı: 0 · PUM 01 girdisi: "
         f"[`{args.pum01}`](../{args.pum01}/README.md) (yeniden kopyalanmadı; sorular/yanıtlar oradan). Başlangıç "
         f"`{args.start_sha}`, kod `{args.code_sha}`, referans `{args.ref_sha}`.", "",
         "Etiketler kör LLM denetiminin **ön etiketleridir** (insan doğrulaması yok). G3 geliştirme verisidir; "
         "aşağıdaki iyileşmeler bağımsız kanıt değildir. Doğruluk alanları `null`, durum `not_run`.", "",
         "## Varyantlar (G3, D22'nin gönderdiği ilişkiler)", "",
         "| Varyant | Uygulanan soru | Doğru-merkezi korunan (değişmeden) | Koruma [GA] | Yanlış elenen | Eleme [GA] | "
         "Yanlış tutulan | pending_review | Ek token (ort.) |", "|---|---|---|---|---|---|---|---|---|"]
    L += [row(v) for v in MAIN]
    xb = s["xsal_returned_questions"]
    L += ["", f"F01: {M['F01']['applied']}/{M['F01']['questions']} soruda blok (D27v11 ile aynı sorular), ort. "
              f"{M['F01']['mean_extra_tokens_applied']} ek token (tahmin).",
          f"Önem süzgeci kapatılınca geri gelen {xb['questions_returned']} sorunun {xb['with_correct_central']}'inde "
          f"blokta değişmemiş doğru-merkezi ilişki var; {xb['with_wrong']}'inde yanlış ilişki var.", "",
          "## Dosyalar", "",
          "- [overfilter_cases.md](overfilter_cases.md) · [underfilter_cases.md](underfilter_cases.md) — vaka kartları",
          "- [variant_metrics.csv](variant_metrics.csv) · [ablation.csv](ablation.csv) — ölçüler, 16 kombinasyon",
          f"- İz: {plink('filter_trace')} · önizleme: {plink('d27_preview')}",
          f"- [blind_review.csv](blind_review.csv) — bağımsız (G3 dışı) insan denetim formu + G3 pending_review "
          f"satırları; anlatılar: {plink('audit_narratives')}",
          f"- [overlaps.csv](overlaps.csv) · [response_conflicts.csv](response_conflicts.csv)",
          f"- Kontrol prompt'ları (B00/F01/D27C[/D22], birebir metin + hash): {plink('control_prompts')}",
          "- [preregistration_draft.md](preregistration_draft.md) · [dry_run_plan.json](dry_run_plan.json)",
          "- [summary.json](summary.json) · [next_actions.json](next_actions.json) · [integrity.json](integrity.json) · "
          "[manifest.json](manifest.json)", "",
          f"Dry-run: birincil {d['calls']['primary_total']} çağrı, tahmini ${d['cost_usd']['primary_total']} "
          f"(isteğe bağlılarla ${d['cost_usd']['with_optional']}); **çalıştırılmadı**.", "",
          "## Yeniden üretim", "", "```", "cd 2026_Tez",
          "python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum \\",
          f"    --start-sha {args.start_sha} --code-sha <kod commit> --sources-root ..", "```",
          "Aynı girdi + aynı kod → aynı içerik (run_id, zaman damgası ve süre alanları dışında).", "",
          "## Sınırlılıklar", "",
          "- Ön etiketler tek LLM denetçisine ait; insan kararı yok → hiçbir sonuç 'doğrulandı' değildir.",
          "- 1.1.0 kuralları G3'e bakılarak yazıldı (aşırı uyum riski); bağımsız denetim seti bu yüzden hazırlandı.",
          "- Düzeltilen satırların doğruluğu bilinmiyor (`pending_review`).",
          "- Yanıt çelişkisi taraması düzenli ifade sezgiseldir; gerekçe metni modelin karar sürecinin kanıtı değildir."]
    return "\n".join(L) + "\n"
