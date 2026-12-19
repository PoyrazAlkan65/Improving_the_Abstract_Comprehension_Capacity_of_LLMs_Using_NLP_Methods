"""
Veri erişimi. PgStore (gerçek DB) ve MemoryStore (testler) aynı arayüzü uygular.

Kurallar:
  * questions / model_responses yalnızca OKUNUR.
  * lab_samples değiştirilemez (DB'de trigger; MemoryStore'da da aynı kontrol).
  * lab_results.request_key tekildir → aynı istek iki kez kaydedilmez.
"""
import json
import threading


def _q_row(r) -> dict:
    (qid, ds, text, a, b, c, d, e, correct, meta, source_id) = r
    return {"question_id": qid, "dataset": ds, "input": text,
            "choices": [x for x in (a, b, c, d, e) if x], "correct_letter": (correct or "").strip(),
            "meta": meta or {}, "source_id": source_id}


class Store:
    """Arayüz (belgeleme amaçlı)."""


class PgStore(Store):
    def __init__(self, conn_factory=None):
        if conn_factory is None:
            from db import get_conn as conn_factory     # 2026_Tez/db.py (mevcut bağlantı ayarları)
        self._conn_factory = conn_factory
        self._local = threading.local()

    def _conn(self):
        c = getattr(self._local, "conn", None)
        if c is None or c.closed:
            c = self._conn_factory()
            c.autocommit = True
            self._local.conn = c
        return c

    def _q(self, sql, params=(), fetch=True):
        with self._conn().cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall() if fetch and cur.description else None

    @staticmethod
    def _j(x):
        from psycopg2.extras import Json
        return Json(x, dumps=lambda o: json.dumps(o, ensure_ascii=False, default=str))

    # ── sorular ve mevcut sonuçlar (salt-okunur) ─────────────────────────────
    def questions(self, dataset=None, ids=None, include_lab=False) -> list:
        """Ana 400 soru. ids verilirse (manifest/istek çözümü) ya da include_lab=True ise lab_questions (Faz G3,
        005 migration) de dahil edilir; kimlik verilmeyen listelemeler (örnekleme, G0 analizleri) eskisi gibi
        yalnız ana soruları görür."""
        cols = ("question_id, dataset, input, choice_a, choice_b, choice_c, choice_d, choice_e, "
                "correct_letter, meta, source_id")
        sql = f"SELECT {cols} FROM questions WHERE TRUE"
        p = []
        if dataset:
            sql += " AND dataset = %s"
            p.append(dataset)
        if ids is not None:
            sql += " AND question_id = ANY(%s)"
            p.append(list(ids))
        if (ids is not None or include_lab) and self._has_lab_questions():
            sub = f"SELECT {cols} FROM lab_questions WHERE TRUE"
            if dataset:
                sub += " AND dataset = %s"
                p.append(dataset)
            if ids is not None:
                sub += " AND question_id = ANY(%s)"
                p.append(list(ids))
            sql = f"{sql} UNION ALL {sub}"
        sql = f"SELECT * FROM ({sql}) u ORDER BY question_id"
        return [_q_row(r) for r in self._q(sql, p)]

    def _has_lab_questions(self) -> bool:
        if not hasattr(self, "_lab_q_exists"):
            self._lab_q_exists = bool(self._q("SELECT to_regclass('public.lab_questions') IS NOT NULL")[0][0])
        return self._lab_q_exists

    def lab_questions(self, holdout_set: str) -> list:
        if not self._has_lab_questions():
            return []
        return [_q_row(r) for r in self._q(
            """SELECT question_id, dataset, input, choice_a, choice_b, choice_c, choice_d, choice_e, correct_letter,
                      meta, source_id FROM lab_questions WHERE holdout_set = %s ORDER BY question_id""", (holdout_set,))]

    def add_lab_questions(self, holdout_set: str, rows: list, source_file: str, selection: dict):
        """Faz G3 sorularını ekler (yalnız INSERT; tablo tetikleyicisi değişiklik/silmeyi engeller)."""
        for q in rows:
            ch = list(q["choices"]) + [None] * (5 - len(q["choices"]))
            self._q("""INSERT INTO lab_questions (question_id, dataset, input, choice_a, choice_b, choice_c, choice_d,
                           choice_e, correct_letter, correct_answer, source_id, meta, holdout_set, source_file, selection)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (q["id"], q["dataset"], q["input"], *ch[:5], q["correct_letter"], q["correct_answer"],
                     q["source_id"], self._j(q["meta"]), holdout_set, source_file, self._j(selection)), fetch=False)

    def baseline_accuracy(self) -> dict:
        """
        Soru başına mevcut 'original' doğruluğu: önce (soru, model) düzeyinde run'lar arası ortalama,
        sonra modeller arası ortalama. Eski/yeni model adları normalize edilir.
        """
        rows = self._q("""
            WITH m AS (
              SELECT question_id,
                     CASE model WHEN 'anthropic/claude-opus-4-5' THEN 'anthropic/claude-opus-4.5'
                                WHEN 'meta-llama/llama-4-scout'  THEN 'meta/llama-4-scout'
                                ELSE model END AS model,
                     AVG(is_correct::int)::float AS acc
                FROM model_responses
               WHERE prompt_type = 'original' AND COALESCE(error, '') = ''
               GROUP BY 1, 2)
            SELECT question_id, AVG(acc), COUNT(*) FROM m GROUP BY 1""")
        return {qid: {"accuracy": float(acc), "n_models": n} for qid, acc, n in rows}

    def dashboard_accuracy(self, question_ids) -> list:
        """Panel dashboard'unun verisi (model_responses, salt-okunur): question hedefli çalıştırmalarda
        (soru, model, prompt_type) doğruluğu — çalıştırmalar arası ortalama. Dashboard gibi hatalı satırlar yanlış sayılır."""
        rows = self._q("""
            SELECT question_id, model, prompt_type, AVG(is_correct::int)::float, COUNT(*)
              FROM model_responses
             WHERE enrich_target = 'question' AND question_id = ANY(%s)
             GROUP BY 1, 2, 3""", (list(question_ids),))
        return [{"question_id": q, "model": m, "prompt_type": p, "accuracy": float(a), "n": n} for q, m, p, a, n in rows]

    # ── NLP önbelleği ────────────────────────────────────────────────────────
    def get_enrichment(self, cache_key):
        r = self._q("SELECT output FROM lab_enrichments WHERE cache_key = %s", (cache_key,))
        return r[0][0] if r else None

    def put_enrichment(self, cache_key, method_id, version, config_hash, nlp_model, text_hash,
                       question_id, field, output):
        self._q("""INSERT INTO lab_enrichments (cache_key, method_id, method_version, config_hash, nlp_model,
                       text_hash, question_id, field, output, annotation_count, processing_ms)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT (cache_key) DO NOTHING""",
                (cache_key, method_id, version, config_hash, nlp_model, text_hash, question_id, field,
                 self._j(output), len(output["annotations"]), output["processing_time_ms"]), fetch=False)

    # ── yöntem / model kayıtları ─────────────────────────────────────────────
    def register_methods(self, methods: list):
        for m in methods:
            self._q("""INSERT INTO lab_methods (method_id, version, name, description, is_control, config)
                       VALUES (%s,%s,%s,%s,%s,%s) ON CONFLICT (method_id, version) DO NOTHING""",
                    (m["method_id"], m["version"], m["name"], m["description"], m["is_control"],
                     self._j(m["config"])), fetch=False)

    def save_prices(self, entries: list):
        for e in entries:
            self._q("""INSERT INTO lab_models (model_id, provider, role, tags, available, last_checked)
                       VALUES (%s,%s,%s,%s,%s,NOW())
                       ON CONFLICT (model_id) DO UPDATE SET tags=EXCLUDED.tags, available=EXCLUDED.available,
                           role=COALESCE(EXCLUDED.role, lab_models.role), last_checked=NOW()""",
                    (e["model_id"], e["model_id"].split("/")[0], e.get("role"), self._j(e.get("tags")),
                     e.get("available", True)), fetch=False)
            if e.get("available", True):
                self._q("""INSERT INTO lab_model_prices (model_id, input_per_m, output_per_m, cache_read_per_m, raw)
                           VALUES (%s,%s,%s,%s,%s)""",
                        (e["model_id"], e.get("input_per_m"), e.get("output_per_m"), e.get("cache_read_per_m"),
                         self._j(e.get("raw"))), fetch=False)

    def latest_prices(self) -> dict:
        rows = self._q("""SELECT DISTINCT ON (model_id) model_id, input_per_m, output_per_m, cache_read_per_m, fetched_at
                            FROM lab_model_prices ORDER BY model_id, fetched_at DESC""")
        return {m: {"input_per_m": float(i) if i is not None else None,
                    "output_per_m": float(o) if o is not None else None,
                    "cache_read_per_m": float(c) if c is not None else None, "fetched_at": str(t)}
                for m, i, o, c, t in rows}

    # ── örneklem manifestleri ────────────────────────────────────────────────
    def manifest(self, manifest_id) -> list:
        rows = self._q("""SELECT question_id, dataset, position, stratum, difficulty, info, phase, seed
                            FROM lab_samples WHERE manifest_id = %s ORDER BY dataset, position""", (manifest_id,))
        return [{"question_id": q, "dataset": d, "position": p, "stratum": s, "difficulty": df,
                 "info": i, "phase": ph, "seed": sd} for q, d, p, s, df, i, ph, sd in rows]

    def save_manifest(self, manifest_id, phase, seed, items: list):
        if self.manifest(manifest_id):
            raise ValueError(f"Manifest zaten var ve değiştirilemez: {manifest_id}")
        for it in items:
            self._q("""INSERT INTO lab_samples (manifest_id, phase, dataset, question_id, position, stratum,
                           difficulty, seed, info) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (manifest_id, phase, it["dataset"], it["question_id"], it["position"], it["stratum"],
                     it["difficulty"], seed, self._j(it.get("info"))), fetch=False)

    def manifests(self) -> list:
        rows = self._q("""SELECT manifest_id, phase, COUNT(*), MIN(created_at) FROM lab_samples
                           GROUP BY 1, 2 ORDER BY 4""")
        return [{"manifest_id": m, "phase": p, "n": n, "created_at": str(t)} for m, p, n, t in rows]

    # ── deneyler ─────────────────────────────────────────────────────────────
    def save_experiment(self, exp: dict):
        self._q("""INSERT INTO lab_experiments (experiment_id, phase, parent_id, manifest_id, status, dry_run,
                       config, estimate, budget_usd, git_sha, template_version, notes)
                   VALUES (%(experiment_id)s, %(phase)s, %(parent_id)s, %(manifest_id)s, %(status)s, %(dry_run)s,
                       %(config)s, %(estimate)s, %(budget_usd)s, %(git_sha)s, %(template_version)s, %(notes)s)""",
                {**exp, "config": self._j(exp["config"]), "estimate": self._j(exp.get("estimate")),
                 "parent_id": exp.get("parent_id"), "notes": exp.get("notes")}, fetch=False)

    def update_experiment(self, experiment_id, **fields):
        sets, p = [], []
        for k, v in fields.items():
            if k in ("started_at", "finished_at") and v == "now":
                sets.append(f"{k} = NOW()")
                continue
            sets.append(f"{k} = %s")
            p.append(self._j(v) if isinstance(v, (dict, list)) else v)
        self._q(f"UPDATE lab_experiments SET {', '.join(sets)} WHERE experiment_id = %s", (*p, experiment_id),
                fetch=False)

    def experiment(self, experiment_id) -> dict:
        rows = self._q("""SELECT experiment_id, phase, parent_id, manifest_id, status, dry_run, config, estimate,
                                 budget_usd, git_sha, template_version, notes, created_at
                            FROM lab_experiments WHERE experiment_id = %s""", (experiment_id,))
        if not rows:
            return None
        k = ("experiment_id", "phase", "parent_id", "manifest_id", "status", "dry_run", "config", "estimate",
             "budget_usd", "git_sha", "template_version", "notes", "created_at")
        e = dict(zip(k, rows[0]))
        e["budget_usd"] = float(e["budget_usd"]) if e["budget_usd"] is not None else None
        return e

    def experiments(self, phase=None) -> list:
        rows = self._q("SELECT experiment_id FROM lab_experiments WHERE (%s::text IS NULL OR phase = %s) "
                       "ORDER BY created_at", (phase, phase))
        return [self.experiment(r[0]) for r in rows]

    # ── prompt ve sonuçlar ───────────────────────────────────────────────────
    def save_prompt(self, prompt_hash, template_version, method_id, target, question_id, text):
        self._q("""INSERT INTO lab_prompts (prompt_hash, template_version, method_id, target, question_id, text)
                   VALUES (%s,%s,%s,%s,%s,%s) ON CONFLICT (prompt_hash) DO NOTHING""",
                (prompt_hash, template_version, method_id, target, question_id, text), fetch=False)

    def existing_keys(self, keys: list) -> dict:
        """request_key → error_kind (api_error olanlar yeniden denenebilir)."""
        if not keys:
            return {}
        rows = self._q("SELECT request_key, error_kind FROM lab_results WHERE request_key = ANY(%s)", (list(keys),))
        return dict(rows)

    def save_result(self, r: dict):
        cols = ("request_key", "experiment_id", "question_id", "dataset", "model", "method_id", "method_version",
                "target", "repeat_id", "prompt_hash", "gen_config_hash", "gen_config", "predicted",
                "correct_letter", "is_correct", "error_kind", "error", "response", "finish_reason",
                "input_tokens", "output_tokens", "reasoning_tokens", "cached_input_tokens", "cost_usd",
                "cost_source", "provider", "model_version", "latency_ms")
        vals = [self._j(r.get(c)) if c == "gen_config" else r.get(c) for c in cols]
        upd = ", ".join(f"{c} = EXCLUDED.{c}" for c in cols if c != "request_key")
        # api_error sonucu, başarılı yeniden denemeyle güncellenebilir; başarılı sonuç asla ezilmez
        self._q(f"""INSERT INTO lab_results ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))})
                    ON CONFLICT (request_key) DO UPDATE SET {upd}
                    WHERE lab_results.error_kind = 'api_error'""", vals, fetch=False)

    def results(self, question_ids=None, models=None, methods=None, target=None, experiment_id=None) -> list:
        sql = """SELECT request_key, experiment_id, question_id, dataset, model, method_id, target, repeat_id,
                        predicted, correct_letter, is_correct, error_kind, input_tokens, output_tokens,
                        reasoning_tokens, cost_usd, latency_ms, gen_config_hash, prompt_hash, method_version, error
                   FROM lab_results WHERE TRUE"""
        p = []
        for col, val in (("question_id", question_ids), ("model", models), ("method_id", methods)):
            if val is not None:
                sql += f" AND {col} = ANY(%s)"
                p.append(list(val))
        if target:
            sql += " AND target = %s"
            p.append(target)
        if experiment_id:
            sql += " AND experiment_id = %s"
            p.append(experiment_id)
        k = ("request_key", "experiment_id", "question_id", "dataset", "model", "method_id", "target", "repeat_id",
             "predicted", "correct_letter", "is_correct", "error_kind", "input_tokens", "output_tokens",
             "reasoning_tokens", "cost_usd", "latency_ms", "gen_config_hash", "prompt_hash", "method_version", "error")
        out = []
        for r in self._q(sql, p):
            d = dict(zip(k, r))
            d["cost_usd"] = float(d["cost_usd"]) if d["cost_usd"] is not None else None
            out.append(d)
        return out

    def spent_usd(self, experiment_ids=None) -> float:
        if experiment_ids is None:
            r = self._q("SELECT COALESCE(SUM(cost_usd), 0) FROM lab_results")
        else:
            r = self._q("SELECT COALESCE(SUM(cost_usd), 0) FROM lab_results WHERE experiment_id = ANY(%s)",
                        (list(experiment_ids),))
        return float(r[0][0])

    # ── kararlar ve raporlar ─────────────────────────────────────────────────
    def save_decision(self, d: dict):
        self._q("""INSERT INTO lab_decisions (from_phase, to_phase, methods, models, rules, approved_by, approved_at, note)
                   VALUES (%s,%s,%s,%s,%s,%s,NOW(),%s)""",
                (d["from_phase"], d["to_phase"], self._j(d["methods"]), self._j(d.get("models")),
                 self._j(d.get("rules")), d.get("approved_by"), d.get("note")), fetch=False)

    def decision(self, to_phase) -> dict:
        rows = self._q("""SELECT from_phase, to_phase, methods, models, rules, approved_by, approved_at, note
                            FROM lab_decisions WHERE to_phase = %s AND approved_at IS NOT NULL
                           ORDER BY approved_at DESC LIMIT 1""", (to_phase,))
        if not rows:
            return None
        k = ("from_phase", "to_phase", "methods", "models", "rules", "approved_by", "approved_at", "note")
        return dict(zip(k, rows[0]))

    def save_report(self, report_type, payload, phase=None, experiment_id=None):
        self._q("INSERT INTO lab_reports (report_type, phase, experiment_id, payload) VALUES (%s,%s,%s,%s)",
                (report_type, phase, experiment_id, self._j(payload)), fetch=False)


class MemoryStore(Store):
    """Testler için bellek içi uygulama (aynı arayüz)."""

    def __init__(self, questions=None, baseline=None, lab_questions=None):
        self._questions = {q["question_id"]: q for q in (questions or [])}
        self._lab_questions = {q["question_id"]: q for q in (lab_questions or [])}
        self._baseline = baseline or {}
        self.enrich, self.samples, self.exps, self.prompts = {}, {}, {}, {}
        self.res, self.decisions, self.reports, self.prices, self.methods = {}, [], [], {}, []
        self._lock = threading.Lock()

    def questions(self, dataset=None, ids=None, include_lab=False):
        pool = dict(self._questions)
        if ids is not None or include_lab:
            pool.update(self._lab_questions)
        qs = sorted(pool.values(), key=lambda q: q["question_id"])
        if dataset:
            qs = [q for q in qs if q["dataset"] == dataset]
        if ids is not None:
            ids = set(ids)
            qs = [q for q in qs if q["question_id"] in ids]
        return [dict(q) for q in qs]

    def baseline_accuracy(self):
        return {k: {"accuracy": v, "n_models": 6} for k, v in self._baseline.items()}

    def dashboard_accuracy(self, question_ids):
        ids = set(question_ids)
        return [r for r in getattr(self, "dashboard", []) if r["question_id"] in ids]

    def get_enrichment(self, k):
        return self.enrich.get(k)

    def put_enrichment(self, cache_key, method_id, version, config_hash, nlp_model, text_hash,
                       question_id, field, output):
        self.enrich.setdefault(cache_key, output)

    def register_methods(self, methods):
        self.methods = list(methods)

    def save_prices(self, entries):
        for e in entries:
            if e.get("available", True):
                self.prices[e["model_id"]] = {k: e.get(k) for k in ("input_per_m", "output_per_m", "cache_read_per_m")}

    def latest_prices(self):
        return dict(self.prices)

    def manifest(self, manifest_id):
        return [dict(x) for x in self.samples.get(manifest_id, [])]

    def lab_questions(self, holdout_set):
        return [dict(q) for q in sorted(self._lab_questions.values(), key=lambda q: q["question_id"])
                if q.get("holdout_set", "G3") == holdout_set]

    def save_manifest(self, manifest_id, phase, seed, items):
        if manifest_id in self.samples:
            raise ValueError(f"Manifest zaten var ve değiştirilemez: {manifest_id}")
        self.samples[manifest_id] = [{**it, "phase": phase, "seed": seed} for it in items]

    def manifests(self):
        return [{"manifest_id": k, "phase": v[0]["phase"] if v else None, "n": len(v)} for k, v in self.samples.items()]

    def save_experiment(self, exp):
        self.exps[exp["experiment_id"]] = dict(exp)

    def update_experiment(self, experiment_id, **fields):
        self.exps[experiment_id].update({k: v for k, v in fields.items() if v != "now"})

    def experiment(self, experiment_id):
        e = self.exps.get(experiment_id)
        return dict(e) if e else None

    def experiments(self, phase=None):
        return [dict(e) for e in self.exps.values() if phase is None or e["phase"] == phase]

    def save_prompt(self, prompt_hash, template_version, method_id, target, question_id, text):
        self.prompts.setdefault(prompt_hash, text)

    def existing_keys(self, keys):
        return {k: self.res[k]["error_kind"] for k in keys if k in self.res}

    def save_result(self, r):
        with self._lock:
            old = self.res.get(r["request_key"])
            if old is None or old["error_kind"] == "api_error":
                self.res[r["request_key"]] = dict(r)

    def results(self, question_ids=None, models=None, methods=None, target=None, experiment_id=None):
        out = []
        for r in self.res.values():
            if question_ids is not None and r["question_id"] not in set(question_ids):
                continue
            if models is not None and r["model"] not in set(models):
                continue
            if methods is not None and r["method_id"] not in set(methods):
                continue
            if target and r["target"] != target:
                continue
            if experiment_id and r.get("experiment_id") != experiment_id:
                continue
            out.append(dict(r))
        return out

    def spent_usd(self, experiment_ids=None):
        return sum((r.get("cost_usd") or 0) for r in self.res.values()
                   if experiment_ids is None or r.get("experiment_id") in set(experiment_ids))

    def save_decision(self, d):
        self.decisions.append({**d, "approved_at": "now"})

    def decision(self, to_phase):
        ds = [d for d in self.decisions if d["to_phase"] == to_phase]
        return ds[-1] if ds else None

    def save_report(self, report_type, payload, phase=None, experiment_id=None):
        self.reports.append({"report_type": report_type, "phase": phase, "payload": payload})
