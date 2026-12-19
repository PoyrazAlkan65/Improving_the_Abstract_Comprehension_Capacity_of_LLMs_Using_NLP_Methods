# Yöntem deneyleri — karar ve gerekçe

Her (koşu, yöntem) ayrı bir deneydir. Karar: B00'a göre eşleştirilmiş doğruluk farkının %95 bootstrap güven aralığı (alt sınır > 0 → işe yaradı; üst sınır < 0 → zarar verdi; aksi hâlde işe yaramadı). Dashboard sütunları aynı sorulardaki mevcut 12.600 sonuçtan (original / NER / NER+W2V) gelir.

| Deney | Yöntem | Karar | Δ (pp) [%95 GA] | B00 → yöntem | Düzelen / bozulan | Hiç çözülemeyen soru B00 → yöntem | B00 ile aynı cevap | Dashboard original | NER Δ | NER+W2V Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| P1-20261203-233540 | C01 | **İŞE YARAMADI** (negatif eğilim) | -6,2 [-17,5, +5,0] | %53,8 → %47,5 | 5 / 10 | 13 → 16 / 40 | %80,0 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D08 | **İŞE YARAMADI** (sınırda: B00 #1'e göre zarar verdi, B00 #2'ye göre işe yaramadı) | -8,8 [-17,5, -1,2] | %53,8 → %45,0 | 2 / 9 | 13 → 16 / 40 | %83,8 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D07-rb | **İŞE YARAMADI** (negatif eğilim) | -7,5 [-17,5, +2,5] | %53,8 → %46,2 | 4 / 10 | 13 → 16 / 40 | %80,0 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D06 | **İŞE YARAMADI** (negatif eğilim) | -10,0 [-21,2, +0,0] | %53,8 → %43,8 | 3 / 11 | 13 → 19 / 40 | %78,8 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D04 | **İŞE YARAMADI** (negatif eğilim) | -5,0 [-12,5, +2,5] | %53,8 → %48,8 | 3 / 7 | 13 → 15 / 40 | %83,8 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D05 | **İŞE YARAMADI** (negatif eğilim) | -5,0 [-13,8, +3,8] | %53,8 → %48,8 | 5 / 9 | 13 → 16 / 40 | %78,8 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D09 | **İŞE YARAMADI** (sınırda: B00 #1'e göre zarar verdi, B00 #2'ye göre işe yaramadı) | -13,8 [-25,0, -3,8] | %53,8 → %40,0 | 4 / 15 | 13 → 20 / 40 | %72,5 | %46,7 | +1,3 | +2,5 |
| P1-20261203-233540 | D10 | **İŞE YARAMADI** (sınırda: B00 #1'e göre zarar verdi, B00 #2'ye göre işe yaramadı) | -12,5 [-23,8, -1,2] | %53,8 → %41,2 | 3 / 13 | 13 → 17 / 40 | %76,2 | %46,7 | +1,3 | +2,5 |
| P1-20261204-194509 | D04-ng | **İŞE YARAMADI** (negatif eğilim) | -5,0 [-13,8, +3,8] | %53,8 → %48,8 | 4 / 8 | 13 → 17 / 40 | %82,5 | %46,7 | +1,3 | +2,5 |
| P1-20261204-194509 | D05-ng | **İŞE YARAMADI** (negatif eğilim) | -6,2 [-15,0, +1,2] | %53,8 → %47,5 | 4 / 9 | 13 → 16 / 40 | %82,5 | %46,7 | +1,3 | +2,5 |
| P1-20261204-194509 | D07-rb-ng | **İŞE YARAMADI** (sınırda: B00 #1'e göre zarar verdi, B00 #2'ye göre işe yaramadı) | -11,2 [-18,8, -2,5] | %53,8 → %42,5 | 2 / 11 | 13 → 15 / 40 | %77,5 | %46,7 | +1,3 | +2,5 |
| P1-20261205-112440 | D11 | **İŞE YARAMADI** (negatif eğilim) | -10,0 [-20,0, +0,0] | %53,8 → %43,8 | 5 / 13 | 13 → 15 / 40 | %76,2 | %46,7 | +1,3 | +2,5 |
| P1-20261205-112440 | D11-ng | **İŞE YARAMADI** (negatif eğilim) | -7,5 [-16,2, +0,0] | %53,8 → %46,2 | 2 / 8 | 13 → 16 / 40 | %86,2 | %46,7 | +1,3 | +2,5 |
| PD-20261205-065740 | X01 | **İŞE YARAMADI** (pozitif eğilim) | +5,1 [+0,0, +10,8] | %6,2 → %11,3 | 15 / 6 | 26 → 20 / 35 | %81,9 | %5,2 | +4,8 | +4,8 |
| PE-20261206-175100 | D08-ng | **İŞE YARAMADI** (negatif eğilim) | -0,6 [-4,0, +3,4] | %6,3 → %5,7 | 5 / 6 | 26 → 29 / 35 | %87,4 | %3,4 | +5,7 | +5,7 |
| PE-20261206-175100 | D13-ng | **İŞE YARAMADI** (negatif eğilim) | -2,3 [-5,7, +1,1] | %6,3 → %4,0 | 4 / 8 | 26 → 28 / 35 | %87,4 | %3,4 | +5,7 | +5,7 |
| PE-20261206-175100 | D14-ng | **İŞE YARAMADI** (negatif eğilim) | -1,1 [-4,6, +2,3] | %6,3 → %5,1 | 5 / 7 | 26 → 27 / 35 | %88,6 | %3,4 | +5,7 | +5,7 |
| PE-20261206-182430 | D15-ng | **İŞE YARAMADI** (pozitif eğilim) | +1,9 [+0,0, +4,8] | %4,8 → %6,7 | 5 / 3 | 30 → 28 / 35 | %84,8 | %2,9 | +5,7 | +6,7 |
| PE-20261206-182430 | D16-ng | **İŞE YARAMADI** (negatif eğilim) | -1,0 [-6,7, +5,7] | %4,8 → %3,8 | 4 / 5 | 30 → 32 / 35 | %82,9 | %2,9 | +5,7 | +6,7 |
| PE-20261206-221555 | CDPE_V1_MINIMAL | **İŞE YARAMADI** (negatif eğilim) | -1,9 [-6,7, +2,9] | %4,8 → %2,9 | 2 / 4 | 30 → 32 / 35 | %82,9 | %2,9 | +5,7 | +6,7 |
| PE-20261206-221555 | CDPE_V1_SEMANTIC | **İŞE YARAMADI** (negatif eğilim) | -1,0 [-4,8, +2,9] | %4,8 → %3,8 | 2 / 3 | 30 → 31 / 35 | %87,6 | %2,9 | +5,7 | +6,7 |
| PE-20261206-221555 | CDPE_V1_EXTENDED | **İŞE YARAMADI** (negatif eğilim) | -1,0 [-4,8, +2,9] | %4,8 → %3,8 | 2 / 3 | 30 → 31 / 35 | %86,7 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D25 | **İŞE YARAMADI** (pozitif eğilim) | +1,0 [-5,7, +8,6] | %4,8 → %5,7 | 6 / 5 | 31 → 31 / 35 | %84,8 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D22 | **İŞE YARAMADI** (negatif eğilim) | -1,9 [-7,6, +2,9] | %4,8 → %2,9 | 2 / 4 | 31 → 32 / 35 | %89,5 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D18 | **İŞE YARAMADI** (fark yok) | +0,0 [-4,8, +4,8] | %4,8 → %4,8 | 2 / 2 | 31 → 30 / 35 | %93,3 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D21 | **İŞE YARAMADI** (negatif eğilim) | -1,9 [-6,7, +2,9] | %4,8 → %2,9 | 2 / 4 | 31 → 32 / 35 | %89,5 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D19 | **İŞE YARAMADI** (negatif eğilim) | -1,9 [-7,6, +2,9] | %4,8 → %2,9 | 3 / 5 | 31 → 32 / 35 | %86,7 | %2,9 | +5,7 | +6,7 |
| PG1-20261219-002935 | D24 | **İŞE YARAMADI** (pozitif eğilim) | +1,0 [-4,8, +7,6] | %4,8 → %5,7 | 4 / 3 | 31 → 30 / 35 | %83,8 | %2,9 | +5,7 | +6,7 |
| PG2-20261219-002951 | D25 | **İŞE YARAMADI** (negatif eğilim) | -0,8 [-5,4, +3,9] | %58,9 → %58,1 | 6 / 7 | 7 → 7 / 43 | %87,6 | %55,0 | +0,0 | +2,3 |
| PG2-20261219-002951 | D22 | **İŞE YARAMADI** (pozitif eğilim) | +2,3 [-2,3, +7,0] | %58,9 → %61,2 | 9 / 6 | 7 → 7 / 43 | %84,5 | %55,0 | +0,0 | +2,3 |
| PG2-20261219-002951 | D18 | **İŞE YARAMADI** (fark yok) | +0,0 [-4,7, +4,7] | %58,9 → %58,9 | 6 / 6 | 7 → 6 / 43 | %86,8 | %55,0 | +0,0 | +2,3 |
| PG3-20261219-012853 | D22 | **İŞE YARAMADI** (pozitif eğilim) | +0,4 [-1,8, +2,6] | %75,7 → %76,1 | 10 / 8 | 16 → 15 / 152 | %95,0 | — | — | — |

## C01 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %47,5 (Δ -6,2 puan, %95 GA [-17,5, +5,0], McNemar p = 0.30).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %80,0'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 10 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -1,2 [-11,2, +8,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (2 soru en az bir modelde çözüldü, 5 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -6,2.
- **Bulgu (günlük):** Faz 1'de yalnız rehber cümle (annotation yok) B00'ın 6,2 puan altında kaldı.
- **Neden (yorum):** Olası neden: rehber cümle modele yeni bilgi vermiyor; B00 tekrarı aynı prompt'ta cevapların %20'sinin değiştiğini gösterdi, bu fark o oynamanın içinde. Rehber cümlenin zararı kanıtlanmadı, yararı da yok; sonraki fazlarda -ng (rehbersiz) varyantlar kullanıldı.

## D08 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %45,0 (Δ -8,8 puan, %95 GA [-17,5, -1,2], McNemar p = 0.07).
- Cevapların %83,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 9 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -3,8 [-13,8, +6,2] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte farklı: sonuç sağlam değil (sınırda).
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (1 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -8,8.
- **Bulgu (günlük):** Söylem ilişkisi etiketleme Faz 1'de B00'ı geçmedi; Faz E'de (D08-ng) zor 35 soruda −0,6 puan.
- **Neden (yorum):** Olası neden: bağlaç ilişkileri metinde zaten açık; modeller ilişkiyi görüyor ama hata soyut dersin seçiminde (Faz D: öz çıkarımı, son kıvrım, kanonik dersi reddetme).

## D07-rb — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %46,2 (Δ -7,5 puan, %95 GA [-17,5, +2,5], McNemar p = 0.18).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %80,0'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 10 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -2,5 [-13,8, +8,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (1 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -7,5.
- **Bulgu (günlük):** Kural tabanlı rol çıkarımı −7,5 puan (Faz 1); rehbersiz hali D07-rb-ng −11,2 (gürültünün ~2 katı).
- **Neden (yorum):** Olası neden: kural tabanlı roller (gerçek SRL değil) hatalı/eksik etiket üretebiliyor ve prompt'u uzatıyor; rehber cümleyi çıkarmak kaybı gidermedi, yani kayıp annotation'ın kendisinden geliyor.

## D06 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %43,8 (Δ -10,0 puan, %95 GA [-21,2, +0,0], McNemar p = 0.06).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %78,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 3 yanlış cevap düzeldi, 11 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -5,0 [-13,8, +3,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 19/40 (1 soru en az bir modelde çözüldü, 7 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -10,0.
- **Bulgu (günlük):** Bağımlılık ilişkileri Faz 1'de B00'ı geçmedi.
- **Neden (yorum):** Olası neden: sözdizimsel yapı modelin zaten çözebildiği bilgi; soyut ders seçimindeki hatayı hedeflemiyor.

## D04 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %48,8 (Δ -5,0 puan, %95 GA [-12,5, +2,5], McNemar p = 0.34).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %83,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 3 yanlış cevap düzeldi, 7 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ +0,0 [-8,8, +10,0] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 15/40 (2 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -5,0.
- **Bulgu (günlük):** WordNet üst kavramı −5 puan (Faz 1); rehbersiz hali D04-ng de −5.
- **Neden (yorum):** Olası neden: üst kavram etiketleri kelimenin sözlük kategorisini veriyor; sorular ise ders/benzetme düzeyinde soyut ilişki istiyor. Bilgi görevin hatasıyla aynı düzeyde değil. Fark gürültü tabanı içinde.

## D05 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %48,8 (Δ -5,0 puan, %95 GA [-13,8, +3,8], McNemar p = 0.42).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %78,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 9 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ +0,0 [-10,0, +8,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (2 soru en az bir modelde çözüldü, 5 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -5,0.
- **Bulgu (günlük):** WSD + WordNet −5 puan (Faz 1), rehbersiz hali −6,2.
- **Neden (yorum):** Olası neden: D04 ile aynı (sözcük düzeyi bilgi); Lesk anlam seçimi de hatalı anlam ekleyebiliyor. Fark gürültü tabanı içinde.

## D09 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %40,0 (Δ -13,8 puan, %95 GA [-25,0, -3,8], McNemar p = 0.02).
- Cevapların %27,5'i değişti: yöntem modelin kararını etkiliyor (yönü aşağıda).
- 4 yanlış cevap düzeldi, 15 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -8,8 [-18,8, +0,0] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte farklı: sonuç sağlam değil (sınırda).
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 20/40 (1 soru en az bir modelde çözüldü, 8 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -13,8.
- **Bulgu (günlük):** SRPE (D07-rb + D08) −12,5 puan (Faz 1), gürültünün ~2 katı.
- **Neden (yorum):** Olası neden: iki annotation türünün birleşimi prompt'u uzatıyor, dikkati olay ayrıntısına çekiyor.

## D10 — P1-20261203-233540 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %41,2 (Δ -12,5 puan, %95 GA [-23,8, -1,2], McNemar p = 0.02).
- Cevapların %76,2'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 3 yanlış cevap düzeldi, 13 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -7,5 [-17,5, +1,2] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte farklı: sonuç sağlam değil (sınırda).
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 17/40 (2 soru en az bir modelde çözüldü, 6 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -12,5.
- **Bulgu (günlük):** Yoğun annotation kontrolü −13,8 puan (Faz 1), en kötü koşul.
- **Neden (yorum):** Filtresiz yoğun annotation en çok zarar veren koşul: annotation miktarı arttıkça kayıp artıyor. Bu, 'daha fazla dilbilgisel bilgi = daha iyi' varsayımına karşı bir bulgu.

## D04-ng — P1-20261204-194509 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %48,8 (Δ -5,0 puan, %95 GA [-13,8, +3,8], McNemar p = 0.39).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %82,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 8 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ +0,0 [-11,2, +11,2] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 17/40 (2 soru en az bir modelde çözüldü, 6 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -5,0.
- **Bulgu (günlük):** Rehbersiz WordNet −5,0 (rehberli ile aynı).
- **Neden (yorum):** Hipotez (kayıp rehber cümleden geliyor) desteklenmedi; kayıp annotation'dan bağımsız da değil.

## D05-ng — P1-20261204-194509 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %47,5 (Δ -6,2 puan, %95 GA [-15,0, +1,2], McNemar p = 0.27).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %82,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 9 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -1,2 [-10,0, +8,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 1/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (1 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -6,2.
- **Bulgu (günlük):** Rehbersiz WSD+WordNet −6,2.
- **Neden (yorum):** Rehber cümleyi çıkarmak kaybı gidermedi.

## D07-rb-ng — P1-20261204-194509 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %42,5 (Δ -11,2 puan, %95 GA [-18,8, -2,5], McNemar p = 0.02).
- Cevapların %77,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 11 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -6,2 [-15,0, +2,5] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte farklı: sonuç sağlam değil (sınırda).
- Δ 0/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 15/40 (1 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -11,2.
- **Bulgu (günlük):** Rehbersiz rol çıkarımı −11,2 (gürültünün ~2 katı).
- **Neden (yorum):** Rehber cümle olmadan kayıp büyüdü: zarar annotation içeriğinden geliyor.

## D11 — P1-20261205-112440 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %43,8 (Δ -10,0 puan, %95 GA [-20,0, +0,0], McNemar p = 0.10).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %76,2'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 13 doğru cevap bozuldu: ağırlıkla bozma.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -5,0 [-15,0, +3,8] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 1/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 15/40 (2 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -10,0.
- **Bulgu (günlük):** Dönüm noktası çıkarımı −10 puan [−20, 0]; örneklemdeki 12 zor sorunun hiçbirini düzeltmedi.
- **Neden (yorum):** Faz D'de görülen 'son kıvrımı atlama' hatasına yönelikti ama işe yaramadı. Pilot modeller de güçlü modellerin seçtiği aynı yanlış şıkları seçiyor: hata modelden bağımsız, sorunun/etiketin kendisinde olabilir (etiket denetimi bekliyor).

## D11-ng — P1-20261205-112440 (Faz 1) · **İŞE YARAMADI**

- Doğruluk B00 %53,8 → yöntem %46,2 (Δ -7,5 puan, %95 GA [-16,2, +0,0], McNemar p = 0.11).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %86,2'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 8 doğru cevap bozuldu: ağırlıkla bozma.
- Değişen cevap oranı (%13,7) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %48,8) göre Δ -2,5 [-11,2, +5,0] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında -5,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 0/4 benchmark'ta ve 0/2 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 13/40 → yöntem 16/40 (0 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, dashboard'daki bütün modeller (lab modeli dashboard'da yok)): original %46,7, NER %47,9 (+1,3), NER+W2V %49,2 (+2,5). Bu yöntemin lab Δ'sı -7,5.
- **Bulgu (günlük):** Rehbersiz dönüm noktası −7,5 [−16,2, 0], gürültü tabanında.
- **Neden (yorum):** D11 ile aynı: zor sorularda düzeltme yok.

## X01 — PD-20261205-065740 (Faz D) · **İŞE YARAMADI**

- Doğruluk B00 %6,2 → yöntem %11,3 (Δ +5,1 puan, %95 GA [+0,0, +10,8], McNemar p = 0.08).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %81,9'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 15 yanlış cevap düzeldi, 6 doğru cevap bozuldu: ağırlıkla düzeltme.
- Δ 4/4 benchmark'ta ve 3/6 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 26/35 → yöntem 20/35 (9 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%6,2): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %5,2, NER %10,0 (+4,8), NER+W2V %10,0 (+4,8). Bu yöntemin lab Δ'sı +5,1. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Yapılandırılmış düşünce zinciri (teşhis koşulu) zor 35 soruda 210 cevabın 163'ünde (%78) orijinaldeki çoğunluk yanlış şıkkını tekrarladı.
- **Neden (yorum):** Bu bir NLP yöntemi değil, teşhis koşuludur (aynı soru, düşünce zinciriyle). Lab B00'a göre küçük, sınırda bir artış var; ama cevapların çoğu yine ortak yanlış şıkta kalıyor: akıl yürütme adımı sistematik hatayı büyük ölçüde düzeltmiyor. Hata kodlaması: etiket şüphesi baskın (19 soruda), gerçek hatalar öz çıkarımı (S1) ve sıralama (S4).

## D08-ng — PE-20261206-175100 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %6,3 → yöntem %5,7 (Δ -0,6 puan, %95 GA [-4,0, +3,4], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %87,4'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 6 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%12,6) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 1/4 benchmark'ta ve 1/5 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 26/35 → yöntem 29/35 (1 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%6,3): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %3,4, NER %9,1 (+5,7), NER+W2V %9,1 (+5,7). Bu yöntemin lab Δ'sı -0,6. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Zor 35 soru × 5 güçlü model: −0,6 [−4,0, 3,4]; 5 düzeltme / 6 bozma; cevapların %87–89'u B00 ile aynı.
- **Neden (yorum):** Bağlaç ilişkisini açıkça yazmak modelin seçtiği yanlış şıkkı değiştirmiyor; hata bağlaç/ilişki düzeyinde değil, soyut dersin seçiminde.

## D13-ng — PE-20261206-175100 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %6,3 → yöntem %4,0 (Δ -2,3 puan, %95 GA [-5,7, +1,1], McNemar p = 0.39).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %87,4'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 8 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%12,6) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 0/4 benchmark'ta ve 1/5 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 26/35 → yöntem 28/35 (3 soru en az bir modelde çözüldü, 5 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%6,3): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %3,4, NER %9,1 (+5,7), NER+W2V %9,1 (+5,7). Bu yöntemin lab Δ'sı -2,3. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Bağlaç yan cümlelerine NER/POS: −2,3 [−5,7, 1,1]; 4 düzeltme / 8 bozma.
- **Neden (yorum):** Varlık/sözcük türü etiketi soyut anlam hakkında bilgi taşımıyor (eski D02 NER'in dashboard'daki etkisizliğiyle tutarlı); bağlaçla sınırlamak bunu değiştirmedi.

## D14-ng — PE-20261206-175100 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %6,3 → yöntem %5,1 (Δ -1,1 puan, %95 GA [-4,6, +2,3], McNemar p = 0.77).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %88,6'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 7 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%11,4) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 1/4 benchmark'ta ve 1/5 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 26/35 → yöntem 27/35 (3 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%6,3): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %3,4, NER %9,1 (+5,7), NER+W2V %9,1 (+5,7). Bu yöntemin lab Δ'sı -1,1. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Bağlaç yan cümlelerine NER + GloVe komşuları: −1,1 [−4,6, 2,3]; 5 düzeltme / 7 bozma.
- **Neden (yorum):** Kelime komşuları (eski D03'ün sınırlı hali) yüzey benzerliğini artırıyor; zor sorulardaki hata zaten yüzeysel çekim (literalizm) olduğu için yardım etmiyor.

## D15-ng — PE-20261206-182430 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %6,7 (Δ +1,9 puan, %95 GA [+0,0, +4,8], McNemar p = 0.73).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %84,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 5 yanlış cevap düzeldi, 3 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ +1,9 [-1,9, +5,7] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 1/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 30/35 → yöntem 28/35 (2 soru en az bir modelde çözüldü, 0 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı +1,9. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Danışman önerisi (yalnız bağlaçların eş anlamlıları): +1,9 [0,0, 4,8]; 5 düzeltme / 3 bozma, net +2 cevap; cevapların %83–85'i B00 ile aynı.
- **Neden (yorum):** Şimdiye kadarki tek pozitif eğilim ama gürültü tabanında: aynı sorular (100319, 200580, 300111) bir modelde düzelip başka modelde bozuluyor. Daha büyük örneklemde (C3 benzeri) test edilmeden kazanım iddia edilemez.

## D16-ng — PE-20261206-182430 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %3,8 (Δ -1,0 puan, %95 GA [-6,7, +5,7], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %82,9'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 5 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,0 [-7,6, +5,7] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 1/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 30/35 → yöntem 32/35 (3 soru en az bir modelde çözüldü, 5 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,0. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Eş anlamlı bağlaçlı şıkka öncelik: −1,0 [−6,7, 5,7]; ARN'de −13,3.
- **Neden (yorum):** Ücretsiz ön kontrol bunu öngördü: eş anlamlı bağlaç paylaşan şık altınla şans düzeyinde örtüşüyor (%33, şans %35; ARN'de şansın altında). 'Öncelik ver' kuralı modeli yüzeysel benzer şıkka itiyor.

## CDPE_V1_MINIMAL — PE-20261206-221555 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %2,9 (Δ -1,9 puan, %95 GA [-6,7, +2,9], McNemar p = 0.69).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %82,9'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 4 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,9 [-7,6, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 30/35 → yöntem 32/35 (2 soru en az bir modelde çözüldü, 4 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,9. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Zor 35 soru × 3 model: −1,9 [−6,7, 2,9]; 2 düzeltme / 4 bozma; ARN −13,3. Hikâyelerin %97'sinde, şıkların hepsinde bağlaç bulundu (kapsam sorunu yok).
- **Neden (yorum):** Bağlaç ve aday ilişki bilgisi modele ulaştı ama seçtiği şıkkı çoğu soruda değiştirmedi. Bu sorulardaki hata (Faz D) birbirine yakın dersler/atasözleri arasında seçim ve hikâyenin özünü çıkarma; bağlaç ilişkisi bu ayrımı yapan bilgiyi taşımıyor (ör. soru 87: 'Make haste slowly' / 'Haste makes waste' — şıklarda bağlaç yok, hikâyede yalnız 'but'). Aynı sorularda D08-ng (benzer ilişki etiketi) −0,6, D15-ng +1,9 ile tutarlı.

## CDPE_V1_SEMANTIC — PE-20261206-221555 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %3,8 (Δ -1,0 puan, %95 GA [-4,8, +2,9], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %87,6'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 3 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%12,4) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,0 [-4,8, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 2/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 30/35 → yöntem 31/35 (2 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,0. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Zor 35 soru × 3 model: −1,0 [−4,8, 2,9]; 2 düzeltme / 3 bozma; ortalama +680 token.
- **Neden (yorum):** İlişkilerin anlamsal açıklaması MINIMAL'den biraz iyi ama B00'ı geçmiyor. BB'deki +11,1 tek cevaptır (BB'de 3 soru × 3 model). Açıklama genel bir okuma talimatı; doğru dersi yanlıştan ayıran bilgiyi vermiyor.

## CDPE_V1_EXTENDED — PE-20261206-221555 (Faz E) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %3,8 (Δ -1,0 puan, %95 GA [-4,8, +2,9], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %86,7'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 3 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%13,3) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,0 [-4,8, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 30/35 → yöntem 31/35 (2 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,0. Bu sorular dashboard'daki original doğruluğu düşük (≤ %20) olduğu için seçildi; dashboard NER/NER+W2V farkının pozitif çıkması büyük ölçüde seçim etkisidir (ortalamaya dönüş), NER'in bu sorularda işe yaradığını göstermez. Lab B00 ve yöntem aynı anda yeniden ölçüldüğü için lab Δ bu etkiden arınmıştır.
- **Bulgu (günlük):** Zor 35 soru × 3 model: −1,0 [−4,8, 2,9]; 2 düzeltme / 3 bozma; ortalama +948 token.
- **Neden (yorum):** Benzer/karşıt işlevli bağlaçlar ve sentaktik ipuçları eklemek SEMANTIC'e bir şey katmadı; daha uzun prompt daha fazla bozma getirmedi ama düzeltme de getirmedi.

## D25 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %5,7 (Δ +1,0 puan, %95 GA [-5,7, +8,6], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %84,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 6 yanlış cevap düzeldi, 5 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ +1,0 [-5,7, +7,6] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 2/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 31/35 (3 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı +1,0.

## D22 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %2,9 (Δ -1,9 puan, %95 GA [-7,6, +2,9], McNemar p = 0.69).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %89,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 4 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%10,5) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,9 [-6,7, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 32/35 (2 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,9.

## D18 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %4,8 (Δ +0,0 puan, %95 GA [-4,8, +4,8], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %93,3'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 2 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%6,7) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ +0,0 [-2,9, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 30/35 (2 soru en az bir modelde çözüldü, 1 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı +0,0.

## D21 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %2,9 (Δ -1,9 puan, %95 GA [-6,7, +2,9], McNemar p = 0.69).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %89,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 2 yanlış cevap düzeldi, 4 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%10,5) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,9 [-6,7, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 1/4 benchmark'ta ve 1/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 32/35 (2 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,9.

## D19 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %2,9 (Δ -1,9 puan, %95 GA [-7,6, +2,9], McNemar p = 0.73).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %86,7'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 3 yanlış cevap düzeldi, 5 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%13,3) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ -1,9 [-6,7, +2,9] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 0/4 benchmark'ta ve 0/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 32/35 (2 soru en az bir modelde çözüldü, 3 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı -1,9.

## D24 — PG1-20261219-002935 (Faz G1) · **İŞE YARAMADI**

- Doğruluk B00 %4,8 → yöntem %5,7 (Δ +1,0 puan, %95 GA [-4,8, +7,6], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %83,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 4 yanlış cevap düzeldi, 3 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- B00 tekrarına (aynı prompt, 2. çekiliş: %4,8) göre Δ +1,0 [-3,8, +6,7] → İŞE YARAMADI. B00'ın kendisi iki çekiliş arasında +0,0 puan oynadı. Karar iki çekilişte de aynı.
- Δ 2/4 benchmark'ta ve 1/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 31/35 → yöntem 30/35 (3 soru en az bir modelde çözüldü, 2 soru hiçbir modelde çözülemez hâle geldi).
- Taban doğruluk çok düşük (%4,8): zor kümede modeller çoğunlukla ortak bir yanlış şıkta birleşiyor (Faz D); düzeltme alanı dar ve hata sistematik.
- Dashboard (aynı sorular, aynı modeller): original %2,9, NER %8,6 (+5,7), NER+W2V %9,5 (+6,7). Bu yöntemin lab Δ'sı +1,0.

## D25 — PG2-20261219-002951 (Faz G2) · **İŞE YARAMADI**

- Doğruluk B00 %58,9 → yöntem %58,1 (Δ -0,8 puan, %95 GA [-5,4, +3,9], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %87,6'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 6 yanlış cevap düzeldi, 7 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%12,4) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 0/4 benchmark'ta ve 1/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 7/43 → yöntem 7/43 (2 soru en az bir modelde çözüldü, 2 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, aynı modeller): original %55,0, NER %55,0 (+0,0), NER+W2V %57,4 (+2,3). Bu yöntemin lab Δ'sı -0,8.

## D22 — PG2-20261219-002951 (Faz G2) · **İŞE YARAMADI**

- Doğruluk B00 %58,9 → yöntem %61,2 (Δ +2,3 puan, %95 GA [-2,3, +7,0], McNemar p = 0.61).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %84,5'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 9 yanlış cevap düzeldi, 6 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Δ 2/4 benchmark'ta ve 2/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 7/43 → yöntem 7/43 (1 soru en az bir modelde çözüldü, 1 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, aynı modeller): original %55,0, NER %55,0 (+0,0), NER+W2V %57,4 (+2,3). Bu yöntemin lab Δ'sı +2,3.

## D18 — PG2-20261219-002951 (Faz G2) · **İŞE YARAMADI**

- Doğruluk B00 %58,9 → yöntem %58,9 (Δ +0,0 puan, %95 GA [-4,7, +4,7], McNemar p = 1.00).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %86,8'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 6 yanlış cevap düzeldi, 6 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%13,2) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 1/4 benchmark'ta ve 2/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 7/43 → yöntem 6/43 (3 soru en az bir modelde çözüldü, 2 soru hiçbir modelde çözülemez hâle geldi).
- Dashboard (aynı sorular, aynı modeller): original %55,0, NER %55,0 (+0,0), NER+W2V %57,4 (+2,3). Bu yöntemin lab Δ'sı +0,0.

## D22 — PG3-20261219-012853 (Faz G3) · **İŞE YARAMADI**

- Doğruluk B00 %75,7 → yöntem %76,1 (Δ +0,4 puan, %95 GA [-1,8, +2,6], McNemar p = 0.81).
- Güven aralığı sıfırı kapsıyor: fark rastlantısal oynamadan ayırt edilemiyor.
- Cevapların %95,0'i B00 ile aynı şık: eklenen bilgi modelin kararını çoğu soruda değiştirmedi.
- 10 yanlış cevap düzeldi, 8 doğru cevap bozuldu: değişimler iki yöne de gidiyor (yönsüz oynama).
- Değişen cevap oranı (%5,0) aynı prompt'un kendi tekrarındaki değişim oranını (%13,0, 185 cevap) aşmıyor: yöntem, B00'ı yeniden çalıştırmaktan daha fazla cevap değiştirmiyor.
- Δ 1/3 benchmark'ta ve 2/3 modelde pozitif.
- Hiçbir modelin çözemediği soru: B00 16/152 → yöntem 15/152 (2 soru en az bir modelde çözüldü, 1 soru hiçbir modelde çözülemez hâle geldi).
