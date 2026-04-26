import json
import random

TASK_JSON = "BIG-bench-main/bigbench/benchmark_tasks/abstract_narrative_understanding/4_distractors/task.json"
OUTPUT_JSON = "abstract_understanding_100.json"
SAMPLE_SIZE = 100
SEED = 42

with open(TASK_JSON, encoding="utf-8") as f:
    data = json.load(f)

examples = data["examples"]
print(f"Toplam soru sayisi: {len(examples)}")

random.seed(SEED)
selected = random.sample(examples, SAMPLE_SIZE)

questions = []
for i, ex in enumerate(selected, 1):
    choices = list(ex["target_scores"].keys())
    scores = ex["target_scores"]
    correct = next(k for k, v in scores.items() if v == 1)

    questions.append({
        "id": i,
        "input": ex["input"],
        "choices": choices,
        "correct_answer": correct,
    })

output = {
    "source": "BIG-bench / abstract_narrative_understanding / 4_distractors",
    "total_questions": SAMPLE_SIZE,
    "seed": SEED,
    "questions": questions,
}

with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"{SAMPLE_SIZE} soru '{OUTPUT_JSON}' dosyasina kaydedildi.")
print(f"\nOrnek soru:")
q = questions[0]
print(f"  ID   : {q['id']}")
print(f"  Metin: {q['input'][:120]}...")
print(f"  Secenekler ({len(q['choices'])}):")
for c in q["choices"]:
    flag = " <- dogru" if c == q["correct_answer"] else ""
    print(f"    - {c}{flag}")
