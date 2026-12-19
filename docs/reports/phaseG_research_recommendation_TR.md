# Faz G — Araştırma önerisi ve tez yönü

Bu rapor yalnız öneridir. **Tez yönü değiştirilmedi.** Karar kullanıcı ve danışmana aittir. Dayanak: `phaseG_historical_analysis_TR.md`, `phaseG_literalism_analysis_TR.md`, `phaseG_noise_analysis_TR.md`, `phaseG_preview_TR.md`, `phaseG_cost_estimation_TR.md`.

## 1. Kanıtın bugünkü durumu (ücretsiz analizlerden)

1. **22 yöntem değerlendirmesinin hiçbiri** Holm düzeltmesinden sonra B00'dan anlamlı farklı değil (en küçük Holm p = 0,40). En iyi eğilimler X01 (CoT teşhis, +5,2 [0, 11,1]) ve D15-ng (+1,9).
2. **Gürültü tabanı yeniden ölçüldü.** "≈ %20 cevap değişimi" yalnız ucuz pilot modellere ait. Tez modellerinde aynı prompt'un tekrarında değişim %6,0 [4,8, 7,3]; zor sorularda %13,5. Net doğruluk farkı −0,2 puan. Değişimlerin büyük kısmı iki yönde birbirini götürüyor.
3. **Modeller yanıldıklarında aynı yanlışta birleşiyor** (yakınsama 0,87–0,90; şans 0,54–0,60).
4. **Kelime düzeyinde literalizm desteklenmedi.** Yanlış cevapların en benzer çeldiriciye gitme fazlası +3,8 [−4,1, 12,1]. MORABLES'ta çeken çeldiriciler hikâyenin alt olayını/sıfatını ders gibi sunuyor, kelime paylaşmıyor.
5. **Ölçülebilir anlatı öznitelikleri hatayı açıklamıyor** (Holm sonrası 0 / 70).
6. **Etiket belirsizliği açık bir risk.** Zor 35'in 19'u LLM kodlayıcıya göre şüpheli; insan kararı 0/35.
7. **Güç sınırı:** 35 × 3 tasarımda MDE80 ≈ 8 puan.

## 2. Tez yönü seçenekleri

| | A — Hedefli NLP yöntemleri (devam) | B — Negatif sonuç + hata analizi | C — Benchmark/etiket kalitesi |
|---|---|---|---|
| Ana iddia | Anlatı yapısını hedefli ve seçici veren NLP (D25/D22) soyut anlama hatalarını azaltır | Genel ve hedefli NLP zenginleştirmeleri güçlü LLM'lerin sistematik soyut anlama hatalarını düzeltmiyor; hatalar ortak, yüzeysel benzerlikle açıklanmıyor | Modeller arası ortak "hata"ların bir kısmı benchmark belirsizliği/etiket gürültüsü |
| Mevcut kanıt | Yok (henüz test edilmedi); önceki 22 değerlendirme olumsuz | **Güçlü:** 22 değerlendirme + G0 analizleri + gürültü tabanı | Orta: 19 LLM-şüpheli; **insan doğrulaması yok** |
| Ek gereken | G1 (≈ $0,74) + mümkünse G3 (yeni sorular, ayrı bütçe) | Ücretsiz. İsteğe bağlı olarak G1 ile 'hedefli yöntemler de yetmiyor' kanıtı | İnsan etiket denetimi (ücretsiz, zaman) + duyarlılık analizi |
| Risk | Pozitif sonuç çıkmazsa B'ye döner; küçük örneklem → sonuçsuz | "Negatif sonuç" algısı; katkı analiz derinliğine bağlı | Denetim etiketlerin çoğunu doğru bulursa iddia zayıflar |
| Özgünlük | D25 kural tabanlı yönlendirme + D22 ilişkisel soyutlama | Sistematik, önceden kayıtlı, gürültü tabanlı negatif sonuç | Benchmark eleştirisi |

**Öneri (bilimsel değerlendirme, karar değil):** B'yi ana çerçeve olarak alıp A'yı son, hedefli bir test olarak eklemek en savunulabilir yol görünüyor. C, insan denetimi tamamlanırsa güçlü bir alt bölüm olur. A tek başına ana iddia olamaz; mevcut kanıtın tamamı olumsuz, yeni yöntemlerin beklenen etkisi de MDE'nin altında olabilir. G1 sonucu ne çıkarsa çıksın B çerçevesinde raporlanabilir: pozitifse "hedefli yapı kısmen yardım ediyor", değilse "hedefli yapı da yetmiyor".

## 3. En güçlü üç yöntem adayı

1. **D25 Uyarlanabilir yönlendirme.** Tezin en özgün katkısı. Soru başına tek, ilgili yapı. Faz 1'deki "çok bilgi zarar veriyor" bulgusuna doğrudan cevap. Zor 35'te 26 soruda bir yöntem uyguluyor. Risk: en sık D19'u seçiyor (12/26), D19 da başarısız D11'e yakın.
2. **D22 İlişkisel soyutlama.** Mevcut yöntemlerde olmayan bilgi türü (ilişki sözlüğü + tür argümanları + kiplik). En düşük token (ort. 26). Olumsuzluk 54/54. Hassasiyet düzeltmeleri sonrası kapsam %51.
3. **D18 Amaç–sonuç.** MORABLES 'partial_story' hatasına (yanlışların en büyük sınıfı) doğrudan hedefli. Kapsam %51, alıntı sadakati yüksek, muhafazakâr durum etiketi.

Düşük öncelik: D19 (D11 tekrarı), D23 (kapsam %1), D24 (D10 benzeri; yalnız kontrol), D17 (kapsam %31, literalizm desteklenmedi), D20 (zor kümede 6 soru), D26 (bireysel pilotlardan sonra).

## 4. Önerilen ilk ücretli deney

**Plan C — G1 tanısal küme, D25 + eşzamanlı yeni B00 (repeat 1).**

- 35 soru × GPT-5.2 / Llama-4-Scout / DeepSeek-R1 × (D25 + B00) = 210 çağrı.
- Gözlenen çağrı maliyetiyle **≈ $0,74**; token tahmini $0,59; muhafazakâr üst **$1,85**. Kalan bütçe $1,98 → üstte $0,13 kalır.
- Gerekçe: eşzamanlı B00 zaman/sürüm kaymasını ve ortalamaya dönüşü kontrol eder. Eski B00 ile birlikte ikinci bir B00 çekilişi (gürültü) sağlar. Fallback olan 9 soru, aynı prompt'un tekrarı olarak bu koşunun gürültü tabanını verir.
- Daha ucuz alternatif: **Plan A** (yalnız D25, önbellekli B00): 105 çağrı, ≈ $0,37, üst $0,93. Zaman kayması kontrolsüz kalır.
- D25 kuralları koşudan önce dondurulmalı (`rules_frozen`). Sonuç G1'de ayarlama için kullanılırsa nihai iddia G3 gerektirir.

## 5. İstatistiksel sınırlılıklar

- 35 soru × 3 model: MDE80 ≈ 8 puan (zor havuz). Bunun altındaki etkiler sonuçsuz çıkar.
- G1 düşük doğruluğa göre seçildi → ortalamaya dönüş (eşzamanlı B00 gerekli).
- Aynı 35 soru Faz D, E ve CDPE'de kullanıldı: **çoklu karşılaştırma ve yeniden kullanım**. Tek başına G1 sonucu doğrulayıcı kanıt değildir.
- Etiketlerin bir kısmı belirsiz olabilir; insan kararları gelmeden düzeltilmiş etiketle analiz yapılamaz.
- Gürültü tabanı model ve zorluğa bağlı; evrensel eşik yok.
- Fallback soruları etkiyi seyreltir (D25'te 9/35); "uygulanan sorular" alt analizi seçim yanlılığı taşır, betimsel raporlanmalı.
- Model sürümleri sağlayıcı tarafında kayıtlı değil.
