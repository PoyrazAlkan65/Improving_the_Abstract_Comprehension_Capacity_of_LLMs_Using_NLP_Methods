"""
Faz G veri erişimi (salt-okunur). PgStore bağlantısını kullanır; hiçbir tabloya yazmaz.

Model adları normalize edilir (BIG-bench v1 eski adlar):
  anthropic/claude-opus-4-5 → anthropic/claude-opus-4.5, meta-llama/llama-4-scout → meta/llama-4-scout.
  xai/grok-3 (yalnız BIG-bench v1) ayrı modeldir; diğer veri setlerinde yerini spacexai/grok-4.7 alır.
"""
import json
import os
from collections import defaultdict

NORMALIZE = {"anthropic/claude-opus-4-5": "anthropic/claude-opus-4.5", "meta-llama/llama-4-scout": "meta/llama-4-scout"}
# Her veri seti için birincil (ilk) çalıştırma: 'original' prompt bu çalıştırmadan alınır (tekrarlar ayrı analiz edilir)
PRIMARY_RUN = {"bigbench_abstract_narrative": "v1_bigbench_2026-04", "arn": "arn_v1_2026-12-02",
               "morables": "morables_v1_choices_2026-12-02", "analobench": "analobench_v1_choices_2026-12-02"}
REPEAT_RUN = {"arn": "arn_v2_choices_2026-12-02", "morables": "morables_v2_question_2026-12-02",
              "analobench": "analobench_v2_question_2026-12-02"}
REPORTS = os.path.join(os.path.dirname(__file__), "..", "..", "..", "docs", "reports")
OUTDIR = os.path.join(REPORTS, "phaseG")
CODING = [os.path.join(REPORTS, "phaseD_coding", f) for f in ("coding_other.json", "coding_analobench.json")]
HARD_MANIFEST = "phaseD_seed42_v1"
DEV_MANIFESTS = ("phase1_seed42_v1", "phaseD_seed42_v1", "phaseE_seed42_v1", "phaseC1_seed42_v1")


def norm_model(m):
    return NORMALIZE.get(m, m)


class Data:
    def __init__(self, store=None):
        if store is None:
            from ..store import PgStore
            store = PgStore()
        self.st = store
        self._cache = {}

    def q(self, sql, p=()):
        return self.st._q(sql, p)

    def questions(self):
        if "q" not in self._cache:
            self._cache["q"] = {q["question_id"]: q for q in self.st.questions()}
        return self._cache["q"]

    def responses(self):
        """Ana veri (12.600): [{'question_id','dataset','model','prompt_type','run_tag','enrich_target',
        'predicted','is_correct','error'}]"""
        if "r" not in self._cache:
            rows = self.q("""SELECT question_id, dataset, model, prompt_type, run_tag, enrich_target, predicted,
                                    is_correct, COALESCE(error, ''), md5(COALESCE(prompt_text, ''))
                               FROM model_responses""")
            self._cache["r"] = [{"question_id": a, "dataset": b, "model": norm_model(c), "prompt_type": d,
                                 "run_tag": e, "enrich_target": f, "predicted": (g or "?").strip() or "?",
                                 "is_correct": bool(h), "error": i, "prompt_md5": j}
                                for a, b, c, d, e, f, g, h, i, j in rows]
        return self._cache["r"]

    def lab_results(self):
        if "l" not in self._cache:
            self._cache["l"] = self.st.results()
        return self._cache["l"]

    def manifest_ids(self, manifest_id):
        return [r[0] for r in self.q("SELECT question_id FROM lab_samples WHERE manifest_id = %s ORDER BY position, "
                                     "question_id", (manifest_id,))]

    def dev_question_ids(self):
        return {r[0] for r in self.q("SELECT DISTINCT question_id FROM lab_samples WHERE manifest_id = ANY(%s)",
                                     (list(DEV_MANIFESTS),))}

    def experiments(self):
        return self.st.experiments()


def primary_answers(responses, prompt_type="original"):
    """(qid, model) → cevap kaydı; birincil çalıştırmadan. Aynı modelin tekrarları ayrı model sayılmaz."""
    out = {}
    for r in responses:
        if r["prompt_type"] == prompt_type and r["run_tag"] == PRIMARY_RUN.get(r["dataset"]):
            out[(r["question_id"], r["model"])] = r
    return out


def by_question(ans):
    d = defaultdict(dict)
    for (qid, m), r in ans.items():
        d[qid][m] = r
    return d


def load_coding():
    qs, resp = {}, defaultdict(list)
    for p in CODING:
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding="utf-8"))
        for x in d.get("questions", []):
            qs[x["question_id"]] = x
        for x in d.get("responses", []):
            resp[x["question_id"]].append(x)
    return qs, resp


def write_csv(name, rows, cols=None):
    import csv
    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, name)
    cols = cols or (list(rows[0].keys()) if rows else [])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v)
                        for k, v in r.items()})
    return path


def write_xlsx(name, sheets: dict):
    from openpyxl import Workbook
    os.makedirs(OUTDIR, exist_ok=True)
    wb = Workbook()
    wb.remove(wb.active)
    for title, rows in sheets.items():
        ws = wb.create_sheet(title[:31])
        if not rows:
            continue
        cols = list(rows[0].keys())
        ws.append(cols)
        for r in rows:
            ws.append([json.dumps(r.get(c), ensure_ascii=False) if isinstance(r.get(c), (list, dict)) else r.get(c)
                       for c in cols])
    path = os.path.join(OUTDIR, name)
    wb.save(path)
    return path


def write_md(name, text):
    path = os.path.join(REPORTS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def tr(x, nd=1):
    """Türkçe ondalık biçim."""
    if x is None:
        return "—"
    if isinstance(x, int):
        return f"{x:,}".replace(",", ".")
    return f"{x:.{nd}f}".replace(".", ",")
