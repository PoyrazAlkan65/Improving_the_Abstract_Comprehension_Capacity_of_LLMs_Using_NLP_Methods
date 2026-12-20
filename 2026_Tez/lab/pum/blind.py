"""Kör denetim envanteri: G3'te D22'nin ürettiği HER ilişki, doğru şık / model cevabı / değişim yönü OLMADAN.

Çıktılar (cli `blind` ve `run` tarafından yazılır):
  relations      : ilişki düzeyi kayıt (kaynak cümle, karakter aralıkları, fiil, argümanlar, kip, olumsuzluk,
                   gerçekten gönderilen satır, gönderilmeme nedeni, otomatik kural işaretleri)
  annotator_packet : nitel denetçiye verilen paket (otomatik işaretler de YOK — bağımsız yargı için)
Kimlik: relation_id = G3-<soru>-R<sıra> (D22 1.0.0 deterministik aday sırası; kod değişmedikçe sabit).
"""
from collections import Counter

from ..common import sha256
from . import d22_audit as A

QUAL_COLS = ["qual_semantic", "qual_error_code", "qual_importance", "qual_rationale", "qual_annotator",
             "qual_blind_status"]
HUMAN_COLS = ["human_semantic", "human_error_code", "human_importance", "human_note", "human_reviewer",
              "human_reviewed_at"]
SEMANTIC = ("doğru", "yanlış", "belirsiz")
ERROR_CODES = ("çok_anlamlı_fiil", "rol_yön", "zamir", "kapsam_olumsuzluk", "kip_inanç", "deyim", "eksik_argüman",
               "diğer", "")
IMPORTANCE = ("merkezi", "ikincil", "ilgisiz", "belirsiz")


def inventory(data, links, d22_cfg, lesk_fn=None):
    """152 soru envanteri + ilişki kayıtları. Doğru cevap ve model sonuçları kullanılmaz."""
    Q, enr = links["Q"], links["enr"]
    g3 = sorted(q["question_id"] for q in data["lab_questions"])
    qinv, rels = [], []
    for qid in g3:
        q = Q[qid]
        cache = (enr.get(qid) or {}).get("output") or {}
        t = A.trace_d22(q["input"], d22_cfg, lesk_fn)
        fb_reason = next((w.split(":", 1)[1] for w in cache.get("warnings", []) if w.startswith("fallback:")), None)
        budget = [w for w in cache.get("warnings", []) if w.startswith("budget_dropped_lines")]
        qinv.append({
            "question_id": qid, "dataset": q["dataset"], "applied": bool(cache.get("annotation_block")),
            "fallback_reason": fb_reason, "cache_status": (enr.get(qid) or {}).get("status"),
            "cache_question_id": (enr.get(qid) or {}).get("cache_question_id"),
            "block_sent": cache.get("annotation_block", ""), "block_recomputed_equal": t["block"] == cache.get(
                "annotation_block", ""), "extra_tokens": cache.get("extra_tokens"),
            "n_candidates": len(t["relations"]), "n_sent": sum(r["send_status"] == "sent" for r in t["relations"]),
            "budget_warnings": budget, "legend_sent": bool(t["legend_sent"]),
            "crlf_restored": bool(q.get("crlf_restored")),
        })
        for r in t["relations"]:
            rid = f"G3-{qid}-R{r['rank']:02d}"
            rels.append(dict(r, relation_id=rid, question_id=qid, dataset=q["dataset"],
                             applied_question=bool(cache.get("annotation_block")),
                             narrative_sha256=sha256(q["input"])))
    return qinv, rels


def annotator_packet(rels, Q):
    """Nitel denetçi paketi: anlatı + ilişki. Otomatik işaret, seçenek, etiket, model cevabı YOK."""
    out = []
    for r in rels:
        out.append({
            "relation_id": r["relation_id"], "dataset_task": r["dataset"],
            "narrative": Q[r["question_id"]]["input"].replace("\r\n", "\n"),
            "sentence": r["sentence_text"].replace("\r\n", "\n"), "source_clause": r["source_text"],
            "verb_in_text": r["verb_text"], "relation_line": r["line_text"],
            "argument_meaning": dict(zip(r["args"], r["args_surface"])),
            "was_sent_to_model": r["send_status"] == "sent",
        })
    return out


def summary_counts(qinv, rels):
    app = [q for q in qinv if q["applied"]]
    return {
        "questions": len(qinv), "applied": len(app), "fallback": len(qinv) - len(app),
        "fallback_reasons": dict(Counter(q["fallback_reason"] for q in qinv if not q["applied"])),
        "relations_total": len(rels), "relations_in_applied": sum(r["applied_question"] for r in rels),
        "send_status": dict(Counter(r["send_status"] for r in rels)),
        "questions_with_budget_drop": [q["question_id"] for q in qinv if q["budget_warnings"]],
        "questions_legend_not_sent": [q["question_id"] for q in app if not q["legend_sent"]],
        "block_recomputed_mismatch": [q["question_id"] for q in qinv if not q["block_recomputed_equal"]],
    }
