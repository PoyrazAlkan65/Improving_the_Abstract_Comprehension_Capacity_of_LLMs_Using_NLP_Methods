# Faz E dry-run planı — PE-20261206-182430

- Manifest: `phaseE_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1
- Koşullar: B00, D15-ng, D16-ng  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **315**  ·  yeniden kullanılan: 105  ·  çalışacak: **210**
- Tahmini token: input 219,867 · output 108,500 (reasoning dahil varsayım)
- Tahmini maliyet: **$0.6234**  ·  bütçe $1.1591 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $8.8409 / $10.0000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 70 | 73,289 | 3,500 | hayır | 1.75/14.0 | $0.1773 |
| meta/llama-4-scout | 70 | 73,289 | 49,000 | hayır | 0.17/0.66 | $0.0448 |
| deepseek/deepseek-r1 | 70 | 73,289 | 56,000 | hayır | 1.35/5.4 | $0.4013 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | hard=3 |
| arn | 5 | hard=5 |
| morables | 12 | hard=12 |
| analobench | 15 | hard=15 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PE-20261206-182430 --confirm-paid
```
