# Faz G3 — D22 bağımsız doğrulama: ön kayıt (2026-12-19)

Bu belge **ücretli koşudan önce** yazıldı ve commit edildi. Ölçütler koşudan sonra değiştirilmeyecek; sapmalar en altta tarihleriyle yazılacak.

## Gerekçe
G2'de (önceden kayıtlı ikincil hipotez) D22 için Δ +2,3 [−2,3, +7,0] puan çıktı: pozitif ama sonuçsuz. MORABLES'ta +10,0 (n = 30) ve yöntemin uygulandığı sorularda +4,5 gözlendi. Bu gözlemler **keşifseldir**; G3 bunları, yöntemin geliştirilmesinde ve önceki hiçbir analizde kullanılmamış sorularda sınamak için yapılıyor.

## Onay, bütçe, yedek
- Kullanıcı (2026-12-19): "D22'yi doğrula … tüm her şeyi yedekle ve öyle çalış". Faz G3 tavanı $3,90 (Faz G toplamı ≤ $8).
- Tam yedek: `~/backups/tez/full_20261219_012150/` (DB dump, globals, repo bundle, çalışma ağacı, tez_deploy; SHA256SUMS). DB dump'ın bir kopyası ayrıca yerel makinede (`C:\Users\p\backups\tez\`), sha256 eşleşmesi doğrulandı.
- DB değişikliği: `migrations/005_lab_questions.sql`. Yeni `lab_questions` tablosu eklendi. lab_* tablolarının `questions` FK'ları, aynı denetimi yapan tetikleyiciyle değiştirildi (kullanıcı kararı: "Lab FK'larını gevşet"). `questions` (400) ve `model_responses` (12.600) değişmedi. `model_responses` FK'sı yerinde.

## Örneklem (`phaseG3_seed42_v1`, 152 soru)
- Kaynaklar mevcut sorularla aynı dosyalar ve aynı dönüştürme (`select_g3.py`): ARN csv, MORABLES MCQA (shuffled), AnaloBench T1-Subset-S10. BIG-bench task.json repo'da yok, bu yüzden dahil edilmedi.
- Dışlama kuralları (mevcut 300 soruya göre; G3 içinde de tekrar yok):
  - aynı kaynak kimliği;
  - sorgu anlatısı ya da doğru seçenek metni mevcut sorularda herhangi bir rolde geçiyor;
  - aynı gizli ders (ARN proverb, MORABLES moral ve story_title, AnaloBench gist).
- Çeldirici metinlerinin tekrarına izin verildi: ARN ve AnaloBench seçenekleri ortak bir havuzdan yeniden kullanılıyor. Bütün seçenekleri dışlayan katı kural AnaloBench'te 240/240 adayı eliyordu. Kural üç veri setinde aynı. Uyumluluk testi: `test_g3_selection_file_is_independent`.
- Kota (sonuç görülmeden sabitlendi): ARN 50 (497 uygun aday), **MORABLES 90** (525 uygun; G2 sinyali buradaydı, en büyük bağımsız havuz), AnaloBench 12 (yalnız 21 uygun aday, tekrar elemesinden sonra 12).
- Seed 2026, rastgele seçim. Seçim D22 çıktısına, zorluğa ya da model cevabına **bakmadan** yapıldı. G3 soruları ve D22 blokları koşudan önce **gözle incelenmedi**.
- Dosya: `2026_Tez/g3_selected.json` (sha256 öneki `6ba491e602a7b43c`).

## Koşul
- Deney `PG3-20261219-012853`: 152 soru × GPT-5.2 / Llama-4-Scout / DeepSeek-R1 × (B00 + D22), repeat 0, aynı anda → 912 çağrı.
- Tahmin: $2,17 (token), ≈ $3,0 (G2'de gözlenen çağrı başına maliyet). Tavan $3,90. Tavan aşılırsa pipeline durur; tamamlanan çiftler analiz edilir ve eksik sayısı raporlanır.
- D22 `version 1.0.0`, G1/G2 ile aynı kod ve yapılandırma (değişiklik yok).

## Hipotezler (iki taraflı, α = 0,05)
- **H1 (birincil, doğrulayıcı):** G3'ün tamamında D22 doğruluğu B00'dan farklıdır (beklenen yön: D22 > B00).
- **H2 (ikincil, doğrulayıcı):** MORABLES alt kümesinde (90 soru × 3 model) D22 > B00.
- H1 ve H2 için Holm düzeltmesi (aile = 2 test).

## Karar kuralı (önceden)
- **"Doğrulandı"** demek için iki koşulun ikisi de sağlanmalı: (a) soru-kümeli bootstrap %95 GA'nın alt sınırı > 0; (b) kesin McNemar Holm-düzeltilmiş p < 0,05.
- Yalnız (a) sağlanırsa "kısmi destek". Δ > 0 ama ikisi de sağlanmazsa "pozitif ama sonuçsuz". Δ ≤ 0 ise "doğrulanmadı".
- Resmi `lab.verdict` kararı ayrıca raporlanır.

## Raporlanacak ikincil / keşifsel analizler (karar vermez)
- D22'nin uygulandığı / fallback'e düştüğü sorular ayrı (seçim yanlılığı uyarısıyla).
- Model ve benchmark bazında Δ. ARN ve AnaloBench alt kümeleri (AnaloBench n = 12, yalnız betimsel).
- Eşzamanlı gürültü: fallback sorularında D22 prompt'u B00 ile aynı (aynı prompt'un ikinci çekilişi).
- Net düzeltme başına maliyet.
- G2 + G3 birleşik tahmin. **Betimsel**; G2 hipotezi doğurduğu için doğrulayıcı sayılmaz.

## Güç
- 456 eşleşmiş gözlem. G2'deki standart hatanın ölçeklenmesiyle MDE80 ≈ 3,5 puan (kaba).
- G2'deki +2,3 puanlık etki gerçekse, bu tasarımın onu saptama gücü yaklaşık %40–50. **Sonuçsuz bir sonuç, "D22 etkisiz" anlamına gelmez**; etkinin ≈ 3,5 puandan küçük olduğu anlamına gelir.
- MORABLES (270 gözlem) için MDE80 ≈ 4,5 puan.

## Sapmalar (koşu sonrası, 2026-12-19)
- Yok. Sonuç: `phaseG3_conclusion_TR.md` (H1 pozitif ama sonuçsuz → doğrulanmadı; H2 doğrulanmadı).
