# Faz E dry-run planı — PE-20261206-221555

- Manifest: `phaseE_seed42_v1` (seed 42)
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1
- Koşullar: B00, CDPE_V1_MINIMAL, CDPE_V1_SEMANTIC, CDPE_V1_EXTENDED  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **420**  ·  yeniden kullanılan: 105  ·  çalışacak: **315**
- Tahmini token: input 531,267 · output 162,750 (reasoning dahil varsayım)
- Tahmini maliyet: **$1.1547**  ·  bütçe $1.5000 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $9.6087 / $11.5000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-5.2 | 105 | 177,089 | 5,250 | hayır | 1.75/14.0 | $0.3834 |
| meta/llama-4-scout | 105 | 177,089 | 73,500 | hayır | 0.17/0.66 | $0.0786 |
| deepseek/deepseek-r1 | 105 | 177,089 | 84,000 | hayır | 1.35/5.4 | $0.6927 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | hard=3 |
| arn | 5 | hard=5 |
| morables | 12 | hard=12 |
| analobench | 15 | hard=15 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PE-20261206-221555 --confirm-paid
```
