# Faz G — Sonuç ve yorum (2026-12-19)

Sayılar: `phaseG_results_TR.md` (ön kayıtlı analiz), `lab_yontem_kararlari.md` (resmi `lab.verdict`). Ön kayıt: `phaseG_preregistration_TR.md`.

## Koşular

| Deney | Örneklem | Çağrı | API hatası | Harcama |
|---|---|---|---|---|
| `PG1-20261219-002935` (G1, tanısal) | 35 zor soru × 3 model × 7 koşul | 735 | 0 | $2,357 |
| `PG2-20261219-002951` (G2, doğrulama) | 43 dengeli soru × 3 model × 4 koşul | 516 | 0 | $1,719 |
| **Toplam Faz G** | | **1.251** | **0** | **$4,076** (onaylanan $8'in %51'i) |

Lab toplamı $14,844 / $20,75. Faz G onayından **$3,92 kullanılmadı**.

## Hipotezlerin sonucu

| Hipotez | Sonuç | Kanıt |
|---|---|---|
| **H1 (birincil):** G2'de D25 > B00 | **Desteklenmedi** | Δ −0,8 [−5,4, +4,7] puan; 6 düzelen / 7 bozulan; Holm p = 1,0 |
| H2: G2'de D22 > B00 | Desteklenmedi (pozitif ama sonuçsuz) | Δ +2,3 [−2,3, +7,0]; 9 / 6; Holm p = 1,0 |
| H2: G2'de D18 > B00 | Desteklenmedi | Δ 0,0 [−4,7, +4,7]; 6 / 6 |
| H3: G1'de hedefli yöntemler net düzeltme sağlar | Desteklenmedi | D25 +1,0 [−5,7, +8,6]; D18 0,0; D19/D21/D22 −1,9; hepsinde Holm p = 1,0 |
| H4: G1'de D24 (hedefsiz yapı kontrolü) etkisiz | Tutarlı | +1,0 [−5,7, +6,7]. Hedefli yöntemlerle hedefsiz kontrol arasında fark yok. |

`lab.verdict` her 9 değerlendirme için "İŞE YARAMADI" diyor. Hiçbir yöntem %95 GA'da B00'dan ayrışmıyor; ön kayıttaki MDE (G1 ≈ 8 puan, G2 ≈ 6–7 puan) sınırında da değil.

**Koşullu adım:** Ön kayıt kuralına göre D26, ancak G1'de D18, D21 ya da D22'den biri Δ > 0 verirse çalıştırılacaktı. Bu üç yöntemin Δ değeri 0,0 / −1,9 / −1,9 çıktı. Bu yüzden **D26 ve ablation'ları çalıştırılmadı.**

## Gürültü (bu koşudan, aynı anda)
- G1'de eski B00 (2026-12-06) ile yeni B00 arasında 93 çift var. Değişim %6,5, doğruluk farkı 0,0 puan: 7 günlük zaman kayması gözlenmedi.
- Fallback sorularında yöntem prompt'u B00 ile birebir aynı. Bu sorular aynı prompt'un eşzamanlı ikinci çekilişi sayılır:
  - G1: 240 çift, değişim %6,7;
  - G2: 141 çift, değişim **%16,3** [7,8, 25,2], doğruluk farkı +0,7 puan.
- G2'de yöntemlerin "B00 ile aynı cevap" oranı %84–88. Yani değişen cevap oranı (%12–16), **aynı prompt'un kendi tekrarındaki değişim oranından farklı değil**. Yöntemler cevapları gürültüden fazla değiştirmiyor.
- G2 orta zorluk stratumunda aynı prompt'un tekrar değişimi yüksek: modeller bu sorularda kararsız. Ana veri (%6,0) ile G2 (%16,3) arasındaki fark, örneklemin zorluk dağılımından kaynaklanıyor.

## Betimsel (keşifsel, kanıt DEĞİL) gözlemler
- D22, G2'de MORABLES'ta +10,0 puan (n = 30), uygulandığı sorularda +4,5 [−1,5, 10,6]. G1'de ise MORABLES +2,8, genel −1,9. Tutarlı bir örüntü değil. Bağımsız, önceden kayıtlı bir test olmadan iddia edilemez.
- D25'in alt grupları karışık: D18'e yönlendirilen sorularda +6,7, D22'ye yönlendirilenlerde −11,1 (n = 9–15). Hepsi tek-iki cevap farkı.
- D18, G2 zor stratumunda +9,1 puan (33 gözlem), orta stratumda −4,2. Alt grup sayısı fazla, örneklem küçük. Çoklu karşılaştırma nedeniyle yorumlanmaz.

## Tez açısından anlamı
1. **Önceki 22 değerlendirme ve bu 9 yeni değerlendirme aynı sonuca işaret ediyor.** Genel amaçlı (D04–D10), bağlaç tabanlı (D13–D16, CDPE) ve anlatı yapısını hedefleyen (D17–D25) kural tabanlı NLP zenginleştirmeleri, güçlü LLM'lerin soyut anlatı anlama doğruluğunu ölçülebilir biçimde değiştirmiyor.
2. **Değişen cevaplar gürültü düzeyinde ve iki yöne dağılıyor.** Yöntem ve aynı prompt'un tekrarı aynı oranda cevap değiştiriyor.
3. **Hedefli ile hedefsiz yapı (D24) arasında fark yok.** Bu, "doğru bilgiyi doğru soruya vermek yeterli" hipotezini (D25) zayıflatıyor.
4. **Zor sorularda hiçbir koşul çözülemeyen soru sayısını anlamlı azaltmadı** (B00 31/35; yöntemler 30–32).
5. Bu bulgu tez yönü **B** (sistematik, önceden kayıtlı, gürültü tabanlı negatif sonuç + hata analizi) için güçlü bir kanıt. Tez yönü kararı yine kullanıcı ve danışmana aittir.

## Sınırlılıklar
- G1 sorularının etiketleri insan tarafından denetlenmedi (19/35 LLM'e göre şüpheli). G1'in taban doğruluğu %4,8 olduğundan bozulma alanı da çok dar.
- G2'de BB ve MOR zor stratumu eksik (43 soru). Kolay stratumda tavan etkisi var (%94).
- Yalnız 3 model kullanıldı. Opus, Gemini ve Grok bu fazda yok.
- spaCy küçük modeli ve elle yazılmış sözlükler kullanıldı. Daha iyi bir çözümleyici farklı sonuç verebilir; bu, kural tabanlı NLP için bir alt sınır.
- G3 (tamamen bağımsız, yeni sorular) yapılmadı.

## Sapmalar (ön kayda göre)
- `lab.verdict` repeat 1 kullanan bir deneyde ikinci B00 çekilişini yanlış arıyordu (TypeError). Düzeltildi: deney repeat ≥ 1 ise ikinci çekiliş repeat 0. Bu bir kod hatasıydı; analiz ölçütü değişmedi. Eski deneylerin kararları değişmedi.
- Ön kayıtta planlanan dışında hiçbir koşu yapılmadı.

## Kalan bütçeyle (≈ $3,9) yapılabilecekler — öneri, onaysız yapılmadı
- **D22 için bağımsız doğrulama (G3):** repo'daki kullanılmamış ARN / MORABLES / AnaloBench öğelerinden yeni sorular eklemek gerekir (yalnız ekleme yapan migration + yedek). Hipotez G2'nin keşifsel gözleminden doğduğu için yeni bir ön kayıt da gerekir. Kabaca 60 soru × 3 model × (B00 + D22) ≈ 360 çağrı ≈ $1,3–2.
- Ya da bütçeyi harcamadan Faz G'yi kapatmak ve tez yazımına geçmek. Bulgu, eldeki haliyle yeterince tutarlı.
