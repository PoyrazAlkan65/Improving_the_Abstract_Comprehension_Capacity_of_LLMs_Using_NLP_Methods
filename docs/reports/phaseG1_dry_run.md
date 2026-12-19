# Faz G1 dry-run planı — PG1-20261219-002935

- Manifest: `phaseG1_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1
- Koşullar: B00, D25, D22, D18, D21, D19, D24  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **735**  ·  yeniden kullanılan: 0  ·  çalışacak: **735**
- Tahmini token: input 675,765 · output 379,750 (reasoning dahil varsayım)
- Tahmini maliyet: **$2.0797**  ·  bütçe $4.0000 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $10.7680 / $20.7500

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 245 | 225,255 | 12,250 | hayır | 1.75/14.0 | $0.5657 |
| meta/llama-4-scout | 245 | 225,255 | 171,500 | hayır | 0.17/0.66 | $0.1515 |
| deepseek/deepseek-r1 | 245 | 225,255 | 196,000 | hayır | 1.35/5.4 | $1.3625 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | hard=3 |
| arn | 5 | hard=5 |
| morables | 12 | hard=12 |
| analobench | 15 | hard=15 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PG1-20261219-002935 --confirm-paid
```
