"""
Aşamalı deney hattı (Successive Halving benzeri).

plan()  — API çağrısı YOK. Manifest (değiştirilemez) + istek listesi + tekilleştirme + maliyet tahmini;
          deneyi 'planned' durumunda kaydeder.
run()   — Gerçek çağrılar. Ücretli sağlayıcıda confirm_paid=True zorunlu. Kaldığı yerden devam eder
          (request_key ile), bütçe ve istek sayısı sınırlarını çağrı ÖNCESİ uygular.

İstek anahtarı = sha256(soru, model, yöntem, yöntem sürümü, hedef, prompt_hash, gen_config_hash, repeat_id)
  → aynı istek iki kez yapılmaz; önceki fazların sonuçları otomatik yeniden kullanılır.
  → Gerçek tekrar deneyleri repeat_id ile ayrılır (önbellekle karışmaz).
B00/C01 kontrol koşulları hedeften bağımsızdır (target='none'): question_only ve choices_only
deneyleri aynı baseline sonuçlarını paylaşır.
"""
import datetime as dt
import math
import os
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from . import config as C
from . import sampling
from .common import approx_tokens, classify_answer, letters_for, sha256
from .enrich import Enricher
from .nlp import registry
from .pricing import check_models, cost_usd, fetch_catalog, is_free
from .prompts import TEMPLATE_VERSION
from .provider import ProviderError

CONTROL_TARGET = "none"
PAID_PHASES = ("1", "2", "3", "3B", "D", "E", "C1", "C3", "G1", "G2", "G3")


class PlanError(Exception):
    pass


class RateLimiter:
    """İstek başlatmaları arasında ≥ 1/rate sn; pause() tüm işçileri birlikte durdurur."""

    def __init__(self, rate_per_sec: float):
        self.interval = 1.0 / rate_per_sec if rate_per_sec > 0 else 0.0
        self.lock = threading.Lock()
        self.next_slot = time.monotonic()

    def acquire(self):
        with self.lock:
            now = time.monotonic()
            slot = max(now, self.next_slot)
            self.next_slot = slot + self.interval
        wait = slot - time.monotonic()
        if wait > 0:
            time.sleep(wait)

    def pause(self, seconds: float):
        with self.lock:
            self.next_slot = max(self.next_slot, time.monotonic() + seconds)


def git_sha() -> str:
    if os.getenv("GIT_SHA"):
        return os.getenv("GIT_SHA")
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], stderr=subprocess.DEVNULL,
                                       cwd=os.path.dirname(__file__)).decode().strip()
    except Exception:  # noqa: BLE001 — konteynerde git yoksa .git dizininden oku
        pass
    git = os.path.join(os.path.dirname(__file__), "..", "..", ".git")
    try:
        head = open(os.path.join(git, "HEAD"), encoding="utf-8").read().strip()
        if not head.startswith("ref:"):
            return head[:7]
        ref = head.split(" ", 1)[1]
        p = os.path.join(git, ref)
        if os.path.exists(p):
            return open(p, encoding="utf-8").read().strip()[:7]
        for line in open(os.path.join(git, "packed-refs"), encoding="utf-8"):
            if line.strip().endswith(ref):
                return line.split()[0][:7]
    except OSError:
        pass
    return None


def request_key(qid, model, method_id, method_version, target, p_hash, gen_hash, repeat_id) -> str:
    return sha256("req", qid, model, method_id, method_version, target, p_hash, gen_hash, repeat_id)


def build_requests(store, cfg, items, models, conditions, target, repeat_id=0, enricher=None) -> list:
    enricher = enricher or Enricher(store)
    qs = {q["question_id"]: q for q in store.questions(ids=[i["question_id"] for i in items])}
    reqs = []
    for it in items:
        q = qs[it["question_id"]]
        for cond in conditions:
            m = registry.get(cond)
            built = enricher.build(q, m.method_id, "question_only" if m.is_control else target)
            tgt = CONTROL_TARGET if m.is_control else built["target"]   # D12: sabit hedef (choices_only)
            est_in = approx_tokens(built["prompt"])
            for model in models:
                gen = C.gen_config(cfg, model)
                gh = sha256(gen)
                reqs.append({
                    "request_key": request_key(q["question_id"], model, m.method_id, m.version, tgt,
                                               built["prompt_hash"], gh, repeat_id),
                    "question_id": q["question_id"], "dataset": q["dataset"], "model": model,
                    "method_id": m.method_id, "method_version": m.version, "target": tgt,
                    "repeat_id": repeat_id, "prompt": built["prompt"], "prompt_hash": built["prompt_hash"],
                    "gen": gen, "gen_hash": gh, "correct_letter": q["correct_letter"],
                    "est_in": est_in, "est_out": C.est_output(cfg, model),
                })
    return reqs


def estimate(reqs: list, prices: dict) -> dict:
    per_model = {}
    for r in reqs:
        m = per_model.setdefault(r["model"], {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0})
        m["calls"] += 1
        m["input_tokens"] += r["est_in"]
        m["output_tokens"] += r["est_out"]
    for model, m in per_model.items():
        p = prices.get(model)
        if p is None:
            raise PlanError(f"{model} için fiyat yok. Önce: python -m lab.cli prices --refresh")
        m["free"] = is_free(p)
        m["cost_usd"] = cost_usd(p, m["input_tokens"], m["output_tokens"])
        m["price"] = p
    return {"calls": sum(m["calls"] for m in per_model.values()),
            "input_tokens": sum(m["input_tokens"] for m in per_model.values()),
            "output_tokens": sum(m["output_tokens"] for m in per_model.values()),
            "cost_usd": sum(m["cost_usd"] for m in per_model.values()),
            "per_model": per_model}


def _resolve_methods(store, phase, methods, models, cfg):
    if phase == "D":        # teşhis: NLP yöntemi yok, tez modelleri
        return [], list(models or cfg["strong_models"]), None
    if phase == "E":        # bağlaç lab'ı: Faz D zor soruları, tez modelleri; varsayılan rehber cümlesiz (-ng)
        default = [m + "-ng" for m in registry.CONNECTIVE_METHODS]
        return list(default if methods is None else methods), list(models or cfg["strong_models"]), None
    if phase in ("G1", "G2", "G3"):   # Faz G: yöntem açıkça verilmeli (pilot listesinden); D26 pilotta kapalı
        if not methods:
            raise PlanError(f"Faz {phase}: --methods zorunlu (pilot: {registry.PHASEG_PILOT}).")
        bad = [m for m in methods if registry.get(m).method_id not in registry.PHASEG_PILOT]
        if bad:
            raise PlanError(f"Faz {phase} pilotunda kapalı / tanımsız yöntem: {bad}. D26 bireysel pilotlardan sonra açılır.")
        return list(methods), list(models or cfg["phaseg_models"]), None
    if phase == "C1":       # CDPE pilotu: 3 varyant, tek ucuz model (config cdpe_models)
        return list(registry.CDPE_METHODS if methods is None else methods), list(models or cfg["cdpe_models"]), None
    if phase == "1":
        return list(registry.NLP_METHODS if methods is None else methods), list(models or cfg["pilot_models"]), None
    if phase in ("2", "3", "3B", "C3"):     # C3: CDPE nihai değerlendirme — C1 raporu sonrası kullanıcı onayı şart
        d = store.decision(phase)
        if d is None:
            raise PlanError(f"Faz {phase} için onay kaydı yok. Önce raporu inceleyip: "
                            f"python -m lab.cli approve --phase {phase} --methods ... --by <ad>")
        approved = [registry.get(m).method_id for m in d["methods"]]
        if methods:
            extra = [m for m in methods if registry.get(m).method_id not in approved]
            if extra:
                raise PlanError(f"Onaylanmamış yöntem(ler): {extra}. Onaylı: {approved}")
            approved = [registry.get(m).method_id for m in methods]
        mdl = list(models or d.get("models") or cfg["cdpe_models" if phase == "C3" else "pilot_models"])
        return approved, mdl, d
    raise PlanError(f"Faz {phase} bu sürümde planlanamaz (Faz 4: protokol dondurulduktan sonra ayrı süreç).")


def plan(store, cfg, phase: str, models=None, methods=None, target="question_only", seed=42,
         include_control=True, repeat_id=0, note=None, prices=None,
         budget_usd: float = None) -> dict:
    phase = str(phase)
    methods, models, decision = _resolve_methods(store, phase, methods, models, cfg)
    if phase == "3B":
        raise PlanError("Faz 3B yeni doğrulama soruları gerektirir (henüz DB'ye yüklenmedi).")
    man = sampling.create_manifest(store, phase, seed)
    if phase == "D":
        conditions = list(registry.DIAGNOSTICS)
    else:
        if phase in ("E", "C1", "C3", "G1", "G2", "G3"):
            include_control = False     # -ng / CDPE koşulları B00 ile doğrudan karşılaştırılır (Faz 1: C01 < B00)
        conditions = ["B00"] + (["C01"] if include_control else []) + [registry.get(m).method_id for m in methods]
    reqs = build_requests(store, cfg, man["items"], models, conditions, target, repeat_id)
    seen_prompts = set()
    for r in reqs:                      # panel prompt inspector'ı çalıştırmadan önce de çalışsın
        if r["prompt_hash"] not in seen_prompts:
            seen_prompts.add(r["prompt_hash"])
            store.save_prompt(r["prompt_hash"], TEMPLATE_VERSION, r["method_id"], r["target"],
                              r["question_id"], r["prompt"])
    existing = store.existing_keys([r["request_key"] for r in reqs])
    done = [r for r in reqs if r["request_key"] in existing and existing[r["request_key"]] != "api_error"]
    todo = [r for r in reqs if not (r["request_key"] in existing and existing[r["request_key"]] != "api_error")]
    prices = prices if prices is not None else store.latest_prices()
    est_all = estimate(reqs, prices)
    est_todo = estimate(todo, prices) if todo else {"calls": 0, "input_tokens": 0, "output_tokens": 0,
                                                    "cost_usd": 0.0, "per_model": {}}
    b = cfg["budget"]
    phase_limit = C.phase_budget(cfg, phase) if budget_usd is None else min(float(budget_usd), C.phase_budget(cfg, phase))
    spent_total = store.spent_usd()
    dev_remaining = b["development_total_max_usd"] - spent_total
    budget = min(phase_limit, dev_remaining)
    checks = {
        "phase_limit_usd": phase_limit, "development_total_max_usd": b["development_total_max_usd"],
        "spent_total_usd": spent_total, "budget_usd": budget,
        "within_budget": est_todo["cost_usd"] <= budget,
    }
    exp_id = f"P{phase}-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d-%H%M%S')}"
    result = {
        "experiment_id": exp_id, "phase": phase, "manifest_id": man["manifest_id"],
        "manifest_created": man.get("created"), "fallbacks": man.get("fallbacks"),
        "sample": sampling.summarize(man["items"]),
        "models": models, "methods": methods, "conditions": conditions, "target": target,
        "seed": seed, "repeat_id": repeat_id,
        "planned_requests": len(reqs), "reused_results": len(done), "to_run": len(todo),
        "estimate_all": est_all, "estimate_to_run": est_todo, "budget": checks,
        "template_version": TEMPLATE_VERSION, "approval": decision,
    }
    # her plan kaydedilir (dry-run kaydı; çağrı yapılmaz)
    store.save_experiment({
        "experiment_id": exp_id, "phase": phase, "parent_id": None, "manifest_id": man["manifest_id"],
        "status": "planned", "dry_run": True,
        "config": {"models": models, "methods": methods, "conditions": conditions, "target": target,
                   "seed": seed, "repeat_id": repeat_id, "include_control": include_control,
                   "gen": {m: C.gen_config(cfg, m) for m in models},
                   "method_versions": {c: registry.get(c).version for c in conditions}},
        "estimate": {k: result[k] for k in ("planned_requests", "reused_results", "to_run",
                                            "estimate_to_run", "budget", "sample", "fallbacks")},
        "budget_usd": budget, "git_sha": git_sha(), "template_version": TEMPLATE_VERSION, "notes": note,
    })
    store.save_report("dry_run", result, phase=phase, experiment_id=exp_id)
    return result


class _Budget:
    def __init__(self, limit_usd: float, request_limit: int):
        self.limit = limit_usd
        self.request_limit = request_limit
        self.spent = 0.0
        self.reserved = 0.0
        self.requests = 0
        self.lock = threading.Lock()

    def reserve(self, est: float) -> bool:
        with self.lock:
            if self.requests >= self.request_limit:
                return False
            if self.spent + self.reserved + est > self.limit + 1e-12:
                return False
            self.reserved += est
            self.requests += 1
            return True

    def settle(self, est: float, actual: float):
        with self.lock:
            self.reserved -= est
            self.spent += actual


def run(store, cfg, experiment_id: str, provider, confirm_paid=False, workers=None, rate=None,
        catalog=None, log=print, sleep=time.sleep) -> dict:
    exp = store.experiment(experiment_id)
    if exp is None:
        raise PlanError(f"Deney yok: {experiment_id}")
    if exp["status"] == "completed":
        return {"experiment_id": experiment_id, "status": "completed", "ran": 0}
    if exp["phase"] not in PAID_PHASES:
        raise PlanError("Bu faz için çalıştırma tanımlı değil.")
    if getattr(provider, "paid", True) and not confirm_paid:
        raise PlanError("Ücretli API çağrısı için açık onay gerekir (--confirm-paid). Önce plan/dry-run'ı inceleyin.")
    conf = exp["config"]
    models = conf["models"]
    for c, v in conf.get("method_versions", {}).items():
        if registry.get(c).version != v:
            raise PlanError(f"{c} sürümü plandan sonra değişti ({v} → {registry.get(c).version}). Yeniden planlayın.")
    for m in models:
        if C.gen_config(cfg, m) != conf["gen"][m]:
            raise PlanError(f"{m} generation ayarı plandan sonra değişti. Yeniden planlayın.")

    prices = store.latest_prices()
    if getattr(provider, "paid", True):
        catalog = catalog if catalog is not None else fetch_catalog(cfg["gateway_base_url"])
        chk = check_models(catalog, models, cfg["alternative_models"])
        if not chk["ok"]:
            store.update_experiment(experiment_id, status="failed",
                                    notes=f"model erişilemiyor: {chk['missing'] or chk['unpriced']}")
            raise PlanError(f"Model(ler) katalogda yok/fiyatsız: {chk['missing'] or chk['unpriced']}. "
                            f"Otomatik geçiş YAPILMAZ. Alternatif öneriler: {chk['suggestions']}")

    items = store.manifest(exp["manifest_id"])
    reqs = build_requests(store, cfg, items, models, conf["conditions"], conf["target"], conf.get("repeat_id", 0))
    existing = store.existing_keys([r["request_key"] for r in reqs])
    todo = [r for r in reqs if not (r["request_key"] in existing and existing[r["request_key"]] != "api_error")]
    rt = cfg["runtime"]
    others = store.spent_usd() - store.spent_usd([experiment_id])
    limit = min(float(exp["budget_usd"]), cfg["budget"]["development_total_max_usd"] - others)
    budget = _Budget(limit - store.spent_usd([experiment_id]),
                     math.ceil(len(todo) * cfg["budget"]["request_limit_factor"]) + 1)
    limiter = RateLimiter(rate or rt["rate_per_sec"])
    fatal = {"error": None}
    stop = threading.Event()
    counts = {"ok": 0, "api_error": 0, "skipped_budget": 0}
    lock = threading.Lock()
    log(f"{experiment_id}: {len(reqs)} istek, {len(reqs) - len(todo)} yeniden kullanıldı, {len(todo)} çalışacak; "
        f"bütçe ≤ ${budget.limit:.4f}")
    store.update_experiment(experiment_id, status="running", dry_run=False, started_at="now")

    def one(r):
        if stop.is_set():
            return
        price = prices.get(r["model"])
        est_cost = 0.0 if getattr(provider, "paid", True) is False else cost_usd(price, r["est_in"], r["est_out"])
        if not budget.reserve(est_cost):
            with lock:
                counts["skipped_budget"] += 1
            stop.set()
            return
        actual = 0.0
        try:
            res, err = None, None
            for attempt in range(rt["max_retries"] + 1):
                if stop.is_set():
                    return
                limiter.acquire()
                try:
                    res = provider.complete(r["model"], r["prompt"], r["gen"])
                    break
                except ProviderError as e:
                    err = e
                    if e.kind in ("auth", "budget"):
                        fatal["error"] = e
                        stop.set()
                        return
                    if e.kind == "bad_request":
                        break
                    wait = min(300, 5 * 2 ** attempt)
                    if e.kind == "rate_limit":
                        limiter.pause(wait)
                    else:
                        sleep(wait)
            store.save_prompt(r["prompt_hash"], TEMPLATE_VERSION, r["method_id"], r["target"],
                              r["question_id"], r["prompt"])
            row = {k: r[k] for k in ("request_key", "question_id", "dataset", "model", "method_id",
                                     "method_version", "target", "repeat_id", "prompt_hash", "correct_letter")}
            row.update({"experiment_id": experiment_id, "gen_config_hash": r["gen_hash"], "gen_config": r["gen"]})
            if res is None:
                row.update({"predicted": None, "is_correct": None, "error_kind": "api_error",
                            "error": f"{err.kind}: {err}" if err else "unknown", "response": None})
                with lock:
                    counts["api_error"] += 1
            else:
                pred, kind = classify_answer(res["content"], letters_for(r["dataset"]), res.get("finish_reason"),
                                             final=r["method_id"] in registry.DIAGNOSTICS)
                if res.get("provider_cost") is not None:
                    actual, src = res["provider_cost"], "provider"
                elif getattr(provider, "paid", True) is False:
                    actual, src = 0.0, "local"
                else:
                    actual = cost_usd(price, res.get("input_tokens") or r["est_in"],
                                      res.get("output_tokens") or 0, res.get("cached_input_tokens") or 0)
                    src = "estimated"
                row.update({"predicted": pred, "is_correct": pred == r["correct_letter"], "error_kind": kind,
                            "error": "", "response": res["content"], "finish_reason": res.get("finish_reason"),
                            "input_tokens": res.get("input_tokens"), "output_tokens": res.get("output_tokens"),
                            "reasoning_tokens": res.get("reasoning_tokens"),
                            "cached_input_tokens": res.get("cached_input_tokens"),
                            "cost_usd": actual, "cost_source": src, "provider": res.get("provider"),
                            "model_version": res.get("model_version"), "latency_ms": res.get("latency_ms")})
                with lock:
                    counts["ok"] += 1
            store.save_result(row)
        finally:
            budget.settle(est_cost, actual)

    try:
        with ThreadPoolExecutor(max_workers=workers or rt["workers"]) as pool:
            list(pool.map(one, todo))
    except KeyboardInterrupt:
        stop.set()
        store.update_experiment(experiment_id, status="paused")
        raise
    if fatal["error"] is not None:
        status = "stopped_budget" if fatal["error"].kind == "budget" else "failed"
        note = f"{fatal['error'].kind}: {fatal['error']}"
    elif counts["skipped_budget"]:
        status, note = "stopped_budget", "bütçe / istek sınırı nedeniyle durduruldu"
    else:
        remaining = store.existing_keys([r["request_key"] for r in reqs])
        left = [r for r in reqs if remaining.get(r["request_key"], "api_error") == "api_error"]
        status, note = ("completed", None) if not left else ("paused", f"{len(left)} istek api_error / eksik")
    store.update_experiment(experiment_id, status=status, finished_at="now", **({"notes": note} if note else {}))
    out = {"experiment_id": experiment_id, "status": status, "note": note, **counts,
           "spent_usd": budget.spent, "requests_made": budget.requests}
    log(out)
    return out
