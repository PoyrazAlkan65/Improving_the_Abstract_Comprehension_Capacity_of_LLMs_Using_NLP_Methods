# Faz G — Hedefli anlatı soyutlama yöntemleri (D17–D26)

Kod: `2026_Tez/lab/nlp/narrative_core.py` (ortak çözümleme), `2026_Tez/lab/nlp/narrative_methods.py` (yöntem sınıfları), `registry.py` kaydı. Testler `tests/test_phaseg.py` dosyasında; tüm paket **473/473** geçti (sunucuda, API yok). Bütün yöntemler `version = 1.0.0` ve deterministik (400 soruda iki çalıştırma aynı: %100). Hiçbiri ücretli koşuda kullanılmadı.

## Ortak kurallar (bütün yöntemler)

- **Girdi:** yalnız anlatı metni (`enrich(text, config)`). D17 ve D25 ayrıca seçenek metinlerini alır (`enrich_pair`). D17 bunu adın bir seçenekte geçip geçmediğine bakmak için, D25 yönlendirmeyi D17'ye vermeden önce kontrol için kullanır. Doğru cevap, model cevapları, geçmiş başarı, soru ID'si ve veri seti meta bilgisi (`choice_classes` dahil) yöntemlere **verilmez**. Testler bunu doğruluyor: imza denetimi, aynı metin farklı ID ile aynı çıktı, meta değiştirildiğinde aynı çıktı.
- **Araçlar:** spaCy 3.8 `en_core_web_sm` (tokenizasyon, POS, bağımlılık, NER) ve NLTK WordNet (antonim, ad üst sınıfı). Generatif LLM, RAG, ajan, vektör DB ya da fine-tuning yok.
- **Prompt:** B00 (V2) şablonu değişmez: talimat, seçenek sırası ve cevap biçimi aynı kalır. Blok, anlatıdan sonra şu başlıkla eklenir: `Additional linguistic structure (automatically extracted from the narrative by NLP tools; it may contain errors):`. Yönlendirici ifade yok ("think step by step", "hidden moral", "ignore literal meaning", "abstract answer", "the correct answer is" … testle yasak). Blok boşsa prompt **birebir B00** olur (fallback). Bu da testle doğrulanıyor.
- **Bütçe:** `compact` 40 / `standard` 80 / `extended` 120 ek token (yaklaşık). Satırlar öncelik sırasıyla eklenir. Bir satır sığmıyorsa **bütünüyle** atlanır; ilişki ya da cümle ortadan kesilmez.
- **Kayıt:** her çağrının `outputs` alanında yapılandırılmış çıktı, `fallback` nedeni, `extra_tokens` ve D25 için yönlendirme izi tutulur.
- **Kaynak notu:** aşağıda anılan dilbilimsel çerçeveler (TimeML, Penn Discourse Treebank, Levin fiil sınıfları, Labov'un anlatı yapısı, WordNet) alanın genel çerçeveleridir. Sözlükler bunlardan **esinlenerek elle** yazıldı, doğrudan alınmadı. Künyeler tez yazımında birincil kaynaktan doğrulanmalıdır. Bu raporda DOI verilmedi.

Kısaltmalar: *kapsam* = fallback olmayan soru oranı (400 soru); *zor 35* = Faz D/E tanısal kümesinde fallback olmayan soru sayısı.

---

## D17 — Varlık anonimleştirme (Delexicalization) · D17-sup

1. **Kimlik / sürüm:** `D17` (replace kipi), `D17-sup` (supplementary kipi), v1.0.0, `Delexicalization` / `DelexicalizationSupplementary`.
2. **Amaç ve hedeflenen hata:** Modelin kişi adlarına ve yüzeydeki karakter kimliğine takılmasını azaltmak. Hedef, şıktaki bir adın ya da kişinin hikâyeyle eşleşmesinden kaynaklanan *yüzeysel eşleme*. Hipotez: adlar nötr etiketlere (`PERSON_1`) dönünce model ilişkiye odaklanır.
3. **Dilbilimsel dayanak:** Delexicalization, NLG ve diyalog sistemlerinde bilinen bir tekniktir; karşı-olgusal veri artırmada da ad değiştirme kullanılır. Burada amaç veri artırma değil, çıkarım sırasında yüzey ipucunu nötrlemek.
4. **Girdi:** anlatı + seçenek metinleri (yalnız adın seçeneklerde geçip geçmediğini görmek için).
5. **Algoritma:** spaCy PERSON varlıkları baştaki PROPN tokenlarına kırpılır ('John apologized' → 'John'). Aynı adın kısa/uzun biçimleri tek kimliğe bağlanır ('Mr. Smith' / 'Smith'). Önünde *the/a/an* varsa, küçük harfle geçiyorsa ya da *in/at/from/near/into/of* + Ad biçimindeyse ad güvenilmez sayılır (yer adı / ortak ad riski). Belirsiz kısa ad, kısmi güvenilirlik, güvenilir ad yokluğu ya da adın bir seçenekte geçmesi durumlarında yöntem fallback'e düşer.
6. **Çıktı:** `replace`: anlatı adları değiştirilmiş hâliyle B00 prompt'unda yer alır (ek blok yok). `sup`: özgün anlatı korunur, altına "Narrative with person names replaced by consistent placeholders:" bloğu eklenir.
7. **Prompt yerleşimi:** `replace` kipinde anlatı metninin kendisi; `sup` kipinde STRUCT bloğu. Seçenekler değişmez (adların seçenekte geçtiği durumda fallback, çünkü şıklarla tutarsızlık yaratırdı).
8. **Fallback:** `no_person_name` 234, `no_reliable_person_name` 26 (400 soru).
9. **Token:** `replace` ≈ 0 (ort. −0,1); `sup` ort. 194, en çok 533. Anlatının tamamı tekrarlandığı için çok pahalı.
10. **Kalite (G6):** kapsam %30,8, zor 35'te 7. Tutarlılık hatası 0. 11 ad güvenilmez sayılıp atlandı. MORABLES'ta karakterler hayvan/unvan olduğu için neredeyse hiç uygulanmıyor.
11. **Örtüşme:** D02 (NER) kişi adlarını *etiketliyordu*; D17 onları *siliyor*. Yeni bilgi eklemiyor, bilgi çıkarıyor. Bu, mevcut yöntemlerde olmayan tek "bilgi azaltma" müdahalesi.
12. **Sınırlılık / test edilecek hipotez:** G0.2 kelime düzeyi literalizmi desteklemediği için beklenen etki küçük. Tek başına pilot için önerilmez; D25 içinde ≥ 2 güvenilir kişi adı olduğunda devreye girer.

## D18 — Amaç–sonuç çözümlemesi (Goal–Outcome)

1. **Kimlik / sürüm:** `D18`, v1.0.0, `GoalOutcome`, varsayılan `max_goals = 2`, bütçe standard.
2. **Amaç ve hedeflenen hata:** Karakterin amacı ile sonucu arasındaki ilişkiyi (gerçekleşti / gerçekleşmedi / bilinmiyor) görünür kılmak. Hedef, kısmi olaydan ders çıkarma: model hikâyenin ortasındaki bir olayı ders gibi alıyor, amaç–sonuç kıvrımını kaçırıyor (MORABLES 'partial_story' çeldiricisi; G0.2).
3. **Dilbilimsel dayanak:** Anlatı dilbiliminde amaç–girişim–sonuç şeması (hikâye dilbilgileri; Labov'un anlatı yapısındaki *complicating action* / *resolution*). Amaç fiilleri (want, try, plan, hope, decide …) ve başarı/başarısızlık fiilleri elle derlenmiş sözlüklerdir.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Amaç fiili + xcomp/to-tümleci → hedef olay. Olumsuzlanmış amaç fiili ('didn't want to') ve 'only to X' kalıbı amaç sayılmaz. Eylem, **aynı aktörün** (ya da zamirin) sonraki gerçek kipli olayıdır; aktör bilinmiyorsa eylem yazılmaz. Durum belirleme: hedef yüklem daha sonra gerçek kipte gerçekleşirse ACHIEVED; açık başarısızlık fiili ya da olumsuzlanmış gerçekleşme varsa NOT_ACHIEVED; aksi UNKNOWN. Kanıt türü kaydedilir.
6. **Çıktı:** `Goal (aktör): "…" / Action: "…" / Outcome: "…" | (not stated) / Goal status: ACHIEVED (evidence: …) | NOT_ACHIEVED | UNKNOWN`. Bütün alıntılar metinden aynen alınır.
7. **Prompt yerleşimi:** STRUCT bloğu, `question_only`.
8. **Fallback:** `no_goal` 197/400.
9. **Token:** ort. 54, en çok 81 (standard).
10. **Kalite:** kapsam %50,8, zor 35'te 18. Kaynakta bulunmayan alıntı 1/583. Olumsuzluk korunumu 15/17. Durum çoğunlukla UNKNOWN; yöntem bilerek muhafazakâr (uydurma 'ACHIEVED' yok).
11. **Örtüşme:** D07-rb'nin *Purpose* rolü amaç tümlecini kısmen yakalıyordu, ama durum (gerçekleşti mi?) bilgisi yoktu. D11 sonu gösteriyordu, amaçla bağlamıyordu. D18 bu ikisinin birleşimi değil: yeni bilgi **amaç durumu**.
12. **Sınırlılık / hipotez:** Açık amaç fiili olmayan hikâyelerde çalışmaz (yarısı). Amaç–sonuç uyumsuzluğunun açık olduğu sorularda doğru dersin seçim oranının artacağı beklenir.

## D19 — Anlatı kırılma noktası (Pivot)

1. **Kimlik / sürüm:** `D19`, v1.0.0, `NarrativePivot`, `min_score = 2.5`.
2. **Amaç ve hedeflenen hata:** Hikâyenin yönünün değiştiği tek bir noktayı, öncesi ve sonrasıyla göstermek. Hedef, sondaki kıvrımın atlanması.
3. **Dayanak:** PDTB tarzı açık karşıtlık bağlaçları ve anlatı yapısındaki dönüm noktası kavramı.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Her cümle bir aday. Bileşen ağırlıkları: karşıtlık bağlacı 2, karşıtlık yan cümlesi 1, konum (ikinci yarı) 1, sonuç bildirme 1, olumsuzluk değişimi 1, amaç–sonuç uyumsuzluğu 2, durum değişimi 1, zaman geçişi 0,5. En az bir **güçlü** bileşen ve toplam skor ≥ 2,5 gerekir. Bütün aday skorları `debug_candidates` alanına yazılır.
6. **Çıktı:** `Prior event: "…" / Potential turning point (sentence k/n): "…" / Subsequent outcome: "…"`. "Potential" sözcüğü yorum değil belirsizlik işaretidir.
7. **Yerleşim:** STRUCT, `question_only`.
8. **Fallback:** `no_pivot` 197/400.
9. **Token:** ort. 62, en çok 79.
10. **Kalite:** kapsam %50,8, zor 35'te 18. Alıntı hatası 5/428 (tırnak içi konuşma sınırı). Olumsuzluk 119/121.
11. **Örtüşme:** **D11 ile yüksek örtüşme.** D11 de son cümle + karşıtlık sonrası yan cümle veriyordu ve Faz 1'de −10,0 [−20, 0] puan getirdi. D19'un farkı tek nokta seçmesi, öncesi/sonrası bağlamı ve puanlama; yine de bilgi içeriği büyük ölçüde aynı.
12. **Sınırlılık / hipotez:** D11'in başarısız olduğu bilgi türünü yeniden veriyor; bağımsız pilot için düşük öncelik. D25 içinde en sık seçilen yöntem (zor 35'te 12). Bu, D25 sonucunun D19'a bağımlı olabileceği anlamına geliyor ve raporlanmalı.

## D20 — Zaman sırasının yeniden kurulması (Temporal reconstruction)

1. **Kimlik / sürüm:** `D20`, v1.0.0, `TemporalReconstruction`, `render = "inversions"`.
2. **Amaç ve hedeflenen hata:** Anlatım sırası ile olay sırası farklıysa (geri dönüş, past perfect, 'before/after' yan cümlesi) gerçek kronolojiyi göstermek. Hedef, zaman sırası karışıklığı.
3. **Dayanak:** TimeML'deki olaylar arası zaman ilişkileri (BEFORE/AFTER/…) ve İngilizce past perfect'in öncelik ifadesi.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Yan cümle bağlaçları (after/before/until/while/as soon as), edat + pcomp, cümleler arası işaretler (later/then/earlier/meanwhile) ve past perfect'ten olaylar arası öncelik kenarları çıkarılır. Özel bir DAG kurulur; döngü oluşturan kenarlar *çelişki* sayılıp atılır. Topolojik sıra hesaplanır. Metin sırası ile zaman sırası arasındaki ters kenarlar *inversion* olarak işaretlenir. Varsayılan olarak yalnız inversion varsa blok yazılır.
6. **Çıktı:** `Text order: E1 … E2 …` ve `Temporal order: E2 → E1 → …` (sıra tamsa zincir, değilse "x before y" çiftleri).
7. **Yerleşim:** STRUCT, `question_only`.
8. **Fallback:** `no_temporal_relation` 256, `no_temporal_inversion` 80.
9. **Token:** ort. 50, en çok 79.
10. **Kalite:** kapsam %16, zor 35'te 6. 73 inversion, çelişki 0, alıntı hatası 0/173.
11. **Örtüşme:** D08 TEMPORAL ilişkisini *etiketliyordu*; sıra yeniden kurulmuyordu. D20'nin bilgisi yeni.
12. **Sınırlılık / hipotez:** Kapsam düşük. Zor 35'te 6 soruyla etki ölçülemez (MDE ≈ 8 puan 35 soruda; 6 soruda anlamsız). Zaman ters çevrilmesinin olduğu sorulardan oluşan ayrı bir örneklem gerekir.

## D21 — Durum geçişi (State transition)

1. **Kimlik / sürüm:** `D21`, v1.0.0, `StateTransition`, `max = 3`.
2. **Amaç ve hedeflenen hata:** Bir varlığın başlangıç ve son durumunu (zengin → yoksul, mutlu → üzgün, sahip → kaybetmiş) göstermek. Hedef, hikâyenin sonucunu (durum değişimini) kaçırıp yüzeydeki olaya odaklanma.
3. **Dayanak:** Levin / VerbNet'teki durum değişimi fiil sınıflarından esinlenen elle yazılmış `STATE_LEXICON` (lemma → boyut, geçiş). Copula + sıfat durumları ve iyelik (have/own/lose) durumları.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Aynı varlık için ilk ve son copular/iyelik durumu ile arada durum değiştiren fiil eşlenir. Olumsuzlanmış, gerçek kipte olmayan ya da tırnak içindeki olaylar durum sayılmaz.
6. **Çıktı:** `Entity: … / DIM: TRANSITION / initial: "…" / action: "…" / final: "…"`.
7. **Yerleşim:** STRUCT, `question_only`.
8. **Fallback:** `no_state_transition` 181/400.
9. **Token:** ort. 38, en çok 79.
10. **Kalite:** kapsam %54,8, zor 35'te 17. Alıntı hatası 1/359. İki durumlu (başlangıç + son) geçiş nadir: satırların çoğu yalnız eylem + boyut veriyor.
11. **Örtüşme:** D06/D07-rb fiil–nesne bilgisini veriyordu, durum boyutunu vermiyordu. Kısmen yeni.
12. **Sınırlılık / hipotez:** Sözlük kapsamı sınırlı. Bağımsız etki küçük beklenir. D26'nın bileşeni olarak değerlendirilmeli.

## D22 — İlişkisel soyutlama (Relational abstraction)

1. **Kimlik / sürüm:** `D22`, v1.0.0, `RelationalAbstraction`, `max_relations = 6`, `legend = True`.
2. **Amaç ve hedeflenen hata:** Hikâyeyi küçük bir ilişki sözlüğüyle (GIVE, RECEIVE, HELP, HARM, TRUST, DECEIVE, PROTECT, REFUSE, ATTEMPT, SUCCEED, LOSE, GAIN …) ve yüzeyden arındırılmış argümanlarla (PERSON_1, ANIMAL_1, RESOURCE_1 …) göstermek. Hedef, anlatı ile ders/analoji arasındaki eşlemenin kelime yerine **ilişki** düzeyinde yapılması. Bu, analojik eşlemedeki ilişkisel yapı fikrine (yapı eşleme kuramı) dayanan bir hipotezdir.
3. **Dayanak:** Yapı eşleme kuramı (Gentner) ve çerçeve/rol semantiği; fiil → ilişki eşlemesi elle yazıldı. WordNet ad üst sınıfları (lexname) argüman tipini verir.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Sözlükteki fiiller için özne + nesne/alıcı. Kimlikler tutarlı: aynı kişi D17 eşlemesiyle, aynı ad WordNet morphy taban biçimiyle tek kimlik alır. Çözümlenmemiş zamirler olduğu gibi kalır, eşleme uydurulmaz. Kiplik etiketleri: `NOT`, `[conditional]`, `[intended, not stated as done]`, `[modal]`, `[reported, not asserted]`. Hassasiyet kuralları (G6 önizlemesinden sonra eklendi): parçacıklı fiiller ('find out', 'give up') ve hafif fiil nesneleri ('pay attention', 'take time') ilişki sayılmaz. Çok anlamlı get/take/pay/pass/catch sözlükten çıkarıldı. Öznesi belirsiz (what/it/that) ve dönüşlü ('lose himself') ilişkiler yazılmaz. 'eat' yalnız canlı nesnede HARM olur.
6. **Çıktı:** ör. `NOT TRUST(he, them)` · `ATTEMPT(they, "to take over his job") [intended, not stated as done]` · `HARM(they, him)` · `Arguments: ANIMAL_1 = jackdaw`.
7. **Yerleşim:** STRUCT, `question_only`.
8. **Fallback:** `no_relation` (≈ %49).
9. **Token:** ort. 26, en çok 77. Yöntemlerin en ucuzu.
10. **Kalite:** kapsam %51,2, zor 35'te 16. Hassasiyet düzeltmelerinden önce %75 / 27'ydi; düzeltmeler yanlış ilişkileri temizlerken kapsamı düşürdü. Olumsuzluk 54/54, kaynak dışı alıntı 0.
11. **Örtüşme:** D07-rb (Agent/Patient) ve D06 rol/bağımlılık bilgisini yüzey kelimeyle veriyordu. D22'nin farkı (a) ilişki **sözlüğüyle soyutlama**, (b) argümanların **tür kimliğine** indirilmesi, (c) kipliğin açık işaretlenmesi. Mevcut yöntemlerden en farklı bilgi türü.
12. **Sınırlılık / hipotez:** Sözlük dışı ilişkiler kayboluyor. spaCy küçük modelinin bağımlılık hataları ilişkiye taşınabilir. Hipotez: ilişkisel özet, analoji görevlerinde (AnaloBench, ARN) ve ders seçiminde yüzeyden bağımsız eşlemeyi kolaylaştırır.

## D23 — Beklenti karşıtlığı (Counter-expectation)

1. **Kimlik / sürüm:** `D23`, v1.0.0, `CounterExpectation`, `max_items = 2`.
2. **Amaç ve hedeflenen hata:** Açık beklenti (expect/think/hope/try) ile gerçekleşen sonuç arasındaki karşıtlığı göstermek. Hedef, ironik ya da beklenmedik sonun kaçırılması.
3. **Dayanak:** PDTB'deki *concession / contra-expectation* ilişkisi; WordNet antonimleri.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Beklenti fiilinin tümleci ile sonraki gerçek olay arasında WordNet antonimi, olumsuzluk ters çevrilmesi ya da açık başarısızlık aranır.
6. **Çıktı:** `Expected/Intended/Attempted: "…" / Actual: "…" / Mismatch evidence: …`.
7. **Yerleşim:** STRUCT.
8. **Fallback:** `no_explicit_counter_expectation` 396/400.
9. **Token:** ort. 43.
10. **Kalite:** kapsam %1 (zor 1/35).
11. **Örtüşme:** D18'in NOT_ACHIEVED durumu ve D08 CONTRAST bu bilginin büyük kısmını zaten taşıyor.
12. **Sınırlılık:** Açık beklenti cümlesi çok nadir; **pilot için uygun değil.** Kod korunuyor, öneri listesinden çıkarıldı.

## D24 — Yapısal sıkıştırma (Structural compression)

1. **Kimlik / sürüm:** `D24`, v1.0.0, `StructuralCompression`.
2. **Amaç:** Anlatıyı özne–yüklem–nesne çekirdek cümlelerine indirip olayları numaralamak. Ayrıntı ve süs sözcükleri çıkarılır.
3. **Dayanak:** Cümle sıkıştırma (bağımlılık budaması) ve olay zinciri gösterimi.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Gerçek kipli ana olaylar sırayla alınır. xcomp/acl/relcl/pcomp yan yüklemleri ve alt dize tekrarları atlanır; çekirdek cümle yalnız doğrudan özne + nesne ile kurulur.
6. **Çıktı:** `Event 1: … / Event 2: …`; `compression_ratio` kaydedilir.
7. **Yerleşim:** STRUCT.
8. **Fallback:** yalnız `too_few_events` (1/400).
9. **Token:** ort. 80,5, en çok 96. Bütçe sınırına dayanıyor.
10. **Kalite:** kapsam %99,8, zor 35/35. Olumsuzluk 295/298.
11. **Örtüşme:** D06/D07-rb'nin olay listesine ve D10'un yoğun annotation'ına yakın. D10 Faz 1'de −12,5 puan getirmişti.
12. **Sınırlılık / hipotez:** Bilgi eklemiyor, tekrar ediyor. Ana aday değil; "ek yapılandırılmış metin tek başına zarar verir mi?" sorusu için **kontrol koşulu** olarak değerli.

## D25 — Uyarlanabilir yönlendirme (Adaptive routing)

1. **Kimlik / sürüm:** `D25`, v1.0.0, `AdaptiveRouting`, kurallar `DEFAULT_RULES` (yapılandırılabilir), `rules_frozen` alanı.
2. **Amaç:** Her soruya **tek bir** hedefli yöntem seçmek; anlatıda o yöntemin işleyeceği yapı yoksa B00'a dönmek. Soru başına tek çağrı kuralı korunur.
3. **Dayanak:** G0.3'te tek bir öznitelik hatayı açıklamıyor; tek tip annotation (Faz 1) zarar verdi. Yöntemin yalnız ilgili yapı bulunduğunda verilmesi, gürültülü/ilgisiz bilgi eklemeyi azaltır. Bu bir tasarım hipotezidir.
4. **Girdi:** yalnız `narrative_core.features(text)` ve aday yöntemlerin fallback durumu. Etiket, model cevabı, doğruluk ve soru ID'si kullanılmaz (test).
5. **Algoritma (sıra önemli):** zaman ters çevrilmesi ≥ 1 → D20; durumu belli amaç ≥ 1 → D18; iki durumlu geçiş ≥ 1 → D21; güvenilir kırılma (D19 fallback değil) → D19; güvenilir kişi adı ≥ 2 → D17; ilişki ≥ 2 → D22; aksi B00. Seçilen yöntem fallback verirse sıradaki kurala geçilir.
6. **Çıktı:** seçilen yöntemin bloğu + `routing` kaydı (öznitelikler, seçilen yöntem, kural, gerekçe, iz).
7. **Yerleşim:** seçilen yönteme göre STRUCT ya da (D17) replace.
8. **Fallback:** `no_rule_fired` 121/400; zor 35'te 9.
9. **Token:** ort. 54, en çok 81.
10. **Kalite / dağılım:** 400 soruda D19 131, B00 121, D20 64, D18 30, D21 21, D22 20, D17 13. Zor 35'te D19 12, B00 9, D20 6, D18 4, D17 2, D22 2.
11. **Örtüşme:** CDPE'nin varyant seçiminden farklı: CDPE kümede en iyi varyantı seçiyordu, D25 her soru için metinden kural uyguluyor. Kural dizisi önceden yazıldı; hiçbir model sonucuna bakılarak ayarlanmadı.
12. **Sınırlılık / hipotez:** Kural sırası keyfi bir öncelik içeriyor ve sonuçları en sık seçilen D19'a bağımlı. **Nihai değerlendirmeden önce kurallar dondurulmalı** (`rules_frozen = True`, sürüm kaydı). Pilot sonucuna göre ayarlanırsa (G1/G2), aynı soruda tekrar değerlendirilemez; G3 bağımsız kümesi gerekir. Kural başına alt grup sonucu raporlanmalı; ancak alt gruplar küçük, yalnız betimsel.

## D26 — Hibrit + ablation (pilotta KAPALI)

1. **Kimlik / sürüm:** `D26` (D18 + D21 + D22), ablation `D26-x18`, `D26-x21`, `D26-x22`; v1.0.0; `pilot = False`. `PHASEG_PILOT` listesinde yok; G1/G2 planı D26'yı reddeder (test).
2. **Amaç:** Amaç durumu, durum geçişi ve ilişkisel özeti tek blokta birleştirmek.
3. **Dayanak:** Bileşenlerin birbirini tamamladığı varsayımı. Bileşenler önce ayrı ayrı test edilmeden hibrit yorumlanamaz.
4. **Girdi:** yalnız anlatı.
5. **Algoritma:** Bileşen blokları başlıklı bölümler hâlinde birleştirilir; ortak alıntılar tekilleştirilir; extended (120) bütçe.
6. **Çıktı:** `Goal and outcome:` / `State transition:` / `Relational structure:` bölümleri.
7. **Yerleşim:** STRUCT.
8. **Fallback:** yalnız bütün bileşenler boşsa (`all_components_empty`).
9. **Token:** ort. 69, en çok 121 (ablation 51–61).
10. **Kalite:** kapsam %83, zor 29/35; ablation %72–78.
11. **Örtüşme:** D09 (rol + söylem birleşimi) ile aynı tasarım mantığı. D09 Faz 1'de sonuçsuz/negatif kalmıştı.
12. **Sınırlılık:** Çoklu bilgi bloğu Faz 1'de zarar vermişti. Yalnız en az bir bileşen bireysel pilotta pozitif eğilim gösterirse ablation'la birlikte açılmalı.

---

## Önceki yöntemlerle örtüşme özeti

| Yeni | En yakın eski | Ortak bilgi | Yeni bilgi | Örtüşme |
|---|---|---|---|---|
| D17 | D02 (NER) | kişi varlıkları | adın **silinmesi** (bilgi azaltma) | düşük |
| D18 | D07-rb (Purpose), D11 (ENDING) | amaç tümleci, son olay | **amaç gerçekleşme durumu** | orta |
| D19 | **D11**, D08 CONTRAST | son/karşıtlık cümlesi | tek nokta + öncesi/sonrası | **yüksek** |
| D20 | D08 TEMPORAL | zaman bağlacı | **kronolojinin yeniden kurulması** | düşük |
| D21 | D06, D07-rb | fiil–nesne | **durum boyutu ve geçiş** | orta |
| D22 | D07-rb, D06 | özne/nesne rolleri | **ilişki sözlüğü + tür argümanları + kiplik** | düşük–orta |
| D23 | D08 CONTRAST/CONCESSION, D18 | karşıtlık | açık beklenti–sonuç | yüksek |
| D24 | **D10**, D06 | olay listesi | — (sıkıştırma) | **yüksek** |
| D25 | CDPE seçimi | — | **soru bazında kural tabanlı tek yöntem** | düşük |
| D26 | **D09** | çoklu yapı birleşimi | bileşen içerikleri | yüksek (tasarım) |
