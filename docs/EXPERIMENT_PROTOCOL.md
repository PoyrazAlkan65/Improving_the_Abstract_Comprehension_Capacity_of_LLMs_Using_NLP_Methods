# Deney protokolü (Successive Halving benzeri aşamalı eleme)

| Faz | Örneklem | Yöntemler | Modeller | Amaç | Çağrı (planlanan) |
|---|---|---|---|---|---|
| 0 | 400 soru | D04–D10 | — | offline NLP doğrulama, API yok | 0 |
| 1 | 10 × 4 = 40 | B00 + C01 + 7 yöntem | 2 pilot | ön eleme / teknik doğrulama | 640 + 80 (C01) = **720** |
| 2 | 30 × 4 (+20/benchmark) | B00 + C01 + en iyi 3 | 2 pilot | kazanımın sürmesi | 20×4×5×2 = 800 (C01 dahil) |
| 3 | 100 × 4 (+70/benchmark) | B00 + C01 + 1–2 finalist | 2 pilot | development değerlendirme | 1 finalist: 70×4×3×2 = 1.680 |
| 3B | 10 yeni/benchmark | B00 + finalist | 2 güçlü model | güçlü modellere aktarım | 160 |
| 4 | bağımsız test (hedef 100/benchmark) | B00 + finalist | orijinal 6 (sabit sürüm) | akademik kanıt | power analysis sonrası |

Notlar:
- Önceki fazların sonuçları **yeniden kullanılır** (istek anahtarı aynıysa). Faz 2 yalnız yeni 20 soru, Faz 3 yalnız yeni 70 soru çağrılır.
- C01 kontrolü varsayılan olarak dahildir (`--no-control` ile çıkarılabilir). B00 ve C01 hedeften bağımsızdır (`target='none'`); question_only / choices_only deneyleri aynı baseline'ı paylaşır.
- Faz 1–3 **development** sonuçlarıdır; bağımsız final test olarak raporlanmaz.

## Akış ve onay noktaları
1. `validate` → Faz 0 raporu → yöntem kalitesi kullanıcıyla gözden geçirilir.
2. `prices --refresh` → `plan --phase 1` (dry-run; çağrı, token ve maliyet tahmini).
3. **Kullanıcı onayı** → `run --experiment-id … --confirm-paid`. Önce 2–4 çağrılık smoke test yapılır (parse, reasoning token, kalibrasyon).
4. `report --phase 1` → öneri (otomatik uygulanmaz) → **kullanıcı** `approve --phase 2 --methods …`.
5. Faz 2 ve 3 aynı döngüyle ilerler.
6. Faz 3B ve 4 için yeni soruların seçimi (kaynak verilerden, development soruları ve hikâye örtüşmeleri dışlanarak), power analysis ve ayrı bütçe onayı gerekir. Algoritma, parametreler ve şablon dondurulur; final sonuçlarına bakarak yeniden optimizasyon yapılmaz.

## Prompt (şablon v2.0)
- Her benchmark kendi görev talimatını korur. Cevap formatı tüm koşullarda yalnızca `Answer: <harf>`.
- B00 = görev + metin + seçenekler + format.
- C01 = B00 + rehber cümle.
- Dxx = C01 + annotation bölümü + "Treat the annotations as supplementary information".
- İlk pilotlarda hedef `question_only`. `choices_only` ve `question_and_choices` yalnızca başarılı yöntemlerle, ayrı ve sınırlı bir deneyde denenir.

## Generation ayarları
`temperature=0`, `max_tokens=2048`. Model bazında ek ayarlar `config.models[...]` ile verilir (`extra_body`, `drop_params`, `params`). Bu ayarlar smoke test sonrasında kalibre edilir. Ayar değişirse `gen_config_hash` değişir: eski sonuçlar yeni isteklerle karışmaz ve plan yeniden yapılmalıdır.

## Tekrar deneyleri
Gerçek tekrarlar `--repeat-id N` ile planlanır. Önbellek veya tekilleştirme tekrarları birleştirmez.

## İzlenebilirlik
Her sonuç `lab_results` tablosunda şunları taşır:
- request_key, prompt_hash (`lab_prompts`'ta tam metin), gen_config (+hash), yöntem sürümü, hedef, repeat_id
- model_version (yanıttaki), provider
- usage (input / output / reasoning / cached)
- maliyet ve kaynağı (provider veya estimated)
- latency

Deney kaydı (`lab_experiments`) config, tahmin, bütçe, git sha ve şablon sürümünü saklar.
