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
