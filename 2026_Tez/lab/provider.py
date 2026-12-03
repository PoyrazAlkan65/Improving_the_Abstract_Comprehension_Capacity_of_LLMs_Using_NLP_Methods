"""
LLM sağlayıcıları.

GatewayProvider : Vercel AI Gateway (OpenAI uyumlu). Usage (input/output/reasoning/cached) ve
                  sağlayıcı maliyeti (varsa) döndürür.
LocalProvider   : Ollama / OpenAI uyumlu yerel uç nokta (ücretsiz; maliyet 0). İsteğe bağlı.
MockProvider    : Testler; gerçek ağ çağrısı yapmaz, çağrıları sayar, hata enjekte edilebilir.

Hatalar ProviderError(kind) olarak sınıflanır:
  rate_limit (429)  → ortak duraklama + üstel geri çekilme
  transient  (5xx, bağlantı, timeout) → üstel geri çekilme
  budget     (402 / quota) → çalıştırma DURUR
  auth       (401/403) → çalıştırma DURUR (mevcut runner'daki sonsuz retry burada yok)
  bad_request (400/404/422 vb.) → yeniden denenmez, api_error olarak kaydedilir
"""
import os
import time


class ProviderError(Exception):
    def __init__(self, kind: str, message: str, status: int = None):
        super().__init__(message)
        self.kind = kind
        self.status = status


def _classify(exc) -> ProviderError:
    from openai import (APIConnectionError, APIStatusError, APITimeoutError, AuthenticationError,
                        PermissionDeniedError, RateLimitError)
    msg = str(exc)[:500]
    if isinstance(exc, AuthenticationError) or isinstance(exc, PermissionDeniedError):
        return ProviderError("auth", msg, getattr(exc, "status_code", None))
    if isinstance(exc, RateLimitError):
        return ProviderError("rate_limit", msg, 429)
    if isinstance(exc, (APIConnectionError, APITimeoutError)):
        return ProviderError("transient", msg)
    if isinstance(exc, APIStatusError):
        s = exc.status_code
        if s == 402 or "quota_for_entity_exceeded" in msg:
            return ProviderError("budget", msg, s)
        if s in (401, 403):
            return ProviderError("auth", msg, s)
        if s == 429:
            return ProviderError("rate_limit", msg, s)
        if s >= 500:
            return ProviderError("transient", msg, s)
        return ProviderError("bad_request", msg, s)
    return ProviderError("transient", msg)


def _usage(resp) -> dict:
    u = getattr(resp, "usage", None)
    if u is None:
        return {"input_tokens": None, "output_tokens": None, "reasoning_tokens": None, "cached_input_tokens": None,
                "provider_cost": None}
    ctd = getattr(u, "completion_tokens_details", None)
    ptd = getattr(u, "prompt_tokens_details", None)
    extra = getattr(u, "model_extra", None) or {}
    cost = extra.get("cost") or extra.get("total_cost")
    return {"input_tokens": u.prompt_tokens, "output_tokens": u.completion_tokens,
            "reasoning_tokens": getattr(ctd, "reasoning_tokens", None) if ctd else None,
            "cached_input_tokens": getattr(ptd, "cached_tokens", None) if ptd else None,
            "provider_cost": float(cost) if cost not in (None, "") else None}


def _provider_name(resp) -> str:
    extra = getattr(resp, "model_extra", None) or {}
    pm = extra.get("provider_metadata") or extra.get("providerMetadata") or {}
    gw = pm.get("gateway") if isinstance(pm, dict) else None
    if isinstance(gw, dict):
        routing = gw.get("routing") or {}
        return routing.get("finalProvider") or routing.get("resolvedProvider") or "gateway"
    return extra.get("provider") or "gateway"


class GatewayProvider:
    paid = True

    def __init__(self, base_url: str = None, api_key: str = None, timeout: int = 180):
        from openai import OpenAI
        key = api_key or os.getenv("VERCEL_AI_API_KEY")
        if not key:
            raise ProviderError("auth", "VERCEL_AI_API_KEY tanımlı değil")
        self.client = OpenAI(api_key=key, base_url=base_url or os.getenv("VERCEL_AI_BASE_URL"),
                             timeout=timeout, max_retries=0)
        self.calls = 0

    def complete(self, model: str, prompt: str, gen: dict) -> dict:
        params = {k: v for k, v in gen.items() if k != "extra_body"}
        self.calls += 1
        t0 = time.monotonic()
        try:
            resp = self.client.chat.completions.create(
                model=model, messages=[{"role": "user", "content": prompt}],
                extra_body=gen.get("extra_body"), **params)
        except Exception as e:  # noqa: BLE001 — sınıflandırılıp yeniden fırlatılır
            raise _classify(e) from e
        ch = resp.choices[0] if resp.choices else None
        msg = ch.message if ch else None
        return {"content": (msg.content if msg else "") or "", "finish_reason": ch.finish_reason if ch else None,
                "model_version": getattr(resp, "model", None), "provider": _provider_name(resp),
                "latency_ms": int((time.monotonic() - t0) * 1000), **_usage(resp)}


class LocalProvider(GatewayProvider):
    """Ollama vb. OpenAI uyumlu yerel uç nokta; maliyet 0 kabul edilir."""
    paid = False

    def __init__(self, base_url: str = "http://localhost:11434/v1", timeout: int = 300):
        from openai import OpenAI
        self.client = OpenAI(api_key="local", base_url=base_url, timeout=timeout, max_retries=0)
        self.calls = 0


class MockProvider:
    """
    answer_fn(model, prompt) → içerik metni. errors: [(kind, sayı)] sırasıyla ilk çağrılarda fırlatılır.
    """
    paid = False

    def __init__(self, answer_fn=None, errors=None, usage=(100, 5, 0)):
        self.answer_fn = answer_fn or (lambda model, prompt: "Answer: A")
        self.errors = list(errors or [])
        self.usage = usage
        self.calls = 0
        self.prompts = []

    def complete(self, model, prompt, gen):
        self.calls += 1
        self.prompts.append((model, prompt))
        if self.errors:
            kind, n = self.errors[0]
            if n <= 1:
                self.errors.pop(0)
            else:
                self.errors[0] = (kind, n - 1)
            raise ProviderError(kind, f"mock {kind}", {"rate_limit": 429, "budget": 402, "auth": 401,
                                                       "bad_request": 400}.get(kind, 503))
        i, o, r = self.usage
        return {"content": self.answer_fn(model, prompt), "finish_reason": "stop", "model_version": model,
                "provider": "mock", "latency_ms": 1, "input_tokens": i, "output_tokens": o,
                "reasoning_tokens": r, "cached_input_tokens": 0, "provider_cost": None}
