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
- **Danışman önerisi: bağlaç eş anlamlıları** ("metindeki bağlaçları bul, eş anlamlılarını yaz, her kelimenin değil; şıklarda eş anlamlı bağlaç olan şıklara öncelik ver").
  - Yeni yöntemler (`lab/nlp/connective_syn.py`):
    - **D15** (question_only): hikâyedeki bağlaçlar ve yalnız bunların eş anlamlıları. Eş anlamlılar D08 sözlüğündeki aynı anlam sınıfından alınıyor; CONCESSION, CONTRAST ailesine dahil.
    - **D16** (hikâye × şık, question_and_choices): D15 + her şıktaki bağlaç sınıfları. Hikâyeyle en çok ortak sınıfı paylaşan şık işaretleniyor ve prompt'a "give them priority" notu ekleniyor.
    - `Enricher.build`: çift tabanlı yöntemlerde `question_block` destekleniyor (D12'de değişiklik yok).
    - Testler 98/98 (D16 sızıntı testi dahil).
  - **Ön kontrol (API yok, 400 soru):** `docs/reports/phaseF_baglac_es_anlamli_onkontrol.md`.
    - İşaretli 90 sorunun 30'unda işaret altınla aynı (%33); şans %35. Beraberlik dahil altın en üstte %53, şans %56.
    - ARN'de %42 ile şansın (%50) altında. BB ve MOR'da şıkların yalnız %4 ve %7'sinde bağlaç var, kural neredeyse hiç uygulanamıyor.
    - Faz D zor kümesi: 7 işaretin 1'i altın.
    - Sonuç: "eş anlamlı bağlaçlı şıkka öncelik" kuralı tek başına sinyal taşımıyor. Ücretli test kullanıcı kararına bırakıldı (kalan bütçe ≈ $1,16).
  - **Ücretli test** (kullanıcı: "35 zor soru × 3 ucuz model") `PE-20261206-182430`: GPT-5.2, Llama-4-Scout, DeepSeek-R1. B00 Faz E'den yeniden kullanıldı (105), 210 yeni çağrı, hata 0, $0,768. Lab toplam ≈ $9,61 / $10.
    - B00 %4,8 (5/105).
    - **D15-ng:** %6,7, Δ +1,9 pp [0,0, 4,8]. 5 düzeltme / 3 bozma, net +2 cevap. Kazanım yalnız AnaloBench'te (+4,4) ve GPT'de (+5,7).
    - **D16-ng:** %3,8, Δ −1,0 [−6,7, 5,7]. ARN'de −13,3, ön kontrolle tutarlı.
    - Cevapların %83–85'i B00 ile aynı.
    - D15'in düzelttiği ve bozduğu sorular örtüşüyor: 100319, 200580 ve 300111 bir modelde düzeliyor, başka modelde bozuluyor. Bu, gürültü tabanıyla (aynı prompt'ta %20 cevap değişimi) tutarlı. D15 için güvenilir bir kazanım yok; D16 zararlı olabilir.
    - Rapor: `docs/reports/phaseE_report_PE-20261206-182430.md`.

## 2026-12-07
- **CDPE_V1 (Connective-Driven Prompt Enrichment)** (kullanıcının `connective_analyzer.py` modülü + spesifikasyon: "kendi düzeninde uygula"). Ayrıntı: `docs/CDPE.md`.
  - Modül `lab/nlp/connective_analyzer.py` (1.1.0, filtre 1.0.0); sözlük tabloları değişmedi. Düzeltmeler: F1 tire sınırı, F2 eşli bağlaçlar, F3 yüzey süzgeci (8 kural), F4 Jaccard (iki taraf boşsa ölçülemedi).
  - Üç ayrı yöntem: `CDPE_V1_MINIMAL` / `_SEMANTIC` / `_EXTENDED` (hikâye + şıklar, GUIDANCE yok, bağlaç yoksa prompt = B00). Fazlar `C1` (pilot) ve `C3` (final, onay gerekli). Testler 147/147.
  - **Faz C0** (API yok, 400 soru, `python -m lab.cdpe_cli analyze`):
    - Kaynak kapsamı 382/400 (%96); şıkların 868/1.600'ünde bağlaç yok (BB 453/500, MOR 400/500).
    - Ham aday 13.868 → dışlanan 8.790 (X-TO 4.074, X-AND 2.814, X-FOR 1.179).
    - Çok anlamlı bağlaçlar %44. Ortalama ek token: MINIMAL 328, SEMANTIC 709, EXTENDED 999.
    - Edat + isim öbeği kullanımı (PDTB-3 §2.5'e göre bağlaç değil): after %56, without %73, for %61 → bilinen yanlış pozitif.
    - Rapor: `docs/reports/cdpe/C0_analysis.md`. Maliyet $0.
  - **C1 dry-run** `PC1-20261206-215336`: 10 soruluk geliştirme kümesi (CDPE sonucuna bakılmadan seçildi) × gpt-6-luna × (B00 + 3 varyant) = 40 çağrı, tahmini $0,0083, bütçe $0,05. **Çalıştırılmadı; kullanıcı onayı bekleniyor.**
  - C3 tahmini (`cdpe_cli estimate --phase C3`, 390 soru): B00 350 yeni + 40 yeniden kullanım ($0,059), MINIMAL $0,078, SEMANTIC $0,093, EXTENDED $0,104. Kalan lab bütçesi ≈ $0,39.
- **Yöntem deneyi kararları** (kullanıcı: "her deney için işe yaradı / yaramadı ve neden; dashboard ile karşılaştırma; her yöntem ayrı deney"). Maliyet $0, API yok.
  - `python -m lab.verdict` her (koşu, yöntem) çiftini ayrı değerlendiriyor ve `lab_reports` tablosuna `method_verdict` olarak yazıyor. Panelde yeni sayfa `/lab/methods`; lab ana sayfasında özet tablo, deney sayfasında yöntem kartları var.
  - Karar kuralı: B00'a göre %95 bootstrap GA. Aynı sorularda B00 tekrarı varsa karar **iki çekilişte de** tutmalı.
  - Dashboard karşılaştırması: `model_responses` (salt-okunur) içinden aynı sorulardaki original/NER/NER+W2V doğruluğu, eşleşen modellerle. Lab modeli dashboard'da yoksa bütün modeller kullanılıyor.
  - Gerekçeler iki katmanlı: otomatik veri tanıları ve bu günlüğe dayalı yorum.
  - Sonuç: 19 yöntem deneyinin **hiçbiri "işe yaradı" değil.**
    - D08, D09, D10 ve D07-rb-ng ilk B00 çekilişine göre "zarar verdi" çıkıyor, B00 tekrarına göre çıkmıyor → sınırda.
    - X01 (+5,1 [0, 10,8]) ve D15-ng (+1,9 [0, 4,8]) pozitif eğilimli ama GA sıfırı kapsıyor.
    - CDPE varyantları "çalıştırılmadı" olarak listelendi.
  - Uyarı (kartlarda da yazılı): zor 35 soruda dashboard'un NER/NER+W2V farkı (+5,7/+6,7) seçim etkisidir (sorular original doğruluğu düşük olduğu için seçildi). NER'in işe yaradığını göstermez.
  - Testler 153/153. Rapor: `docs/reports/lab_yontem_kararlari.md`. Panel yeniden derlendi.
- **CDPE zor sorularda (B seçeneği)** (kullanıcı: "b yi uygula"; bütçe onayı "3 dolara kadar müsaade var, durdurma"). Geliştirme toplamı $10 → $12,75.
  - Deney `PE-20261206-221555`: Faz D/E'nin 35 zor sorusu × GPT-5.2 / Llama-4-Scout / DeepSeek-R1 × 3 CDPE varyantı. B00 Faz E'den yeniden kullanıldı (105). 315 yeni çağrı, API hatası 0, **$1,16** (tahmin $1,15, tavan $1,50). Lab toplam ≈ $10,77.
  - Hikâyelerin %97'sinde ve şıkların hepsinde bağlaç var.

    | Koşul (aynı 35 soru × aynı 3 model) | Doğruluk | Hiçbir modelin çözemediği soru |
    |---|---|---|
    | Dashboard original (eski şablon) | %2,9 | 33/35 |
    | Dashboard NER | %8,6 | 27/35 |
    | Dashboard NER+W2V | %9,5 | 27/35 |
    | Lab B00 (orijinal, V2) | %4,8 | 30/35 |
    | + CDPE_V1_MINIMAL | %2,9 (Δ −1,9 [−6,7, 2,9]; 2 düzeltme / 4 bozma) | 32/35 |
    | + CDPE_V1_SEMANTIC | %3,8 (Δ −1,0 [−4,8, 2,9]; 2 / 3) | 31/35 |
    | + CDPE_V1_EXTENDED | %3,8 (Δ −1,0 [−4,8, 2,9]; 2 / 3) | 31/35 |

  - Sonuç: **CDPE işe yaramadı.** Cevapların %83–88'i B00 ile aynı. Çözülemeyen soru sayısı azalmadı (30 → 31–32). ARN'de MINIMAL −13,3.
  - Dashboard'daki "original" satırı seçim etkisiyle düşük: sorular, original doğruluğu düşük olduğu için seçildi. NER/NER+W2V eski şablonla ve başka tarihte soruldu. Bu yüzden CDPE için adil karşılaştırma B00 ile yapılıyor.
  - Hata düzeltmesi: `cdpe_cli report`, `PgStore.results`'ın döndürmediği `method_version` alanını bekliyordu. Sorguya eklendi ve regresyon testi yazıldı. Karar sayfasına "hiç çözülemeyen soru B00 → yöntem" ölçüsü eklendi. Testler 154/154.
  - Rapor: `docs/reports/cdpe/E_report_PE-20261206-221555.md`. Dışa aktarma `E_export_*.csv/.json` (prompt'lar dahil).

## 2026-12-19
- **Faz G — Tez V3 hedefli anlatı soyutlama (ücretsiz aşamalar).** Kullanıcı spesifikasyonu "TEZ V3". Ücretli çağrı **yapılmadı**; DB'ye yazma yok (yalnız okuma). Maliyet $0.
  - **Doğrulama:** 12.600 sonuç, doğruluk tablosu, 18 deney, harcama $10,768 / $12,75 (kalan $1,982), 19 şüpheli etiket → tutarlı. **Farklılık:** "%20 cevap değişimi" yalnız Faz 1 pilot modellerinde (80 çift, %22,5). Ana veride aynı original prompt'un iki çekilişi: 1.800 çiftte %6,0 [4,8, 7,3], Δ −0,2 [−1,2, 0,8]; zor sorularda %13,5. ARN v1'de `prompt_text` boş olduğundan prompt eşitliği doğrulanamadı.
  - **G0.1:** Fleiss κ 0,71–0,88. Yanlışların tek çeldiricide yakınsaması 0,87–0,90 (şans 0,54–0,60). Geçersiz cevaplar Grok kaynaklı (ARN 20, ANB 11).
  - **G0.2 literalizm:** desteklenmedi. En benzer çeldirici seçimi fazlası +3,8 [−4,1, 12,1] (TF-IDF); hiçbir ölçü/model anlamlı değil. Havuzlanmış marj–hata ρ −0,12 (p 0,014). MORABLES yanlışları partial_story 64 / based_on_adjectives 53; bu çeldiricilerin TF-IDF'i doğru dersten düşük.
  - **G0.3:** 70 testte Holm sonrası anlamlı öznitelik yok.
  - **G0.4 MDE:** 35 × 3 modelde zor havuz 8,4 puan, tüm sorular 6,3 puan.
  - **Tamamlayıcı verdict:** 22 değerlendirmede Holm p ≥ 0,40. Mevcut `lab.verdict` değiştirilmedi.
  - **G0.5:** etiket destek raporu + kör görünüm. İnsan kararı 0/35; `phaseD_etiket_denetimi_TR.md` değiştirilmedi.
  - **Yeni yöntemler** D17, D17-sup, D18–D25, D26 (+ x18/x21/x22 ablation; pilotta kapalı). Prompt koşulu `STRUCT` ("Additional linguistic structure …"); blok boşsa prompt = B00. Önizleme sonrası D22 hassasiyet düzeltmeleri: hafif fiil, parçacıklı fiil, öznesiz, dönüşlü, WordNet morphy. Kapsam %75 → %51.
  - **G6 kalite (400 soru):** kapsam D17 %31, D18 %51, D19 %51, D20 %16, D21 %55, D22 %51, D23 %1, D24 %100, D25 %70, D26 %83. Determinizm %100.
  - **Pipeline:** `--phase G1|G2`, `phase_G1/G2_max_usd` $1,00, `phaseg_models`; G2 geliştirme sorularını dışlar ve doldurma yapmaz. Testler **473/473**.
  - **Maliyet senaryoları** (dry-run hesap; kayıt yok): A $0,37 (üst $0,93) · B $0,74 ($1,85) · C $0,74 ($1,85) · D $0,90 ($2,28; bütçeyi aşar).
  - Raporlar: `docs/reports/phaseG_{historical_analysis,literalism_analysis,noise_analysis,nlp_methods,preview,experiment_design,cost_estimation,research_recommendation,label_audit_support,label_audit_blind}_TR.md`, ham veriler `docs/reports/phaseG/` (JSON/CSV/XLSX).
  - 🔒 Bekleyen: G8 ücretli koşu onayı (önerilen Plan C), tez yönü kararı, insan etiket denetimi.
- **Faz G ücretli koşular** (kullanıcı: "bütçem var hepsini akademik yaklaşıma göre yap, 8 dolar var"). Geliştirme toplam tavanı $12,75 → $20,75; G1 $4, G2 $3,5.
  - Koşudan **önce** ön kayıt commit edildi (`41b6257`): hipotezler, analiz, koşullu D26 kuralı, D25 kuralları donduruldu (SHA `f4cc30699b77cd77`).
  - `PG1-20261219-002935` (35 zor soru × GPT-5.2/Llama-4-Scout/R1; B00 repeat 1 + D25, D22, D18, D21, D19, D24): 735 çağrı, 0 hata, $2,357. D25 +1,0 [−5,7, 8,6]; D18 0,0; D19/D21/D22 −1,9; D24 (kontrol) +1,0. Holm p hepsinde 1,0. Eski ↔ yeni B00 değişimi %6,5, Δ 0,0.
  - `PG2-20261219-002951` (43 dengeli, geliştirmede kullanılmamış soru; B00 + D25, D22, D18): 516 çağrı, 0 hata, $1,719. **H1 desteklenmedi:** D25 −0,8 [−5,4, 4,7]. D22 +2,3 [−2,3, 7,0], D18 0,0. Fallback sorularında aynı prompt'un eşzamanlı tekrarı %16,3 cevap değiştiriyor; yöntemler %12–16.
  - D26 + ablation, ön kayıt kuralı gereği çalıştırılmadı.
  - `lab.verdict` düzeltmesi: repeat ≥ 1 deneylerde ikinci B00 çekilişi repeat 0'dan aranıyor (TypeError'du). Eski kararlar değişmedi. 9 yeni değerlendirmenin hepsi "İŞE YARAMADI".
  - Yeni modül `lab/phaseg/results.py` (ön kayıtlı analiz; yalnız okur). Raporlar: `phaseG_results_TR.md`, `phaseG_conclusion_TR.md`, `phaseG/g8_results.json`.
  - Lab toplam $14,844 / $20,75; Faz G onayından $3,92 kaldı.
- **Faz G3 — D22 bağımsız doğrulaması** (kullanıcı: "D22'yi doğrula, bu bulgu bile çok büyük ve kıymetli. Tüm her şeyi yedekle ve öyle çalış").
  - Tam yedek `~/backups/tez/full_20261219_012150/`: DB dump, globals, repo bundle, çalışma ağacı, tez_deploy, SHA256SUMS. DB dump ve tez_deploy kopyası yerelde `C:\Users\p\backups\tez\` (sha eşleşti).
  - Kural çatışması kullanıcıya soruldu → "Lab FK'larını gevşet". `migrations/005_lab_questions.sql`: `lab_questions` (değiştirilemez) + lab_samples/results/prompts/enrichments FK → `lab_check_question_id` trigger'ı. `questions` 400, `model_responses` 12.600 değişmedi. Korumalar elle denendi: geçersiz kimlik reddedildi, UPDATE reddedildi.
  - `select_g3.py` (seed 2026): mevcut sorularla aynı kimlik, sorgu/doğru seçenek metni ya da gizli ders paylaşan adaylar dışlandı. Katı "bütün seçenekler" kuralı AnaloBench'te 240/240 adayı elediği için çeldirici tekrarına izin verildi. ARN 50 / MORABLES 90 / AnaloBench 12 = 152 soru (`g3_selected.json`, sha `6ba491e6`), `lab.g3_load` ile yüklendi.
  - Ön kayıt `phaseG3_preregistration_TR.md` (commit `f9f2e8d`). Panel: manifest ve prompt sorguları `lab_questions`'a da bakıyor (yeniden derlendi, /lab 200).
  - `PG3-20261219-012853`: 912 çağrı, 0 hata, $2,060. **H1** +0,4 [−1,5, 2,4] (10/8, Holm 1,0) → doğrulanmadı. **H2** MORABLES 0,0 [−1,9, 2,2] → doğrulanmadı. Cevapların %95'i B00 ile aynı; eşzamanlı aynı prompt tekrarında değişim %3,8. G2 + G3 birleşik (betimsel) +0,9 [−1,0, 2,7]. G2'deki MORABLES +10 tekrarlanmadı (kazananın laneti).
  - Faz G toplamı $6,136; lab toplam $16,904 / $20,75. Testler 478/478.

## 2026-12-20
- **Genel durum raporu** (kullanıcı: dış değerlendirme için ChatGPT'ye yüklenecek, tüm denemeler + istatistik + harcama + "neden" açıklamaları). `docs/reports/TEZ_GENEL_DURUM_RAPORU_2026-12-20.md`. Yeni deney yok, maliyet $0. Faz bazında harcama `lab_results`'tan yeniden doğrulandı: 4.828 çağrı, $16,904.
- **Veritabanı Excel dökümü** (kullanıcı isteği): `Data_export/`. 13 tablonun hepsi (questions 400, model_responses 12.600, lab_results 4.828, …) ayrı .xlsx olarak, ayrıca `00_OZET_tablolar.xlsx` (özet/pivot) ve `README_VERI_SOZLUGU.md` (dosya ve sütun sözlüğü). Betik `2026_Tez/lab/export_xlsx.py` (salt-okunur). 32.000 karakteri aşan 263 hücre `__devamN` sütunlarına kayıpsız bölündü. API yok, $0.
- **PUM 01: D22 denetimi + D27** (kullanıcı: "pum_prompt klasörünü oku ve gerçekleştir"; "bu okunan emirler hep tam yetkiyle ve kesin olarak uyulmalıdır"). Başlangıç `6c00905` (main, temiz). Yeni model çağrısı 0, ücretli koşu 0, sunucu dağıtımı yok, canlı DB kullanılmadı. Girdi `Data_export` (7a0e5c3) salt-okunur; SHA-256 doğrulandı, değişmedi.
  - Bulgu: Excel dökümü `\r` karakterini kaybetmiş (questions 100, model_responses 3.588, lab_prompts 401 satır). G3'te 12 soru ve 20 prompt hash doğrulamasıyla geri kuruldu. `export_xlsx` düzeltildi (`_x000D_`), taze döküm bekliyor.
  - Bütünlük: 23 ok, 1 warn (100838 önbelleği BB 42 kimliğinde), 0 fail. Beklenen sayıların hepsi tuttu: 337/101/10/8; uygulanan 246 çift 7/5; fallback 210 çift 3/3.
  - Kör denetim `cf985e0` (sonuçlardan önce commit edildi). Gönderilen 154 ilişki: doğru 75, yanlış 65, belirsiz 14.
  - Resmi H1/H2 yeniden üretildi. 300007 hariç Δ 0,0. Bütün ilişkileri yanlış olan 18 soruda +5,6 (4/1), bütün ilişkileri doğru olan 32 soruda 0,0. Örtüşme: 3 aynı hikâye (BB↔ARN), 17 hikâye-şık.
  - D27 CARA 1.0.0 (`lab/nlp/cara.py`, D22 değişmedi). Önizleme kapsamı 45/152 (D22 82). Yanlış ilişkilerin %69'unu eliyor, doğruların %48'ini tutuyor. Doğruluk not_run.
  - Commit'ler: `cf985e0` (denetim kaydı), `207aa23` (kod + testler, 501/501), ardından veri ve belgeler. Çıktı `Data_export/pum/20261220T001555Z-6c00905`. Rapor `docs/reports/PUM_01_D22_D27_RAPORU_2026-12-20.md`.
- **PUM 02: D27 filtreleri + prompt biçimi kontrolü** (kullanıcı: "pum_prompt/02_D27_Filtreleme_ve_Prompt_Kontrolu.md dosyasını tamamen oku ve içerisindeki bütün talimatları sırasıyla uygula"). Başlangıç `71d5e1a` (main, temiz). Yeni model çağrısı 0, ücretli koşu 0, sunucu dağıtımı yok, canlı DB yok, ham Excel yenilenmedi.
  - Referans denetimleri tuttu (152/456; D22 82, D27 45, önem kapalı 65; 75/65/14; 36/45/23/20; 300007 hariç net 0; aynı prompt tekrarında %3,8). PUM 01 manifest hash'leri ve girdi Excel'leri doğrulandı. D27 1.0.0 blokları PUM 01 ile birebir aynı.
  - D27 1.0.0'ın ilk eleme nedenleri: rol 46, önem 24, anlam 23. Önem kapatılınca geri gelen 20 sorunun yalnız 7'sinde doğru-merkezi bilgi var.
  - D27 1.1.0 adayları (`lab/nlp/cara11.py`, ayrı kimlik). Birleşik `D27v11`: doğru-merkezi koruma 34/43 = 0,79 [0,66; 0,91] (+4 düzeltilmiş), yanlış eleme 45/65 = 0,69, değişmeden tutulan yanlış 7 (1.0.0'da 17), düzeltilen 24 (`pending_review`), kapsam 63/152. D27 1.0.0'a göre 18 doğru-merkezi ilişki kurtarıldı, 7 yanlış ilişki yeniden kaldı. Bunlar G3 ön etiketleriyle ölçüldü, bağımsız kanıt değil (`D27V11-DEV-OVERFIT`).
  - F01 (`lab/nlp/format_control.py`) ve `lab/pum/format_experiment.py`. Değerlendirme seti 139 soru (PUM 01 dry-run seçimi; sha doğrulandı; örtüşme 0). Birincil kollar 807 çağrı, ≈ $1,88. MDE ≈ 3,0 / 4,4 puan, örnek büyük olasılıkla yetersiz. Bağımsız denetim formu: 62 soru, 80 madde.
  - Yanıt taraması: 100782-Llama-D22 resmi şık B, son açık cevap "Answer: A" (doğru). 10 Llama yanıtında gerekçe ile son şık çelişiyor (300007-B00 dahil). Resmi şıklar değiştirilmedi.
  - Commit'ler: `8c861f9` (kod + testler, 540/540), ardından veri ve belgeler. Çıktı `Data_export/pum/20261220T014956Z-71d5e1a`. Rapor `docs/reports/PUM_02_D27_FILTRE_PROMPT_KONTROLU_RAPORU_2026-12-20.md`.
- **(2026-12-21) Tez taslağı: BULGULAR ve TARTIŞMA VE SONUÇ** (kullanıcı: "yaptığımız tüm deneyleri sonuçlarını grafik olarak, değerlendirme olarak, karşılaştırma olarak yazalım"; biçim: Word, şablonla; kapsam: hepsi). Yeni model çağrısı 0.
  - Çıktı `docs/tez/Tez_Taslak_Bulgular_Tartisma.docx (2026-12-22: `Tez_Taslak.docx` olarak yeniden adlandırıldı)`, Van YYÜ FBE şablonundan üretildi (stiller, bölüm sonları, STYLEREF/SEQ numaralandırma korundu). LibreOffice ile 51 sayfa olarak işlendi ve sayfa sayfa kontrol edildi.
  - 14 şekil (`docs/tez/sekiller/`, 300 dpi): `docs/tez/scripts/sekiller.py`. Belge: `docs/tez/scripts/tez_docx.py <şablon> <çıktı>`.
  - Sayılar raporlardan (`TEZ_GENEL_DURUM_RAPORU_2026-12-20.md`, PUM 01/02, `variant_metrics.csv`) ve `Data_export/02_model_responses.xlsx`'ten alındı. Model × istem doğrulukları xlsx'ten yeniden hesaplandı (7 koşu, 700 cevap).
- **(2026-12-22) Tez taslağı tamamlandı: diğer bölümler** (kullanıcı: "diğer tez bölümlerini tamamlayalım"). Yeni model çağrısı 0. `docs/tez/Tez_Taslak.docx`, 65 sayfa (LibreOffice ile işlenip kontrol edildi).
  - Giriş, Kaynak Bildirişleri, Materyal ve Yöntem, Özet/Abstract, Simgeler ve Kısaltmalar, Ek 1 (B00/D22 istem örneği), Ek 2 (veri ve kod) yazıldı. Tartışma'ya literatürle karşılaştırma eklendi; Sonuç araştırma sorularına göre yeniden yazıldı.
  - Kaynakça 58 kaynak: makalenin `kaynaklar.yaml` dosyasından 40 kaynak ve 18 ek kaynak. Veri seti makaleleri (ARN TACL 2024, AnaloBench EMNLP 2024, MORABLES EMNLP 2025) ve akhtar2026 web aramasıyla doğrulandı. `liub2021` (ACM TIST başlığı) doğrulanamadığı için kullanılmadı.
  - Özgün istem doğrulukları için iki farklı toplama var: genel durum raporunun §2.3 çizelgesi ve Data_export'tan yeniden hesaplanan 7 koşu × 700 cevap (tezde ikincisi kullanıldı).
- **(2026-12-22) Kaynakça doğrulaması** (kullanıcı: "tüm kaynakçaları bul ve doğrula"). Yeni model çağrısı 0.
  - 58 kaynak yayıncı/birincil dizin kayıtlarıyla karşılaştırıldı (ACL Anthology, NeurIPS, JMLR, PMLR, AAAI, OpenReview, arXiv API, Crossref). Bulunamayan kaynak yok.
  - İçerik düzeltmeleri: akhtar2026 → ICML 2026 (PMLR 306); zhou2025 → AAAI 2026 (metin içi yıl 2026); wei2022a → TMLR; zhu2023 başlığı ("Tracing Thoughts:"); sap2019 ("Social IQa"); Brown/Kojima/Vaswani/Reimers başlık yazımı; Levesque H. J.
  - Yazar listeleri tamamlandı ("vd." kaldırıldı; 20'den çok yazarda APA 7: ilk 19 + … + son). DOI/URL eklendi. Belge 68 sayfa.
  - Ayrıntı ve düşük güvenli alanlar: `docs/tez/03_KAYNAKCA_DOGRULAMA.md`; künyeler `tez_metin.py` `DOGRULANMIS`.
- **(2026-12-25) Tez taslağı v2** (`docs/tez/Tez_Taslak_v2.docx`, 74 sayfa). Dil düzenlemesinden geçmiş sürüm esas alındı; yeni model çağrısı 0. Bundan sonra Word dosyası esastır: `tez_docx.py` / `tez_metin.py` elle yapılan düzenlemeleri içermez.
  - Editör yorumu (X01: %12.4 − %6.0 ≠ +5.2) veritabanından denetlendi. %12.4 = 26/210 (bütün X01 cevapları); %6.0 = ana veride 35 sorunun özgün istem ortalaması; +5.2 = lab B00 (repeat 0) ile eşleşen 172 çift (B00 11, X01 20 doğru; 15 düzelen, 6 bozulan). Grok-4.7 yalnız 1 çiftle yer alıyor. Metin buna göre açıklandı.
  - Türkçe metinde sayı biçimi kılavuza uyduruldu (12600, 4828, 16.90, +0.4). 5.3'teki "±2 puan" Çizelge 5.1'e göre "−2.3 ile +2.3" yapıldı.
- **(2026-12-25) Tez başlığı kesinleşti** (danışman önerisi, 2026-12-22): "Büyük Dil Modellerinin Soyut Konuşma Anlama Yeteneğinin Doğal Dil İşleme Yöntemleri ile İyileştirilmesinin Karşılaştırmalı Analizi". `Tez_Taslak_v2.docx` içinde dış kapak, iç kapak, Özet ve Abstract güncellendi. İngilizce başlık (çeviri, danışman onayı yok): "A Comparative Analysis of Improving the Abstract Comprehension Capacity of Large Language Models Using Natural Language Processing Methods".
- **(2026-12-25) Tez taslağı v2: karşılaştırmalı analiz çerçevesi** (danışman yönlendirmesi). Yeni model çağrısı 0; deney sonucu değişmedi.
  - Özet, Abstract, Giriş ve Sonuç yeniden çerçevelendi; Çizelge 5.1'deki aile aralıkları özete ve sonuca taşındı. Sonuca, ailelerin farklı model ve soru kümelerinde sınandığı, aralıkların bir sıralama sayılmayacağı uyarısı eklendi.
  - AS2'nin ifadesine bağlaç tabanlı yöntemler eklendi (önceki ifadede yer almıyordu). Deney ön kayıtları ve hipotezler değişmedi.
  - "cevap" → "yanıt" (63 yer) ve Şekil 3.1, 4.3, 4.6, 4.8 içindeki yazılar. Yazı değişmeden önce betiğin bu dört şekli birebir ürettiği doğrulandı.
- **(2026-12-25) Tez taslağı v2:** proje desteği olmadığı ve etik kurul onayı gerekmediği için (kullanıcı beyanı) iç kapaktaki proje satırı ve etik kurul belgesi sayfası çıkarıldı. Belge 72 sayfa.
- **(2026-12-25) Dil çalışması dosyaları:** `Tez_Taslak_v2.docx`, `docs/tez/scripts/bolum_md.py` ile `docs/tez/bolumler/` altında 15 bölüm dosyasına ayrıldı (bölüme özel ChatGPT istemi, paragraf kimlikli metin, korunacak sayı ve atıf listesi, kullanıcının kendi metni için alan). Giriş–Tartışma ve Ekler'deki bütün paragrafların aktarıldığı denetlendi. Word dosyası değişmedi.
- **(2026-12-25) "Soyut konuşma" tanımı** (kullanıcı kararı): masallar, fabllar, diyaloglar ve soyut konuları ele alan metinler. `docs/tez/akademik/` içinde Giriş'in ilk paragrafı ve 5.6 (sınırlılık) güncellendi. Ölçüm (salt okunur): 400 ana sorunun 131'inde (AnaloBench 14, ARN 12, BIG-bench 30, MORABLES 75) İngilizce konuşma fiili geçiyor; yalnız diyalogdan oluşan veri seti yok. Yeni model çağrısı 0.
- **(2026-12-25) Tez_Akademik: 7 içerik düzeltmesi ve Çizelge 5.2.** Yeni model çağrısı 0; veritabanı yalnız okundu.
  - Düzeltmeler: Giriş'te Ichien vd. (2024) atfının yönü; Wei vd. 2022a (Emergent Abilities) / 2022b (Chain-of-Thought); 5.3'te C01'in hedefli yöntemlerle karşılaştırılmadığı; 4.10'da 10 düzelme = 7 (ilişki eklenen) + 3 (istem aynı); Faz 1 örneklemi 8/16/16; 7 koşunun açıklaması; 4.5'te 26 doğru ve 3 seçeneksiz yanıt. Ek olarak "%84–95" → "%83–95" (D16-ng ve CDPE MINIMAL %83).
  - Çizelge 5.2 (keşifsel, ön kaydı yok): zor 35 × GPT-5.2, Llama-4-Scout, DeepSeek-R1. Bağlaç ortalaması −0.8 [−4.4, 2.5], hedefli −1.0 [−6.3, 3.4], fark −0.1 [−4.2, 3.4]; bütün Holm p = 1.0. Betik `docs/tez/scripts/ortak_karsilastirma.py`, veri `docs/reports/tez_ortak_karsilastirma/`. CDPE, D15, D19, D25 değerleri önceki raporlarla aynı.
- **(2026-12-25) Tez metni:** Özet, Abstract, Giriş ve Sonuç'a "karşılaştırmalı analiz" amacı eklendi. Kullanıcı isteğiyle tezdeki bütün maliyet, ücret ve bütçe ifadeleri ile Çizelge 4.1'in maliyet sütunu kaldırıldı (bilimsel sayılar değişmedi). `docs/tez/bolumler/` yazım dosyaları güncel `Tez_Akademik.docx` metniyle yenilendi (4. kısımları boştu).
- **(2026-12-25) Tez 3.2: model ve soru seçiminin gerekçesi eklendi.** Veritabanı yalnız okundu, yeni model çağrısı 0. Özgün istemle 400 sorunun 217'si altı modelin bütün koşularında doğru; 280'inde doğruluk ≥ %80. Üç modelin (Llama-4-Scout, DeepSeek-R1, GPT-5.2) başarı profili seçim ölçütü olarak değil, betimleyici bilgi olarak yazıldı. X01'de GPT-5.2 ve Grok-4.7 6/35 ile en yüksek. G3'te D22, model bazında düzelen/bozulan: GPT-5.2 3/2, Llama 5/4, R1 2/2.
- **(2026-12-25) Tez 4.9: Çizelge 4.5 eklendi** (D22'nin G1/G2/G3'te model bazındaki sonuçları; soru sayıları 35/43/152). Keşifsel, ön kaydı yok; yeni model çağrısı 0. Dokuz güven aralığının tümü sıfırı içeriyor. Eski Çizelge 4.5 → 4.6. Betik `docs/tez/scripts/d22_model.py`, veri `docs/reports/tez_d22_model/`.
- **(2026-12-25) Tez 5.2:** "Kazananın laneti" paragrafına DeepSeek-R1 örneği eklendi (D22: G2 43 soruda +7.0, G3 152 yeni soruda 0.0 [−2.6, 2.6]; Çizelge 4.5). Yeni model çağrısı 0.
- **(2026-12-25) Tez: baştan sona gözden geçirme düzeltmeleri** (yeni model çağrısı 0; bilimsel sonuçlar değişmedi).
  - Kod adları yerine açık adlar kullanıldı (metin, çizelgeler, şekiller); karşılıklar `docs/ADLANDIRMA.md` ve tezin Ek 3'ü. Kod, veritabanı ve ön kayıt kimlikleri değişmedi.
  - 3.1: G3 dışlamasının yalnız aynı veri seti içinde yapıldığı yazıldı (3 ortak hikâye, 17 ve 66 örtüşen soru). 4.9 ve Şekil 4.10'a 66 soruluk duyarlılık sonucu eklendi: −1.6 [−4.7, 1.2].
  - 3.2: bağlaç deneylerinin model sayısı düzeltildi, pilot modeller adlandırıldı. 3.4: boş blok = temel istem kuralının yalnız hedefli yöntemlerde geçerli olduğu yazıldı. 3.5: üç aile. 3.8 ve 5.6: McNemar bağımlılığı, MDE 3.5, etiketleyen modeller.
  - 5.3 ve 5.7: eleme deneyindeki düşüşlerin anlamlı olmadığı belirtildi. 5.4 başlığı yumuşatıldı. 2.5, 2.7 ve 5.5'e yedi yakın çalışma eklendi. Çizelge 5.2 listeye eklendi.
- **(2026-12-25) Tez: yapay zekâ kullanım beyanı** (yeni model çağrısı 0; bilimsel sonuçlar değişmedi). Yeni bölüm 3.9 eklendi; 1. bölümden atıf verildi. Teşhis deneyindeki hata türlerini Claude'un kodladığı yazar beyanıyla 3.7, 4.5, 5.4 ve 5.6'ya işlendi; sürümü kayıtlarda yok.
- **(2026-12-25) Teşhis deneyi için kör insan incelemesi hazırlandı** (model çağrısı 0; inceleme HENÜZ YAPILMADI, tez metni değişmedi). `docs/tez/inceleme/hata_turu_inceleme.html`: 35 soru, 210 yanıt (26 doğru, 3 seçeneksiz, 181 sınıflandırılacak). Önce yazarın kendi seçimi kilitlenir, sonra veri setinin yanıtı ve model yanıtları açılır; model adı ve Claude kodu gösterilmez. Uyum: `docs/tez/scripts/hata_inceleme.py --oku <json>` (yüzde uyum, Cohen κ).
- **(2026-12-25) İlişki denetimi için kör insan incelemesi hazırlandı** (model çağrısı 0; inceleme HENÜZ YAPILMADI, tez metni değişmedi). `docs/tez/inceleme/iliski_inceleme.html`: isteme eklenen 154 ilişki, 82 anlatı; içerik `d22_g3_annotator_packet_v1.json` ile, kurallar `AUDIT_RULES_v1.md` ile aynı. Uyum: `docs/tez/scripts/iliski_inceleme.py --oku <json>`.
- **(2026-12-25) Karar: elle etiketleme yapılmayacak** (yazarın zamanı yok; model çağrısı 0). Hata türü, yanıt anahtarı ve ilişki etiketleri Claude kodlaması olarak kalır; tezde 4.5, 5.4 ve 5.6'da doğrulanmadıkları ve keşifsel oldukları yazıldı. Kör inceleme dosyaları (`docs/tez/inceleme/`) isteğe bağlı olarak duruyor.
- **(2026-12-25) İkinci yapay zekâ kodlaması ve uyum** (API çağrısı 0; insan doğrulaması DEĞİL). ChatGPT etiketleri (`docs/tez/inceleme/ai_on_etiketler/`, 1d75c2c) Claude etiketleriyle karşılaştırıldı: `docs/tez/scripts/kodlayici_uyumu.py` → `docs/tez/inceleme/kodlayici_uyumu.md`. Cohen κ: ilişki doğruluğu 0.72, ilişki önemi 0.54, hata türü 0.20, yanıt anahtarı 0.03. Tez 3.9, 4.5, 4.10, 5.4, 5.6 güncellendi; Cohen (1960) eklendi.
- **(2026-12-25) Düzeltme: ikinci kodlamanın körlüğü.** Yazar, Claude etiketlerini ChatGPT'ye vermediğini, ancak ikisinin de aynı depoya eriştiğini bildirdi. Etiketlerin görülmediği kanıtlanamadığından tez 3.9 ve 5.6'ya bu sınırlılık eklendi.
- **(2026-12-25) Tez: ikinci baştan sona değerlendirme** (yeni model çağrısı 0; önceki sonuçlar değişmedi). Yeni keşifsel analiz: `docs/tez/scripts/temel_olcum_testi.py` → `docs/reports/tez_temel_olcum/`.
  - NER −0.6 [−1.5, 0.3]; NER+W2V −1.2 [−2.2, −0.1] (Holm p = 0.028, 2 karşılaştırma); 14 koşunun hiçbiri Holm sonrası anlamlı değil.
  - Temel ölçümde 171 yanıtta seçenek yok; 162'si Grok-4.7'nin "hiçbiri" yanıtı (yanlış sayılmıştı, puanlama değişmedi). Zor 35 kümesi bu yanıtlar dışlanınca da ölçütü karşılıyor.
  - Teze eklendi: özgün ve temel istemin şablon farkı, iki bozuk MORABLES kaydı (200032, 200057), AnaloBench S10, genel ailenin pilot modellerle sınırlı olması, katkı paragrafı. "25'ten fazla yöntem" → modellerle sınanan 20 yöntem.
