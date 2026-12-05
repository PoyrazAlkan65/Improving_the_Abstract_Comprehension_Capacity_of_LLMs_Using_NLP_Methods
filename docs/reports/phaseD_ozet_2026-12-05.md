# Faz D ve B00 tekrarı — özet (2026-12-05)

Ayrıntı: `phaseD_diagnosis_PD-20261205-065740.md` (soru tablosu) · kodlama verisi `phaseD_coding/` · günlük `../EXPERIMENT_LOG.md` (2026-12-05).

## B00 tekrarı (gürültü tabanı)
`P1-20261205-064336`, repeat_id=1, 80 çağrı, $0.005. Aynı prompt'un tekrarında (soru, model) cevaplarının **%20'si (16/80) değişti**; doğruluk %53,8 → %48,8.
- C01 (−6,2), D04/D05 (−5) ve -ng varyantları gürültü sınırı içinde, "bozuyor" sonucu desteklenmiyor.
- D09/D10 (−12,5/−13,8) ve D07-rb-ng (−11,2) gürültünün ~2 katı, muhtemelen gerçek kayıp.

## Faz D: zor sorularda düşünce zinciri (X01)
35 soru (orijinal doğruluk ≤%20) × 6 tez modeli = 210 çağrı, API hatası 0, **$3,38** (`PD-20261205-065740` + kalibrasyon `PD-20261205-065646`).

- **CoT hatayı düzeltmiyor:** doğruluk 26/210 (%12,4; orijinal %6,0, kısmen ortalamaya dönüş). Cevapların **%78'i** orijinal çoğunluk yanlış şıkkının aynısı, yani hata sistematik.
- **Etiket şüphesi baskın:** LLM kodlayıcılara göre 35 sorunun 19'unda modelin seçimi en az altın etiket kadar savunulabilir, 8'i belirsiz, yalnız 8'inde etiket sağlam.
  - BIG-bench 64/85/87: neredeyse eş anlamlı atasözleri var ("He who hesitates is lost" hikâyeye en az altın cevap kadar uyuyor).
  - AnaloBench: altın eş çoğu zaman genişletilmiş hikâyede artık görünmeyen tek bir kaynak cümleye dayanıyor (300274, 300282, 300335).
  - Etiket şüphesi "evet": BB 64, 85, 87 · ARN 100089, 101095 · MOR 200166, 200459, 200464, 200470, 200558, 200580 · ANB 300035, 300114, 300205, 300258, 300274, 300282, 300318, 300335.
  - Belirsiz: ARN 100319, 100351 · MOR 200224, 200473 · ANB 300047, 300063, 300080, 300279.
  - Sağlam: ARN 100690 · MOR 200057, 200159, 200623, 200695 · ANB 300107, 300111, 300186.
- **Etiketi sağlam 8 soruda gerçek hatalar:**
  - Öz yanlış çıkarılıyor (S1, 14 cevap): son kıvrım/ironi (coda) atlanıyor, ders ana olay örgüsünden çıkarılıyor. Örnek 200695: 6 model de son Tilki–Tavşan sahnesini görmüyor.
  - Sıralama hatası (S4, 12 cevap): doğru şıkkın uyduğu görülüyor ama başka şık tercih ediliyor. Örnek 300186: beş model "son anda" bağlantısını fark edip maratonu seçiyor.
- **Ortak karakteristik (literalizm):** metinde kelimesi/olayı geçen ders seçiliyor, kanonik-metaforik ders "fazla zorlama" diye reddediliyor. MORABLES yanlışlarını çeken çeldiriciler: based_on_adjectives 33, partial_story 16, injected_adjectives 12, similar_characters 0.
- Diğer davranışlar: yakın eş anlamlılarda "daha eksiksiz/nedensel" olanı seçme; hikâyenin açıkça söylediği gerekçe/duyguya eşleme (AnaloBench'te dönüm cümlesi kaçıyor); ARN'de konu çekimi.
- **Model imzaları:** Grok en bağımsız (uymayınca cevap vermemeyi seçebiliyor). Opus ve DeepSeek hemen her zaman metne en yakın şıkkı seçiyor. Llama genel geçer ahlak dersleri yazıyor. Gemini güvenle zorlama yapısal eşlemeler kuruyor. GPT-5.2 "kısmen uyuyor" deyip yine o şıkkı seçiyor.

Uyarı: etiket şüphesi ve hata adımı kodlaması LLM yargısıdır; tezde kullanılmadan önce insan doğrulaması gerekir.

## Açık kararlar (kullanıcıda)
1. **Etiket denetimi (ücretsiz):** şüpheli/belirsiz 27 soruyu kullanıcı veya danışman doğrulayacak; onaylananlar "etiket tartışmalı" olarak ayrılacak. Bu kendi başına bir tez bulgusu olur: "tüm modellerin başarısız olduğu soruların çoğu benchmark gürültüsü."
2. **Gerçek hatalar için NLP yöntemi adayları** (kural tabanlı, generatif LLM yok; CLAUDE.md'ye uygun):
   - Anlatı dönüm noktası çıkarımı: son cümle, zıtlık bağlaçlarından ("but", "however", "finally") sonraki kısım, sondaki doğrudan konuşma. Hedef: S1 (öz çıkarımı).
   - Yüzeysel örtüşme işareti: şık ile hikâye arasındaki kelime/varlık örtüşmesi; çok yüksek örtüşme "metinden kopyalanmış olabilir" diye işaretlenir. Hedef: literalizm ve MORABLES çeldiricileri.
   - Test: ucuz pilot modellerle, zor ve kolay sorularda, B00 tekrarlarıyla birlikte.
3. **Commit:** kod değişiklikleri (faz D, X01, `parse_final_answer`, `--methods` boş liste, `tests/test_diagnostic.py`; 56/56 test geçiyor) ve bu raporlar commit edilmedi. Değişiklikler sunucu klonuna scp ile kopyalandı.
