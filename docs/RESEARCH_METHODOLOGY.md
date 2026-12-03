# Araştırma metodolojisi

**Soru.** Soyut anlatı anlamayı ölçen çoktan seçmeli görevlerde, yerel NLP araçlarıyla çıkarılan *anlamsal ve ilişkisel* bilgi prompt'a seçici biçimde eklendiğinde LLM doğruluğu artar mı?

**Bağlam (v1 bulgusu).** Kelime düzeyinde NER/POS etiketleri ve GloVe çağrışımları, 4 benchmark ve 6 modelde belirgin kazanç sağlamadı. Seçeneklerin yoğun zenginleştirilmesi kayba yol açabildi. V2, kelime çağrışımı yerine olay yapısını (roller), olaylar arası ilişkileri (söylem) ve kavramsal soyutlamayı (hypernym) test eder.

**Benchmark'lar.** BIG-bench abstract_narrative_understanding, ARN (Analogical Reasoning on Narratives), MORABLES, AnaloBench T1-S10.

**Bağımsız değişken.** Prompt koşulu:
- B00
- C01
- D04–D10
- (sonraki aşamada) zenginleştirme hedefi: question / choices / both

**Bağımlı değişkenler.** Eşleştirilmiş doğruluk farkı, net kazanım, onarma/bozma oranları, token ve maliyet.

**Kontroller.**
- Aynı şablon, sistem prompt'u yok, aynı cevap formatı, `temperature=0`, model bazında sabit generation ayarı.
- C01 rehber cümle etkisini ayırır; D10 seçicilik etkisini ayırır.
- Orijinal metin her koşulda aynen bulunur.
- NLP ön işleme doğru cevabı görmez.

**Tasarım.** Successive halving ile geliştirme (Faz 1–3, ucuz pilot modeller), güçlü modellere aktarım testi (3B) ve bağımsız test kümesinde önceden kayıtlı final değerlendirme (Faz 4). Geliştirme ve kanıt aşamaları ayrıdır: final sonuçlarına bakarak yöntem yeniden ayarlanmaz.

**Geçerlilik tehditleri.**
- Ucuz modellerde görülen etki güçlü modellere aktarılmayabilir (3B bunu test eder).
- Zor soru ağırlıklı development örneklemi, genel doğruluğu yanlı gösterir (yalnız eşleştirilmiş farklar yorumlanır).
- Kural tabanlı NLP hataları gürültü ekler (Faz 0 nicel olarak ölçer, örnekler elle incelenir).
- Etiket gürültüsü olasılığı: 6 güçlü modelin hepsinin yanıldığı sorular.
- Sağlayıcı ve model sürümü değişimi (her sonuçta model_version ve provider saklanır).
- Ücretsiz kampanya modelinin kalkması (otomatik geçiş yok; alternatif onayla).
