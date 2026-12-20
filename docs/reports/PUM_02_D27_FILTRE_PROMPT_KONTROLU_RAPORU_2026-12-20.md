# PUM 02 — D27 filtreleri ve prompt biçimi kontrol deneyi hazırlığı (2026-12-20)

Koşu: [`Data_export/pum/20261220T014956Z-71d5e1a`](../../Data_export/pum/20261220T014956Z-71d5e1a/README.md) · görev: `pum_prompt/02_D27_Filtreleme_ve_Prompt_Kontrolu.md` · başlangıç `71d5e1a` (main, temiz) · kod `8c861f9` · referans `0a94afd` / PUM 01 `20261220T001555Z-6c00905`.

**Bu görevde:** yeni model çağrısı 0 · ücretli koşu 0 · faz onayı yok · sunucu dağıtımı yok · canlı DB değişikliği yok · ham Excel yenilenmedi (yeni DB kaydı yok).

> **Önemli:** Bu rapordaki bütün ilişki doğruluğu sayıları PUM 01 kör denetiminin **ön etiketlerine** dayanır. Bu etiketleri tek bir LLM denetçisi koydu, insan doğrulaması yok. G3, D27 için **geliştirme verisi**dir: 1.1.0 kuralları bu etiketlere bakılarak yazıldı, bu yüzden aşağıdaki iyileşme bağımsız kanıt değildir. LLM doğruluğunun iyileştiği iddiası ancak yeni deneyle sınanabilir; bu görevde doğruluk ölçülmedi (`not_run`).

## 1. Dört soruya kısa cevap

### Ne düzeldi?

Ölçüm D22'nin G3'te gönderdiği 154 ilişki üzerinde. 43'ü ön etikette doğru+merkezi, 65'i yanlış. GA, soru kümeli bootstrap (10 000 tekrar, seed 42) ile hesaplandı.

| Ölçü | D27 1.0.0 | **D27v11** (birleşik aday) |
|---|---|---|
| Doğru-merkezi, değişmeden tutulan | 18/43 = **0,42** [0,28; 0,57] | 34/43 = **0,79** [0,66; 0,91] |
| Doğru-merkezi, düzeltilerek tutulan (`pending_review`) | 2 | 4 |
| Yanlış ilişki elenen | 45/65 = 0,69 [0,57; 0,81] | 45/65 = 0,69 [0,59; 0,80] |
| Yanlış ilişki, değişmeden tutulan | **17** | **7** |
| Yanlış ilişki, düzeltilen (`pending_review`) | 3 | 13 |
| Blok üreten soru (152 sorudan) | 45 | 63 |
| Blokta değişmemiş doğru-merkezi ilişki olan soru | 17 | 28 |
| Blokta değişmemiş yanlış ilişki olan soru | 16 | 7 |
| Ortalama ek token (tahmin) | 24,2 | 25,5 |

- **1.0.0'ın tuttuğu 20 yanlış ilişki:** 1.1.0 bunların 9'unu siliyor ve 11'ini düzeltiyor (`pending_review`). Hiçbiri olduğu gibi kalmıyor.
- **1.0.0'ın elediği 23 doğru-merkezi ilişki:** 18'i geri geliyor. Kalan 5 kaybın nedenleri:
  - eksik nesne (200041),
  - edilgen yapı + alıntı (200083),
  - 4 aday öncüllü zamir (200261-R07, 200266-R01),
  - alıntı + zamir (200308-R01).

### Ne kötüleşti?

- **Yeni yanlış ilişkiler:** Önem süzgecini yumuşatmak, 1.0.0'ın elediği **7 yanlış** ve **4 belirsiz** ilişkiyi geri getiriyor. Kurtarılan her doğru-merkezi ilişki başına 0,39 yeni yanlış ilişki düşüyor. Bu ilişkiler modele giden bloğa girer, yani kapsama artışı tek başına başarı değildir.
- **Değerlendirilmemiş düzeltmeler:** `pending_review` sayısı 6'dan 24'e çıktı. Düzeltilen satırların doğruluğu bilinmiyor, eski etiket aktarılmadı.
- **Bileşenler tek başına zayıf:**
  - Yalnız önem düzeltmesi (`D27v11-sal`): yanlış eleme 0,52'ye düşüyor, 23 yanlış ilişki değişmeden kalıyor.
  - Yalnız anlam/rol düzeltmesi (`D27v11-sr`): yanlış eleme 0,83 ve yalnız 1 yanlış kalıyor. Ama doğru-merkezi koruma 0,51 ve kapsama 41 soru.
  - Hedeflere (≥ 0,80 / ≥ 0,70) G3'te en yakın aday birleşik olan. Yine de doğru-merkezi koruma 0,79 ile sınırın hemen altında, ve bu sonuç geliştirme verisinde.
- **Alternatif sıralama politikası:** `D27v11[order]`, yani düşük önemli ilişkiyi yalnız sıralamada sona atmak, aynı kurtarmayı daha pahalı yapıyor: 9 yeni yanlış ilişki, yanlış eleme 0,66.

### Hangi kanıt eksik?

1. **İnsan etiketi yok.** Ne G3'te ne bağımsız sette insan kararı var.
   - Kabul ölçütleri (aynı adayda doğru-merkezi koruma ≥ %80 ve yanlış eleme ≥ %70, G3 dışı, insan etiketli ve ayar seçiminde kullanılmamış örnek) **null / pending_human_labels**. Hiçbir sonuç "doğrulandı" değildir.
   - Bağımsız denetim formu hazır: [`blind_review.csv`](../../Data_export/pum/20261220T014956Z-71d5e1a/blind_review.csv), 62 soru (2 ARN + 60 MORABLES), 80 ilişki maddesi, ayrıca G3'ten 29 `pending_review` maddesi.
   - Kalıcı karar dosyası: [`human_decisions/d27_relations_v1.csv`](../../Data_export/pum/human_decisions/d27_relations_v1.csv) (boş).
2. **Aşırı uyum riski.** 1.1.0 kuralları G3 ön etiketlerine bakılarak yazıldı (`D27V11-DEV-OVERFIT`).
3. **Doğruluk etkisi bilinmiyor.** B00/F01/D27 deneyi koşulmadı. Planlanan değerlendirme setinde en küçük saptanabilir fark yaklaşık 3,0 puan (toplam) ve 4,4 puan (uygulanabilir alt küme); kümelenme yok sayıldığı için bu iyimser bir tahmin. G3'te gözlenen etkiler (0–2 puan) bunun altında, yani **örnek büyük olasılıkla yetersiz**.
4. **Bağımsız set küçük.** ARN'de kullanılmamış anlatı neredeyse kalmadı (2). AnaloBench S10 havuzunda uygun soru yok.
5. **Token sayıları tahmin.** Ortamda sağlayıcı tokenizer'ı yok. Oran G3'teki D22−B00 giriş farkından ölçüldü: GPT 0,96, Llama 0,97, R1 1,00.

### Sıradaki en küçük deney

1. **Maliyetsiz (önce bu):** İnsanın `blind_review.csv` dosyasındaki 80 bağımsız maddeyi etiketlemesi. Ardından aynı aday (D27v11) için iki kabul ölçütü hesaplanır.
2. **Ücretli (yalnız 1. adım geçerse, ön kayıt kesinleşip onay verilirse):**
   - Kollar: B00 / F01 / D27C.
   - Örnek: 139 örtüşmesiz soru (60 ARN, 79 MORABLES) × 3 model.
   - Çağrı sayısı: **807** (B00 417 + F01 195 + D27C 195). Fallback sorularında aynı metin tek çağrı.
   - Tahmini maliyet **1,88 $**. İsteğe bağlı D22 ve B00 tekrarıyla 3,38 $.
   - Plan: [`dry_run_plan.json`](../../Data_export/pum/20261220T014956Z-71d5e1a/dry_run_plan.json), [`preregistration_draft.md`](../../Data_export/pum/20261220T014956Z-71d5e1a/preregistration_draft.md).

## 2. Referans sabitleme ve kaynak denetimi (§0)

- **PUM 01 koşusu:** 31 dosyanın SHA-256'sı manifestle eşleşti. Girdi Excel'lerinin hash'leri PUM 01 manifestiyle aynı ve koşu boyunca değişmedi. Denetim dosyası hash'i de eşleşti.
- **G3 anlatıları:** CR onarımı dahil, 152 anlatının SHA-256'sı PUM 01 `questions` kayıtlarıyla aynı. CRLF onarımı belgelendi: 12 soru ve 20 prompt kayıtlı hash'le geri kuruldu, ham girdi değiştirilmedi.
- **D27 1.0.0 değişmedi:** 1.0.0, D22 ve üç ablation bloğu PUM 01 önizlemesiyle 152 soruda birebir aynı. `CARA11(sal_fix=off, sr_fix=off)` çıktısı da D27 1.0.0 ile aynı. Bu denetimler `integrity.json` ve `tests/test_pum02.py` içinde.
- **Referans sayıları:** Hepsi tuttu (`integrity.json` → `pum_prompt/02 §0 referans denetimleri`):
  - G3: 152 soru, 456 çift; D22 82 soru, D27 45 soru, D27 önem kapalı 65 soru.
  - Ön etiketler: 75 doğru, 65 yanlış, 14 belirsiz.
  - D27: 36 doğru ilişkiyi tutuyor, 45 yanlış ilişkiyi eliyor; 23 doğru-merkezi kayıp, 20 yanlış ilişki kalıyor.
  - 300007 hariç net kazanç 0. Aynı prompt tekrarında şık değişimi %3,8.
- **Bütünlük:** ok 33 · uyarı 1 (100838 önbelleği ana soru 42 kimliğiyle kayıtlı; PUM 01'den bilinen) · hata 0.
- **Hipotez notu:** "300007 tek başına kazancı taşıyor" ve "yanlış bilgi eklemek faydalı" gözlemleri yalnız hipotez olarak ele alındı. Yanlış bilginin faydalı olduğu sonucu **çıkarılmadı**.

## 3. Doğru ilişkiler neden eleniyor? (D27-OVERFILTER)

Kartlar: [`overfilter_cases.md`](../../Data_export/pum/20261220T014956Z-71d5e1a/overfilter_cases.md). 23 doğru-merkezi kaybın tamamı kart olarak var. Her kartta kaynak aralığı, gönderilen satır, ilk eleme nedeni ve tetiklenen bütün kurallar yer alıyor. Anlam, rol/kip, güvenilirlik, önem ve tekilleştirme/bütçe kararları ayrı ayrı izleniyor. Ayrıca her kartta dört aday için önce/sonra tablosu, kod yolu ve regresyon testi bulunuyor. Merkezi olmayan 16 doğru ilişki kaybı da sayıldı; ilk eleme nedenleri: önem 7, rol 5, anlam 4.

**1.0.0'ın ilk eleme nedenleri** (154 ilişki; her ilişki tek kez sayıldı): rol 46, önem 24, anlam 23. Birden fazla kural kategorisine takılan 27 ilişki var. Bunlar çift sayılmadı; `ablation.csv` dosyasında ayrı sütunda.

**Sekiz açık/kapalı kombinasyonu** ([`ablation.csv`](../../Data_export/pum/20261220T014956Z-71d5e1a/ablation.csv), 1.0.0):

| Anlam/Rol/Önem | Soru | Doğru-merkezi koruma | Yanlış eleme | Değişmeden kalan yanlış |
|---|---|---|---|---|
| 1/1/1 (D27) | 45 | 0,42 | 0,69 | 17 |
| 1/1/0 | 65 | 0,70 | 0,49 | 25 |
| 1/0/1 | 54 | 0,67 | 0,48 | 34 |
| 1/0/0 | 74 | 0,95 | 0,23 | 50 |
| 0/1/1 | 49 | 0,47 | 0,58 | 24 |
| 0/1/0 | 70 | 0,74 | 0,35 | 35 |
| 0/0/1 | 60 | 0,72 | 0,31 | 45 |
| 0/0/0 (= D22 adayları) | 82 | 1,00 | 0,00 | 65 |

**Önem süzgeci kapatılınca geri gelen 20 soru:** yalnız 7'sinin bloğunda değişmemiş doğru-merkezi ilişki var. 3'ünde yanlış ilişki var. 13'ünde doğru-merkezi bilgi yok (yalnız ikincil, belirsiz ya da düzeltilmiş satırlar).

**Yumuşatılmış önem (`sal_fix`):**
- Kanıt bileşenleri ayrı saklanıyor: ana olayla bağ, aktör devamlılığı (zamir sınıfları dahil), amaç–sonuç, tekrar, anlatı dönüşü.
- Son cümle yalnız kaydediliyor, tek başına puan getirmiyor.
- Dilsel açıdan güvenilir bir ilişkide (güvenilirlik yüksek, ya da orta ve rol notu yok) düşük önem artık elemiyor. Bu ilişki yalnız daha güçlü bir ilişki kalmadıysa kullanılıyor (varsayılan `backfill` politikası).
- Önem puanı, anlam ya da rol hatasını geçersiz kılamaz: önem yalnız bu iki denetimi geçen adaylara bakılarak hesaplanır.

## 4. Yanlış ilişkiler neden kalıyor? (D27-UNDERFILTER)

Kartlar: [`underfilter_cases.md`](../../Data_export/pum/20261220T014956Z-71d5e1a/underfilter_cases.md). 20 kartın her birinde kaynak cümle, mevcut çıktı, hata türü, kaçıran fonksiyon, uygulanan ya da önerilen genel kural, karşı örnek ve test kimliği var.

1.1.0'daki genel kurallar (`lab/nlp/cara11.py`). Hiçbiri soru numarasına ya da belirli bir hikâyeye bağlı değil:

- **Olumsuz emir / uyarı** ("Don't let X fool you"): olay gerçekleşmiş sayılmaz, ELE. Karşı örnek: "The fox fooled the crow" (ilişki korunur).
- **Olumsuz içerimli yönetici fiil** (deny / refuse / avoid / fail / stop + iç olay): iç olay gerçekleşmemiş, ELE.
- **Hafif fiil:**
  - give + türev ad: ilişkiye DÜZELT (gave a bite → HARM, gave assistance → HELP).
  - Türev yoksa ve adın hiçbir anlamı aktarılabilir nesne değilse: ELE (gave her a stomachache).
- **Deyim / litotes:**
  - find + öznenin iyeliği (find their tune): ELE.
  - couldn't ignore: ELE.
  - gather + canlı nesne: ELE.
  - Söylem kalıbındaki ad özne olamaz ("Long story short"): ELE.
- **Cansız özne:** aracılık gerektiren yüklemlerde, WordNet'te hiçbir anlamı canlı olmayan özne: ELE. "kite" gibi canlı anlamı da olan adlarda kural çekimser kalır.
- **Kip:**
  - söz / anlaşma / istek / would / was to → `[intended, not stated as done]`;
  - rüya bağlamı → `[belief, not asserted]`.
- **Rol:**
  - edilgen sıfat-fiil + by-tümleci → yön düzeltmesi;
  - `to/with` tümlecindeki alıcı GIVE'a eklenir;
  - edat argüman olmuşsa tümlecin adı kullanılır, tümleç yoksa ELE;
  - zamir öncülleri: önceki 2 cümle, sayı uyumu ve Bağlama İlkesi B;
  - mastar amaç cümleciğinde kontrolcü belirsizse ceza.
- **Kontrol fiilleri:** try / refuse / fail / manage + to-tümleç → anlam "confirmed".

Düzeltmek, silmek ve olduğu gibi tutmak ayrı sonuçlar. Düzeltilen satırlar `pending_review` sayılır ve eski etiket aktarılmaz.

Prompt'taki dört minimal çift bağımsız sentetik cümlelerle test edildi: lie on / lie to, manage money / manage to, find a lion / acquire a resource, lose footing / lose property. Bunlara olumsuz emir, olumsuz içerimli fiil, litotes, cansız özne, hafif fiil, gather, edilgen sıfat-fiil, rüya, söz, kontrolcü ve söylem kalıbı çiftleri de eklendi.

**Sürümler ve önbellek:**
- D27 1.0.0 korundu. Registry aynı kimlikle iki sürüm tutamadığı için adaylar ayrı kimlikle eklendi: `D27v11` (birleşik), `D27v11-sal` (yalnız önem düzeltmesi), `D27v11-sr` (yalnız anlam/rol düzeltmesi); sürüm 1.1.0.
- Önbellek ve istek anahtarları kimlik + sürüm + config'e bağlı. F01'in anahtarına kaynak yöntemin sürümü ve config'i de giriyor (test edildi).
- Güvenilir ilişki kalmazsa prompt tam B00 olur.
- `enrich(text, config)` yalnız metni ve sabit config'i görür. Testte, kodda soru kimliği, seçenek, etiket ya da sonuç alanı adının geçmediği AST üzerinden kontrol ediliyor.
- Üretim varsayılanı değişmedi: `PHASEG_CARA` hâlâ 1.0.0.

## 5. Bilgi etkisi ile biçim etkisini ayırma (§3) — yalnız hazırlık

**Kollar:**
- **B00** — orijinal prompt.
- **F01** (`lab/nlp/format_control.py`) — D27C bloğunun konumu, başlığı (`[Structure]` / STRUCT başlığı), satır sayısı ve yaklaşık token uzunluğu korunur. İçerik `Field k: ____ …` biçiminde numaralı boş alanlardır: hikâyeye dair iddia, gerçek ya da uydurma olay, başka sorudan metin yok.
- **D27C** — dondurulacak D27 adayı (öneri D27v11).
- **D22** — isteğe bağlı, ayrı maliyetlendirildi.
- **B00 tekrarı** — gürültü kontrolü, ayrı maliyetlendirildi.

D27C fallback verirse F01 de B00 ile birebir aynı olur ve ayrı çağrı yapılmaz.

**Kontrol prompt'ları:** [`control_prompts`](../../Data_export/pum/20261220T014956Z-71d5e1a/README.md). G3 için 152 × 3 ve değerlendirme seti için 139 × 4 prompt; her biri birebir metin ve hash ile. Denetimler:
- Seçenek sırası, görev talimatı ve cevap biçimi korunuyor; blok yalnız eklenen bölüm (`integrity.json`).
- F01 satır sayısı D27C ile aynı.
- Ortalama ek token G3'te 25,5 / 25,5, değerlendirme setinde 24,0 / 24,0 (tahmin).

**Sınır:** Nötr blok da dikkat dağıtabilir ve uzunluk etkisi taşıyabilir. F01 bilgi dışı her şeyi sabitlemez.

**Analiz kodu** (`lab/pum/format_experiment.py`):
- Birincil karşılaştırma D27C−F01, ikinciller D27C−B00 ve F01−B00. Toplam etki ve önceden belirlenen uygulanabilir alt küme ayrı raporlanıyor.
- Soru kümeli eşleştirilmiş bootstrap; havuzlanmış ve model bazında McNemar.
- Aileler içinde Holm düzeltmesi: birincil aile {toplam, uygulanabilir}.
- Dengeli çağrı sırası (seed 2028, kol sırası döngüsel).
- MockProvider ile simülasyon. Ücretli sağlayıcı reddediliyor.
- Gerçek sonuç olmadığı için bütün alanlar null ve `not_run`.

**Değerlendirme seti:** PUM 01 dry-run seçimiyle aynı, sha ile doğrulandı. Ana 400 + G3'ün sorgu, seçenek ve altın metinleriyle tam ve normalize karşılaştırmada **0 örtüşme** var ([`overlaps.csv`](../../Data_export/pum/20261220T014956Z-71d5e1a/overlaps.csv)). Bağımsız denetim setinin anlatıları da hiçbir kümede geçmiyor.

İzinli olup raporlanan eşleşmeler: MORABLES derslerinin ve ARN çeldiricilerinin set içinde tekrarı, ve denetim seti seçeneklerinin değerlendirme setinde geçmesi. Denetim formu yalnız anlatıyı gösterdiği için bunlar sorun değil.

**Yanıt çelişkileri** ([`response_conflicts.csv`](../../Data_export/pum/20261220T014956Z-71d5e1a/response_conflicts.csv); G1, G2, G3 ham yanıtları, 2.163 yanıt):
- **Ayrıştırma farkı (1):** 100782, Llama, D22. Resmi şık **B**, ama yanıttaki son açık cevap satırı "Answer: A" (doğru etiket A). Resmi ayrıştırıcı ilk eşleşmeyi alıyor. Son satır esas alınsaydı bu çift "düzelen" olurdu. **Resmi şık değiştirilmedi.**
- **Gerekçe ile son şık arasında çelişki (10, hepsi Llama):** sezgisel tarama son gerekçe paragrafında tek bir başka şıkkın anıldığı yanıtları işaretliyor. 300007-B00 (gerekçe A'yı savunuyor, son satır C) bu listede. Bazıları yanlış pozitif olabilir; örneğin 100450'de "candidate A'dan daha yakın" diye karşılaştırmalı bir anma var.
- Gerekçe metni modelin gerçek karar sürecinin kanıtı sayılmadı.

## 6. Çıktılar ve yeniden üretim

- **Koşu dizini:** `Data_export/pum/20261220T014956Z-71d5e1a/`. Dosyalar:
  - `README.md`, `summary.json`, `manifest.json`, `integrity.json`, `next_actions.json`
  - `filter_trace.part*.jsonl`, `overfilter_cases.md`, `underfilter_cases.md`, `ablation.csv`, `variant_metrics.csv`, `d27_preview.part*.jsonl`
  - `blind_review.csv`, `audit_narratives.part*.jsonl`, `overlaps.csv`, `response_conflicts.csv`, `control_prompts.part*.jsonl`
  - `preregistration_draft.md`, `dry_run_plan.json`
  - Sorular ve yanıtlar kopyalanmadı; PUM 01'e göreli bağlantı var.
- **Biçim:** JSONL parçaları yaklaşık 250 KB, UTF-8, LF, kalıcı kimliklerle (`G3-<soru>-R<sıra>`, `AUD2-<soru>-R<sıra>[-C<n>]`). Manifestte kaynak ve çıktı SHA-256 değerleri, sürümler ve config sha'ları var.
- **Tek komutla yeniden üretim:**
  `cd 2026_Tez && python -m lab.pum.cli run02 --input ../Data_export --pum-root ../Data_export/pum --start-sha 71d5e1a --code-sha 8c861f9 --sources-root ..`
  İki koşu süre alanları ve zaman damgası dışında bayt-bayt aynı çıktı verdi.
- **`next_actions.json`:** önceki 17 `issue_id` korundu.
  - `D27-OVERFILTER` ve `D27-UNDERFILTER` → `improved_on_dev_pending_independent_eval` (kanıt alanıyla).
  - `D27-NOT-RUN` ve `AUDIT-HUMAN-PENDING` açık kaldı.
  - Yeni maddeler: `D27V11-DEV-OVERFIT`, `FORMAT-CONTROL-NOT-RUN`, `EVAL-SET-POWER`, `ANALOBENCH-NO-POOL`, `RESPONSE-REASONING-CONFLICT`, `TOKENIZER-ESTIMATE`.

## 7. Testler

`python -m pytest -q tests` (sunucudaki `tez_lab` imajı, ağsız sandbox): **540 passed**. Bunların 39'u yeni: `tests/test_pum02.py` 38, `tests/test_nlp.py` 1. Kapsam:
- eski D27 çıktılarının değişmediği (PUM 01 önizlemesiyle karşılaştırma dahil);
- sızıntı (imza + AST);
- varyant izolasyonu;
- önbellek anahtarları;
- fallback metin eşitliği;
- F01 biçimi;
- seçenek sırası ve bölümler;
- JSONL bütünlüğü;
- insan kararlarının korunması;
- seçim ayrıklığı ve örtüşme;
- çelişki taraması;
- MockProvider + MemoryStore ile benzersiz prompt başına tek çağrı ve DB'ye yazmama;
- dengeli çağrı sırası;
- boş analizde null alanlar;
- minimal çiftler.

**Çalışmayan / sınanamayan kontroller:**
- Ön etiketlerin doğruluğu (insan yok).
- Düzeltilen satırların doğruluğu.
- Gerçek tokenizer farkı.
- Yeni deneyin doğruluk sonuçları.
- Yanıt çelişkisi taramasının kesinliği (insan örneklemesi yok).
- Minimal çiftler spaCy `en_core_web_sm` ayrıştırmasına bağlıdır; model sürümü değişirse bazı çiftler aday üretmeyebilir (testler bu durumda başarısız olur, sessizce geçmez).
