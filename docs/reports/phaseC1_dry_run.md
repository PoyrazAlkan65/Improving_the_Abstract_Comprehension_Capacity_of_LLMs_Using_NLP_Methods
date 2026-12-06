# Faz C1 dry-run planı — PC1-20261206-215336

- Manifest: `phaseC1_seed42_v1` (seed 42)
- Modeller: openai/gpt-6-luna
- Koşullar: B00, CDPE_V1_MINIMAL, CDPE_V1_SEMANTIC, CDPE_V1_EXTENDED  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **40**  ·  yeniden kullanılan: 0  ·  çalışacak: **40**
- Tahmini token: input 42,807 · output 8,000 (reasoning dahil varsayım)
- Tahmini maliyet: **$0.0083**  ·  bütçe $0.0500 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $9.6087 / $10.0000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| openai/gpt-6-luna | 40 | 42,807 | 8,000 | hayır | 0.1/0.5 | $0.0083 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 3 | cdpe_dev=3 |
| arn | 3 | cdpe_dev=3 |
| morables | 2 | cdpe_dev=2 |
| analobench | 2 | cdpe_dev=2 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id PC1-20261206-215336 --confirm-paid
```
