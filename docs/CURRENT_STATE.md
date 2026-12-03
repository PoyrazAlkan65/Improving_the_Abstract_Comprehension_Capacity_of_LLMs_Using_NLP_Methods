# Mevcut durum (TASK 01–02) — 2026-12-04

## Mimari
| Bileşen | Konum | Not |
|---|---|---|
| Değerlendirme hattı (v1) | `2026_Tez/runner.py`, `evaluate_arn.py`, `evaluate_morables.py`, `evaluate_analobench.py`, `evaluate.py` (BIG-bench, eski) | `DatasetConfig` + ThreadPool, ≤2 istek/sn, 429'da ortak duraklama, 402'de durma, `is_done` ile devam |
| NLP (v1) | `2026_Tez/augment.py` | spaCy `en_core_web_sm` NER/POS etiketleri + GloVe (`glove-wiki-gigaword-100`) komşu kelimeler |
| DB | PostgreSQL 16, `tez_postgres` (sunucu) | `questions`, `model_responses` (+ Tez V2: `lab_*`) |
| Panel | `2026_tez_fe/` Express 4 + Handlebars + AdminLTE + Chart.js | Salt-okunur; `tez.poyrazalkan.com` (nginx basic auth) |
| Dağıtım | `~/tez_deploy/docker-compose.yml` (git dışı) | servisler: postgres, app, panel, *_eval (profile eval), **lab** (profile eval) |
| Eski / kullanılmayan | `tez-dashboard/` (Flask+Vite+Tauri), `tez_deploy/` (eski kopya), `chatgpt_promptner_w2v.py` (Colab dökümü, çalışmaz) | |

## Veri ve mevcut deneyler (bütünlük kontrolü 2026-12-04, salt-okunur SQL)
- 4 benchmark × 100 soru: BIG-bench abstract_narrative (qid 1–100, 5 seçenek), ARN (100000+id, 2), MORABLES (200000+sıra, 5), AnaloBench T1-S10 (300000+Index, 4). Hepsi seed 42 ile seçildi.
- 7 run_tag × 1800 = **12.600** cevap; tekrar eden (soru, model, prompt, run) yok; `is_correct` ↔ `predicted = correct_letter` tutarsızlığı yok; hata satırı yalnızca eski `xai/grok-3`'te 4 adet.
- Prompt türleri: `original | ner | nerw2v` (D01–D03). Zenginleştirme hedefi `question` veya `choices` (`enrich_target`).
- Original doğruluk (modeller arası, soru başına) dağılımı — Faz 1 örneklemi için yeterli:

| Benchmark | kolay (≥0.8) | orta (0.4–0.8) | zor (<0.4) |
|---|---|---|---|
| BIG-bench | 84 | 11 | 5 |
| ARN | 68 | 18 | 14 |
| MORABLES | 65 | 20 | 15 |
| AnaloBench | 63 | 13 | 24 |

BIG-bench'te 5 zor soru olduğundan Faz 2 (hedef 12 zor) deterministik fallback kullanacaktır. 6 güçlü modelin hepsinin yanıldığı soruların bir kısmı etiket gürültüsü olabilir; Faz 1 raporunda soru bazında incelenmelidir.

## Prompt ve model ayarları (v1)
- Sistem prompt'u yok; tek `user` mesajı. Şablonlar emoji/markdown başlıklı, cevap + 2–3 cümle gerekçe istiyor.
- `temperature`, `max_tokens`, reasoning ayarı yok (sağlayıcı varsayılanı). Token/usage saklanmıyor.
- Cevap ayrıştırma: `runner.parse_answer` (büyük harf, ardından harf yok; bulunamazsa `?` → yanlış sayılır).
- Gateway: Vercel AI Gateway (OpenAI SDK, `https://ai-gateway.vercel.sh/v1`); Llama için `providerOptions.gateway.only=["deepinfra"]`.

## Bilinen tuhaflıklar / riskler
- BIG-bench şablonu "four multiple-choice answers" diyor ama 5 seçenek (A–E) sunuyor. V2 şablonunda "five" olarak düzeltildi.
- `runner.ask_rate_limited`, `AuthenticationError`'ı erişim hatası sayıp sonsuz yeniden deniyor. Lab provider'ında auth hatası çalıştırmayı hemen durdurur. v1 koduna dokunulmadı.
- `tez-dashboard/server.py` içinde varsayılan DB parolası gömülü. **Parola değiştirilmeli / dosya temizlenmeli.**
- Public repo geçmişinde eski API anahtarları var (daha önce iptal edildi; history yeniden yazılmadı).
- `evaluate.py` import edildiğinde API anahtarı ister (modül düzeyinde OpenAI istemcisi). Lab bu yüzden `runner`'ı import etmez; `parse_answer` kopyalandı ve eşdeğerliği test edildi.

## Tez V2 eklemeleri
- `2026_Tez/lab/` paketi, `2026_Tez/tests/` (52 test), `2026_Tez/migrations/004_lab.sql` (yalnızca ekleme; yedek: `~/backups/tez/tez_db_ONCESI_LAB_20261203_225903.dump`).
- Panel: `/lab`, `/lab/phase0`, `/lab/experiment/:id`, `/lab/prompt/:qid`.
