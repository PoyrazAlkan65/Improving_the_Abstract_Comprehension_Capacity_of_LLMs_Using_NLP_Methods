# Faz G — Ön kayıt (preregistration), 2026-12-19

Bu belge **ücretli koşulardan önce** yazıldı ve commit edildi. Analiz ölçütleri koşudan sonra değiştirilmeyecek. Sapma olursa bu belgeye "Sapmalar" başlığı altında, tarih ve gerekçeyle eklenecek.

## Onay ve bütçe
- Kullanıcı onayı (2026-12-19): "bütçem var hepsini akademik yaklaşıma göre yap, 8 dolar var".
- Geliştirme toplam tavanı $12,75 → **$20,75** (+$8). Faz tavanları: G1 $4,00, G2 $3,50. Pipeline tavanı aşınca durur.
- Daha pahalı modele otomatik geçiş yok. API hatası olan çağrılar `resume` ile yeniden denenir; ek model eklenmez.

## Dondurulan unsurlar
- Yöntemler D17–D26 `version 1.0.0` (commit bu belgeyle aynı). D25 kuralları donduruldu: `rules_frozen = True`, kural listesi SHA-256 öneki `f4cc30699b77cd77` (test: `test_d25_rules_frozen_before_paid_runs`).
- Prompt şablonu V2 + STRUCT başlığı; generation ayarları B00 ile aynı.
- Modeller: openai/gpt-5.2, meta/llama-4-scout, deepseek/deepseek-r1.

## Deney 1 — G1 tanısal (`PG1-20261219-002935`)
- Örneklem `phaseG1_seed42_v1`: Faz D/E ile aynı 35 zor soru (35/35 örtüşme doğrulandı).
- Koşullar (repeat 1, hepsi aynı anda): **B00 (yeni çekiliş)**, D25, D22, D18, D21, D19, D24 → 735 çağrı. Tahmin $2,08 (token), ≈ $2,6 (gözlenen çağrı maliyeti).
- D24 bir **kontrol koşulu**: "yapılandırılmış ek metnin kendisi" etkisini ölçer, hedefli bilgi taşımaz.
- **Kapsam dışı (önceden belirlenmiş gerekçe):** D17 (zor 35'te 7 soru), D20 (6), D23 (1). Bu yöntemlerde soruların %80'inden fazlası fallback'e düşer, yani prompt B00 ile aynı kalır; etki ölçülemez. D17-sup ek token nedeniyle dışarıda (ort. 194). D26 ve ablation'ları koşullu (aşağıda).
- Statü: **tanısal**. Sorular düşük doğruluğa göre seçildi ve daha önce kullanıldı. Sonuç tek başına doğrulayıcı kanıt sayılmaz.

## Deney 2 — G2 doğrulama (`PG2-20261219-002951`)
- Örneklem `phaseG2_seed42_v1`: geliştirmede kullanılmış 74 soru hariç, benchmark başına 4 kolay / 4 orta / 4 zor. Zor stratumda BB'de 3, MOR'da 2 soru eksik; doldurma yapılmadı. Toplam 43 soru.
- Koşullar (repeat 0): B00, **D25 (birincil)**, D22, D18 → 516 çağrı. Tahmin $1,36 (token), ≈ $1,8 (gözlenen).
- G2 koşulları G1 sonucundan **bağımsız olarak şimdiden** belirlendi; G1 sonucu G2'yi değiştirmeyecek.

## Hipotezler
- **H1 (birincil, G2):** D25 doğruluğu B00'dan yüksektir.
- **H2 (ikincil, G2):** D22 > B00; D18 > B00.
- **H3 (tanısal, G1):** hedefli yöntemler (D25, D22, D18, D21, D19), zor sorularda eşzamanlı B00'a göre net düzeltme sağlar.
- **H4 (kontrol, G1):** D24 (hedefsiz yapı) B00'dan farklı değildir ya da zarar verir.

## Analiz
- Eşleştirme: soru × model; aynı repeat_id içinde yöntem vs. B00.
- Birincil karar: mevcut `lab.verdict` (değiştirilmedi).
- Tamamlayıcı ölçüler:
  - Δ doğruluk ve soru-kümeli bootstrap %95 GA (10.000 yeniden örnekleme);
  - kesin McNemar;
  - Holm düzeltmesi (G2'de 3 test; G1'de 6 test, ayrı aile);
  - 5 kategorili sınıflama;
  - net düzeltme başına maliyet.
- Raporlanacak alt analizler:
  - model bazında sonuçlar;
  - G2'de stratum bazında sonuçlar (kolay stratumda bozulma ayrıca);
  - yöntemin uygulandığı / fallback'e düştüğü sorular ayrı (betimsel; seçim yanlılığı uyarısıyla);
  - D25 kural alt grupları (betimsel).
- Gürültü kontrolü: G1'de eski B00 (repeat 0, 2026-12-06) ile yeni B00 (repeat 1) arasındaki değişim oranı. Fallback sorularında yöntem prompt'u B00 ile aynı olduğundan bu sorular gürültünün ikinci ölçümüdür.
- Geçersiz cevap yanlış sayılır (lab'ın mevcut kuralı); sayısı ayrıca raporlanır.
- Etiketler orijinal hâliyle kullanılır. İnsan kararları gelince ayrı duyarlılık analizi yapılır.

## Koşullu adım (önceden belirlenmiş)
- G1'de D18, D21 ve D22'den **en az biri** B00'a göre Δ > 0 ise **ve** kalan Faz G bütçesi yeterliyse, G1 sorularında D26 + D26-x18 / x21 / x22 (420 çağrı, ≈ $1,5) yapılır. Aksi hâlde D26 test edilmez; bu durum raporlanır.
- Hiçbir yöntem G1 ya da G2 sonucuna göre ayarlanmayacak. Ayarlama gerekirse yeni sürüm + G3 (yeni sorular) gerekir.

## Güç
- MDE80: G1'de ≈ 8,4 puan. G2'de (43 × 3 = 129 gözlem, karışık zorluk) ≈ 6–7 puan; G0.4 tüm sorular değeri 35 soruda 6,3 puan.
- Daha küçük gerçek etkiler "pozitif ama sonuçsuz" görünecek; bu önceden kabul edildi.

## Sapmalar (koşu sonrası eklendi, 2026-12-19)
- `lab.verdict`, repeat 1 kullanan bir deneyde (G1) ikinci B00 çekilişini yine repeat 1'de arıyordu ve TypeError veriyordu. Düzeltme: deney repeat ≥ 1 ise ikinci çekiliş repeat 0. Kod hatası; analiz ölçütü değişmedi.
- Koşullu D26 adımı kural gereği yapılmadı: G1'de D18 / D21 / D22 Δ = 0,0 / −1,9 / −1,9.
- Başka sapma yok. Sonuçlar: `phaseG_results_TR.md`, yorum: `phaseG_conclusion_TR.md`.
