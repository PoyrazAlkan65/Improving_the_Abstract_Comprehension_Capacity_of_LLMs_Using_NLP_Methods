# Faz G3 dry-run planı — PG3-20261219-012853

- Manifest: `phaseG3_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1
- Koşullar: B00, D22  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **912**  ·  yeniden kullanılan: 0  ·  çalışacak: **912**
- Tahmini token: input 464,040 · output 471,200 (reasoning dahil varsayım)
- Tahmini maliyet: **$2.1723**  ·  bütçe $3.9000 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $14.8441 / $20.7500

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 304 | 154,680 | 15,200 | hayır | 1.75/14.0 | $0.4835 |
| meta/llama-4-scout | 304 | 154,680 | 212,800 | hayır | 0.17/0.66 | $0.1667 |
| deepseek/deepseek-r1 | 304 | 154,680 | 243,200 | hayır | 1.35/5.4 | $1.5221 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| arn | 50 | holdout=50 |
| morables | 90 | holdout=90 |
| analobench | 12 | holdout=12 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PG3-20261219-012853 --confirm-paid
```
