# Geliştirme planı ve durum

Durum: ✅ tamam · ⏳ bekliyor · 🔒 kullanıcı onayı gerekli

| Task | İçerik | Durum | Çıktı |
|---|---|---|---|
| 01 | Repository / altyapı analizi | ✅ | `docs/CURRENT_STATE.md` |
| 02 | DB bütünlük kontrolü | ✅ | 12.600 sonuç tutarlı (CURRENT_STATE) |
| 03 | Ortak NLP arayüzü | ✅ | `lab/nlp/base.py`, `registry.py` |
| 04 | D08 Discourse | ✅ | `lab/nlp/discourse.py` |
| 05 | D07 SRL → D07-rb | ✅ | araştırma + `lab/nlp/srl.py` |
| 06 | D06 Dependency | ✅ | `lab/nlp/dependency.py` |
| 07 | D04 WordNet | ✅ | `lab/nlp/wordnet.py` |
| 08 | D05 WSD + WordNet | ✅ | `lab/nlp/wordnet.py` |
| 09 | D09 SRPE | ✅ | `lab/nlp/srpe.py` |
| 10 | D10 Dense + C01 | ✅ | `lab/nlp/srpe.py`, `registry.py` |
| 11 | Offline validation | ✅ | `lab/validate.py`, `docs/reports/phase0_*.md` |
| 12 | Zorluk tabanlı örnekleme | ✅ | `lab/sampling.py`, manifest `phase1_seed42_v1` |
| 13 | Fiyat ve bütçe | ✅ | `lab/pricing.py`, `config.py`, `pipeline._Budget` |
| 14 | Cache, dedup, resume | ✅ | `lab/pipeline.py`, `lab_results.request_key` |
| 15 | Aşamalı deney hattı | ✅ | `lab/pipeline.py`, `report.py`, `cli.py` |
| 16 | İstatistik motoru | ✅ | `lab/metrics.py`, `stats.py` |
| 17 | Experiment Lab paneli | ✅ | `2026_tez_fe/routes/lab.js` ve diğerleri |
| 18 | Unit / integration testleri | ✅ | `2026_Tez/tests/` (52 test, API yok) |
| 19 | Faz 1 dry-run raporu | ✅ | `docs/reports/phase1_dry_run.md` (720 çağrı, ~$0.14) |
| 20 | Gerçek pilot (Faz 1) | ✅ | `P1-20261203-233540`, $0.054; hiçbir yöntem B00'ı geçmedi → Faz 2 kararı kullanıcıda |

## Sıradaki adımlar
1. 🔒 Smoke test (kullanıcı onayıyla, < $0.01): her pilot modelde 1–2 B00 çağrısı. Kontrol edilecekler:
   - `temperature` kabul ediliyor mu, reasoning tokenları ne kadar, `Answer: X` ayrıştırılıyor mu?
   - Gerekirse `config.models[...]` (`drop_params` / `extra_body` reasoning ayarı) ve `est_output_tokens` güncellenir, plan yenilenir.
2. 🔒 Faz 1 çalıştırma (720 çağrı, tahmini $0.14, bütçe $0.50).
3. Faz 1 raporu → kullanıcı onayı → Faz 2 planı.
4. Faz 3B / 4 için yeni soru seçimi (`select_*.py` + dışlama listesi + hikâye örtüşme kontrolü) ve power analysis.

## Açık riskler / kararlar
- D07 gerçek SRL değil (D07-rb). Yerel ve uyumlu bir SRL modeli bulunursa ayrı kimlikle eklenebilir.
- D09 token artışı (~%75) D07-rb'den (%62) fazla. Faz 1 sonucuna göre `max_frames` ve `rel_arg_tokens` sıkılaştırılabilir (sürüm artırılarak).
- `tez-dashboard/server.py`'deki gömülü DB parolası temizlenmeli (kullanıcı kararı).
