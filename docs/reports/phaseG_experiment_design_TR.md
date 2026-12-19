# Faz G — Deney tasarımı (G1 / G2 / G3)

Bu rapor yalnız tasarımdır. **Manifest, deney kaydı ya da ücretli çağrı oluşturulmadı.** Kod hazır: `sampling.select` "G1"/"G2", `pipeline` `PAID_PHASES` + yöntem doğrulaması, `config` `phase_G1_max_usd` / `phase_G2_max_usd` = $1,00 ve `phaseg_models`, CLI `--phase G1|G2`. Testlerde G1 ve G2 seçim kuralları, D26'nın reddi ve planın dry-run olduğu doğrulandı.

## Sabit unsurlar

- **Karşılaştırma:** her yöntem B00'a karşı; aynı soru × model eşleştirmesi. Kontrol (C01) yok, çünkü yöntemler yönlendirici cümle içermiyor; STRUCT başlığı bilgi niteliğinde.
- **Modeller:** GPT-5.2, Llama-4-Scout, DeepSeek-R1. Zor 35'te önbellekli B00 var, D15/D16 ve CDPE ile karşılaştırılabilir.
- **Soru × model × yöntem başına tek çağrı.** Generation ayarları B00 ile aynı (`gen_hash`).
- **Birincil karar:** mevcut `lab.verdict` (değiştirilmedi). Tamamlayıcı: 5 kategori (desteklenen iyileşme / pozitif ama sonuçsuz / sonuçsuz / negatif ama sonuçsuz / desteklenen bozulma), kesin McNemar, soru-kümeli bootstrap %95 GA, birden çok yöntemde Holm, net düzeltme başına maliyet.
- **Fallback soruları:** yöntem prompt'u B00 ile birebir aynı olduğundan bu sorular *etki tahminine katkı vermez*. Ayrı raporlanır: (a) bütün sorular (niyet-tedavi benzeri), (b) yalnız yöntemin uygulandığı sorular. Yeni B00 tasarımında fallback soruları aynı prompt'un ikinci çekilişi olarak gürültü ölçümüne de katkı verir.

## G1 — Tanısal zor küme

- **Örneklem:** Faz D/E ile aynı 35 soru (original doğruluğu ≤ %20). `sampling.select("G1")` = D/E mantığı, aynı seed → aynı sorular.
- **Amaç:** "Yöntem modelin çözemediği sorularda bir şey değiştiriyor mu?" Tanısal; **bağımsız test değildir.**
- **Önemli risk — ortalamaya dönüş:** sorular *düşük doğrulukları nedeniyle* seçildi. Herhangi bir yeniden çekilişte doğruluk kendiliğinden yükselme eğiliminde olur (G0.4: zor sorularda tekrar değişimi %13,5). Bu yüzden G1'de tarihsel B00 yerine **eşzamanlı yeni B00** (Plan C) tercih edilmeli. Yöntem etkisi, aynı anda çekilen B00'a göre ölçülmeli; tarihsel B00'a göre yükseliş tek başına kanıt değildir.
- **Güç:** MDE80 ≈ 8,4 puan (zor havuz, 35 × 3). Bunun altındaki gerçek etkiler büyük olasılıkla 'pozitif ama sonuçsuz' çıkar.
- **Etiket:** 35 sorunun 19'u LLM kodlayıcıya göre etiket şüpheli; insan kararı 0/35. Sonuçlar orijinal etiketle raporlanır. İnsan kararları girildikten sonra *ayrı* bir duyarlılık analizi yapılır.

## G2 — Dengeli doğrulama kümesi

- **Örneklem:** `sampling.select("G2")`. Benchmark başına 4 kolay + 4 orta + 4 zor (original doğruluğu ≥ 0,8 / 0,4–0,8 / < 0,4). Faz 1, D/E ve C1 manifestlerindeki 74 geliştirme sorusu **hariç**. Eksik stratum komşudan doldurulmaz. Mevcut veride BB zor 1, MOR zor 2 → toplam 43 soru (öneri, kaydedilmedi).
- **Amaç:** genellenebilirlik ve yan etki ("kolay soruları bozuyor mu?"). Kolay stratum tavan etkisi taşır; orada bozulma ölçülür.
- **Ortalamaya dönüş:** kolay/orta stratumda ters yönde etki beklenir (aşağı dönüş). Eşzamanlı B00 zorunlu.
- **Önizleme kuralı:** G2 soruları yöntem geliştirmede gözle incelenmedi (önizlemeler yalnız geliştirme havuzundan).

## G3 — Bağımsız değerlendirme

- DB'deki 400 sorunun tamamı ana deneyde kullanıldı. Repo'da kullanılmamış öğe havuzları var: ARN csv (1.095 öğe, 100'ü DB'de), MORABLES MCQA (709, 100'ü DB'de), AnaloBench T1-S10 (340, 100'ü DB'de). BIG-bench `task.json` repo'da yok, sayı doğrulanamadı.
- G3 için yeni sorular **yalnız ekleme yapan migration** ile eklenmeli. Aynı hikâyenin farklı sürümü / aynı ders tekrarı hariç tutulmalı. Yöntem ve D25 kuralları G3'ten **önce** dondurulmalı.
- G3, tezin nihai kanıtı için tek temiz seçenek; maliyeti mevcut bütçenin dışında, ayrı onay gerektirir.

## Analiz planı (önceden kayıt)

1. Birincil: D25 vs. eşzamanlı B00, 35 × 3, `lab.verdict`.
2. İkincil: model bazında Δ; yalnız uygulanan sorular; D25 kural alt grupları (betimsel).
3. Tamamlayıcı: McNemar (kesin), soru-kümeli bootstrap, birden çok yöntemde Holm, net düzeltme başına maliyet.
4. Gürültü kontrolü: eski B00 (repeat 0) ile yeni B00 (repeat 1) arasındaki değişim → bu koşudaki gürültü tabanı.
5. Sonuç ne olursa olsun raporlanır; ölçüt koşu sonrasında değiştirilmez.
