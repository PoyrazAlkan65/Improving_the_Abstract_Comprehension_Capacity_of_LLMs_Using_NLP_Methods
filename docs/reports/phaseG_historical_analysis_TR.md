# Faz G0 — Tarihsel veri analizi (model uyuşması, anlatı öznitelikleri)

Kaynak: `python -m lab.phaseg.g0` (API çağrısı yok; `questions`, `model_responses`, `lab_results` yalnız okundu). Ham çıktılar: `docs/reports/phaseG/g0_results.json`, `g0_analysis.xlsx`.

## 1. Bildirilen durumun doğrulanması

| Bildirilen | Kayıtlardan | Durum |
|---|---|---|
| 12.600 ana cevap, 7 çalıştırma × 1.800 | 12.600 (7 run_tag × 1.800) | doğrulandı |
| Doğruluk tablosu (BB 89,5 … ANB v2 70,2) | SQL ile aynı değerler | doğrulandı |
| 18 deney, 2.665 lab sonucu | `lab_experiments` 18 kayıt (planlananlar dahil), `lab_results` 2.665 | doğrulandı |
| 22 koşu/yöntem değerlendirmesi, başarılı 0 | `lab_yontem_kararlari.md` 22 satır, 0 'İŞE YARADI' | doğrulandı |
| Harcama ≈ $10,77, bütçe $12,75, kalan ≈ $1,98 | SUM(cost_usd) = $10,768; kalan $1,982 | doğrulandı |
| 19 şüpheli etiket | LLM kodlayıcı `label_suspect = yes` 19 / unclear 8 / no 8 | doğrulandı |
| 35 zor sorunun 30'u çözülemedi | CDPE koşusundaki 3 modelin B00'ında 30/35 (Faz E 5 modelde 26/35) | doğrulandı (koşula bağlı) |
| X01 +5,1 [0, +10,8]; yanlışların %78'i aynı | verdict tablosu ile aynı (bu analizdeki yeniden eşleştirme +5,2 [0, 11,1]) | doğrulandı |
| **Aynı prompt tekrarında ≈ %20 cevap değişimi** | **Yalnız Faz 1 pilot modellerinde (40 soru × 2 model, 80 çift): %22,5. Ana verideki 6 güçlü modelde aynı original prompt'un iki çekilişi: %6,0 (1.800 çift)** | **FARKLILIK — bkz. gürültü raporu** |
| B00 tekrarları arası ≈ 5 puan | yalnız bir tekrar çifti (Faz 1 pilot): −5,0 [−15, +5] | doğrulandı; tek çiftten genelleme yapılamaz |

Sonuç: bildirilen sayılar kayıtlarla tutarlı. Tek önemli farklılık, %20'lik değişim oranının bütün modeller için geçerli olmamasıdır. Bu oran ucuz pilot modellere ve küçük, zorluğa ağırlık verilmiş örnekleme aittir; tez modellerinde aynı prompt'un tekrarında değişim %3–9 aralığındadır.

## 2. G0.1 — Model uyuşması (birincil çalıştırma, original prompt, 6 model; tekrarlar ayrı model sayılmadı)

| Veri seti | Soru | Şık | Ort. doğruluk | Geçersiz cevap | Oybirliği doğru | Hepsi yanlış | Hepsi AYNI yanlış | Çoğunluk doğru / yanlış / eşit | Ort. entropi (bit) | İkili uyuşma | Fleiss κ | En kalabalık yanlış şıkkın payı (gözlenen / şans) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BB | 100 | 5 | %89,5 | 2 | 77 | 3 | 3 | 91 / 6 / 3 | 0,184 | 0,901 | 0,880 | 0,885 / 0,554 |
| ARN | 100 | 2 | %79,3 | 20 | 57 | 3 | 0 | 80 / 16 / 4 | 0,296 | 0,831 | 0,747 | 1,000 / 1,000 |
| MOR | 100 | 5 | %75,3 | 0 | 46 | 6 | 5 | 76 / 14 / 10 | 0,430 | 0,771 | 0,713 | 0,902 / 0,542 |
| ANB | 100 | 4 | %71,7 | 11 | 46 | 9 | 3 | 73 / 21 / 6 | 0,436 | 0,767 | 0,743 | 0,870 / 0,596 |

Notlar:
- Geçersiz cevaplar (`?`) ayrı sayıldı: ARN 20 ve ANB 11 geçersiz cevabın tamamı Grok-4.7'nin 'Neither' / şık dışı cevapları; BB'deki 2 tanesi Grok-3 (1 API hatası). Geçersiz cevap yanlış sayılmadı, uyuşma ölçülerinde dışarıda bırakıldı.
- 'En kalabalık yanlış şıkkın payı': en az 2 modelin yanıldığı sorularda yanlış cevapların ne kadarının TEK bir çeldiricide toplandığı. Şans değeri, yanlışlar çeldiricilere rastgele dağılsaydı beklenen pay (simülasyon). BB, MOR ve ANB'de gözlenen yakınsama (0,87–0,90) şansın (0,54–0,60) çok üstünde: **modeller yanıldıklarında büyük ölçüde AYNI yanlış şıkkı seçiyor.** ARN'de tek çeldirici olduğundan bu ölçü anlamsızdır (1,0).
- Yüksek ortak yanlış, ya ortak bir model yanlılığına ya da etiketin/şıkların kendisine işaret eder; iki açıklama bu veriyle ayrıştırılamaz (bkz. etiket denetimi desteği raporu).

## 3. G0.3 — Anlatı öznitelikleri ve hata oranı

Her anlatı için 14 öznitelik `lab/nlp/narrative_core.features()` ile yalnız metinden hesaplandı (spaCy en_core_web_sm). Hata oranı = soru başına 6 modelin original cevaplarındaki yanlış payı. Spearman korelasyonu; havuzlanmış sütun veri seti içi sıra-merkezleme kullanır (veri seti farkı karışmasın). Toplam 70 test → Holm düzeltmesi.

| Öznitelik | Havuzlanmış ρ (veri seti içi) | p | p (Holm) |
|---|---|---|---|
| cümle sayısı | 0,021 | 0,676 | 1,000 |
| token sayısı | 0,051 | 0,310 | 1,000 |
| varlık (NER) sayısı | 0,011 | 0,832 | 1,000 |
| fiil sayısı | 0,006 | 0,909 | 1,000 |
| olay (yüklem) sayısı | 0,010 | 0,841 | 1,000 |
| zaman işareti | 0,067 | 0,179 | 1,000 |
| olumsuzluk | 0,005 | 0,919 | 1,000 |
| karşıtlık işareti | -0,019 | 0,710 | 1,000 |
| neden-sonuç işareti | -0,023 | 0,643 | 1,000 |
| zamir yoğunluğu | -0,037 | 0,461 | 1,000 |
| sözcük çeşitliliği (MATTR) | -0,125 | 0,013 | 0,887 |
| bağımlılık derinliği | -0,059 | 0,241 | 1,000 |
| amaç göstergesi | 0,055 | 0,274 | 1,000 |
| sonuç göstergesi | 0,078 | 0,121 | 1,000 |

Veri seti bazında nominal p < 0,05 olan ilişki: ARN bağımlılık derinliği ρ = -0,223 (p = 0,026, Holm 1,000).

**Bulgu:** Hiçbir yüzey/yapı özniteliği, çoklu karşılaştırma düzeltmesinden sonra soru düzeyindeki hata oranıyla anlamlı ilişki göstermiyor. En güçlü havuzlanmış eğilim sözcük çeşitliliği (ρ = −0,125, nominal p = 0,013, Holm sonrası anlamsız). Yani hata, anlatının uzunluğu, olay sayısı, zaman/karşıtlık/olumsuzluk işareti gibi ölçülebilir yüzey özellikleriyle açıklanmıyor. Bu, genel amaçlı NLP zenginleştirmelerinin neden işe yaramadığıyla tutarlı. Hedefli yöntemlerin de **yalnız bu özniteliklere dayalı bir yönlendirmeden (D25) büyük kazanç beklememek gerektiğini** gösteriyor.

Model bazında (havuzlanmış, keşif amaçlı, düzeltmesiz) p < 0,01 olan ilişkiler:
- GPT-5.2: neden-sonuç işareti ρ = 0,185 (p = < 0,001)
- Opus-4.5: amaç göstergesi ρ = 0,161 (p = 0,001)
- Gemini-2.5P: neden-sonuç işareti ρ = 0,145 (p = 0,004)
- Gemini-2.5P: amaç göstergesi ρ = 0,133 (p = 0,008)
- R1: neden-sonuç işareti ρ = 0,151 (p = 0,002)

Neden-sonuç işareti (because/so/therefore …) GPT-5.2, Gemini ve R1'de hatayla küçük ama tutarlı pozitif ilişkide. Bu bir hipotez olarak not edildi: açık nedensel işaret, modelin metindeki AÇIK neden-sonucu ders yerine koymasına yol açıyor olabilir (literalizmin olay düzeyindeki bir biçimi). Keşifseldir; doğrulama gerekir.

## 4. Mevcut 22 değerlendirmenin tamamlayıcı sınıflaması (mevcut verdict DEĞİŞTİRİLMEDİ)

Aynı eşleştirme (soru × model, B00 repeat 0), soru-kümeli bootstrap %95 GA, kesin McNemar, 22 test üzerinde Holm. Eşleştirme verdict modülünden bağımsız yapıldığından bazı Δ değerleri birkaç onda bir puan farklıdır.

| Deney | Yöntem | n | Δ (puan) [%95 GA] | Net düzeltme | McNemar p | Holm p | Tamamlayıcı kategori |
|---|---|---|---|---|---|---|---|
| P1-20261203-233540 | D04 | 78 | -5,1 [-13,0, 2,6] | -4 | 0,344 | 1,000 | Negatif ama sonuçsuz |
| P1-20261203-233540 | D05 | 78 | -5,1 [-13,9, 3,8] | -4 | 0,424 | 1,000 | Negatif ama sonuçsuz |
| P1-20261203-233540 | D06 | 78 | -10,3 [-21,5, 0,0] | -8 | 0,057 | 1,000 | Negatif ama sonuçsuz |
| P1-20261203-233540 | D07-rb | 78 | -6,4 [-15,4, 3,8] | -5 | 0,267 | 1,000 | Negatif ama sonuçsuz |
| P1-20261203-233540 | D08 | 78 | -9,0 [-17,5, -1,2] | -7 | 0,065 | 1,000 | İstatistiksel olarak desteklenen bozulma |
| P1-20261203-233540 | D09 | 78 | -14,1 [-25,0, -3,8] | -11 | 0,019 | 0,403 | İstatistiksel olarak desteklenen bozulma |
| P1-20261203-233540 | D10 | 78 | -12,8 [-24,1, -1,3] | -10 | 0,021 | 0,425 | İstatistiksel olarak desteklenen bozulma |
| P1-20261204-194509 | D04-ng | 80 | -5,0 [-13,8, 3,8] | -4 | 0,388 | 1,000 | Negatif ama sonuçsuz |
| P1-20261204-194509 | D05-ng | 80 | -6,2 [-15,0, 1,2] | -5 | 0,267 | 1,000 | Negatif ama sonuçsuz |
| P1-20261204-194509 | D07-rb-ng | 80 | -11,2 [-18,8, -2,5] | -9 | 0,022 | 0,427 | İstatistiksel olarak desteklenen bozulma |
| P1-20261205-112440 | D11 | 80 | -10,0 [-20,0, 0,0] | -8 | 0,096 | 1,000 | Negatif ama sonuçsuz |
| P1-20261205-112440 | D11-ng | 80 | -7,5 [-16,2, 0,0] | -6 | 0,109 | 1,000 | Negatif ama sonuçsuz |
| PD-20261205-065740 | X01 | 172 | 5,2 [0,0, 11,1] | +9 | 0,078 | 1,000 | Pozitif ama sonuçsuz |
| PE-20261206-175100 | D08-ng | 155 | 0,0 [-3,9, 4,5] | +0 | 1,000 | 1,000 | Sonuçsuz |
| PE-20261206-175100 | D13-ng | 159 | -1,9 [-5,7, 1,9] | -3 | 0,549 | 1,000 | Negatif ama sonuçsuz |
| PE-20261206-175100 | D14-ng | 160 | -0,6 [-4,4, 3,1] | -1 | 1,000 | 1,000 | Negatif ama sonuçsuz |
| PE-20261206-182430 | D15-ng | 105 | 1,9 [0,0, 4,8] | +2 | 0,727 | 1,000 | Pozitif ama sonuçsuz |
| PE-20261206-182430 | D16-ng | 105 | -1,0 [-6,7, 5,7] | -1 | 1,000 | 1,000 | Negatif ama sonuçsuz |
| PE-20261206-221555 | CDPE_V1_EXTENDED | 105 | -1,0 [-4,8, 2,9] | -1 | 1,000 | 1,000 | Negatif ama sonuçsuz |
| PE-20261206-221555 | CDPE_V1_MINIMAL | 105 | -1,9 [-6,7, 2,9] | -2 | 0,688 | 1,000 | Negatif ama sonuçsuz |
| PE-20261206-221555 | CDPE_V1_SEMANTIC | 105 | -1,0 [-4,8, 2,9] | -1 | 1,000 | 1,000 | Negatif ama sonuçsuz |

Holm düzeltmesinden sonra hiçbir yöntemin etkisi (olumlu ya da olumsuz) anlamlı değil. Bootstrap GA'sına göre D08, D09, D10 ve D07-rb-ng Faz 1'de (pilot modeller, 40 soru) 'bozulma' sınıfında; ancak McNemar + Holm bu bozulmayı desteklemiyor (en küçük Holm p = 0,40). Mevcut verdict'teki 'sınırda' ifadesi bu ikiliği zaten yansıtıyor.
