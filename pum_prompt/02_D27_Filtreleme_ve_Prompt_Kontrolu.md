# PUM 02 — D27 filtrelerini iyileştir ve prompt biçiminin etkisini sınayacak deneyi hazırla

Claude Code, bu görevi tez reposunun kökünde yürüt. Önce kısa plan ver, ardından kod, çevrimdışı analiz, test, veri aktarımı, dokümantasyon, commit ve push işlemlerini tamamla. Yalnız öneri yazıp durma. Türkçe raporla. Bu görevde yeni model çağrısı, ücretli koşu, faz onayı, sunucu dağıtımı ve canlı DB değişikliği yok. İnsan değerlendirmesi gerektiren alanları beklemede bırak, diğer işleri tamamla.

## 0. Referansı sabitle

CLAUDE.md, pum_prompt/01_D22_D27.md, Data_export/LATEST.md, README_VERI_SOZLUGU.md, ilgili koşunun README, manifest, summary, next_actions, relations, changed_cases, d27_preview, d27_variants ve overlaps dosyalarını oku. docs/reports/PUM_01_D22_D27_RAPORU_2026-12-20.md ile karşılaştır. 2026_Tez/lab/ altında nlp/cara.py, narrative_core.py, registry.py, pum/d22_audit.py, pum/d27_preview.py, prompt üretimi, cache ve testleri incele. Sürümler değişmişse kaydet.

Referans commit 0a94afd, PUM 01 koşusu 20261220T001555Z-6c00905. Başlangıç SHA, branch ve git status kaydet. Kullanıcı değişikliklerini koru. B00, D22, D27 v1.0.0, resmi G3 analizi, ön kayıt, ham Excel, insan kararları ve önceki koşu çıktıları değişmeden yeniden çalışabilsin. G3, D27 için geliştirme verisidir.

Referans kontrolleri (çıktıya sabit sayı yazma):
- G3 152 soru, 456 çift. D22 82 soru, D27 45 soru. D27 önem filtresi kapatılınca 65 soru.
- Gönderilen 154 ilişkide 75 doğru, 65 yanlış, 14 belirsiz ön etiket. D27 doğru ilişkilerin 36'sını tutuyor, yanlışların 45'ini eliyor. 23 doğru ve merkezi ilişki elenmiş, 20 yanlış ilişki kalmış.
- 300007 çıkarılınca net D22 kazancı sıfır. Aynı prompt tekrarında şık değişimi yaklaşık %3,8. Bu gözlemleri hipotez olarak ele al. Yanlış bilgi eklemenin faydalı olduğu sonucunu çıkarma.
- İnsan doğrulaması olmayan etiketleri açıkça ön etiket olarak göster. Kaynak kayıtları ve hash'leri denetle. CRLF onarımını belgele, ham girdiyi değiştirme. Fark varsa kanıtıyla yaz.

## 1. Doğru ilişkiler neden eleniyor? D27-OVERFILTER

1. Her ilişkiyi kalıcı relation_id, kaynak aralığı ve gönderilen satıra bağla. İlk 23 doğru-merkezi kaybın tamamı için kart üret. Diğer doğru kayıpları da say. Anlam, rol/kip, önem, tekilleştirme ve token bütçesi kararlarını ayrı izle. İlk eleme sebebiyle birlikte tüm tetiklenen kuralları yaz.
2. Aynı adaylar üzerinde anlam, rol ve önem filtrelerinin sekiz açık/kapalı kombinasyonunu çevrimdışı karşılaştır. Birden fazla kurala takılan örnekleri çift sayma. Önem filtresi kapalıyken geri gelen 20 sorunun kaçında gerçekten doğru ve merkezi bilgi döndüğünü ölç.
3. Önem filtresini yumuşatan bir aday geliştir. Dilsel açıdan güvenilir ilişkilerde düşük önem puanını öncelikle sıralama için kullan. Ana olayla bağ, aktör devamlılığı, amaç–sonuç, tekrar ve anlatı dönüşü kanıtlarını ayrı sakla. Son cümleyi otomatik merkezi sayma. Önem puanı ciddi bir anlam veya rol hatasını geçersiz kılmasın.
4. Her kurtarılan ilişki için yeni eklenen yanlış ilişkilerin maliyetini de göster. Kapsama artışını tek başına başarı kabul etme.

## 2. Yanlış ilişkiler neden kalıyor? D27-UNDERFILTER

1. Kalan 20 yanlış ilişkinin tamamını incele. Her biri için kaynak cümle, mevcut çıktı, hata türü, kaçıran fonksiyon, önerilen genel kural, karşı örnek ve test kimliği ver.
2. sense_check, role_check ve salience işlevlerini kaynak kod üzerinden değerlendir. Çok anlamlı fiiller, edilgenlik, alıcı/veren yönü, olumsuz emir, dolaylı anlatım, varsayım, deyimler ve belirsiz zamirleri kapsa. Özellikle “Don't let X fool you” kalıbını gerçekleşmiş aldatma olarak aktarma. lie on / lie to, manage money / manage to, find a lion / acquire a resource, lose footing / lose property için bağımsız sentetik minimal çiftler yaz. İstisnaları soru numarasına veya ezberlenmiş hikâyeye bağlama.
3. Desteklenen düzeltme varsa düzelt, yeterli kanıt yoksa çekimser kal. Yanlış ilişkiyi düzeltmek, silmek ve olduğu gibi tutmak ayrı sonuçlar olsun. Değişen metne eski doğruluk etiketini otomatik aktarma. Yeniden değerlendirilmemiş çıktıyı pending_review yap.
4. Eski sürümü koruyarak yeni sürümlü aday ekle (öneri D27 v1.1.0, registry aynı ID ile iki sürümü desteklemiyorsa ayrı varyant). Yeni sürüm, config ve cache anahtarlarını test et. Ayrı ayrı çalışabilen önem düzeltmesi, anlam/rol düzeltmesi ve birleşik aday üret. Güvenilir ilişki kalmazsa tam B00'a dön.
5. enrich(text, config) yalnız orijinal anlatıyı ve sabit yapılandırmayı görsün. Soru ID, benchmark, seçenek, cevap anahtarı, önceki model cevabı, insan etiketi ve başarı bilgisini kullanma. Üretken LLM, RAG, ajan, vektör DB veya fine-tuning kullanma.

### Ölçüm ve karar

Her varyantta ham sayılar, paydalar, doğru-merkezi koruma, yanlış eleme, yanlış tutma, belirsizler, yeni değerlendirme bekleyenler, kapsama, fallback, ek token ve süreyi göster. İlişki, soru ve model çifti düzeylerini karıştırma. Aynı soru içindeki ilişkileri birlikte örnekleyen bootstrap ile belirsizliği raporla. Etiketlere erişim yalnız değerlendirme katmanında olsun.

PUM 01 kabul hedeflerini koru. G3 dışı, insan etiketli ve ayar seçiminde kullanılmamış örnekte doğru-merkezi koruma ≥ %80 ve yanlış eleme ≥ %70. İki ölçütü aynı aday üzerinde değerlendir. Boş paydalar null. İnsan kararı yoksa doğrulandı deme. G3 dışından mümkünse ayrı bir insan denetim seti hazırla. Tüm benchmarklarda sorgu, seçenek ve doğru anlatı örtüşmelerini tam ve normalize metinle kontrol et. Kör formda altın cevap, model sonucu ve yöntem adı gösterme. Varsa önceki insan kararlarını koru. Uygun örnek yoksa açığı raporla. G3 sonuçlarına bakarak üretim varsayılanını değiştirme.

## 3. Bilgi etkisi ile biçim etkisini ayır

Bu bölümde yalnızca prompt üretimi, kontrol testleri, deney protokolü ve dry-run maliyet tahmini yap. Gerçek doğruluk, fark, p ve güven aralıkları yeni deney için null, durum not_run olacak.

Aynı soru ve modellerde şu eşleştirilmiş kolları tasarla:
- B00 — orijinal prompt.
- F01 — aynı konum ve başlık, aynı satır yapısı ve yaklaşık token uzunluğunda, hikâyeye dair iddia içermeyen nötr alanlar. Örneğin numaralı boş alanlar kullan. Gerçek veya uydurma olay, doğru cevaba yönlendirme ve başka sorudan metin ekleme.
- D27 adayı — güvenilir ilişkilerle gerçek ek bağlam.
- İsteğe bağlı D22 — tarihsel yöntemle eş zamanlı karşılaştırma. Ayrı maliyetlendir.

F01'i D27 bloğunun yalnız biçim özelliklerinden üret. Soru ve seçeneklerin sırasını, sistem mesajını, görev talimatını ve cevap formatını koru. Gerçek token farkını kullanılan tokenizer ile kaydet. Tokenizer yoksa tahmin olduğunu belirt. Nötr bloğun da dikkat dağıtabileceğini sınır olarak yaz. D27 fallback ise F01 de B00 olsun. Aynı metni bağımsız müdahale gibi sayma. Aynı prompt tekrarlarını ayrı gürültü kontrolü olarak planla.

Birincil karşılaştırma D27–F01, ikinciller D27–B00 ve F01–B00. Toplam etkiyi ve önceden belirlenen uygulanabilir alt kümeyi ayrı raporlayacak analiz kodunu hazırla. Daha önce kullanılmamış, örtüşmesiz değerlendirme seti, sabit model sürümleri, dengelenmiş çağrı sırası, sabit seed, soru kümeli eşleştirilmiş bootstrap, model bazında McNemar, çoklu test ailesi ve Holm düzeltmesini ön kayıt taslağına yaz. Model başına soru ve yöntem başına tek çağrı kuralını koru. Örnek sayısı yetersizse bildir. Güncel kayıtlı fiyatlara göre maliyet ve varsayımları çıkar. Ücretli çağrı başlatma.

300007 ve benzerlerinde model gerekçesi ile son şık çelişkilerini mevcut ham yanıtlarda incele. Ayrıştırma hatası ve modelin çelişkili cevap vermesini ayır. Resmi son şıkkı değiştirme. Gerekçe metnini modelin gerçek karar sürecinin kanıtı sayma.

## 4. GitHub üzerinden bir sonraki inceleme

PUM 01 dışa aktarma altyapısını genişlet. Yeni koşuyu Data_export/pum/<UTC>-<başlangıç_kısa_SHA>/ altına yaz. Eski dizinleri koru. Tek komutla yeniden üretim, UTF-8, kalıcı ID, parça başına yaklaşık 250 KB JSONL, kaynak ve çıktı SHA-256, sürüm ve config kaydı sağla. Aynı veriyi gereksiz kopyalamadan PUM 01'e göreli bağlantı ver.

Üretilecek dosyalar:
- README.md, summary.json, manifest.json ve next_actions.json. Önceki 17 issue_id'yi koru, durum değişikliklerini kanıtla. D27-NOT-RUN ve insan denetimi tamamlanmadıkça açık kalsın.
- filter_trace.jsonl, overfilter_cases.md, underfilter_cases.md, ablation.csv, variant_metrics.csv ve d27_preview.jsonl. Her vaka kartında kaynak, önce/sonra, karar gerekçesi, kod yolu ve regresyon testi bulunsun.
- blind_review.csv, overlaps.csv, response_conflicts.csv, control_prompts.jsonl, preregistration_draft.md ve dry_run_plan.json. Önizlemelerde B00/F01/D27 için birebir metin veya çözülebilir hash referansı sağla.
- docs/reports/ altında Türkçe PUM 02 raporu. İlk bölümde ne düzeldi, ne kötüleşti, hangi kanıt eksik ve sıradaki en küçük deney ne sorularını sayılarla yanıtla.

Data_export/LATEST.md, Data_export/README.md, Data_export/README_VERI_SOZLUGU.md, kök README, docs/DEVELOPMENT_PLAN.md ve docs/EXPERIMENT_LOG.md güncellensin. LATEST.md üzerinden özet, vaka kartları, açık sorunlar ve yeniden üretim komutu doğrudan bulunabilsin. Yeni DB kaydı yoksa ham Excel dökümünü yenileme.

## 5. Test ve teslim

MockProvider ve MemoryStore kullan. Eski D27 çıktılarının değişmediğini, veri sızıntısı olmadığını, varyant izolasyonunu, fallback metin eşitliğini, kontrol biçimini, seçenek sırasını, JSONL bütünlüğünü ve yeniden üretilebilirliği test et. Gerçek test sayılarını ve çalışmayan kontrolleri yaz. Çıktıları tekrar açıp toplamları bağımsız doğrula.

Yalnız bu görevin dosyalarını stage et. Gizli bilgi ve git diff --cached --check denetimi yap. Önce kod/test commit'i, sonra o SHA'yı manifestte gösteren veri/belge commit'i oluştur. Son düzeltmeleri de dahil et. Mevcut tez dalına normal push yap, main'de başladıysan origin/main kullan. Force push yapma. Dal korumalıysa ayrı dala push edip bağlantı ver. Uzak commit SHA ve LATEST.md içeriğini doğrula. Engel varsa yapılanları ve eksik kısmı açıkça belirt.

Son mesajda LATEST.md, rapor, next_actions.json, commit bağlantıları, test durumu, önce/sonra tablosu, açık insan kararları ve gerçek yeni model çağrısı sayısını paylaş. Bu aşamada amaç NLP temsilinin kalitesini ölçmek ve kontrollü deney hazırlamaktır. LLM doğruluğu iyileşti iddiası ancak yeni deneyle sınanabilir.
