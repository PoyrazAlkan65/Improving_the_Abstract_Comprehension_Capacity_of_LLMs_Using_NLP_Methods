# Faz 1 dry-run planı — P1-20261205-112440

- Manifest: `phase1_seed42_v1` (seed 42)
- Modeller: nvidia/nemotron-3.5-lightning-free, openai/gpt-6-luna
- Koşullar: B00, C01, D11, D11-ng  ·  hedef: `question_only`  ·  şablon v2.0
- Planlanan istek: **320**  ·  yeniden kullanılan: 160  ·  çalışacak: **160**
- Tahmini token: input 129,432 · output 176,000 (reasoning dahil varsayım)
- Tahmini maliyet: **$0.0145**  ·  bütçe $0.5000 (UYGUN)
- Şimdiye kadar harcanan (lab toplam): $3.4520 / $5.0000

| Model | Çağrı | Input token | Output token | Ücretsiz | Fiyat in/out ($/1M) | Maliyet |
|---|---|---|---|---|---|---|
| nvidia/nemotron-3.5-lightning-free | 80 | 64,716 | 160,000 | evet | 0.0/0.0 | $0.0000 |
| openai/gpt-6-luna | 80 | 64,716 | 16,000 | hayır | 0.1/0.5 | $0.0145 |

## Örneklem

| Benchmark | n | Strata |
|---|---|---|
| bigbench_abstract_narrative | 10 | easy=2, hard=4, medium=4 |
| arn | 10 | easy=2, hard=4, medium=4 |
| morables | 10 | easy=2, hard=4, medium=4 |
| analobench | 10 | easy=2, hard=4, medium=4 |

Bu bir dry-run'dır; API çağrısı yapılmadı. Çalıştırmak için (kullanıcı onayıyla):

```
python -m lab.cli run --experiment-id P1-20261205-112440 --confirm-paid
```
