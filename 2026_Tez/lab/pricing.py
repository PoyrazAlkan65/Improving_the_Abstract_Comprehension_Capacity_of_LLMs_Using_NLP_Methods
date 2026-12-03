"""
Gateway model kataloğu ve fiyatlar.

  * /v1/models (anahtarsız, salt-okunur) çekilir; fiyatlar USD/1M token'a çevrilir ve DB'ye snapshot yazılır.
  * Model erişilemezse OTOMATİK olarak başka (özellikle pahalı) modele geçilmez:
    yalnızca alternatif önerilir, karar kullanıcıya bırakılır.

Maliyet formülü:
  cost = (input_tokens − cached) × in_price + cached × cache_read_price + output_tokens × out_price   (÷ 1e6)
  output_tokens reasoning tokenlarını içerir (OpenAI usage sözleşmesi). Sağlayıcı maliyet bildirirse o kullanılır.
"""
import json
import urllib.request


def fetch_catalog(base_url: str, timeout: int = 30) -> list:
    req = urllib.request.Request(base_url.rstrip("/") + "/models", headers={"User-Agent": "lab-client"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.load(r)["data"]
    out = []
    for m in data:
        p = m.get("pricing") or {}

        def per_m(k):
            v = p.get(k)
            return None if v in (None, "") else round(float(v) * 1_000_000, 6)
        out.append({"model_id": m["id"], "input_per_m": per_m("input"), "output_per_m": per_m("output"),
                    "cache_read_per_m": per_m("input_cache_read"), "tags": m.get("tags"),
                    "type": m.get("type"), "available": True, "raw": m})
    return out


def check_models(catalog: list, models: list, alternatives: list) -> dict:
    ids = {m["model_id"]: m for m in catalog}
    missing = [m for m in models if m not in ids]
    unpriced = [m for m in models if m in ids and ids[m]["input_per_m"] is None]
    suggestions = []
    if missing:
        alts = [ids[a] for a in alternatives if a in ids and a not in models]
        alts.sort(key=lambda m: ((m["input_per_m"] or 0) + (m["output_per_m"] or 0)))
        suggestions = [{"model_id": a["model_id"], "input_per_m": a["input_per_m"],
                        "output_per_m": a["output_per_m"]} for a in alts]
    return {"ok": not missing and not unpriced, "missing": missing, "unpriced": unpriced,
            "suggestions": suggestions}


def cost_usd(price: dict, input_tokens: int, output_tokens: int, cached_tokens: int = 0) -> float:
    if price is None:
        raise ValueError("Fiyat bilgisi yok — maliyet hesaplanamaz (fiyat snapshot'ı alın: lab.cli prices --refresh)")
    inp = price.get("input_per_m") or 0.0
    out = price.get("output_per_m") or 0.0
    cr = price.get("cache_read_per_m")
    cached = min(cached_tokens or 0, input_tokens or 0)
    cr = inp if cr is None else cr
    return ((input_tokens - cached) * inp + cached * cr + output_tokens * out) / 1_000_000


def is_free(price: dict) -> bool:
    return price is not None and not (price.get("input_per_m") or 0) and not (price.get("output_per_m") or 0)
