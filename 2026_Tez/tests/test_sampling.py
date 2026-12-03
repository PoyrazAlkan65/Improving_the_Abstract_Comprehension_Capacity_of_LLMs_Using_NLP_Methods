import copy

import pytest

from lab import sampling
from lab.store import MemoryStore

from conftest import make_questions


def test_phase1_quota_and_determinism(store):
    a = sampling.select(store.questions(), store.baseline_accuracy(), "1", 42)
    b = sampling.select(store.questions(), store.baseline_accuracy(), "1", 42)
    assert [i["question_id"] for i in a["items"]] == [i["question_id"] for i in b["items"]]
    for ds, s in sampling.summarize(a["items"]).items():
        assert s["n"] == 10
        assert s["strata"] == {"easy": 2, "medium": 4, "hard": 4}
    c = sampling.select(store.questions(), store.baseline_accuracy(), "1", 7)
    assert [i["question_id"] for i in a["items"]] != [i["question_id"] for i in c["items"]]


def test_nested_manifests_and_immutability(store):
    m1 = sampling.create_manifest(store, "1", 42)
    with pytest.raises(RuntimeError):
        sampling.create_manifest(MemoryStore(*make_questions()), "2", 42)   # üst faz yoksa olmaz
    # fixture'da 12 soru/benchmark var: Faz 2 (30) için yetersiz → kalan 2 soru eklenir + eksik raporlanır
    m2 = sampling.create_manifest(store, "2", 42)
    ids1 = {(i["question_id"], i["position"]) for i in m1["items"]}
    ids2 = {(i["question_id"], i["position"]) for i in m2["items"]}
    assert ids1 <= ids2                                   # Faz 1 soruları aynı pozisyonda korunur
    assert any("missing" in f for f in m2["fallbacks"])
    again = sampling.create_manifest(store, "1", 42)      # mevcut manifest döner, değişmez
    assert not again["created"]
    pos = [(i["question_id"], i["position"]) for i in again["items"]]
    assert pos == [(i["question_id"], i["position"]) for i in m1["items"]]
    with pytest.raises(ValueError):
        store.save_manifest(m1["manifest_id"], "1", 42, m1["items"])


def test_fallback_when_stratum_short():
    qs, base = make_questions()
    base = {k: (0.9 if v < 0.4 else v) for k, v in base.items()}     # hiç 'hard' yok
    res = sampling.select(copy.deepcopy(qs), {k: {"accuracy": v} for k, v in base.items()}, "1", 42)
    assert any(f["target_stratum"] == "hard" for f in res["fallbacks"])
    for ds, s in sampling.summarize(res["items"]).items():
        assert s["n"] == 10
        assert any(k.startswith("fill:") for k in s["strata"])


def test_arn_diversity(store):
    items = sampling.select(store.questions(), store.baseline_accuracy(), "1", 42)["items"]
    keys = {tuple(i["info"]["diversity_key"]) for i in items if i["dataset"] == "arn"}
    assert len(keys) >= 3
