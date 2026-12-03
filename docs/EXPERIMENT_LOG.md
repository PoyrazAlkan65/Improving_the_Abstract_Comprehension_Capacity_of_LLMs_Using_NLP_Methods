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

## Bekleyen (kullanıcı onayı)
- Smoke test (2–4 çağrı, < $0.01).
- Faz 1 gerçek çalıştırma: `docker compose --profile eval run --rm lab python -m lab.cli run --experiment-id P1-20261203-232602 --confirm-paid`
