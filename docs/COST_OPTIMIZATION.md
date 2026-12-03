# Maliyet ve token optimizasyonu

## Pilot modeller (gateway kataloğu, 2026-12-03 snapshot — `lab_model_prices`)
| Model | Input $/1M | Output $/1M | Not |
|---|---|---|---|
| `nvidia/nemotron-3.5-lightning-free` | 0 | 0 | ücretsiz kampanya modeli; reasoning |
| `openai/gpt-6-luna` | 0.10 | 0.50 | reasoning |
| alternatif: `deepseek/deepseek-v4.1-flash` | **0.30** | **1.20** | ilk taslaktaki "$0.02/$0.30" bilgisi katalogla uyuşmuyor |
| alternatif: `google/gemini-2.5-flash-lite` | 0.10 | 0.40 | |
| alternatif: `openai/gpt-5-nano` | 0.05 | 0.40 | |
| alternatif: `anthropic/claude-haiku-5.5` | 0.10 | 0.50 | |
| alternatif: `nvidia/nemotron-3.5-lightning` (ücretli) | 0.06 | 0.16 | ücretsiz sürüm kalkarsa en yakın aday — **otomatik geçilmez** |

Fiyatlar `python -m lab.cli prices --refresh` ile güncellenir (anahtarsız GET `/v1/models`).

## Uygulanan önlemler
- **Baseline yeniden kullanımı:** B00/C01 hedeften bağımsızdır. Önceki fazların sonuçları istek anahtarıyla yeniden kullanılır.
- **İstek anahtarı:** `sha256(soru, model, yöntem, sürüm, hedef, prompt_hash, gen_config_hash, repeat_id)`. Aynı istek iki kez yapılmaz. Başarılı sonuç ezilmez; yalnız `api_error` yeniden denenir.
- **NLP önbelleği:** `lab_enrichments`; 400 soru × 7 yöntem ≈ 19 sn.
- **Sürdürülebilir çalıştırma:** `resume` kaldığı yerden devam eder; durum: planned, running, paused, completed, stopped_budget, failed.
- **Bütçe:** faz limiti ve geliştirme toplamı. Her çağrıdan önce tahmini maliyet rezerve edilir. `harcanan + rezerve + bu çağrı > limit` ise yeni çağrı başlatılmaz. Planlanan istek sayısının en fazla %10 fazlası kadar istek yapılabilir (retry payı).
- **Hatalar:**

| Hata | Davranış |
|---|---|
| 429 | ortak duraklama + üstel geri çekilme (5 → 300 sn) |
| 5xx / bağlantı | üstel geri çekilme |
| 400 | api_error, retry yok |
| 401 / 403 | **anında durma** |
| 402 / quota | **anında durma** |

  Bu davranışların her biri testlerle doğrulanır.
- **Eşzamanlılık:** varsayılan 4 işçi, ≤ 1 istek/sn (`config.runtime`).
- **Kısa cevap:** gerekçe istenmez, yalnız `Answer: X`. `max_tokens=2048`. Reasoning modellerinde çıktı tokenlarının çoğu reasoning olabilir; smoke test sonrasında model bazında reasoning ayarı (`config.models[m].extra_body`) kalibre edilir.

## Maliyet formülü
```
cost = ((input − cached) × in_price + cached × cache_read_price + output × out_price) / 1e6
```
`output` reasoning tokenlarını da içerir (OpenAI usage sözleşmesi). Sağlayıcı maliyet bildirirse (`usage.cost`) o kullanılır (`cost_source='provider'`), bildirmezse tahmin kullanılır (`cost_source='estimated'`).

## Faz 1 tahmini (dry-run `P1-20261203-232602`)
720 çağrıda tahmini token: 640K input, 432K output (varsayım: çağrı başına 600 output token). Tahmini maliyet **$0.14**; tamamı GPT-6 Luna'dan, çünkü Nemotron ücretsiz. Bütçe $0.50. Output varsayımı smoke testte ölçülüp `est_output_tokens` güncellenecek.

## Geleneksel ve aşamalı karşılaştırma (taslaktaki varsayımlarla)
| Strateji | Çağrı |
|---|---|
| 7 yöntem × 400 × 6 model + baseline | 19.200 |
| Faz 1 + 2 + 3 (C01'siz, 1 finalist) | 640 + 640 + 1.120 = 2.400 |
| Aynı, C01 kontrolü dahil | 720 + 800 + 1.680 = 3.200 |
