# İstatistiksel analiz (`2026_Tez/lab/metrics.py`, `stats.py`)

## Eşleştirme
Her yöntem sonucu aynı (soru, model, repeat_id) için B00 sonucuyla eşleştirilir.
- `api_error` satırları eşleştirmeden çıkarılır ve modelin yanlış cevabı sayılmaz; `missing_pairs` olarak raporlanır.
- `parse_error`, `length` ve `refusal` modelin davranışıdır: yanlış sayılır, oranları ayrıca gösterilir.

## Metrikler
- accuracy, baseline_accuracy (Wilson %95 CI), delta_pp
- fixed (W→C), broken (C→W), C→C, W→W
- `net_gain = (fixed − broken) / pairs`
- `repair_rate = fixed / baseline_wrong`, `damage_rate = broken / baseline_correct` (payda 0 → null)
- refusal, parse ve API hata oranları
- ortalama input / output / reasoning token, toplam maliyet, soru başına maliyet
- kırılımlar: benchmark ve model bazında
- **macro_delta_pp**: benchmark ortalaması; birincil sıralama metriği
- `delta_vs_c01_pp`: NLP annotation'ın rehber cümleden bağımsız etkisi

## Testler
- **Exact McNemar** (iki yönlü binom; b = broken, c = fixed).
- **Soru düzeyinde kümelenmiş bootstrap** (2000 tekrar, seed 42): aynı sorunun farklı modellerdeki sonuçları birlikte yeniden örneklenir; doğruluk farkı için %95 CI.
- **Holm–Bonferroni** düzeltmesi: yöntemler arası çoklu karşılaştırma.

## Faz bazında kullanım
| Faz | Yaklaşım |
|---|---|
| 1–2 | Anlamlılık şartı aranmaz (küçük örneklem). Teknik eleme ve sıralama yapılır. Eşik farkı ≤ tie_margin (≈ 2 soru-model eşdeğeri) olan yöntemler "belirsiz" sayılır, elenmez; +10 soruluk tie-breaker önerilir. |
| 3 | CI'lar raporlanır. Seçim yanlılığı nedeniyle nihai kanıt değildir. |
| 4 (önceden kayıtlı) | Birincil hipotez: *finalist yöntem, B00'a göre benchmark macro-average doğruluğunu artırır* (tek yönlü yorum, iki yönlü test). Eşleştirilmiş McNemar (model × benchmark başına) ve kümelenmiş bootstrap CI; ikincil karşılaştırmalara Holm. Örneklem büyüklüğü, Faz 3'te gözlenen uyumsuz çift oranından power analysis ile belirlenir (hedef 100/benchmark). |

## Öneri kuralları (`report.py`)
| Kural | İçerik |
|---|---|
| R1 | Parse/format hatası > %10 veya API hatası > %10 → elenir |
| R2 | Sıralama: macro_delta ↓, net_gain ↓, maliyet ↑ |
| R3 | Faz 1'de ilk 3 önerilir; eşiğe yakın yöntemler belirsiz sayılır |
| R4 | Kazanımın ≥ 2 benchmark ve ≥ 1 modelde pozitif olup olmadığı ile damage > repair durumu uyarı olarak gösterilir |
| R5 | Development sonuçları nihai değildir |

Kararları her zaman kullanıcı verir (`approve`).
