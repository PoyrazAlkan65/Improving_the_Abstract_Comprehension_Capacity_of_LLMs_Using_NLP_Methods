import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from lab import config as C          # noqa: E402
from lab.store import MemoryStore    # noqa: E402

TEXTS = [
    "John worked hard, but he spent everything he earned.",
    "The fox could not reach the grapes, so he said they were sour.",
    "Although she was tired, she kept walking because she wanted to reach home before dark.",
    "He saved money in order to buy a house. However, he never bought one.",
    "If you help me, I will help you. Despite the storm, the ship sailed.",
    "John gave Mary a book. She read it in Paris yesterday.",
    "The farmer planted seeds, and after the rain the crops grew tall.",
    "A wolf wore a sheep's skin to fool the shepherd. Nobody noticed the trick.",
    "The boy shouted that a wolf was coming, but the villagers did not believe him.",
    "The ant worked all summer while the grasshopper was singing.",
    "Since the war ended, the old soldier has lived alone in the mountains.",
    "The king was proud, yet his advisors told him the truth.",
]
SPEC = {"bigbench_abstract_narrative": (0, 5), "arn": (100000, 2), "morables": (200000, 5), "analobench": (300000, 4)}
# 12 soru/benchmark: 3 easy, 4 medium, 5 hard
ACCS = [0.95, 0.9, 0.85, 0.7, 0.6, 0.5, 0.45, 0.3, 0.2, 0.1, 0.05, 0.0]


def make_questions():
    qs, base = [], {}
    for ds, (off, n_choices) in SPEC.items():
        for i, text in enumerate(TEXTS):
            qid = off + i + 1
            letters = "ABCDE"[:n_choices]
            choices = [f"Option {L} for question {qid}: the moral is lesson {L}." for L in letters]
            meta = {"analogy_level": ["near", "far"][i % 2], "distractor_similarity": ["low", "high"][(i // 2) % 2]} \
                if ds == "arn" else ({"collection": ["aesop", "gibbs", "perry"][i % 3]} if ds == "morables" else {})
            qs.append({"question_id": qid, "dataset": ds, "input": text, "choices": choices,
                       "correct_letter": letters[i % n_choices], "meta": meta, "source_id": str(i)})
            base[qid] = ACCS[i]
    return qs, base


@pytest.fixture
def store():
    qs, base = make_questions()
    st = MemoryStore(copy.deepcopy(qs), base)
    st.save_prices([
        {"model_id": "free/model", "input_per_m": 0.0, "output_per_m": 0.0},
        {"model_id": "paid/model", "input_per_m": 0.10, "output_per_m": 0.50},
    ])
    return st


@pytest.fixture
def cfg():
    c = C.load(path="__yok__.json")
    c["pilot_models"] = ["free/model", "paid/model"]
    c["alternative_models"] = []
    c["runtime"]["rate_per_sec"] = 0          # testte bekleme yok
    c["runtime"]["workers"] = 4
    return c


@pytest.fixture(autouse=True)
def _fake_w2v(monkeypatch):
    """D14: testlerde GloVe indirilmez; deterministik sahte komşular (gerçek W2V yalnızca sunucu çalıştırmasında)."""
    from lab.nlp import connective
    monkeypatch.setattr(connective, "similar_words", lambda lemma, topn=3: tuple(f"{lemma}{i}" for i in range(1, topn + 1)))
