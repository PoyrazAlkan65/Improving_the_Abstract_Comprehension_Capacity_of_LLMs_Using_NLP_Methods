# Ön kayıt TASLAĞI — bilgi etkisi × biçim etkisi (PUM 02, `20261220T014956Z-71d5e1a`)

> Durum: **taslak**, dondurulmadı, onaylanmadı. Ücretli çağrı yapılmadı. Bütün doğruluk/fark/p/GA alanları null, durum `not_run`.

## 1. Soru
D27 adayının eklediği ilişki bilgisi, aynı biçimdeki içeriksiz bloğa (F01) göre doğruluğu değiştiriyor mu? (Bilgi etkisi = D27C − F01; biçim etkisi = F01 − B00.)

## 2. Kollar (aynı soru, aynı model, eşleştirilmiş)
- **B00** — orijinal prompt.
- **F01** — `lab/nlp/format_control.py` (1.0.0): D27C bloğunun konumu, başlığı, satır sayısı ve ≈ token uzunluğu; içerik `Field k: ____ …` (hikâyeye dair iddia yok). D27C fallback ise F01 = B00.
- **D27C** — dondurulacak D27 adayı. Öneri: `D27v11` (1.1.0, config sha `08751f929ee61067`). Seçim, bağımsız insan denetimi kabul ölçütleri (doğru-merkezi koruma ≥ %80 ve yanlış eleme ≥ %70, aynı aday) sağlanmadan kesinleşmez.
- **D22** (isteğe bağlı, ayrı maliyet) — tarihsel yöntemle eş zamanlı karşılaştırma.
- **B00 tekrarı** (isteğe bağlı) — aynı prompt gürültü kontrolü; ayrı rapor.

## 3. Örneklem
- Değerlendirme seti: 139 soru {'arn': 60, 'morables': 79} — daha önce kullanılmamış; ana 400 + G3'ün bütün sorgu, seçenek ve altın metinleriyle (tam + normalize) ve gizli derslerle örtüşmez (`overlaps.csv`). AnaloBench S10 havuzunda uygun soru yok (açık).
- Uygulanabilir alt küme (önceden belirlenen): D27C fallback DEĞİL → 65 soru (dondurulan kodla yeniden hesaplanır).
- Güç: MDE ≈ 3.0 puan (toplam), 4.4 puan (uygulanabilir); kümelenme yok sayıldı. **Örnek yetersiz olabilir.**

## 4. Modeller ve çağrılar
- Modeller: deepseek/deepseek-r1, meta/llama-4-scout, openai/gpt-5.2; sürümler G3'te gözlenen: ['deepseek/deepseek-r1=deepseek/deepseek-r1', 'meta/llama-4-scout=meta/llama-4-scout', 'openai/gpt-5.2=openai/gpt-5.2']. Çalıştırma anında model sürümü kaydedilir; sürüm değişirse rapor edilir.
- Model başına soru × yöntem başına **tek çağrı**; fallback'te aynı metin tek çağrı (B00 yanıtı üç kol için).
- Çağrı sayısı (birincil kollar): 807; isteğe bağlı: {'B00': 417, 'F01': 195, 'D27C': 195, 'D22(optional)': 234, 'B00-repeat(noise, optional)': 417}.
- Tahmini maliyet: birincil $1.875, isteğe bağlılarla $3.384 (11_lab_model_prices (son snapshot) × G3 gözlenen ortalama token; blok tokenı approx × G3'te ölçülen gerçek/approx oranı (tahmin)).
- Çağrı sırası dengeli: model başına sorular seed 2028 ile karıştırılır; kol sırası soru başına döngüsel kaydırılır (`format_experiment.call_plan`). Sıcaklık/üretim ayarları G3 ile aynı.

## 5. Analiz (kod: `lab/pum/format_experiment.py:analyze`)
- **Birincil aile (Holm):** D27C−F01 toplam; D27C−F01 uygulanabilir alt küme.
- **İkincil aile (Holm):** D27C−B00 ve F01−B00 (toplam ve uygulanabilir).
- Etki: doğruluk farkı (puan); belirsizlik: soru kümeli eşleştirilmiş bootstrap (10000, seed 42); test: kesin McNemar (havuzlanmış) + model bazında McNemar (betimsel).
- Ayrıştırılamayan cevap yanlış sayılır; resmi şık değiştirilmez; gerekçe metni karar süreci kanıtı sayılmaz.
- Karar: Holm p < 0,05 ve GA sıfırı dışlıyorsa 'doğrulandı'; aksi 'sonuçsuz'. Yan bulgular keşifseldir.

## 6. Sınırlar
- F01 nötr blok da dikkat dağıtabilir / uzunluk etkisi taşıyabilir; F01 bilgi dışı her şeyi sabitlemez.
- Token eşleştirmesi yaklaşık tokenizer'la yapıldı (gerçek fark API usage ile ölçülecek).
- D27 kuralları G3'te geliştirildi; G3 sonuçları bu deneyin kanıtı değildir.

## 7. Ön koşullar (hepsi sağlanmadan çalıştırılmaz)
1. Bağımsız insan denetimi (`blind_review.csv`, set=independent_audit) ve kabul ölçütleri.
2. D27C kod commit'i + config sha dondurulur; bu taslak kesinleştirilip commit edilir.
3. Kullanıcı onayı (`--confirm-paid`).
