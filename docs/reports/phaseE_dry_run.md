# Faz E dry-run planı — PE-20261206-173516

- Manifest: `phaseE_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, anthropic/claude-opus-4.5, google/gemini-2.5-pro, meta/llama-4-scout, spacexai/grok-4.7, deepseek/deepseek-r1
- Koşullar: B00, D08-ng, D13-ng, D14-ng  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **840**  ·  yeniden kullanılan: 0  ·  çalışacak: **840**
- Tahmini token: input 963,216 · output 1,708,000 (reasoning dahil varsayım)
- Tahmini maliyet: **$17.5613**  ·  bütçe $1.5372 (AŞIM — çalıştırılmaz)
- Şimdiye kadar harcanan (lab toplam): $3.4628 / $5.0000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 140 | 160,536 | 280,000 | hayır | 1.75/14.0 | $4.2009 |
| anthropic/claude-opus-4.5 | 140 | 160,536 | 126,000 | hayır | 5.0/25.0 | $3.9527 |
| google/gemini-2.5-pro | 140 | 160,536 | 420,000 | hayır | 1.25/10.0 | $4.4007 |
| meta/llama-4-scout | 140 | 160,536 | 112,000 | hayır | 0.17/0.66 | $0.1012 |
| spacexai/grok-4.7 | 140 | 160,536 | 350,000 | hayır | 2.0/6.0 | $2.4211 |
| deepseek/deepseek-r1 | 140 | 160,536 | 420,000 | hayır | 1.35/5.4 | $2.4847 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | hard=3 |
| arn | 5 | hard=5 |
| morables | 12 | hard=12 |
| analobench | 15 | hard=15 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PE-20261206-173516 --confirm-paid
```
