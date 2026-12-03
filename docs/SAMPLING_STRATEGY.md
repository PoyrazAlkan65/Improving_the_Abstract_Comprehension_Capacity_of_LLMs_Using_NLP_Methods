# Örnekleme stratejisi (`2026_Tez/lab/sampling.py`)

**Zorluk.** `difficulty = 1 − baseline_accuracy`. baseline_accuracy, mevcut `original` cevaplarından iki adımda hesaplanır:
1. (soru, model) düzeyinde run'lar arası ortalama alınır (ARN, MORABLES ve AnaloBench'te 2 original run var). Hatalı satırlar hariç tutulur; eski ve yeni model adları normalize edilir.
2. Modeller arası ortalama alınır (6 model).

**Strata.** kolay ≥ 0.80 · orta 0.40–0.80 · zor < 0.40.

| Faz | Benchmark başına | Dağılım |
|---|---|---|
| 1 | 10 | 2 kolay / 4 orta / 4 zor |
| 2 | 30 (Faz 1 + 20) | hedef 6 / 12 / 12 |
| 3 | tüm 100 (Faz 2 + 70) | — |

Kolay sorular, yöntemin zaten doğru cevaplanan soruları **bozup bozmadığını** görmek için dahil edilir.

**Determinizm.** Seed 42. Stratum içi sıra `sha256(seed, dataset)` tohumlu karıştırma ile belirlenir. Ardından açgözlü metadata çeşitliliği uygulanır: o ana kadar en az temsil edilen anahtar önce seçilir.
- ARN: (analogy_level, distractor_similarity), yani near/far × low/high.
- MORABLES: `collection` (aesop, gibbs, abstemius, perry, phaedrus). MCQA'da her soruda aynı 4 çeldirici türü bulunur; bu yüzden çeşitlilik koleksiyon üzerinden sağlanır.
- BIG-bench ve AnaloBench: metadata yok.

**Fallback.** Bir stratum yetersizse komşu stratumdan deterministik olarak doldurulur:
- zor eksikse ortanın en düşük doğruluklu soruları,
- kolay eksikse ortanın en yüksek doğruluklu soruları,
- orta eksikse önce zor, sonra kolay.

Bu kayıtlar `stratum='fill:<kaynak>'` olarak işaretlenir ve rapora yazılır.

**İç içe ve değiştirilemez manifestler.** `phase{N}_seed{S}_v1`. Faz 2 manifesti Faz 1 sorularını aynı pozisyonlarla içerir. `lab_samples` üzerinde UPDATE ve DELETE trigger ile engellenir.

**Faz 1 manifesti (`phase1_seed42_v1`, 2026-12-03).** Her benchmark'ta 2/4/4, fallback gerekmedi. ARN'de 4 metadata kombinasyonunun hepsi, MORABLES'ta 5 koleksiyonun hepsi temsil edildi.

**Uyarı.** Bu örneklem bilinçli olarak zor sorulara ağırlık verir. Buradaki doğruluk benchmark geneli olarak raporlanmaz; yalnızca eşleştirilmiş (aynı soru × model) fark ve onarma/bozma oranları yorumlanır.

**Faz 3B / 4.** Kaynak veri setlerinden (BIG-bench task.json, ARN csv, MORABLES MCQA, AnaloBench csv) daha önce kullanılmamış sorular seçilir:
- mevcut 400 soru dışlanır,
- benchmark'lar arası kaynak hikâye örtüşmesi metin benzerliğiyle kontrol edilir.

Bu adım henüz uygulanmadı (Faz 3 sonrası). `plan --phase 3B` bilinçli olarak hata verir.
