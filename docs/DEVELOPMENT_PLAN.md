# Geliştirme planı ve durum

Durum: ✅ tamam · ⏳ bekliyor · 🔒 kullanıcı onayı gerekli

| Task | İçerik | Durum | Çıktı |
|---|---|---|---|
| 01 | Repository / altyapı analizi | ✅ | `docs/CURRENT_STATE.md` |
| 02 | DB bütünlük kontrolü | ✅ | 12.600 sonuç tutarlı (CURRENT_STATE) |
| 03 | Ortak NLP arayüzü | ✅ | `lab/nlp/base.py`, `registry.py` |
| 04 | D08 Discourse | ✅ | `lab/nlp/discourse.py` |
| 05 | D07 SRL → D07-rb | ✅ | araştırma + `lab/nlp/srl.py` |
| 06 | D06 Dependency | ✅ | `lab/nlp/dependency.py` |
| 07 | D04 WordNet | ✅ | `lab/nlp/wordnet.py` |
| 08 | D05 WSD + WordNet | ✅ | `lab/nlp/wordnet.py` |
| 09 | D09 SRPE | ✅ | `lab/nlp/srpe.py` |
| 10 | D10 Dense + C01 | ✅ | `lab/nlp/srpe.py`, `registry.py` |
| 11 | Offline validation | ✅ | `lab/validate.py`, `docs/reports/phase0_*.md` |
| 12 | Zorluk tabanlı örnekleme | ✅ | `lab/sampling.py`, manifest `phase1_seed42_v1` |
| 13 | Fiyat ve bütçe | ✅ | `lab/pricing.py`, `config.py`, `pipeline._Budget` |
| 14 | Cache, dedup, resume | ✅ | `lab/pipeline.py`, `lab_results.request_key` |
| 15 | Aşamalı deney hattı | ✅ | `lab/pipeline.py`, `report.py`, `cli.py` |
| 16 | İstatistik motoru | ✅ | `lab/metrics.py`, `stats.py` |
| 17 | Experiment Lab paneli | ✅ | `2026_tez_fe/routes/lab.js` ve diğerleri |
| 18 | Unit / integration testleri | ✅ | `2026_Tez/tests/` (52 test, API yok) |
| 19 | Faz 1 dry-run raporu | ✅ | `docs/reports/phase1_dry_run.md` (720 çağrı, ~$0.14) |
| 20 | Gerçek pilot (Faz 1) | ✅ | `P1-20261203-233540`, $0.054; hiçbir yöntem B00'ı geçmedi → Faz 2 kararı kullanıcıda |
| 21 | Faz 1b rehbersiz annotation (-ng) | ✅ | `P1-20261204-194509`, $0.017; hipotez desteklenmedi |
| 22 | B00 tekrarı (gürültü tabanı) | ✅ | `P1-20261205-064336`, $0.005; cevapların %20'si değişiyor, ±5 pp gürültü |
| 23 | Faz D teşhis (X01 düşünce zinciri, 35 zor soru × 6 tez modeli) | ✅ | `PD-20261205-065740`, $3.38; `docs/reports/phaseD_ozet_2026-12-05.md` |
| 24 | Etiket denetimi tablosu (35 soru, insan doğrulaması için) | ✅ | `docs/reports/phaseD_etiket_denetimi.xlsx`, `lab/label_review.py` |
| 25 | D11 dönüm noktası + D12 yüzeysel örtüşme yöntemleri (ücretsiz, testler 71/71) | ✅ | `docs/reports/phaseD_yontemler_D11_D12.md` |
| 26 | D11 pilotu (Faz 1 örneklemi, pilot modeller) | ✅ | `P1-20261205-112440`, $0.011; D11 −10, D11-ng −7,5 pp → yardımcı değil |
| 27 | Faz E bağlaç lab'ı (D13/D14 + D08-ng) ve danışman fikri D15/D16 | ✅ | `PE-20261206-175100`, `PE-20261206-182430`; yardımcı değil, D15-ng +1,9 (gürültü düzeyi) |
| 28 | CDPE_V1 (kullanıcı modülü, 3 varyant, fazlar C0–C3) | ✅ kod · 🔒 C1 | `docs/CDPE.md`, `lab/nlp/cdpe.py`, `lab/cdpe_cli.py`; C0 raporu; C1 dry-run `PC1-20261206-215336` ($0,0083) |
| 29 | Yöntem deneyi kararları + dashboard karşılaştırması | ✅ | `lab/verdict.py`, panel `/lab/methods`, `docs/reports/lab_yontem_kararlari.md` (testler 153/153) |
| 30 | CDPE zor 35 soru × 3 model (B seçeneği) | ✅ | `PE-20261206-221555`, $1,16; üç varyant da B00'ı geçmedi (−1,9 / −1,0 / −1,0), çözülemeyen soru 30 → 31–32 |
| 31 | Faz G0 tarihsel analiz (uyuşma, literalizm, öznitelik, gürültü, etiket desteği) | ✅ | `lab/phaseg/g0.py`, `docs/reports/phaseG_*_TR.md`, `docs/reports/phaseG/` ($0) |
| 32 | D17–D26 hedefli anlatı yöntemleri (STRUCT prompt koşulu) | ✅ kod | `lab/nlp/narrative_core.py`, `narrative_methods.py`; testler 473/473 |
| 33 | G6 kalite + önizleme, G1/G2 tasarımı, A–D maliyet senaryoları | ✅ | `lab/phaseg/quality.py`, `design.py`; `phaseG_preview_TR.md`, `phaseG_cost_estimation_TR.md` |
| 35 | Faz G3: D22 bağımsız doğrulaması (tam yedek → migration 005 `lab_questions` → 152 yeni soru → ön kayıt → koşu) | ✅ | `PG3-20261219-012853` 912 çağrı, $2,060; D22 doğrulanmadı (+0,4 [−1,5, 2,4]; MORABLES 0,0); `phaseG3_conclusion_TR.md` |
| 36 | PUM 01 (`pum_prompt/01_D22_D27.md`): D22 G3 ilişki denetimi (kör, kayıtlı), kazanım/kayıp yeniden analizi, örtüşme ve duyarlılık, D27 CARA 1.0.0 (önizleme + ablation), maliyetsiz dry-run planı, `Data_export/pum/` | ✅ | Koşu `20261220T001555Z-6c00905`; `Data_export/LATEST.md`; `docs/reports/PUM_01_D22_D27_RAPORU_2026-12-20.md`; yeni model çağrısı 0; testler 501/501 |
| 37 | PUM 02 (`pum_prompt/02_D27_Filtreleme_ve_Prompt_Kontrolu.md`): D27 aşırı/eksik süzme denetimi, 8+8 filtre kombinasyonu, D27 1.1.0 adayları (`D27v11`, `-sal`, `-sr`; 1.0.0 değişmedi), F01 biçim kontrolü, bağımsız insan denetim formu, B00/F01/D27C ön kayıt taslağı + dry-run, yanıt çelişkisi taraması | ✅ | Koşu `20261220T014956Z-71d5e1a`; `docs/reports/PUM_02_D27_FILTRE_PROMPT_KONTROLU_RAPORU_2026-12-20.md`; yeni model çağrısı 0; testler 540/540 |
| 34 | G8 ücretli koşular (kullanıcı onayı +$8): ön kayıt → G1 (735 çağrı) + G2 (516 çağrı) | ✅ | `PG1-20261219-002935` $2,357, `PG2-20261219-002951` $1,719; H1 desteklenmedi (D25 −0,8 [−5,4, 4,7]); 9 değerlendirmenin hepsi "işe yaramadı"; D26 kural gereği çalıştırılmadı; `phaseG_conclusion_TR.md` |
| 38 | Tez metni: karşılaştırmalı analiz amacı, 3.2 seçim gerekçesi, Çizelge 4.5 (D22 model bazında), 5.2 DeepSeek-R1 örneği | ✅ | `docs/tez/akademik/Tez_Akademik.docx` (76 s.) |
| 39 | Tez: gözden geçirme düzeltmeleri, açık yöntem/deney adları (`docs/ADLANDIRMA.md`, Ek 3), yedi yakın çalışma | ✅ | `docs/tez/akademik/Tez_Akademik.docx` (80 s.) |
| 40 | Tez: yapay zekâ kullanım beyanı (3.9) ve hata kodlayıcının adı (Claude) | ✅ | `docs/tez/akademik/Tez_Akademik.docx` |
| 41 | Teşhis deneyi: 210 yanıt + 35 yanıt anahtarı için kör insan incelemesi | ⏸ yapılmayacak (yazar kararı, 2026-12-25); tezde sınırlılık olarak yazıldı | `docs/tez/inceleme/hata_turu_inceleme.html` |
| 42 | Doğrulama deneyi: 154 ilişki için kör insan incelemesi | ⏸ yapılmayacak (yazar kararı, 2026-12-25); tezde sınırlılık olarak yazıldı | `docs/tez/inceleme/iliski_inceleme.html` |
| 43 | İki yapay zekâ kodlayıcısı (Claude, ChatGPT) arasındaki uyum | ✅ | `docs/tez/inceleme/kodlayici_uyumu.md` |
| 44 | Tez: ikinci değerlendirmenin düzeltmeleri, temel ölçüm testleri | ✅ | `docs/reports/tez_temel_olcum/ozet.md`, `docs/tez/akademik/Tez_Akademik.docx` (84 s.) |

## Sıradaki adımlar
000000. **(2026-12-20) PUM 02:**
   - ✅ D27v11 (G3 geliştirme, ön etiket): doğru-merkezi koruma 0,42 → 0,79; değişmeden tutulan yanlış 17 → 7; yanlış eleme 0,69 (değişmedi); `pending_review` 24. Bağımsız kanıt değil.
   - ✅ F01 + ön kayıt taslağı + dry-run (139 soru, 807 çağrı, ≈ $1,88). Doğruluk not_run.
   - 🔒 İnsan denetimi: `Data_export/pum/human_decisions/d27_relations_v1.csv` (80 bağımsız + 29 G3 maddesi) → kabul ölçütleri (≥ %80 / ≥ %70) → D27C'yi dondur → ön kaydı kesinleştir → kullanıcı onayı → B00/F01/D27C koşusu. Ayrıntı: `next_actions.json`.
0000000. **(2026-12-25) Tez taslağı v2:** `docs/tez/Tez_Taslak_v2.docx` (72 sayfa) esas belgedir; `tez_docx.py` ile yeniden üretilmez.
   - ✅ Başlık (danışman önerisi: "…İyileştirilmesinin Karşılaştırmalı Analizi"), Özet/Abstract, Giriş ve Sonuç karşılaştırmalı analiz çerçevesine uyarlandı; "cevap" → "yanıt" terim birliği; X01 eşleştirme açıklaması.
   - ⏳ Dil çalışması: `docs/tez/bolumler/` (15 bölüm dosyası + kılavuz). Kullanıcı metni kendi cümleleriyle yazacak; tamamlanan bölümler paragraf kimliğiyle Word'e aktarılacak.
   - ✅ Güncel belge `docs/tez/akademik/Tez_Akademik.docx` (76 sayfa): içerik düzeltmeleri, "soyut konuşma" tanımı, Çizelge 5.2. ⏳ Giriş, 5.3 yorumu, 5.4 ve Sonuç kullanıcı tarafından yazılacak.
   - 🔒 Sonraki: Teşekkür, Öz Geçmiş (kullanıcı); İngilizce başlık ve AS2 ifadesi (danışman); insan etiket denetimi.
000000. **(2026-12-22) Tez taslağı, bütün bölümler:** `docs/tez/Tez_Taslak.docx` (65 sayfa, Van YYÜ FBE şablonu).
   - ✅ Giriş (araştırma soruları AS1–AS4), Kaynak Bildirişleri (genelden özele, 7 alt bölüm), Materyal ve Yöntem (Şekil 3.1 akış, Çizelge 3.1 veri setleri, Çizelge 3.2 yöntemler), Bulgular (13 şekil), Tartışma ve Sonuç (literatürle karşılaştırma eklendi, sonuç AS1–AS4'e göre). Özet/Abstract, simgeler ve kısaltmalar, Ek 1 (B00/D22 istem örneği), Ek 2 (veri ve kod), KAYNAKLAR (58 kaynak). Betikler `docs/tez/scripts/` (`tez_metin.py`, `tez_docx.py`, `sekiller.py`). API yok, $0.
   - ✅ Kaynakça doğrulandı (2026-12-22): 58/58 kaynak birincil kayıtlarla eşleşti; tam yazar listeleri, DOI/URL; düzeltmeler `docs/tez/03_KAYNAKCA_DOGRULAMA.md`.
   - 🔒 Danışman okuması; başlık ("konuşma"/"anlatı"); Teşekkür, Öz Geçmiş, jüri bilgileri; etik kurul sayfasının çıkarılması; Word'de alanların güncellenmesi (F9); insan etiket denetimi.
00000. **(2026-12-20) PUM 01:**
   - ✅ D22 denetimi: gönderilen 154 ilişkinin 65'i kör denetimde yanlış. H1'in +0,4'ü tamamen 300007'ye bağlı. Kazanımlar ağırlıkla yanlış ilişkili sorularda.
   - ✅ D27 (CARA) kod, testler ve önizleme hazır. Doğruluk not_run. G3 artık D27 geliştirme verisi.
   - 🔒 İnsan denetimi (`Data_export/pum/human_decisions/d22_g3_relations.csv`), D27 aşırı süzme düzeltmesi, taze Excel dökümü (CR), D27 ön kaydı ve bağımsız test onayı (dry-run: 139 soru, 834 çağrı, ≈ $1,88). Ayrıntı: `next_actions.json`.
0000. **(2026-12-19) Faz G (Tez V3):**
   - ✅ G0, D17–D26, G6 kalite/maliyet, Türkçe raporlar (`docs/reports/phaseG_*_TR.md`). Ücretli çağrı yok.
   - ✅ G8: ön kayıt (`phaseG_preregistration_TR.md`) → G1 + G2 koşuldu ($4,08). Hiçbir yöntem B00'dan ayrışmadı.
   - ✅ G3 (kullanıcı: "D22'yi doğrula, her şeyi yedekle"): D22 bağımsız sorularda doğrulanmadı. Faz G toplamı $6,14 / $8.
   - 🔒 Sonraki: tez yönü kararı (B güçlü desteklendi), insan etiket denetimi, tez yazımı.
   - 🔒 Tez yönü (A/B/C) kararı: `phaseG_research_recommendation_TR.md`.
   - 🔒 Etiket denetimi: kör görünüm `phaseG_label_audit_blind_TR.md`, kararlar yine `phaseD_etiket_denetimi_TR.md` dosyasına.
   - G3 (bağımsız küme) için yeni soru ekleme migration'ı ve ayrı bütçe gerekir.
000. **(2026-12-07)** CDPE ve yöntem kararları:
   - ✅ CDPE zor sorularda ölçüldü (`PE-20261206-221555`): işe yaramadı. C1 pilotu (10 karışık soru, gpt-6-luna) ve C3 artık öncelikli değil; 🔒 yapılıp yapılmayacağı kullanıcı kararı.
   - Sonrasında `cdpe_cli report` → C2 seçimi → 🔒 `approve --phase C3` → C3 planı (≈ $0,33, kalan bütçe ≈ $0,39).
   - Her yeni koşudan sonra `python -m lab.verdict` (panel `/lab/methods`).
   - Kullanıcı isteği (2026-12-07): her adım sonunda otomatik commit + push + sunucu güncel.
   - İsteğe bağlı: C0 spaCy denetiminde `cc` için baş POS kontrolü (and/but/or oranları iyimser).
00. **(2026-12-06)** Bağlaç lab'ı (Faz E, D13/D14 + D08-ng):
   - Kod, testler (84/84) ve önizleme hazır.
   - Dry-run `PE-20261206-173516`: 840 çağrı, kaba gerçekçi tahmin $5–10, kalan bütçe $1,54.
   - Kalibrasyon yapıldı ($0,356). Bütçe $10'a çıkarıldı (kullanıcı onayı).
   - Tam koşu (Grok hariç) `PE-20261206-175100` tamamlandı ($4,53).
   - Sonuç: D08-ng, D13-ng ve D14-ng B00'ı geçmiyor (Δ −0,6 / −2,3 / −1,1 pp, CI sıfırı kapsıyor); cevapların %88'i B00 ile aynı.
   - Lab toplam ≈ $8,84 / $10.
   - 🔒 Kullanıcı kararları:
     - Grok eklenecek mi?
     - Kod commit edilecek mi?
     - Tez yönü: etiket gürültüsü + "NLP annotation sistematik hatayı düzeltmiyor" ana bulgu olarak mı yazılacak?
   - 🔒 `phaseD_etiket_denetimi_TR.md` kullanıcı tarafından doldurulacak.
0. **(2026-12-05 itibarıyla güncel)** Faz D sonrası, kullanıcı kararı bekleyenler:
   - 🔒 27 şüpheli/belirsiz etiketin insan denetimi: tablo hazır (`phaseD_etiket_denetimi.xlsx`), kullanıcı/danışman dolduracak.
   - D11 pilotu tamamlandı: yardımcı değil (−10 / −7,5 pp; zor sorularda düzeltme yok). D12 pilotu yapılmadı (ön kontrolde zayıf).
   - 🔒 Yön kararı: etiket denetimi sonucu tezin ana bulgusu olabilir ("ortak hataların çoğu benchmark gürültüsü"); NLP yöntemlerinin hiçbiri gürültü tabanını aşmadı.
   - 🔒 Lab harcaması ≈ $3,46 / $5: yeni ücretli deney için bütçe artışı gerekebilir.
   - Aşağıdaki 1–2 tamamlandı; 3 (Faz 2) bu bulgular ışığında yeniden değerlendirilecek.
1. 🔒 Smoke test (kullanıcı onayıyla, < $0.01): her pilot modelde 1–2 B00 çağrısı. Kontrol edilecekler:
   - `temperature` kabul ediliyor mu, reasoning tokenları ne kadar, `Answer: X` ayrıştırılıyor mu?
   - Gerekirse `config.models[...]` (`drop_params` / `extra_body` reasoning ayarı) ve `est_output_tokens` güncellenir, plan yenilenir.
2. 🔒 Faz 1 çalıştırma (720 çağrı, tahmini $0.14, bütçe $0.50).
3. Faz 1 raporu → kullanıcı onayı → Faz 2 planı.
4. Faz 3B / 4 için yeni soru seçimi (`select_*.py` + dışlama listesi + hikâye örtüşme kontrolü) ve power analysis.

## Açık riskler / kararlar
- Migration 005: lab_* tablolarının `questions` FK'ları trigger ile değiştirildi (kullanıcı kararı). Geri alma adımları migration başlığında. Yedek: `~/backups/tez/full_20261219_012150/` + yerel `C:\Users\p\backups\tez\`.
- Gürültü tabanı düzeltmesi: "%20 cevap değişimi" yalnız pilot modellere ait; tez modellerinde %6,0 (zor sorularda %13,5). Görev 22 satırı tarihsel kayıt olarak bırakıldı.
- D25 en sık D19'u seçiyor (D11'e yakın); kural sırası ücretli koşudan önce dondurulmalı.
- D07 gerçek SRL değil (D07-rb). Yerel ve uyumlu bir SRL modeli bulunursa ayrı kimlikle eklenebilir.
- D09 token artışı (~%75) D07-rb'den (%62) fazla. Faz 1 sonucuna göre `max_frames` ve `rel_arg_tokens` sıkılaştırılabilir (sürüm artırılarak).
- `tez-dashboard/server.py`'deki gömülü DB parolası temizlenmeli (kullanıcı kararı).
