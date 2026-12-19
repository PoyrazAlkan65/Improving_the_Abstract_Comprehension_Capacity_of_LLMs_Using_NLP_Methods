"""
Zorluk tabanlı, iç içe (nested), deterministik örnekleme.

difficulty = 1 − baseline_accuracy;  baseline_accuracy = mevcut 'original' cevapların
(soru, model) düzeyinde run'lar arası ortalaması → modeller arası ortalama (store.baseline_accuracy).

Strata:  easy: acc ≥ 0.80   medium: 0.40 ≤ acc < 0.80   hard: acc < 0.40
Faz 1: benchmark başına 10 = 2 easy + 4 medium + 4 hard
Faz 2: 30'a genişlet (hedef 6/12/12); Faz 1 soruları aynen korunur, 20 yeni soru eklenir
Faz 3: benchmark'ın tüm soruları (mevcut 100); Faz 2 soruları korunur

Strata içinde sıra: seed'li deterministik karıştırma + metadata çeşitliliği (açgözlü:
o ana kadar en az temsil edilen metadata anahtarı önce). Bir stratum yetersizse komşu
stratumdan deterministik kuralla doldurulur ve 'fill:<kaynak>' olarak işaretlenir.

CDPE (docs/CDPE.md):
Faz C1: 10 soruluk sabit geliştirme kümesi — yalnız NLP özellikleriyle (ilişki kategorisi kapsamı, çok anlamlı
        bağlaç, bağlaçsız anlatı), benchmark'lar sırayla; doğru cevap/model sonucu kullanılmaz (nlp.cdpe.select_devset)
Faz C3: C1'de KULLANILMAYAN bütün sorular (iç içe değil, dışlayıcı)

Faz G (Tez V3, docs/reports/phaseG_experiment_design_TR.md):
Faz G1: tanısal zor küme = Faz D/E ile aynı 35 soru (original doğruluğu ≤ %20) — bağımsız test DEĞİLDİR
Faz G2: dengeli doğrulama kümesi, benchmark başına 4 easy + 4 medium + 4 hard; daha önce lab'da kullanılmış
        sorular (Faz 1, D/E, C1 manifestleri) HARİÇ (dışlayıcı). Zor stratum yetersizse komşu stratumdan doldurulmaz,
        eksik raporlanır (regression-to-the-mean riskini büyütmemek için).

UYARI: Bu örneklem bilinçli olarak zor sorulara ağırlık verir; buradaki doğruluk
benchmark'ın genel doğruluğu olarak raporlanmaz.
"""
import random
from collections import Counter

from .common import DATASET_ORDER, sha256

QUOTAS = {"1": {"easy": 2, "medium": 4, "hard": 4},
          "2": {"easy": 6, "medium": 12, "hard": 12},
          "G2": {"easy": 4, "medium": 4, "hard": 4}}
NO_FILL = {"G2"}
G2_EXCLUDE_MANIFESTS = ("phase1_seed42_v1", "phaseD_seed42_v1", "phaseE_seed42_v1", "phaseC1_seed42_v1")
FILL_ORDER = {"hard": ["medium", "easy"], "medium": ["hard", "easy"], "easy": ["medium", "hard"]}
PARENT = {"2": "1", "3": "2"}
DIAG_MAX_ACC = 0.20     # Faz D (teşhis): mevcut 'original' doğruluğu ≤ %20 olan TÜM sorular


def stratum(acc: float) -> str:
    if acc >= 0.80:
        return "easy"
    if acc >= 0.40:
        return "medium"
    return "hard"


def diversity_key(q: dict) -> tuple:
    m = q.get("meta") or {}
    ds = q["dataset"]
    if ds == "arn":
        return (m.get("analogy_level"), m.get("distractor_similarity"))
    if ds == "morables":
        return (m.get("collection"),)
    return ()


def manifest_id(phase: str, seed: int) -> str:
    return f"phase{phase}_seed{seed}_v1"


def _order(cands: list, dataset: str, seed: int) -> list:
    rng = random.Random(int(sha256(seed, dataset)[:12], 16))
    cands = sorted(cands, key=lambda q: q["question_id"])
    rng.shuffle(cands)
    return cands


def _pick(pool: list, k: int, counts: Counter) -> list:
    chosen = []
    pool = list(pool)
    while pool and len(chosen) < k:
        best = min(range(len(pool)), key=lambda i: (counts[diversity_key(pool[i])], i))
        q = pool.pop(best)
        counts[diversity_key(q)] += 1
        chosen.append(q)
    return chosen


def select(questions: list, baseline: dict, phase: str, seed: int = 42, previous: list = None,
           exclude: set = None) -> dict:
    """
    questions: store.questions() (tüm benchmark'lar); baseline: store.baseline_accuracy()
    previous: üst fazın manifest kayıtları (iç içe genişleme için)
    Dönüş: {"items": [...], "fallbacks": [...]}
    """
    previous = previous or []
    if phase in ("C1", "C3"):
        return _select_cdpe(questions, baseline, phase, seed, previous)
    prev_ids = {p["question_id"] for p in previous}
    items, fallbacks = [], []
    for ds in DATASET_ORDER:
        dq = [q for q in questions if q["dataset"] == ds]
        if not dq:
            continue
        for q in dq:
            b = baseline.get(q["question_id"])
            q["_acc"] = b["accuracy"] if b else None
            q["_stratum"] = stratum(b["accuracy"]) if b else "unknown"
        keep = sorted([p for p in previous if p["dataset"] == ds], key=lambda p: p["position"])
        out = [dict(p) for p in keep]
        counts = Counter(diversity_key(next(q for q in dq if q["question_id"] == p["question_id"])) for p in keep)
        rest = [q for q in dq if q["question_id"] not in prev_ids and q["question_id"] not in (exclude or set())]

        if phase in QUOTAS:
            # 'fill:x' kaydı kaynağı tutar; kota sayımı için hedef stratum (info.target_stratum) kullanılır
            have =Counter(p.get("info", {}).get("target_stratum", p["stratum"]) for p in keep)
            need = {s: max(0, QUOTAS[phase][s] - have.get(s, 0)) for s in ("easy", "medium", "hard")}
            pools = {s: _order([q for q in rest if q["_stratum"] == s], ds, seed) for s in need}
            picked = {}
            for s in ("hard", "medium", "easy"):
                picked[s] = _pick(pools[s], need[s], counts)
                pools[s] = [q for q in pools[s] if q not in picked[s]]
            for s in ("hard", "medium", "easy"):
                short = need[s] - len(picked[s])
                for src in ([] if phase in NO_FILL else FILL_ORDER[s]):
                    if short <= 0:
                        break
                    # hard eksikse medium'un EN ZOR soruları; easy eksikse medium'un EN KOLAYLARI
                    srcpool = sorted(pools[src], key=lambda q: q["_acc"], reverse=(s == "easy"))
                    take = srcpool[:short]
                    for q in take:
                        pools[src].remove(q)
                        q["_fill"] = (s, src)
                    picked[s] += take
                    short -= len(take)
                    if take:
                        fallbacks.append({"dataset": ds, "target_stratum": s, "from": src, "n": len(take)})
                if short > 0:
                    fallbacks.append({"dataset": ds, "target_stratum": s, "from": None, "missing": short})
            new = [q for s in ("easy", "medium", "hard") for q in picked[s]]
        elif phase == "3":
            new = _order(rest, ds, seed)
        elif phase in ("D", "E", "G1"):    # E (bağlaç lab'ı) ve G1 (Faz G tanısal küme): Faz D ile aynı zor sorular
            new = sorted([q for q in rest if q["_acc"] is not None and q["_acc"] <= DIAG_MAX_ACC],
                         key=lambda q: q["question_id"])
        else:
            raise ValueError(f"Faz {phase} için örnekleme tanımlı değil (3B/4 yeni sorular gerektirir).")

        pos = len(out)
        for q in new:
            fill = q.pop("_fill", None)
            target = fill[0] if fill else q["_stratum"]
            out.append({"question_id": q["question_id"], "dataset": ds, "position": pos,
                        "stratum": f"fill:{fill[1]}" if fill else q["_stratum"],
                        "difficulty": None if q["_acc"] is None else round(1 - q["_acc"], 4),
                        "info": {"target_stratum": target, "baseline_accuracy": q["_acc"],
                                 "diversity_key": list(diversity_key(q))}})
            pos += 1
        items += out
    return {"items": items, "fallbacks": fallbacks}


def _select_cdpe(questions: list, baseline: dict, phase: str, seed: int, dev: list) -> dict:
    """C1: nlp.cdpe.select_devset (yalnız metin özellikleri). C3: dev kümesi dışındaki bütün sorular.
    difficulty yalnız bilgi amaçlı yazılır (seçimde kullanılmaz)."""
    from .nlp.cdpe import select_devset

    def diff(qid):
        b = baseline.get(qid)
        return None if b is None else round(1 - b["accuracy"], 4)
    items = []
    if phase == "C1":
        picked = select_devset(questions, seed)
        pos = {}
        for p in picked:
            ds = p["dataset"]
            items.append({"question_id": p["question_id"], "dataset": ds, "position": pos.get(ds, 0),
                          "stratum": "cdpe_dev", "difficulty": diff(p["question_id"]),
                          "info": {"selection": "nlp_features_only", **p["info"]}})
            pos[ds] = pos.get(ds, 0) + 1
    else:
        dev_ids = {d["question_id"] for d in dev}
        for ds in DATASET_ORDER:
            rest = sorted([q for q in questions if q["dataset"] == ds and q["question_id"] not in dev_ids],
                          key=lambda q: q["question_id"])
            for i, q in enumerate(rest):
                items.append({"question_id": q["question_id"], "dataset": ds, "position": i, "stratum": "cdpe_eval",
                              "difficulty": diff(q["question_id"]), "info": {"excludes_manifest": "C1"}})
    return {"items": items, "fallbacks": []}


def create_manifest(store, phase: str, seed: int = 42) -> dict:
    """Manifest yoksa oluşturur (değiştirilemez); varsa mevcut olanı döndürür."""
    mid = manifest_id(phase, seed)
    existing = store.manifest(mid)
    if existing:
        return {"manifest_id": mid, "items": existing, "fallbacks": None, "created": False}
    previous = []
    if phase == "C3":                   # dışlayıcı: C1 geliştirme kümesi değerlendirmede kullanılmaz
        previous = store.manifest(manifest_id("C1", seed))
        if not previous:
            raise RuntimeError("Faz C3 için önce Faz C1 (CDPE geliştirme kümesi) manifesti oluşturulmalı.")
        res = select(store.questions(), store.baseline_accuracy(), phase, seed, previous)
        store.save_manifest(mid, phase, seed, res["items"])
        return {"manifest_id": mid, "items": res["items"], "fallbacks": [], "created": True,
                "new_items": len(res["items"])}
    if phase == "G3":                   # bağımsız küme: lab_questions (005 migration) içindeki G3 sorularının tamamı
        qs = store.lab_questions("G3")
        if not qs:
            raise ValueError("G3 soruları yok: önce 005 migration + python -m lab.g3_load")
        items = [{"question_id": q["question_id"], "dataset": q["dataset"], "position": k, "stratum": "holdout",
                  "difficulty": None, "info": {"source_id": q["source_id"], "selection": "select_g3.py"}}
                 for k, q in enumerate(qs)]
        store.save_manifest(mid, phase, seed, items)
        return {"manifest_id": mid, "items": items, "fallbacks": [], "created": True, "new_items": len(items)}
    if phase == "G2":                   # dışlayıcı: geliştirmede kullanılmış sorular doğrulamaya girmez
        excl = {p["question_id"] for m in G2_EXCLUDE_MANIFESTS for p in (store.manifest(m) or [])}
        res = select(store.questions(), store.baseline_accuracy(), phase, seed, [], exclude=excl)
        store.save_manifest(mid, phase, seed, res["items"])
        return {"manifest_id": mid, "items": res["items"], "fallbacks": res["fallbacks"], "created": True,
                "new_items": len(res["items"])}
    if phase in PARENT:
        previous = store.manifest(manifest_id(PARENT[phase], seed))
        if not previous:
            raise RuntimeError(f"Faz {phase} için önce Faz {PARENT[phase]} manifesti oluşturulmalı.")
    res = select(store.questions(), store.baseline_accuracy(), phase, seed, previous)
    new_items = [it for it in res["items"] if it["question_id"] not in {p["question_id"] for p in previous}]
    # iç içe yapı: manifest, üst fazın sorularını da (aynı pozisyonlarla) içerir
    store.save_manifest(mid, phase, seed, res["items"])
    return {"manifest_id": mid, "items": res["items"], "fallbacks": res["fallbacks"], "created": True,
            "new_items": len(new_items)}


def summarize(items: list) -> dict:
    out = {}
    for ds in DATASET_ORDER:
        di = [i for i in items if i["dataset"] == ds]
        if di:
            out[ds] = {"n": len(di), "strata": dict(Counter(i["stratum"] for i in di))}
    return out
