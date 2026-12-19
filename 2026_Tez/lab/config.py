"""
Lab yapılandırması. Varsayılanlar burada; 2026_Tez/lab_config.json varsa üzerine yazar
(sığ birleştirme, üst düzey anahtar bazında; 'models' ve 'budget' içi anahtar bazında).
"""
import copy
import json
import os

DEFAULTS = {
    "pilot_models": ["nvidia/nemotron-3.5-lightning-free", "openai/gpt-6-luna"],
    "alternative_models": ["deepseek/deepseek-v4.1-flash", "google/gemini-2.5-flash-lite", "openai/gpt-5-nano",
                           "anthropic/claude-haiku-5.5", "nvidia/nemotron-3.5-lightning"],
    "strong_models": ["openai/gpt-5.2", "anthropic/claude-opus-4.5", "google/gemini-2.5-pro",
                      "meta/llama-4-scout", "spacexai/grok-4.7", "deepseek/deepseek-r1"],
    # CDPE (Faz C1/C3): tek düşük maliyetli model. gpt-6-luna: Faz 1'de 0 hata, ~130 output token, ~1,5 sn;
    # Faz 1'in 40 sorusunda B00 sonuçları zaten var (aynı prompt/gen → request_key ile yeniden kullanılır).
    "cdpe_models": ["openai/gpt-6-luna"],
    # Faz G (Tez V3): zor 35 soruda B00 önbelleği bulunan, D15/D16 ve CDPE'de kullanılan 3 düşük maliyetli model
    "phaseg_models": ["openai/gpt-5.2", "meta/llama-4-scout", "deepseek/deepseek-r1"],
    # Generation ayarları: tüm koşullar için aynı (model bazında sabit).
    "generation": {"temperature": 0, "max_tokens": 2048},
    # Model bazında ek ayar: extra_body (gateway providerOptions / reasoning), parametre çıkarma vb.
    # Smoke test sonrasında kalibre edilir; değişirse gen_config_hash değişir → yeni istekler.
    "models": {
        "meta/llama-4-scout": {"extra_body": {"providerOptions": {"gateway": {"only": ["deepinfra"]}}},
                               "params": {"max_tokens": 4096}},
        # Faz 1 ilk çalıştırma (2026-12-04): 2048 sınırında 20 çağrının 11'i reasoning içinde kesildi
        # (ort. ~1.450 output token, %90+ reasoning). Ücretsiz model → sınır yükseltildi.
        "nvidia/nemotron-3.5-lightning-free": {"params": {"max_tokens": 16384}},
        # Faz D (düşünce zinciri teşhisi): reasoning modelleri gizli düşünceyi de max_tokens'tan harcar
        "openai/gpt-5.2": {"params": {"max_tokens": 8192}},
        "google/gemini-2.5-pro": {"params": {"max_tokens": 8192}},
        "deepseek/deepseek-r1": {"params": {"max_tokens": 8192}},
        "spacexai/grok-4.7": {"params": {"max_tokens": 8192}},
        "anthropic/claude-opus-4.5": {"params": {"max_tokens": 4096}},
    },
    # Maliyet tahmini için çağrı başına varsayılan output token (reasoning dahil). Smoke test ile kalibre edilir.
    "est_output_tokens": {"default": 600, "openai/gpt-6-luna": 200,
                          "nvidia/nemotron-3.5-lightning-free": 2000,
                          # Yalnız-cevap (Answer: X) kalibrasyonu PE-20261206-173716, 48 çağrı, ortalama output:
                          # GPT 7, Opus 5, Gemini 1578, Llama 492, Grok 1350, R1 483 → ~%30–60 pay bırakıldı.
                          # (Faz D CoT değerleri: GPT 2000, Opus 900, Gemini 3000, Llama 800, Grok 2500, R1 3000;
                          #  X01 gibi düşünce zinciri koşulları için yeniden yükseltin.)
                          "openai/gpt-5.2": 50, "anthropic/claude-opus-4.5": 20,
                          "google/gemini-2.5-pro": 2200, "meta/llama-4-scout": 700,
                          "spacexai/grok-4.7": 2000, "deepseek/deepseek-r1": 800},
    "budget": {
        "dry_run": True,
        "phase_1_max_usd": 0.50,
        "phase_2_max_usd": 1.00,
        "phase_3_max_usd": 2.00,
        "phase_3B_max_usd": 2.00,
        "phase_D_max_usd": 4.00,              # teşhis (kullanıcı onayı 2026-12-05: ~$2–4)
        "phase_E_max_usd": 6.50,              # bağlaç lab'ı (35 zor soru × 6 model); kullanıcı onayı 2026-12-06 (kalibrasyon ~$5,5)
        "phase_C1_max_usd": 0.05,             # CDPE pilotu: 10 soru × (B00 + 3 varyant) × 1 ucuz model
        "phase_C3_max_usd": 0.30,             # CDPE nihai: kalan 390 soru × (B00 + seçilen varyant)
        "phase_G1_max_usd": 4.00,             # Faz G tanısal zor küme (35 × 3 model × 7 koşul ≈ $2,6); 2026-12-19 onay
        "phase_G3_max_usd": 3.90,             # Faz G3 bağımsız D22 doğrulaması (152 soru × 3 model × 2); 2026-12-19 onay
                                              # (Faz G toplamı ≤ $8: G1 2,36 + G2 1,72 + G3 ≤ 3,90)
        "phase_G2_max_usd": 3.50,             # Faz G doğrulama (43 soru × 3 model × 4 koşul ≈ $1,8) + koşullu adım payı
        "development_total_max_usd": 20.75,   # 2026-12-19 onay: Faz G için +$8 ("8 dolar var, hepsini akademik yaklaşımla yap")
                                              # önceki: 12.75   # 2026-12-06 onay: $5 → $10 (Faz E); 2026-12-07 onay: CDPE B seçeneği için $3'e kadar ("durdurma, sonuç önemli") → $12,75
        "final_requires_approval": True,
        "request_limit_factor": 1.10,          # planlanan istek sayısının en fazla %10 fazlası (retry'lar)
    },
    "runtime": {"workers": 4, "rate_per_sec": 1.0, "max_retries": 6, "timeout_s": 300},
    "gateway_base_url": "https://ai-gateway.vercel.sh/v1",
    "local_base_url": "http://localhost:11434/v1",
}

CONFIG_FILE = os.path.join(os.path.dirname(__file__), "..", "lab_config.json")


def load(path: str = None) -> dict:
    cfg = copy.deepcopy(DEFAULTS)
    path = path or CONFIG_FILE
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            over = json.load(f)
        for k, v in over.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    return cfg


def gen_config(cfg: dict, model: str) -> dict:
    """Bir model için kesin generation ayarı (gen_config_hash bunun üzerinden hesaplanır)."""
    g = dict(cfg["generation"])
    m = cfg["models"].get(model, {})
    for k in m.get("drop_params", []):
        g.pop(k, None)
    g.update(m.get("params", {}))
    if m.get("extra_body"):
        g["extra_body"] = m["extra_body"]
    return g


def est_output(cfg: dict, model: str) -> int:
    e = cfg["est_output_tokens"]
    return int(e.get(model, e["default"]))


def phase_budget(cfg: dict, phase: str) -> float:
    return float(cfg["budget"].get(f"phase_{phase}_max_usd", cfg["budget"]["development_total_max_usd"]))
