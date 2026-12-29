# CLAUDE.md — Tez projesi kuralları

Yüksek lisans tezi: *Improving Large Language Models' Abstract Narrative Understanding through Advanced NLP Techniques*.
Ayrıntılı durum: `docs/CURRENT_STATE.md` · plan: `docs/DEVELOPMENT_PLAN.md` · deney günlüğü: `docs/EXPERIMENT_LOG.md`.
Yeni bilgisayarda ilk açılış (eksik `.env`, SSH anahtarı vb.): `docs/YENI_BILGISAYAR_KURULUMU.md`.

## Dokunulmazlar
- `questions` ve `model_responses` tabloları ile içindeki **12.600 mevcut sonuç** değiştirilmez, silinmez. Lab yalnızca `lab_*` tablolarına yazar.
- `lab_samples` (örneklem manifestleri) değiştirilemez (DB trigger). Yeni örneklem = yeni manifest_id.
- `lab_questions` (migration 005, 2026-12-19): ana 400 soruya eklenmeyen bağımsız değerlendirme soruları (Faz G3); değiştirilemez/silinemez (trigger). Kullanıcı kararıyla lab_* tablolarının `questions` FK'ları, `questions ∪ lab_questions` denetleyen trigger ile değiştirildi (bilinçli istisna). `store.questions()` kimlik verilmeden çağrılınca yalnız ana soruları döndürür.
- DB değişikliği yalnızca **ekleme yapan migration** ile yapılır, öncesinde yedek alınır:
  `docker exec tez_postgres pg_dump -U postgres -Fc tez_db > ~/backups/tez/tez_db_ONCESI_<konu>_<ts>.dump`
- `docker compose down -v` ASLA çalıştırılmaz (pgdata volume).
- Mevcut değerlendirme kodu (`2026_Tez/runner.py`, `evaluate_*.py`, `db.py`, `augment.py`) geriye dönük uyumluluk için korunur.

## Deney güvenliği ve maliyet
- **Kullanıcı açıkça onay vermeden ücretli toplu API çağrısı yapılmaz.** `plan` her zaman dry-run'dır; gerçek çağrı yalnızca `run/resume --confirm-paid` ile.
- Bir sonraki faz otomatik başlamaz: faz raporu → kullanıcı onayı (`approve`) → yeni plan.
- Ücretsiz/seçilen model erişilemezse **otomatik olarak başka (pahalı) modele geçilmez**; alternatif önerilir, karar kullanıcınındır.
- Varsayılan bütçeler (`2026_Tez/lab/config.py`, `2026_Tez/lab_config.json` ile değiştirilebilir):
  faz 1 $0.50 · faz 2 $1.00 · faz 3 $2.00 · geliştirme toplamı $5.00 · final (faz 4) ayrı onay.
- Doğru cevap bilgisi NLP ön işlemeye asla verilmez (`PromptEnrichmentMethod.enrich(text, config)` yalnızca metin alır; test: `tests/test_prompts_leakage.py`).
- NLP zenginleştirmede generatif LLM, RAG, ajan, vektör DB, fine-tuning kullanılmaz. Soru × yöntem başına tek hedef LLM çağrısı.
- Deney sonucu tahminle üretilmez; development (faz 1–3) sonuçları nihai bilimsel kanıt olarak raporlanmaz.

## Yöntem kimlikleri
D01=original, D02=ner, D03=nerw2v (mevcut) · B00 baseline V2 · C01 instruction-only · D04 WordNet hypernym ·
D05 WSD+WordNet · D06 dependency · **D07-rb** kural tabanlı rol çıkarımı (gerçek SRL değil — öyle raporlanmaz) ·
D08 discourse · D09 SRPE · D10 dense kontrol. D11 dönüm noktası · D12 örtüşme · D13–D16 bağlaç · CDPE_V1_* · **Faz G:** D17 anonimleştirme (+D17-sup) · D18 amaç–sonuç · D19 kırılma · D20 zaman sırası · D21 durum geçişi · D22 ilişkisel soyutlama · D23 beklenti karşıtlığı · D24 sıkıştırma · D25 uyarlanabilir yönlendirme · D26 hibrit (pilotta kapalı; x18/x21/x22 ablation). Yöntem mantığı değişirse `version` artırılır (önbellek ve istek anahtarı sürüme bağlı).

Tez metninde ve şekillerde bu kodlar değil, `docs/ADLANDIRMA.md` içindeki açık adlar kullanılır; koddaki, veritabanındaki ve ön kayıttaki kimlikler değiştirilmez.

## Çalıştırma (sunucu: `ssh tez`, dizin `~/tez_deploy`)
```
docker compose --profile eval run --rm lab python -m pytest -q tests            # testler (API yok)
docker compose --profile eval run --rm lab python -m lab.cli validate           # Faz 0 (API yok)
docker compose --profile eval run --rm lab python -m lab.cli prices --refresh   # katalog/fiyat snapshot (anahtarsız GET)
docker compose --profile eval run --rm lab python -m lab.cli plan --phase 1     # dry-run
docker compose --profile eval run --rm lab python -m lab.cli run --experiment-id <ID> --confirm-paid   # ONAYLA
docker compose --profile eval run --rm lab python -m lab.cli report --phase 1
docker compose --profile eval run --rm lab python -m lab.cli approve --phase 2 --methods D08 D09 D06 --by <ad>
```
- ssh heredoc içinde `docker compose run` stdin'i yutar → komutun sonuna `</dev/null` ekleyin.
- Panel güncelleme: sunucu repo klonunda `git pull` → `cd ~/tez_deploy && docker compose up -d --build --no-deps panel`.
- Lab imajı: `docker compose build lab` (`~/tez_deploy/lab.Dockerfile`, repo kopyası `tez_deploy/lab.Dockerfile`).
- Raporlar `docs/reports/` altına yazılır (`LAB_REPORT_DIR` ile değiştirilebilir).

## Kod kuralları
- Yeni NLP yöntemi: `2026_Tez/lab/nlp/` altında `PromptEnrichmentMethod` alt sınıfı + `registry.py` kaydı + `tests/test_nlp.py` testi.
- Testler MockProvider/MemoryStore ile çalışır; testlerde gerçek API çağrısı yapılmaz.
- Panel (`2026_tez_fe`) salt-okunurdur; Experiment Lab yalnızca CLI komutu gösterir, POST uç noktası eklenmez.
- Kök `.gitignore`'daki Python `lib/` kuralı: yeni `lib/` klasörleri için istisna gerekir (`!2026_tez_fe/lib/`).
- Her görev sonunda `docs/DEVELOPMENT_PLAN.md` ve `docs/EXPERIMENT_LOG.md` güncellenir.
