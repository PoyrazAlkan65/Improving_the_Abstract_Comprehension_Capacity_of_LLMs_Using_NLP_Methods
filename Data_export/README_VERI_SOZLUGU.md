# Data_export — Tez veritabanının tam Excel dökümü

**Ne:** PostgreSQL `tez_db` veritabanının tamamı. 13 tablonun hepsi, bütün satırlar ve sütunlar, en baştan (BIG-bench v1, 2026-04) son deneye (Faz G3, 2026-12-19) kadar.
**Ne zaman:** dışa aktarma zamanı `export_manifest.json` içinde (UTC).
**Nasıl:** `2026_Tez/lab/export_xlsx.py` (salt-okunur bağlantı; veritabanında hiçbir şey değişmedi). Yeniden üretmek için (sunucu):

```
cd ~/tez_deploy && docker compose --profile eval run --rm lab python -m lab.export_xlsx /repo/Data_export </dev/null
```

Bu döküm **ham veridir**. İstatistiksel sonuçlar (Δ, güven aralığı, Holm) burada hesaplanmış hâliyle yok. Onlar için `docs/reports/TEZ_GENEL_DURUM_RAPORU_2026-12-20.md` ve faz raporlarına bakın.

---

## 1. Önce bunu açın: `00_OZET_tablolar.xlsx`

Hazır özet tablolar. Her sayfanın 1. satırında açıklama var.

| Sayfa | İçerik |
|---|---|
| `dosya_listesi` | Her dosyanın tablo adı, satır ve sütun sayısı |
| `dashboard_dogruluk` | Ana veri: benchmark × model × prompt türü (original/ner/nerw2v) doğruluğu |
| `dashboard_kosular` | Ana veri: 7 koşunun (run_tag) prompt türüne göre doğruluğu ve tarihleri |
| `lab_deneyler` | 21 lab deneyi: faz, durum, yeni sonuç sayısı, **harcama (USD)**, yöntemler, modeller, notlar |
| `lab_dogruluk_deney_yontem` | Deney × yöntem × tekrar doğruluğu |
| `lab_dogruluk_yontem_model` | Yöntem × model doğruluğu (bütün deneyler birleşik) |
| `lab_harcama_model` | Model başına çağrı, token, harcama, ortalama gecikme |
| `lab_hata_turleri` | Model × hata türü |
| `yontem_kararlari` | Her (deney, yöntem) için resmi "işe yaradı / yaramadı" kararı (JSON) |

> **Uyarı:** `lab_dogruluk_*` sayfalarındaki ham doğruluklar, yöntemleri **birbiriyle** karşılaştırmak için kullanılmamalı. Her deney farklı soru kümesinde ve farklı modellerle yapıldı (ör. zor 35 soruda B00 %5, G3'te %76). Doğru karşılaştırma, aynı deneydeki B00 ile aynı (soru, model) çiftlerinde eşleştirilerek yapılır. Bu karşılaştırma raporlarda var.

---

## 2. Dosyalar ve tablolar

Veri iki katmandan oluşuyor:

- **Ana veri (Tez V1):** `questions` + `model_responses`. Tezin ilk deneyi, yani original / NER / NER+W2V. **Dokunulmaz:** lab bu tablolara asla yazmaz.
- **Lab verisi (Tez V2/V3):** `lab_*` tabloları. Faz 0'dan G3'e kadar bütün NLP yöntem deneyleri.

| Dosya | Tablo | Satır | Ne ifade ediyor |
|---|---|---|---|
| `01_questions.xlsx` | questions | 400 | Ana 400 soru (4 benchmark × 100) |
| `02_model_responses.xlsx` | model_responses | 12.600 | Ana deneyin bütün cevapları |
| `03_lab_questions.xlsx` | lab_questions | 152 | Faz G3 bağımsız doğrulama soruları (ana 400'e dahil değil) |
| `04_lab_experiments.xlsx` | lab_experiments | 21 | Lab deneyleri: dry-run planları, durdurulanlar ve tamamlananlar |
| `05_lab_results.xlsx` | lab_results | 4.828 | **Lab'ın asıl verisi:** her ücretli LLM çağrısının cevabı, doğruluğu, token ve maliyeti |
| `06_lab_prompts.xlsx` | lab_prompts | 1.392 | Gönderilen prompt metinleri (hash ile `lab_results`'a bağlanır) |
| `07_lab_enrichments.xlsx` | lab_enrichments | 5.774 | NLP yöntemlerinin her soru için ürettiği çıktı (önbellek) |
| `08_lab_samples.xlsx` | lab_samples | 740 | Örneklem manifestleri: her fazda hangi soruların hangi sırayla seçildiği |
| `09_lab_methods.xlsx` | lab_methods | 12 | Yöntem kaydı (yalnız Faz 1 yöntemleri kayıtlı; diğerleri kodda, bkz. §4) |
| `10_lab_models.xlsx` | lab_models | 13 | Model kataloğu ve rolü (strong / pilot / alternative) |
| `11_lab_model_prices.xlsx` | lab_model_prices | 13 | Fiyat snapshot'ı (1M token başına USD) |
| `12_lab_reports.xlsx` | lab_reports | 101 | Panelde gösterilen raporlar (JSON): dry-run, faz raporu, yöntem kararı, CDPE |
| `13_lab_decisions.xlsx` | lab_decisions | 0 | Faz geçiş onayları. Boş: hiçbir yöntem "Faz 2'ye geç" onayı almadı. |
| `export_manifest.json` | — | — | Dışa aktarma zamanı, satır sayıları, bölünen hücre sayısı |

### İlişkiler (anahtarlar)

```
questions.question_id ─┬─< model_responses.question_id
                       ├─< lab_results.question_id      (ya da lab_questions.question_id, G3)
                       ├─< lab_samples.question_id
                       ├─< lab_prompts.question_id
                       └─< lab_enrichments.question_id
lab_experiments.experiment_id ─< lab_results.experiment_id
lab_prompts.prompt_hash ─< lab_results.prompt_hash
lab_samples.manifest_id = lab_experiments.manifest_id
```

---

## 3. Sütun sözlüğü

### 3.1 `questions` (ana 400 soru)
| Sütun | Anlamı |
|---|---|
| question_id | Kimlik. Aralık benchmark'ı gösterir: **1–100 BIG-bench**, **100000+ ARN**, **200000+ MORABLES**, **300000+ AnaloBench** |
| dataset | `bigbench_abstract_narrative` (5 şık, atasözü) · `arn` (2 şık, analojik hikâye) · `morables` (5 şık, fabl dersi) · `analobench` (4 şık, analojik eş) |
| input | Hikâye / soru metni (orijinal) |
| input_ner, input_nerw2v | Eski deneyde NER ve NER+GloVe ile zenginleştirilmiş metin |
| choice_a … choice_e | Şıklar (ARN'de yalnız A–B, AnaloBench'te A–D dolu) |
| correct_letter, correct_answer | Altın (doğru kabul edilen) cevap |
| choices_ner, choices_nerw2v | Şıkların zenginleştirilmiş hâli (JSON) |
| source_id | Kaynak veri setindeki kimlik |
| meta | Ek bilgi (JSON). MORABLES'ta `choice_classes`: her şıkkın çeldirici sınıfı (`ground_truth`, `partial_story`, `based_on_adjectives`, `injected_adjectives`, `similar_characters`) |
| run_tag, added_at | Yükleme etiketi ve tarihi |

### 3.2 `model_responses` (ana deney, 12.600 cevap)
7 koşu (run_tag) × 1.800 = 6 model × 100 soru × 3 prompt türü.

| Sütun | Anlamı |
|---|---|
| question_id, dataset | Soru |
| model | Model. BIG-bench koşusunda eski adlar var (`xai/grok-3`, `meta-llama/llama-4-scout`, `anthropic/claude-opus-4-5`); diğer 6 koşuda Grok-4.7 ve güncel adlar |
| prompt_type | `original` (zenginleştirme yok) · `ner` (spaCy NER/POS etiketleri) · `nerw2v` (NER + GloVe komşu kelimeleri) |
| enrich_target | Zenginleştirmenin uygulandığı yer: `question` (hikâye) ya da `choices` (şıklar) |
| run_tag | Koşu: `v1_bigbench_2026-04`, `arn_v1_…` (question), `arn_v2_choices_…`, `morables_v1_choices_…`, `morables_v2_question_…`, `analobench_v1_choices_…`, `analobench_v2_question_…` |
| predicted | Modelin cevap harfi. `?` = ayrıştırılamadı ya da şık dışı cevap; yanlış sayılır |
| is_correct | predicted = correct_letter |
| response | Modelin ham cevap metni |
| prompt_text | Gönderilen prompt. Bazı eski koşularda boş, ör. ARN v1 |
| error | API hatası (yalnız Grok-3'te 4 satır) |

Aynı soru, model ve original prompt her benchmark'ta iki koşuda (v1/v2) bulunur. Bu ikili, **aynı prompt'un iki çekilişi** olarak gürültü tabanı ölçümünde kullanıldı (değişim %6,0).

### 3.3 `lab_questions` (G3, 152 soru)
`questions` ile aynı yapı (ner sütunları yok) ve şu ek alanlar:
- `holdout_set`: `G3`
- `source_file`: kaynak dosya
- `selection`: seçim kuralı ve tohum (seed 2026; mevcut sorularla aynı hikâye, doğru şık ya da ders paylaşanlar dışlandı)

### 3.4 `lab_experiments`
| Sütun | Anlamı |
|---|---|
| experiment_id | Önek fazı gösterir: `P1-` Faz 1 pilot (+1b, B00 tekrarı, D11) · `PD-` Faz D (CoT teşhisi) · `PE-` Faz E/F/CDPE (zor 35, bağlaç) · `PC1-` CDPE pilotu (yalnız plan) · `PG1/PG2/PG3-` Faz G. Sonrası tarih-saat (UTC) |
| phase | 1, D, E, C1, G1, G2, G3 |
| manifest_id | Kullanılan örneklem (`lab_samples`) |
| status | `planned` (yalnız dry-run) · `paused` (durduruldu) · `completed` |
| dry_run | true = yalnız planlandı, API çağrısı yapılmadı |
| config | Modeller, yöntemler, üretim ayarları (`temperature 0`, `max_tokens`), seed (JSON) |
| estimate | Dry-run maliyet tahmini |
| budget_usd | Deneyin bütçe tavanı |
| git_sha, template_version | Kod sürümü, prompt şablonu sürümü (V2) |
| notes | Açıklama |

### 3.5 `lab_results` (en önemli lab tablosu)
Her satır bir LLM çağrısıdır.

| Sütun | Anlamı |
|---|---|
| request_key | Tekil istek anahtarı (soru + model + yöntem + sürüm + hedef + tekrar + config). Aynı istek tekrar çalıştırılmaz, sonraki deneyler bunu yeniden kullanır |
| experiment_id | Sonucu **ilk üreten** deney. Yeniden kullanılan B00 sonuçları burada eski deneyle görünür |
| question_id, dataset, model | Soru ve model |
| method_id, method_version | Koşul: B00, C01, D04…D25, X01, CDPE_V1_* (bkz. §4). `-ng` = rehber cümlesiz |
| target | `none` (B00 / C01 / X01: zenginleştirme yok) · `question_only` (yalnız hikâye zenginleştirildi) · `question_and_choices` (hikâye + şıklar birlikte, ör. D16, CDPE) |
| repeat_id | 0 = ilk çekiliş, 1 = **aynı prompt'un ikinci çekilişi** (gürültü ölçümü) |
| prompt_hash | `lab_prompts.prompt_hash` ile prompt metnine bağlanır. Yöntem fallback'e düştüyse B00 ile aynı hash olur |
| gen_config, gen_config_hash | Üretim ayarları (temperature, max_tokens …) |
| predicted, correct_letter, is_correct | Cevap harfi (`?` ya da boş = geçersiz, 41 satır), altın harf, doğru mu |
| error_kind | `ok` 4.787 · `length` 35 (token sınırında kesildi, çoğu Nemotron) · `parse_error` 4 · `refusal` 2. `ok` dışındakiler yanlış sayılır |
| response | Ham cevap (X01'de düşünce zinciri dahil) |
| finish_reason | Sağlayıcının bitiş nedeni |
| input/output/reasoning/cached_input_tokens | Token kullanımı |
| cost_usd, cost_source | Çağrı maliyeti; `provider` = sağlayıcının bildirdiği, `estimated` = fiyat tablosundan hesaplanan |
| provider, model_version, latency_ms | Yönlendirilen sağlayıcı, sürüm (çoğu boş), gecikme |

**Toplam:** 4.828 çağrı, **$16,904** (bütün lab harcaması).

### 3.6 `lab_prompts`
| Sütun | Anlamı |
|---|---|
| prompt_hash | Anahtar |
| template_version | Prompt şablonu sürümü |
| method_id | Koşul |
| target | Hedef |
| question_id | Soru |
| text | **LLM'e gönderilen tam metin.** Yöntemin prompt'a tam olarak ne eklediğini görmek için en iyi yer |

### 3.7 `lab_enrichments`
NLP çıktılarının önbelleği. Bazıları hiç ücretli koşuda kullanılmadı: Faz 0 doğrulaması ve G6 kalite önizlemesi 400 sorunun hepsinde üretildi.

| Sütun | Anlamı |
|---|---|
| method_id, method_version, config_hash, nlp_model | Hangi yöntem, sürüm, ayar ve spaCy modeli |
| question_id, field | Soru; `field` = `question` (yalnız hikâye) ya da `pair` (hikâye + şıklar) |
| output | Yöntem çıktısı (JSON): üretilen satırlar, fallback nedeni, ek token, D25'te yönlendirme izi |
| annotation_count | Üretilen işaret sayısı |
| processing_ms | Süre |

`output` 32.000 karakteri aşan 1 sütunda `output__devam1` sütunu var (bkz. §5).

### 3.8 `lab_samples`
| Sütun | Anlamı |
|---|---|
| manifest_id | Örneklem: `phase1_seed42_v1` (40, zor ağırlıklı) · `phaseD_seed42_v1` / `phaseE_…` / `phaseG1_…` (aynı **zor 35** soru; original doğruluğu ≤ %20) · `phaseG2_seed42_v1` (43 dengeli, önceden kullanılmamış) · `phaseG3_seed42_v1` (152 bağımsız) · `phaseC1_…` (10) / `phaseC3_…` (390): CDPE için planlandı, **koşulmadı** |
| position | Sıra |
| stratum | Katman: `easy` / `medium` / `hard` (zorluk) · `holdout` (G3) · `cdpe_dev` / `cdpe_eval` (CDPE planı) |
| difficulty | Ana verideki original doğruluk (0–1) |
| seed, info | Seçim tohumu, ek bilgi |

### 3.9 Diğer küçük tablolar
- **lab_methods:** Faz 1'de kayıtlı yöntemler (ad, açıklama, kontrol mü). Sonraki yöntemlerin (D11–D26, CDPE, X01) tanımı kodda ve `docs/NLP_METHODS.md`, `docs/CDPE.md`, `docs/reports/phaseG_nlp_methods_TR.md` içinde.
- **lab_models:** `strong` = 6 tez modeli · `pilot` = gpt-6-luna, nemotron-free (Faz 1) · `alternative` = kullanılmayan aday modeller.
- **lab_model_prices:** girdi / çıktı / önbellek fiyatı (USD / 1M token), `raw` katalog yanıtı.
- **lab_reports:** `report_type`: `method_verdict` 68 (yöntem kararları, panel /lab/methods) · `dry_run` 21 · `phase_report` 7 · `phase0_validation` 3 · `cdpe_c0_analysis` 1 · `cdpe_report` 1. İçerik `payload` (JSON); uzun olanlar `payload__devam1..3` sütunlarına bölündü.

---

## 4. Koşul (method_id) kısa sözlüğü

| Kimlik | Anlamı |
|---|---|
| B00 | Temel prompt: hikâye + şıklar, ek bilgi yok. **Bütün karşılaştırmalar buna göre yapılır** |
| C01 | Yalnız rehber cümle (NLP'siz kontrol) |
| D04 / D05 | WordNet üst kavram / + Lesk anlam ayrımı |
| D06 / D07-rb | Bağımlılık ilişkileri / kural tabanlı anlamsal rol (gerçek SRL değil) |
| D08 / D09 / D10 | Söylem bağlacı ilişkileri / seçici çerçeve + ilişki / filtresiz yoğun kontrol |
| D11 / D12 | Anlatı dönüm noktası / yüzeysel örtüşme işareti (D12 ücretli koşulmadı) |
| D13 / D14 | Bağlaç yan cümlelerine NER / + GloVe |
| D15 / D16 | Bağlaç eş anlamlıları / + eş anlamlı bağlaçlı şıkka öncelik |
| CDPE_V1_MINIMAL / SEMANTIC / EXTENDED | Bağlaç tabanlı söylem analizi (kullanıcının analizörü), 3 ayrıntı düzeyi |
| X01 | Yapılandırılmış düşünce zinciri (teşhis amaçlı, yöntem değil) |
| D18 / D19 / D21 | Amaç–sonuç / kırılma noktası / durum geçişi |
| **D22** | İlişkisel soyutlama (TRUST/HARM/… + PERSON_1 gibi argümanlar) |
| D24 | Hedefsiz yapısal sıkıştırma (kontrol) |
| D25 | Uyarlanabilir yönlendirme: her soruya tek yöntem ya da B00 |
| `-ng` eki | "no guidance": rehber cümle olmadan yalnız annotation |

Yöntemlerin ayrıntısı ve sonuçları: `docs/reports/TEZ_GENEL_DURUM_RAPORU_2026-12-20.md`.

---

## 5. Teknik notlar ve dikkat edilecekler

1. **Uzun metinler bölündü.** Excel bir hücrede en fazla 32.767 karakter tutar. 32.000 karakteri aşan 263 hücre `<sütun>__devam1`, `__devam2` … sütunlarına kayıpsız bölündü. Özgün metin = sütunların sırayla birleştirilmesi. Yalnız `lab_enrichments.output` ve `lab_reports.payload` etkilendi.
2. **JSON sütunları** (meta, config, output, payload, gen_config …) metin olarak yazıldı. Excel'de Power Query → JSON ile açılabilir.
3. **Zaman damgaları UTC**, `YYYY-MM-DD HH:MM:SS` metni.
4. **Yeniden kullanım:** bir deneyin B00'ı çoğu zaman önceki deneyden alındı. Örneğin Faz E'nin B00'ı CDPE ve D15/D16'da kullanıldı. Bir deneyin bütün koşullarını görmek için `lab_samples.manifest_id` ile soru kümesini, `request_key` / method / model ile sonuçları eşleştirin. `experiment_id` sütunu yalnız sonucu ilk üreten deneyi gösterir.
5. **Doğruluk hesabında** `predicted = '?'`, `error_kind <> 'ok'` satırları yanlış sayılır (raporlarla tutarlı).
6. **Etiketler denetlenmedi.** Zor 35 sorunun 19'unda altın etiket LLM kodlayıcıya göre şüpheli (`docs/reports/phaseD_etiket_denetimi_TR.md`). `correct_letter` veri setinin orijinal etiketidir.
7. **Benchmark lisansları:** soru metinleri BIG-bench, ARN, MORABLES ve AnaloBench veri setlerinden alınmıştır. Yeniden dağıtım ilgili veri setinin lisansına tabidir. BIG-bench, test verisinin web'de yayımlanmasının sonraki modellerin eğitim verisine sızabileceği konusunda uyarır.

## 6. Bilinen döküm hatası: `\r` kaybı (7a0e5c3)

Bu dökümde hücrelerdeki `\r\n` dizisi `\n`'e dönüştü (XML satır sonu normalizasyonu). CR içeren DB satırları: `questions` 100 (AnaloBench), `model_responses` 3.588, `lab_prompts` 401. Bu metinlerin SHA-256'sı DB'deki `prompt_hash` / `text_hash` ile tutmaz. `lab/pum` kayıtlı hash ile doğrulayarak geri kurar (`d22_audit.restore_crlf`). `lab/export_xlsx.py` artık `\r` karakterini `_x000D_` olarak yazıyor (`export_manifest.json → cr_escape`), `lab/pum/xlsx_io.read_table` geri çeviriyor. Taze döküm alınana kadar ham dosyalar olduğu gibi bırakıldı.

## PUM türetilmiş çıktılar

`pum/<run_id>/` (`run_id` = `<UTC>Z-<başlangıç kısa SHA>`) ham dökümden türetilir. Ham dosyaları değiştirmez, eski koşuları silmez. Güncel koşu ve sonuçlar: [`LATEST.md`](LATEST.md). Düzen ve yenileme: [`README.md`](README.md).

| Dosya | Birim / anahtar | Bağlantılar |
|---|---|---|
| `questions.partNNN.jsonl` | 152 G3 sorusu, `question_id`; anlatı ve seçenekler, **etiketsiz** | `labels.partNNN.jsonl` (doğru cevap, gizli ders) aynı anahtarla |
| `relations.partNNN.jsonl` | D22 aday ilişkisi, `relation_id` = `G3-<soru>-R<sıra>` | `question_id`; kaynak/cümle/fiil karakter aralıkları özgün (CR'li) anlatıya göre; `auto_flags` (kural) · `qual_*` (kör LLM denetimi) · `human_*` (insan) ayrı sütunlar |
| `blind_review.csv` | `relations` ile aynı, sonuç ve etiket içermez | `human_decisions/d22_g3_relations.csv` insan kararları (kalıcı) |
| `pairs.partNNN.jsonl` | (soru, model) çifti, `pair_id` = `G3-<soru>-<GPT\|LLAMA\|R1>`; 456 | `b00_result_id` / `d22_result_id` → `responses.result_id` (= `05_lab_results.id`); `*_prompt_hash` → `prompts.prompt_hash` |
| `prompts.partNNN.jsonl` | benzersiz prompt (234) | `used_by_result_ids`; `crlf_restored_from_export` |
| `responses.partNNN.jsonl` | 912 sonuç satırı | tekrarlı yanıt metni bir kez, diğerleri `response_ref_result_id` ile |
| `d27_preview.partNNN.jsonl` | soru başına D22 / D27 / 3 ablation bloğu ve D27 aday izi | `relation_changes[].relation_id`; `d27_accuracy` = null, `d27_status` = not_run |
| `overlaps.csv` | ana 400 ↔ G3 metin örtüşmesi | `kind`, `exact_match`, `normalized_match`, `*_role_is_gold` |
| `sensitivity.csv` · `quality_by_group.csv` · `leave_one_out.csv` | analiz tabloları (paydalar dahil) | `summary.json` |
| `next_actions.json` | kalıcı `issue_id` sorun listesi | önceki koşuya göre `delta_vs_previous_run` |
| `manifest.json` | girdi/çıktı SHA-256, kod commit'i, config, seed, satır sayıları, JSONL parça sırası ve kimlik aralıkları | kendini içermez |

### PUM 02 (`run02`) ek dosyaları

Koşu `pum/20261220T014956Z-71d5e1a/`. Etiketler PUM 01 kör denetiminin **ön etiketleridir** (`qual_*`, tek LLM denetçisi). İnsan kararı `human_*` sütunlarında ve `pum/human_decisions/` altında.

| Dosya | Birim / anahtar | Bağlantılar ve alanlar |
|---|---|---|
| `filter_trace.partNNN.jsonl` | G3 aday ilişki (160), `relation_id` | `pre_label` (ön etiket), `v100_triggered_all` (ilk elemeden sonra da bütün tetiklenen kurallar), `v100_checks` (anlam / rol / güvenilirlik / hepsi sağken önem), `decisions.<varyant>` = karar, ilk neden, son durum (`sent`, `rejected`, `not_sent_duplicate`, `not_sent_max_relations`, `not_sent_budget`), satır, `eval_status` (`pending_review` = düzeltilmiş satır, eski etiket aktarılmaz) |
| `variant_metrics.csv` | varyant (D22, D27, D27v11-sal, D27v11-sr, D27v11, D27v11[order], F01) | ham sayılar ve paydalar; `cc_*` = doğru+merkezi; `*_ci95` soru kümeli bootstrap; `vs_D27_*` kurtarılan / yeni tutulan; `accuracy` = null (`not_run`); `independent_acceptance` = null; `mean_ms_per_question` deterministik değil |
| `ablation.csv` | 16 satır: sürüm (1.0.0 / 1.1.0) × anlam / rol / önem açık-kapalı | `rejected_by_first_reason` (her ilişki tek kez); birden çok kural kategorisine takılanlar ayrı sütunda |
| `overfilter_cases.md` / `underfilter_cases.md` | vaka kartları | kaynak, önce/sonra, karar gerekçesi, kod yolu, regresyon testi |
| `d27_preview.partNNN.jsonl` | G3 sorusu | `variants.<ad>` = blok, fallback, ek token, `prompt_hash`, `equals_b00` |
| `blind_review.csv` | `item_id` = `AUD2-<soru>-R<sıra>[-C<n>]` (G3 dışı) ya da `G3-<soru>-R<sıra>-C<n>` (düzeltilmiş G3 satırı) | `set` ∈ independent_audit, g3_dev_pending_review; anlatı `audit_narratives` içinde; insan kararları `human_decisions/d27_relations_v1.csv` (kalıcı, dolu değer korunur) |
| `overlaps.csv` | set × alan (sorgu / seçenek / altın) × karşı küme × eşleşme (tam / normalize) | `n_matches`, `examples` |
| `response_conflicts.csv` | G1, G2 ve G3 ham yanıtında işaretlenen satır, `result_id` | `kind`: parse_mismatch (resmi şık ≠ son açık cevap) / reasoning_final_conflict (sezgisel); `official_answer_changed` = False |
| `control_prompts.partNNN.jsonl` | `prompt_id` = `<set>-<soru>-<kol>` | kol ∈ B00, F01, D27C, D22; `prompt_text` birebir, `prompt_hash`, `equals_b00` |
| `preregistration_draft.md`, `dry_run_plan.json` | deney taslağı | çağrı ve maliyet (fiyat snapshot'ı × G3 token ortalaması), MDE, çağrı sırası; doğruluk / fark / p / GA = null |
