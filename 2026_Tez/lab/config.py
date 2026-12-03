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
    # Generation ayarları: tüm koşullar için aynı (model bazında sabit).
    "generation": {"temperature": 0, "max_tokens": 2048},
    # Model bazında ek ayar: extra_body (gateway providerOptions / reasoning), parametre çıkarma vb.
    # Smoke test sonrasında kalibre edilir; değişirse gen_config_hash değişir → yeni istekler.
    "models": {
        "meta/llama-4-scout": {"extra_body": {"providerOptions": {"gateway": {"only": ["deepinfra"]}}}},
        # Faz 1 ilk çalıştırma (2026-12-04): 2048 sınırında 20 çağrının 11'i reasoning içinde kesildi
        # (ort. ~1.450 output token, %90+ reasoning). Ücretsiz model → sınır yükseltildi.
        "nvidia/nemotron-3.5-lightning-free": {"params": {"max_tokens": 16384}},
    },
    # Maliyet tahmini için çağrı başına varsayılan output token (reasoning dahil). Smoke test ile kalibre edilir.
    "est_output_tokens": {"default": 600, "openai/gpt-6-luna": 200,
                          "nvidia/nemotron-3.5-lightning-free": 2000},
    "budget": {
        "dry_run": True,
        "phase_1_max_usd": 0.50,
        "phase_2_max_usd": 1.00,
        "phase_3_max_usd": 2.00,
        "phase_3B_max_usd": 2.00,
        "development_total_max_usd": 5.00,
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
