# Faz D dry-run planı — PD-20261205-065740

- Manifest: `phaseD_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, anthropic/claude-opus-4.5, google/gemini-2.5-pro, meta/llama-4-scout, spacexai/grok-4.7, deepseek/deepseek-r1
- Koşullar: X01  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **210**  ·  yeniden kullanılan: 5  ·  çalışacak: **205**
- Tahmini token: input 202,731 · output 417,800 (reasoning dahil varsayım)
- Tahmini maliyet: **$4.2202**  ·  bütçe $4.0000 (AŞIM — çalıştırılmaz)
- Şimdiye kadar harcanan (lab toplam): $0.1391 / $5.0000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| deepseek/deepseek-r1 | 35 | 35,201 | 105,000 | hayır | 1.35/5.4 | $0.6145 |
| openai/gpt-5.2 | 34 | 33,506 | 68,000 | hayır | 1.75/14.0 | $1.0106 |
| anthropic/claude-opus-4.5 | 34 | 33,506 | 30,600 | hayır | 5.0/25.0 | $0.9325 |
| google/gemini-2.5-pro | 34 | 33,506 | 102,000 | hayır | 1.25/10.0 | $1.0619 |
| meta/llama-4-scout | 34 | 33,506 | 27,200 | hayır | 0.17/0.66 | $0.0236 |
| spacexai/grok-4.7 | 34 | 33,506 | 85,000 | hayır | 2.0/6.0 | $0.5770 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | hard=3 |
| arn | 5 | hard=5 |
| morables | 12 | hard=12 |
| analobench | 15 | hard=15 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PD-20261205-065740 --confirm-paid
```
