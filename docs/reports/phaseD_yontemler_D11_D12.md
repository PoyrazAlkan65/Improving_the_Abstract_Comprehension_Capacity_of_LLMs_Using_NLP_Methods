# Faz D sonrası yöntemler: D11 ve D12 (2026-12-05)

Ücretsiz çalışma, API çağrısı yok. Testler 71/71 (`tests/test_nlp.py`, `tests/test_prompts_leakage.py`).

## D11: Anlatı dönüm noktası çıkarımı (`lab/nlp/turning.py`)
Hedef S1 hatası (öz yanlış çıkarılıyor, son kıvrım atlanıyor). Yorum üretmez, yalnızca metinden alıntı yapar:
- **ENDING:** son cümle; çok kısaysa son iki cümle. Her metinde vardır.
- **TURN:** but, however, yet, instead, still, suddenly, only to … gibi bağlaçlardan sonraki yan cümle. Sondakilere öncelik verilir, en fazla 3.
- **RESOLUTION:** hikâyenin ikinci yarısındaki finally, in the end, at last, eventually … işaretleri.
- **CLOSING_SPEECH:** son iki cümlede ya da son çeyrekte biten doğrudan konuşma. Çift ve tek tırnak tanınır.

Hedef `question_only`. `D11-ng` (rehber cümlesiz) varyantı da var.

Etiketi sağlam 8 soruda gözle kontrol: 200695'te (6 modelin de kaçırdığı Tilki–Tavşan sahnesi) ENDING tam olarak Tilki'nin son sözünü veriyor. 200159'da CLOSING_SPEECH çalının sözünü yakalıyor. Bilinen sınır: kanonik dersin metinde hiç geçmediği sorularda (300186 "son anda") D11 yalnızca konumu gösterebilir, anlam eşlemesini yapamaz.

## D12: Yüzeysel örtüşme işareti (`lab/nlp/overlap.py`)
Hedef literalizm. Her seçenek için hikâyeyle ortak içerik lemması sayılır (örtüşme katsayısı) ve ortak özel adlar listelenir. En yüksek skor ikinciden ≥0,15 fazlaysa ve ≥0,30 ise o seçenek `[highest surface overlap]` ile işaretlenir. Prompt'a şu not eklenir: "reflects shared wording, not shared meaning".
- Hikâye ile seçenekleri birlikte alan ilk yöntem bu: `enrich_pair(text, choices, config)`. Altın cevap ve meta (choice_classes dahil) verilmez; yeni sızıntı testi bunu doğruluyor.
- Hedef sabit `choices_only` (pipeline'da `target` olarak kaydedilir).

### Ücretsiz ön kontrol: D12 gerçek veride ne işaretliyor?
| Veri seti | n | En yüksek örtüşme = altın | Şans | İşaretlenen | İşaretli = altın |
|---|---|---|---|---|---|
| BIG-bench | 100 | 27 | 20 | 29 | 10 |
| ARN | 100 | 46 | 50 | 9 | 5 |
| MORABLES | 100 | 22 | 20 | 23 | 7 |
| AnaloBench | 100 | 46 | 25 | 0 | 0 |

Faz D'nin 35 zor sorusunda en yüksek örtüşmeli şık 12 soruda modellerin çoğunluk yanlışıyla aynı, 10 soruda altınla aynı. İşaret yalnız 4 soruda tetikleniyor; çoğunluk yanlışını yakaladığı 2 soru (64, 100351) zaten etiket şüphesi "evet" ya da "belirsiz" olan sorular.

**Yorum (ön bulgu, kanıt değil):**
- Modellerin literalizmi büyük ölçüde **kelime düzeyinde değil.** MORABLES çeldiricileri hikâyenin kelimelerini değil, olayını ya da sıfatını başka sözcüklerle taşıyor; lemma örtüşmesi bunu yakalamıyor.
- AnaloBench'te yüzeysel örtüşme altını **destekliyor** (%46'ya karşı %25 şans). Burada "yüksek örtüşme şüphelidir" mesajı zarar verebilir; işaret orada hiç tetiklenmiyor, ama skorlar yine prompt'a giriyor.
- D12 haliyle zayıf bir müdahale. Pilot yapılacaksa yalnız MORABLES ve BIG-bench'te denemek mantıklı. Daha güçlü bir sürüm için anlam düzeyinde örtüşme gerekir; kural çerçevesinde bu, mevcut D03'teki gibi Word2Vec benzerliği olabilir.

## Etiket denetimi tablosu
`docs/reports/phaseD_etiket_denetimi.xlsx` (`python -m lab.label_review`): 35 soru, önce şüphe=evet (19), sonra belirsiz (8), sonra sağlam (8).
- Hikâye ve şıklar yer alır; altın şık yeşil, çoğunluk yanlışı kırmızı.
- Model seçimleri ve kodlayıcı gerekçesi de tabloda.
- Sarı sütunlar denetçi içindir: KARAR (Etiket doğru / tartışmalı / yanlış / emin değilim), daha iyi şık, not.

Doldurulan dosya `python -m lab.label_review --read <xlsx>` ile özetlenir.
