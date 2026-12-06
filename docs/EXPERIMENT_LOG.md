# Deney günlüğü

Saatler UTC. Her kayıt: ne yapıldı · sonuç · maliyet · onay.

## 2026-12-03
- **TASK 02 bütünlük kontrolü** (salt-okunur): 7 run × 1800 = 12.600, tekrar yok, `is_correct` tutarlı, hata yalnız grok-3'te 4 satır. Maliyet $0.
- **Migration 004** uygulandı (yalnız `lab_*` tabloları). Yedek: `~/backups/tez/tez_db_ONCESI_LAB_20261203_225903.dump` (13 MB). Sonrasında `model_responses` = 12.600 (değişmedi).
- **Faz 0** (`validate`, 400 soru × 7 yöntem, question_only): NLP hatası %0, orijinal metin korunumu %100, span hatası 0, toplam ~19 sn. Rapor: `docs/reports/phase0_validation.md`. Maliyet $0.
  - Geliştirme sırasında bulunan hata: spaCy token kimliği karşılaştırması (`is`) kök düğümde sonsuz döngüye yol açıyordu; indeks karşılaştırmasıyla düzeltildi (ilk çalıştırma iptal edildi).
  - D07-rb/D09/D10 1.1.0: no/nothing/without olumsuzlukları Negation rolüne eklendi. Olumsuzluk korunumu ölçümündeki regex hatası düzeltildi.
- **Fiyat snapshot** (`prices --refresh`): pilot modeller katalogda mevcut (nemotron-3.5-lightning-free $0/$0, gpt-6-luna $0.10/$0.50).
- **Faz 1 manifesti** `phase1_seed42_v1`: 4 × (2 kolay / 4 orta / 4 zor), fallback yok.
- **Faz 1 dry-run** `P1-20261203-232602`: 720 istek (B00 + C01 + 7 yöntem × 40 × 2 model), tahmini $0.14 / bütçe $0.50. **API çağrısı yapılmadı.** Bir önceki dry-run kaydı (`P1-20261203-232137`, prompt'lar kaydedilmeden oluşturulmuştu) silinip yeniden planlandı.

## 2026-12-04
- **Faz 1 çalıştırma onayı** (kullanıcı: "2 hepsini test et" → smoke test atlanıp Faz 1'in tamamı).
- `P1-20261203-232602` ilk dakikada **durduruldu** (40 çağrı, $0.0048): Nemotron 20 çağrının 11'inde `max_tokens=2048` sınırında reasoning içinde kesildi. Luna sorunsuzdu (ort. 140 output token). Durum `paused`.
- Düzeltme (commit 0d9c06f): Nemotron `max_tokens=16384`, timeout 300 sn, output tahmini kalibre edildi (Luna 200, Nemotron 2000). Yeni plan `P1-20261203-233540`: 720 istek, 20 Luna sonucu yeniden kullanıldı.
- **`P1-20261203-233540` tamamlandı**: 700 çağrı, API hatası 0, ~55 dk. Bu çalıştırmada $0.049, Faz 1 toplam $0.0538, lab toplam $0.054.
  - Nemotron ort. ~3.500 output token (en fazla 16.384), ~67 sn/çağrı. 360 çağrının 16'sı yine sınırda kesildi, 2'si parse hatası (%5).
  - Sonuç: **hiçbir koşul B00'ı geçmedi.** C01 (yalnız rehber cümle) −6,2 pp. Yöntemlerin C01'e göre farkı −7,5 … +1,2 pp. D04/D05 −5 pp (C01'e göre +1,2), D09/D10 en kötü (−12,5/−13,8). Kazanım yalnız MORABLES'ta pozitif.
  - Kurallara göre mekanik öneri D05, D04, D07-rb; hepsi için "bozma > onarma" uyarısı var. **Faz 2 onayı verilmedi**, kullanıcı kararı bekleniyor.
  - Rapor: `docs/reports/phase1_report_P1-20261203-233540.md`.
- **Faz 1b — rehbersiz annotation** (kullanıcı: "2 ile devam et"). Commit 81e93d3 ile `Dxx-ng` varyantları eklendi (B00 + annotation bölümü + not, GUIDANCE yok; NLP çıktısı ortak). Deney `P1-20261204-194509`: D04/D05/D07-rb ve -ng varyantları, aynı 40 soru. 400 sonuç yeniden kullanıldı, 240 yeni çağrı, API hatası 0, $0.0171.
  - Δ (pp, B00'a göre): D04-ng −5,0 (D04 −5,0) · D05-ng −6,2 (D05 −5,0) · D07-rb-ng −11,2 (D07-rb −7,5).
  - **Hipotez desteklenmedi:** rehber cümleyi çıkarmak kaybı gidermiyor; -ng varyantları eşit ya da daha kötü. Kayıp yalnız rehber cümleden gelmiyor.
  - Dikkat: tüm koşullar aynı tek B00 çalıştırmasıyla karşılaştırılıyor ve hepsi negatif. B00 şanslı bir çekilişse (reasoning modellerinde temperature 0 da deterministik değil) bu sistematik negatifliği açıklayabilir. Gürültü tabanını ölçmek için B00 tekrarı (repeat_id=1, 80 çağrı, ~$0.003) önerildi; kullanıcı onayı bekleniyor.
  - Rapor: `docs/reports/phase1_report_P1-20261204-194509.md`. Lab toplam harcama $0.071.

## 2026-12-05
- **B00 tekrarı / gürültü tabanı** (kullanıcı onayı: "B00 tekrarını çalıştır"). `plan --methods` boş listeyi kabul edecek şekilde düzeltildi (yalnız B00). Deney `P1-20261205-064336`, repeat_id=1, 80 çağrı, hata 0, $0.0050.
  - B00 #1 → #2: Luna 22→21/40, Nemotron 21→18/40 (2 kesik/parse); toplam %53,8 → %48,8. **Aynı prompt'ta (soru, model) cevaplarının %20'si (16/80) değişti.**
  - Sonuç: C01 (−6,2), D04/D05 (−5,0), D04-ng/D05-ng farkları gürültü tabanı içinde; "bozuyor" sonucu desteklenmiyor. D09/D10 (−12,5/−13,8) ve D07-rb-ng (−11,2) gürültünün ~2 katı.
- **Yön değişikliği (kullanıcı):** tüm modellerin çözemediği sorulara odaklan; düşünce zinciriyle hata adımını bul; ortak hatayı telafi eden NLP yöntemi ara.
- Ücretsiz analiz (`model_responses`, orijinal prompt): 6 modelin tamamının yanlış yaptığı 19 soru (AnaloBench 8, MORABLES 5, ARN 3, BIG-bench 3); doğruluk ≤%20 olan 35 soru. 19 sorunun 14'ünde modeller **aynı yanlış şıkta** birleşiyor (iki çekilişte de).
- **Faz D (teşhis)** eklendi: koşul `X01` (B00 + yapılandırılmış düşünce zinciri: öz → seçenek analizi → karar; son satır `Answer:`), manifest `phaseD_seed42_v1` = orijinal doğruluğu ≤0,20 olan 35 soru, 6 tez modeli, bütçe $4. Son `Answer:` satırı ayrıştırılır (`parse_final_answer`). Testler 56/56.
  - Dry-run `PD-20261205-065631`: 210 istek, tahmin $4,33 (bütçe aşımı → çalıştırılmadı). Kalibrasyon `PD-20261205-065646` (bütçe $0,13): 5 çağrı, $0,063 (gerçek maliyet tahminin ~%25–75'i).
  - Tam çalıştırma `PD-20261205-065740`: 205 yeni çağrı, API hatası 0, $3,31 (Grok-4.7 $1,35). Faz D toplam $3,38; lab toplam ≈ $3,46 / $5.
  - Sonuç: CoT ile doğruluk 26/210 (%12,4; aynı sorularda orijinal %6,0 — seçim düşük doğruluğa göre yapıldığı için kısmen ortalamaya dönüş). Model: GPT-5.2 6, Grok 6 (3 cevapsız), Llama 5, Opus 4, Gemini 3, R1 2 /35. **210 cevabın 163'ü (%78) orijinaldeki çoğunluk yanlış şıkkıyla aynı** → hata düşünce zinciriyle düzelmiyor, sistematik.
  - Hata adımı kodlaması (LLM kodlayıcı, insan doğrulaması bekliyor): S5 etiket şüphesi 116, S1 öz yanlış 32, doğru 26, S2 doğru şık yanlış okunmuş 13, S4 sıralama 13, S3 yüzeysel 7, parse 3. Soru düzeyinde etiket şüphesi: evet 19, belirsiz 8, hayır 8. Etiketi sağlam 8 soruda baskın hata S1 (14) ve S4 (12).
  - Tekrarlayan davranışlar: (1) metinde izlenebilen/kelimesi geçen dersi seçme, kanonik-metaforik dersi reddetme (MORABLES çeldiricileri: based_on_adjectives 33, partial_story 16, injected_adjectives 12); (2) yakın eş anlamlılarda "daha eksiksiz/nedensel" olanı seçme; (3) son kıvrımı/ironiyi (coda) atlayıp ana olay örgüsünden ders çıkarma; (4) hikâyenin açıkça söylediği gerekçe/duyguya eşleme, dönüm cümlesini kaçırma (AnaloBench); (5) ARN'de konu çekimi.
  - Rapor: `docs/reports/phaseD_diagnosis_PD-20261205-065740.md`. Kodlama verisi: `docs/reports/phaseD_coding/`.
- **Faz D sonrası (kullanıcı: "ikisiyle başla"), ücretsiz:**
  - Etiket denetimi tablosu `docs/reports/phaseD_etiket_denetimi.xlsx` (`lab/label_review.py`): 35 soru, şıklar, altın, CoT seçimleri, kodlayıcı gerekçesi ve denetçi sütunları.
  - Yeni yöntemler: **D11** anlatı dönüm noktası (ENDING/TURN/RESOLUTION/CLOSING_SPEECH, question_only) ve **D12** yüzeysel örtüşme işareti (hikâye × seçenek, `enrich_pair`, sabit choices_only, "örtüşme ≠ anlam" notu). -ng varyantları var. `NLP_METHODS` (Faz 1 varsayılanı) değişmedi; yeni liste `PHASE_D_METHODS`. Testler 71/71 (D12 sızıntı testi dahil).
  - D12 ön kontrolü (400 soru, API yok): en yüksek örtüşmeli şık altınla aynı → BB 27/100, ARN 46/100, MOR 22/100 (≈ şans), ANB 46/100 (şans 25). Zor 35 soruda çoğunluk yanlışıyla aynı 12, işaret yalnız 4 soruda tetikleniyor → literalizm kelime düzeyinde değil, D12 zayıf. Rapor: `docs/reports/phaseD_yontemler_D11_D12.md`. Maliyet $0.
- **D11 pilotu** (kullanıcı onayı: "onaylıyorum, çalıştır"). Deney `P1-20261205-112440`: Faz 1 örneklemi (40 soru), Nemotron + Luna, B00/C01 yeniden kullanıldı, 160 yeni çağrı (D11, D11-ng), API hatası 0, $0.0108. Lab toplam ≈ $3,46.
  - Δ (pp, B00 #0'a göre): D11 −10,0 [−20, 0] · D11-ng −7,5 [−16,2, 0] · C01 −6,2. Model: D11 Nemotron −22,5, Luna +2,5. MORABLES'ta D11 +5, diğer benchmark'larda negatif.
  - Zor katman (32 cevap): B00 %28,1, B00 #1 %18,8 (iki çekiliş arası 9 pp), D11 ve D11-ng %15,6. Kolay ve orta katmanda farklar gürültü içinde.
  - Örneklemdeki 12 Faz D sorusunda D11 hiçbir yanlışı düzeltmedi. Pilot modeller de güçlü modellerin seçtiği aynı yanlış şıkları seçiyor (64, 85, 87, 200459, 300111) → hata modelden bağımsız, sorunun/etiketin kendisinde.
  - Sonuç: **D11 yardımcı olmuyor.** D11-ng kaybı gürültü tabanında, D11 kaybı sınırda. Raporun mekanik "önerilen" işareti (yalnız iki yöntem karşılaştırıldığı için) Faz 2 onayı anlamına gelmez; onay verilmedi.
  - Rapor: `docs/reports/phase1_report_P1-20261205-112440.md`.

## 2026-12-06
- **Etiket denetimi Türkçe dosyası:** `docs/reports/phaseD_etiket_denetimi_TR.md`. 35 sorunun hikâyesi ve tüm şıkları tam Türkçe çevrildi; her soruda Claude önerisi var: 17 doğru, 12 tartışmalı, 6 yanlış (4, 5, 12, 15, 16, 17; 17 geçersiz madde adayı). Soru 29'da MORABLES B şıkkı bozuk ("gibbs_382_357."). Kullanıcı dolduracak, sonra kararlar xlsx'e aktarılacak.
- **Bağlaç lab'ı (Faz E)** (kullanıcı: "sorudaki bağlaçları tespit edelim, onları yalnızca çalışalım, hem NER hem diğer yöntem"). Kararlar: etiket yalnız bağlaç yan cümlelerine uygulanacak, üç yöntem (NER, NER+W2V, D08) karşılaştırılacak, 35 zor soru × 6 güçlü model.
  - Yeni yöntemler (`lab/nlp/connective.py`):
    - **D13:** D08 bağlaçlarının Arg1/Arg2 yan cümlelerine yalnız NER/POS etiketi; eski D02 biçimi.
    - **D14:** D13 + NOUN/VERB/ADJ için GloVe'dan 3 komşu; eski D03 biçimi. Sürüm 1.0.1, çünkü 1.0.0 önbelleği GloVe yükleme hatasıyla boş kalmıştı.
    - İlişki türü prompt'a yazılmaz; ayrım D08 = ilişki anlamı, D13 = varlık/POS, D14 = + sözcük komşuları.
    - -ng varyantları var.
  - Faz `E`: manifest `phaseE_seed42_v1` (Faz D ile aynı 35 soru). Varsayılan koşullar B00, D08-ng, D13-ng, D14-ng; C01 yok, çünkü Faz 1'de C01 < B00 çıkmıştı. Bütçe $4 (`phase_E_max_usd`).
  - `Enricher`: `nlp_error` içeren çıktılar artık önbelleğe yazılmıyor.
  - GloVe volume'u (`tez_deploy_glove_cache`) root'a ait (700). D14 gereken komutlar `-u 0 -v tez_deploy_glove_cache:/tmp/gensim-data:ro` ile çalıştırılıyor; dosya doğrudan `KeyedVectors` ile okunuyor.
  - Testler 84/84.
  - Önizleme (API yok, `python -m lab.connective_preview`): 35 sorunun 31'inde bağlaç var (BB 3/3, ARN 5/5, MOR 9/12, ANB 14/15).
    - En sık bağlaçlar: but 22, after 9, if 6, then 6, before 6.
    - İlişki türleri: TEMPORAL 32, CONTRAST 26, CAUSE 7, CONDITION 6, RESULT 6, CONCESSION 4.
    - Rapor: `docs/reports/phaseE_baglac_onizleme.md`.
  - Dry-run `PE-20261206-173516`: 840 istek, tahmin $17,56. Bu tahmin şişkin, çünkü `est_output_tokens` CoT için kalibre edilmişti. Kaba gerçekçi tahmin $5–10. Kalan bütçe $1,54 → çalıştırılmadı. Kalibrasyon ve bütçe kararı bekleniyor.
  - **Kalibrasyon** (kullanıcı: "Önce kalibrasyon") `PE-20261206-173716`, bütçe $0,40.
    - 48 çağrı (AnaloBench 300035 ve 300047 × 4 koşul × 6 model), API hatası 0, $0,356.
    - Çağrı başı gerçek maliyet: Gemini $0,0177 (output ~1.580, reasoning ~1.430) · Grok $0,0110 · Opus $0,0082 · R1 $0,0047 · GPT-5.2 $0,0026 · Llama $0,0003.
    - Dry-run tahmini (CoT'ye göre kalibre) yaklaşık 3 kat şişkinmiş.
  - **Parser:** Opus-4.5 yalnız-cevap modunda 8 çağrının 5'inde `Answer:` yazmadan yalnız harf döndürdü.
    - `common.parse_answer`'a yalnız-harf kalıbı eklendi. `runner.parse_answer`'dan tek fark bu; önceden `?` olanlar dışında etkisi yok. Eski 12.600 sonuçta bu durum yok. Testler 85/85.
    - pg_dump yedeği alındı (`~/backups/tez/tez_db_ONCESI_opus_rescore_20261206_174240.dump`). Bu 5 `lab_results` satırı yeniden puanlandı: predicted, is_correct ve error_kind güncellendi, response değişmedi, error notu düşüldü. Opus'un 8 cevabının hepsi yanlış.
  - **Bütçe** (kullanıcı onayı: "Bütçeyi $10'a çıkar, tam koşu"): geliştirme toplamı $5 → $10, `phase_E_max_usd` $6,50.
  - `est_output_tokens` yalnız-cevap kalibrasyonuna çekildi (GPT 50, Opus 20, Gemini 2200, Llama 700, Grok 2000, R1 800). CoT değerleri yorumda duruyor.
  - **Tam koşu** `PE-20261206-174314`: 840 istek, 48 yeniden kullanıldı, 792 çalışıyor. Tahmin $6,96, bütçe $6,18. Log: sunucuda `~/phaseE_logs/`.
  - **Duraklatıldı:** ~6 dakika sonra 34 çağrı, $0,496.
    - Grok-4.7 uzun AnaloBench sorularında çağrı başı ~12.350 output token ve 228 sn harcıyor ($0,078/çağrı); kalibrasyonda ~1.350 token idi.
    - Projeksiyon: >2 saat ve bütçe sınırına yarı yolda takılma. Bu yüzden konteyner durduruldu, deney `paused` yapıldı. Sonuçlar kayıtlı, `resume` ile devam edilebilir.
    - Kullanıcı kararı bekleniyor (Grok hariç devam / Grok'a reasoning sınırı / olduğu gibi devam).
  - **Grok hariç tam koşu** (kullanıcı: "a") `PE-20261206-175100`: 5 model × 35 soru × 4 koşul = 700 sonuç; 71 yeniden kullanıldı, 629 yeni çağrı, API hatası 0. Bu koşu $4,53 (sonuçlar toplamı $5,11). Lab toplam ≈ $8,84 / $10.
  - **Sonuç: bağlaç yöntemleri yardımcı değil.**
    - B00 doğruluğu %6,3 (11/175).
    - Δ (pp) [%95 CI]: D08-ng −0,6 [−4,0, 3,4] · D14-ng −1,1 [−4,6, 2,3] · D13-ng −2,3 [−5,7, 1,1]. Hepsi sıfırı kapsıyor.
    - Düzeltilen / bozulan soru: D08-ng 5/6 · D14-ng 5/7 · D13-ng 4/8.
  - Bağlaçlı 31 soru: B00 %6,5 · D08-ng %5,8 · D14-ng %4,5 · D13-ng %3,9. Bağlaçsız 4 soru (200159, 200558, 200623, 300107) değişmedi.
  - Cevapların %87–89'u B00 ile aynı şık → annotation, modellerin seçtiği yanlış şıkkı değiştirmiyor. Faz D bulgusuyla tutarlı: hata sistematik, kelime/varlık/bağlaç düzeyinde değil.
  - Rapor: `docs/reports/phaseE_report_PE-20261206-175100.md`. Raporun mekanik "önerilen: D08-ng" işareti bir öneri değildir: kazanım yok, bozma onarmadan fazla.
