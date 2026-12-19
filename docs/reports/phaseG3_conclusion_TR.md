# Faz G3 — D22 bağımsız doğrulamasının sonucu (2026-12-19)

Ön kayıt: `phaseG3_preregistration_TR.md` (commit `f9f2e8d`, koşudan önce). Sayılar: `phaseG_results_TR.md` (G3 bölümü), `phaseG/g8_results.json`, resmi karar: `lab_yontem_kararlari.md`.

## Koşu
`PG3-20261219-012853`: 152 yeni soru (ARN 50, MORABLES 90, AnaloBench 12) × GPT-5.2 / Llama-4-Scout / DeepSeek-R1 × (B00 + D22) = **912 çağrı**, API hatası 0, **$2,060** (tahmin $2,17–3,0, tavan $3,90).

## Ön kayıtlı sonuç

| Hipotez | n | B00 → D22 | Δ puan [%95 GA] | Düzelen / bozulan | Holm p | Karar |
|---|---|---|---|---|---|---|
| **H1:** G3 tümü | 456 | %75,7 → %76,1 | +0,4 [−1,5, +2,4] | 10 / 8 | 1,0 | **Pozitif ama sonuçsuz → doğrulanmadı** |
| **H2:** MORABLES | 270 | %78,5 → %78,5 | 0,0 [−1,9, +2,2] | 4 / 4 | 1,0 | **Doğrulanmadı** |

Resmi `lab.verdict`: **İŞE YARAMADI** (pozitif eğilim), Δ +0,4 [−1,8, +2,6]. Bootstrap tohumu ve tekrar sayısı farklı olduğu için GA biraz farklı.

## Yorum
1. **G2'deki sinyal tekrarlanmadı.** G2'nin MORABLES alt kümesinde görülen +10,0 puan (30 gözlem, keşifsel), 3 kat daha büyük bağımsız bir MORABLES örnekleminde 0,0 [−1,9, +2,2] oldu. Bu, küçük alt gruplarda seçilen etkinin bağımsız veride küçülmesinin (kazananın laneti / ortalamaya dönüş) tipik bir örneği. Ön kayıt ve bağımsız küme tam da bunu ayırt etmek için yapıldı.
2. **Bu "bilgilendirici bir sıfır" sonucu.** GA dar: D22'nin bu modellerde ve görevlerde gerçek bir etkisi varsa bile büyük olasılıkla **+2,4 puandan küçük**. G2 ile G3 birleştirildiğinde (betimsel) Δ +0,9 [−1,0, +2,7].
3. **D22 cevapları neredeyse hiç değiştirmiyor.** Cevapların %95,0'i B00 ile aynı. Aynı prompt'un eşzamanlı tekrarında değişim %3,8. Yöntem uygulandığında Δ +0,8 [−2,0, +4,1].
4. AnaloBench'te +5,6 (36 gözlem, 2 düzeltme / 0 bozulma) gözlendi. Yalnız betimsel; ön kayıtta karar vermeyen bir alt grup ve n çok küçük.

## Faz G bütünü
| Deney | Çağrı | Harcama | Sonuç |
|---|---|---|---|
| G1 (35 zor soru, 6 yöntem + yeni B00) | 735 | $2,357 | hiçbir yöntem ayrışmadı |
| G2 (43 dengeli soru, 3 yöntem) | 516 | $1,719 | H1 (D25) desteklenmedi; D22 +2,3 sonuçsuz |
| G3 (152 bağımsız soru, D22) | 912 | $2,060 | D22 doğrulanmadı (+0,4 [−1,5, +2,4]) |
| **Toplam** | **2.163** | **$6,136** | onaylanan $8'in %77'si; kalan $1,86 |

Lab toplamı $16,904 / $20,75.

## Tez için anlamı
- Faz 1'den G3'e kadar **32 yöntem değerlendirmesinin hiçbiri** B00'ı anlamlı biçimde geçmiyor. Bunlar kural tabanlı ve NLP tabanlı yöntemler: genel, bağlaç tabanlı, hedefli anlatı yapısı ve uyarlanabilir yönlendirme.
- En umut verici aday (D22), önceden kayıtlı bağımsız doğrulamada da tutmadı. Bu, tezin negatif sonucunu (yön B) "denenmedi" itirazına karşı güçlendiriyor: en iyi aday bağımsız veride, yeterli güçle (MDE ≈ 3,5 puan) test edildi.
- Doğru ifade: *"Hedefli, kural tabanlı NLP yapı bilgisinin prompt'a eklenmesi, güçlü LLM'lerin soyut anlatı anlama doğruluğunu ≈ 2–3 puandan büyük ölçüde değiştirmiyor."* Bu, "NLP hiçbir koşulda işe yaramaz" iddiası değildir.

## Sınırlılıklar
- Yalnız 3 model. BIG-bench G3'te yok (kaynak dosya repo'da değil). AnaloBench'te bağımsız soru yalnız 12.
- Çeldirici metinlerinin bir kısmı mevcut sorularla ortak (ön kayıtta belirtildi). Sorgu anlatısı, doğru seçenek ve gizli ders yeni.
- spaCy küçük modeli ve elle yazılmış sözlükler; daha güçlü bir ayrıştırıcı farklı sonuç verebilir.

## Sapmalar
Yok. Koşu, analiz ve karar kuralı ön kayıttaki gibi uygulandı.
