# Faz G2 dry-run planı — PG2-20261219-002951

- Manifest: `phaseG2_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1
- Koşullar: B00, D25, D22, D18  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **516**  ·  yeniden kullanılan: 0  ·  çalışacak: **516**
- Tahmini token: input 381,336 · output 266,600 (reasoning dahil varsayım)
- Tahmini maliyet: **$1.3586**  ·  bütçe $3.5000 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $10.7680 / $20.7500

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 172 | 127,112 | 8,600 | hayır | 1.75/14.0 | $0.3428 |
| meta/llama-4-scout | 172 | 127,112 | 120,400 | hayır | 0.17/0.66 | $0.1011 |
| deepseek/deepseek-r1 | 172 | 127,112 | 137,600 | hayır | 1.35/5.4 | $0.9146 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 9 | easy=4, hard=1, medium=4 |
| arn | 12 | easy=4, hard=4, medium=4 |
| morables | 10 | easy=4, hard=2, medium=4 |
| analobench | 12 | easy=4, hard=4, medium=4 |

Fallback: [{"dataset": "bigbench_abstract_narrative", "target_stratum": "hard", "from": null, "missing": 3}, {"dataset": "morables", "target_stratum": "hard", "from": null, "missing": 2}]

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PG2-20261219-002951 --confirm-paid
```
