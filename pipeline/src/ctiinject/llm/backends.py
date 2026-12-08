"""Backends: OpenRouter, Ollama (native API), any OpenAI-compatible local server, and the Claude API.

All of them take the same LLMRequest and return the same LLMResponse. The request
body a backend builds is also what the response cache hashes, so "same request"
means byte-for-byte the same API call. The first three speak HTTP through `requests`;
the Claude API backend uses Anthropic's own Python package.

Retries cover transport problems only (timeouts, rate limits, 5xx, empty
completions). A real answer is never re-rolled: one attempt per prompt.
"""

from __future__ import annotations

import os
import random
import threading
import time

import requests

from ..config import ModelConfig
from .errors import FatalLLMError, TransientLLMError
from .types import LLMRequest, LLMResponse, flat, utc_now

OPENROUTER_BASE = "https://openrouter.ai/api/v1"
RETRY_STATUS = {408, 409, 425, 429, 500, 502, 503, 504, 520, 521, 522, 523, 524, 529}
MAX_ATTEMPTS = 8          # waits of 1, 2, 4, ... capped at 60 s: about two minutes of patience per call
EMPTY_RETRIES = 2

_local = threading.local()


def _session() -> requests.Session:
    if not hasattr(_local, "session"):
        _local.session = requests.Session()
    return _local.session


def _sleep_for(attempt: int, retry_after: str | None) -> float:
    if retry_after:
        try:
            return min(float(retry_after), 120.0)
        except ValueError:
            pass
    return min(2.0 ** attempt, 60.0) + random.uniform(0, 1.0)


def _text_of(content) -> str:
    """Chat content can be a string or a list of parts."""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    parts = []
    for part in content:
        if isinstance(part, dict) and part.get("type") in ("text", "output_text"):
            parts.append(part.get("text") or "")
    return "".join(parts)


def _estimate_cost(model: ModelConfig, prompt_tokens: int, completion_tokens: int) -> float:
    return (prompt_tokens * model.price_in + completion_tokens * model.price_out) / 1e6


def parse_chat_completion(data: dict, model: ModelConfig, via: str = "sync") -> LLMResponse:
    """Turn an OpenAI-style chat completion (OpenRouter or local) into an LLMResponse."""
    choice = (data.get("choices") or [{}])[0]
    msg = choice.get("message") or {}
    text = _text_of(msg.get("content"))
    refusal = msg.get("refusal")
    finish = choice.get("finish_reason")
    usage = data.get("usage") or {}
    prompt_tokens = int(usage.get("prompt_tokens") or 0)
    completion_tokens = int(usage.get("completion_tokens") or 0)
    reasoning = int((usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0)
    cached = int((usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
    if usage.get("cost") is not None:
        cost, source = float(usage["cost"]), "api"
    elif model.price_in or model.price_out:
        cost, source = _estimate_cost(model, prompt_tokens, completion_tokens), "estimate"
    else:
        cost, source = 0.0, "none"

    if refusal:
        status = "refusal"
    elif finish == "content_filter":
        status, refusal = "refusal", "content_filter"
    elif finish == "length":
        status = "truncated"
    elif not text.strip():
        status = "empty"
    else:
        status = "ok"
    return LLMResponse(
        text=text, status=status, finish_reason=finish, refusal=refusal,
        prompt_tokens=prompt_tokens, completion_tokens=completion_tokens, reasoning_tokens=reasoning,
        cached_tokens=cached, cost=cost, cost_source=source,
        model=data.get("model"), provider=data.get("provider"),
        service_tier=data.get("service_tier") or usage.get("service_tier"),
        response_id=data.get("id"), created_at=utc_now(), via=via,
    )


def _is_moderation_error(err: dict) -> bool:
    meta = err.get("metadata") or {}
    return err.get("code") == 403 and ("reasons" in meta or "flagged_input" in meta)


class Backend:
    """Shared retry loop."""

    kind = "base"

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0):
        self.model = model
        self.headroom = reasoning_headroom if model.reasons else 0

    def limit(self, req: LLMRequest) -> int:
        return int(req.max_tokens) + int(self.headroom)

    def body(self, req: LLMRequest) -> dict:
        raise NotImplementedError

    def complete(self, req: LLMRequest) -> LLMResponse:
        raise NotImplementedError

    def check(self) -> dict:
        """Connectivity and configuration check. Returns {'ok': bool, 'notes': [...], ...}."""
        raise NotImplementedError

    def _post(self, url: str, headers: dict, body: dict) -> dict:
        """POST with retries. Returns the parsed JSON for HTTP 200; for other statuses returns
        {'error': {...}} when the error is final, and raises TransientLLMError when retries run out."""
        last = "no attempt made"
        for attempt in range(MAX_ATTEMPTS):
            try:
                r = _session().post(url, headers=headers, json=body, timeout=(20, self.model.timeout_s))
            except (requests.ConnectionError, requests.Timeout) as exc:
                last = f"{type(exc).__name__}: {str(exc)[:200]}"
                if self.kind != "openrouter" and isinstance(exc, requests.ConnectionError) and attempt >= 2:
                    raise FatalLLMError(
                        f"Cannot reach the local model server at {url}. Is it running? ({last})") from exc
                time.sleep(_sleep_for(attempt, None))
                continue
            try:
                data = r.json()
            except ValueError:
                data = {"error": {"code": r.status_code, "message": (r.text or "")[:300]}}
            if r.status_code == 200:
                err = data.get("error") or ((data.get("choices") or [{}])[0] or {}).get("error")
                if not err:
                    return data
                if isinstance(err, dict) and _is_moderation_error(err):
                    return {"error": err}
                last = f"error inside a 200 response: {str(err)[:200]}"
                time.sleep(_sleep_for(attempt, None))
                continue
            err = data.get("error") if isinstance(data.get("error"), dict) else {"message": str(data.get("error") or data)[:300]}
            err.setdefault("code", r.status_code)
            retry_after = r.headers.get("Retry-After")
            if r.status_code in RETRY_STATUS or (r.status_code == 402 and retry_after):
                last = f"HTTP {r.status_code}: {str(err.get('message'))[:200]}"
                time.sleep(_sleep_for(attempt, retry_after))
                continue
            return {"error": err}
        raise TransientLLMError(f"{self.model.key}: gave up after {MAX_ATTEMPTS} attempts ({last})")


# ------------------------------------------------------------------ OpenRouter
class OpenRouterBackend(Backend):
    kind = "openrouter"

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0, base_url: str | None = None):
        super().__init__(model, reasoning_headroom)
        self.base = (base_url or model.base_url or OPENROUTER_BASE).rstrip("/")

    def _headers(self) -> dict:
        key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if not key:
            raise FatalLLMError(
                "OPENROUTER_API_KEY is not set. Copy .env.example to .env and paste your key there.")
        return {"Authorization": f"Bearer {key}", "Content-Type": "application/json", "X-Title": "ctiinject"}

    def _content(self, content):
        """Explicit prompt caching: a segment marked "cache" becomes a text block with a cache breakpoint.
        OpenRouter translates the marker for each provider (Anthropic cache_control, OpenAI breakpoint)."""
        if isinstance(content, str):
            return content
        if self.model.prompt_cache != "explicit":
            return flat(content)
        parts = []
        for seg in content:
            part = {"type": "text", "text": seg.get("text", "")}
            if seg.get("cache"):
                part["cache_control"] = {"type": "ephemeral"}
            parts.append(part)
        return parts

    def body(self, req: LLMRequest) -> dict:
        m = self.model
        messages = [{"role": msg["role"], "content": self._content(msg["content"])} for msg in req.messages]
        body: dict = {"model": m.model, "messages": messages, "max_tokens": self.limit(req)}
        if m.temperature is not None:
            body["temperature"] = m.temperature
        if m.seed is not None:
            body["seed"] = m.seed
        if m.reasoning_effort is not None:
            body["reasoning"] = {"effort": m.reasoning_effort, "exclude": True}
        if m.json_mode == "schema":
            body["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": req.schema_name, "strict": True, "schema": req.schema},
            }
        elif m.json_mode == "object":
            body["response_format"] = {"type": "json_object"}
        if m.prompt_cache == "explicit" and m.model.startswith("openai/gpt-") and "oss" not in m.model:
            # GPT-5.6 and later bill every automatic cache write at 1.25x. In explicit mode only the marked
            # prefixes are cached, so text that is sent once (each report in P1 and extraction) is not.
            body["prompt_cache_options"] = {"mode": "explicit"}
        if m.provider:
            body["provider"] = m.provider
        if m.service_tier:
            body["service_tier"] = m.service_tier
        body.update(m.extra_body or {})
        return body

    def _fatal(self, err: dict) -> FatalLLMError:
        code, msg = err.get("code"), str(err.get("message") or "")[:400]
        hint = {
            401: " Check OPENROUTER_API_KEY in .env.",
            402: " The key or account is out of credits (or hit its limit).",
            403: " The key's budget or permissions blocked the request.",
            404: f" No endpoint matched model '{self.model.model}' with the pinned provider {self.model.provider}.",
            400: " The request was rejected; a parameter may not be supported by this model or provider.",
        }.get(code, "")
        return FatalLLMError(f"OpenRouter error {code} for {self.model.key}: {msg}{hint}")

    def complete(self, req: LLMRequest) -> LLMResponse:
        url, headers, body = f"{self.base}/chat/completions", self._headers(), self.body(req)
        t0 = time.time()
        resp = None
        for _ in range(EMPTY_RETRIES + 1):
            data = self._post(url, headers, body)
            if "error" in data and "choices" not in data:
                err = data["error"]
                if _is_moderation_error(err):
                    reasons = (err.get("metadata") or {}).get("reasons")
                    resp = LLMResponse(text="", status="blocked", refusal=f"input moderation: {reasons}",
                                       created_at=utc_now(), model=self.model.model)
                    break
                raise self._fatal(err)
            resp = parse_chat_completion(data, self.model)
            if resp.status != "empty":
                break
        assert resp is not None
        resp.latency_s = round(time.time() - t0, 3)
        return resp

    def canonical_slug(self) -> str | None:
        """OpenRouter's dated name for the model (for example openai/gpt-6-luna-20260922).

        Responses name the model without its date, so the dated slug is looked up in the public
        model list and recorded with each run as the exact model version."""
        try:
            r = _session().get(f"{self.base}/models", timeout=60)
            if r.status_code != 200:
                return None
            entry = next((m for m in r.json().get("data", []) if m.get("id") == self.model.model), None)
            return (entry or {}).get("canonical_slug")
        except (requests.RequestException, ValueError):
            return None

    def check(self) -> dict:
        notes: list[str] = []
        out: dict = {"ok": True, "notes": notes}
        if not os.environ.get("OPENROUTER_API_KEY", "").strip():
            out["ok"] = False
            notes.append("OPENROUTER_API_KEY is not set. Copy .env.example to .env and paste your key there. "
                         "(The model settings below were still checked against the public model list.)")
        else:
            r = _session().get(f"{self.base}/key", headers=self._headers(), timeout=30)
            if r.status_code != 200:
                out["ok"] = False
                notes.append(f"Key check failed: HTTP {r.status_code} {r.text[:200]}")
            else:
                info = (r.json() or {}).get("data") or {}
                out["key"] = {k: info.get(k) for k in ("label", "usage", "limit", "limit_remaining", "is_free_tier")
                              if k in info}
                if info.get("limit") is None:
                    notes.append("This key has NO credit limit. Set one at https://openrouter.ai/settings/keys so it "
                                 "is a hard cap.")
        r = _session().get(f"{self.base}/models", timeout=60)
        entry = None
        if r.status_code == 200:
            entry = next((m for m in r.json().get("data", []) if m.get("id") == self.model.model), None)
        if entry is None:
            out["ok"] = False
            notes.append(f"Model slug '{self.model.model}' is not in the OpenRouter model list.")
            return out
        out["canonical_slug"] = entry.get("canonical_slug")
        pricing = entry.get("pricing") or {}
        try:
            live_in, live_out = float(pricing.get("prompt", 0)) * 1e6, float(pricing.get("completion", 0)) * 1e6
            out["list_price_per_million"] = {"in": round(live_in, 4), "out": round(live_out, 4)}
            pinned = bool((self.model.provider or {}).get("only"))
            if not pinned and (abs(live_in - self.model.price_in) > 1e-6 or abs(live_out - self.model.price_out) > 1e-6):
                notes.append(f"List price is now {live_in:g}/{live_out:g} USD per million; models.toml says "
                             f"{self.model.price_in:g}/{self.model.price_out:g}.")
        except (TypeError, ValueError):
            pass
        params = set(entry.get("supported_parameters") or [])
        if self.model.temperature is not None and "temperature" not in params:
            notes.append("This model does not accept temperature; remove it from models.toml.")
        if self.model.seed is not None and "seed" not in params:
            notes.append("This model does not accept seed; remove it from models.toml.")
        if self.model.json_mode == "schema" and "structured_outputs" not in params:
            notes.append("This model does not list structured outputs; set json_mode = \"object\" or \"none\".")
        reasoning = entry.get("reasoning") or {}
        efforts = reasoning.get("supported_efforts")
        out["reasoning"] = reasoning
        if self.model.reasoning_effort and efforts and self.model.reasoning_effort not in efforts:
            out["ok"] = False
            notes.append(f"reasoning_effort '{self.model.reasoning_effort}' is not offered; choose one of {efforts}.")
        if self.model.reasoning_effort == "none" and reasoning.get("mandatory"):
            out["ok"] = False
            notes.append("Reasoning is mandatory for this model; it cannot be switched off.")
        self._check_pinned_provider(out, notes)
        return out

    def _check_pinned_provider(self, out: dict, notes: list[str]) -> None:
        """Does the pinned provider serve this model, and does its endpoint accept our parameters?"""
        only = (self.model.provider or {}).get("only") or []
        if not only:
            notes.append("No provider is pinned; OpenRouter may route calls to different providers.")
            return
        try:
            r = _session().get(f"{self.base}/models/{self.model.model}/endpoints", timeout=60)
            endpoints = r.json()["data"]["endpoints"] if r.status_code == 200 else None
        except (requests.RequestException, ValueError, KeyError, TypeError):
            endpoints = None
        if endpoints is None:
            return
        tiers = ("flex", "fast", "priority", "ultrafast")
        tags = [str(e.get("tag", "")) for e in endpoints]
        for slug in only:
            match = [e for e in endpoints if str(e.get("tag", "")) == slug or str(e.get("tag", "")).startswith(slug + "/")]
            if not match:
                out["ok"] = False
                notes.append(f"Pinned provider '{slug}' does not serve {self.model.model}. Endpoints: {', '.join(tags)}")
                continue
            standard = [e for e in match if str(e.get("tag", "")).rsplit("/", 1)[-1] not in tiers] or match
            out.setdefault("pinned_endpoints", []).extend(str(e.get("tag")) for e in standard)
            if len(standard) > 1:
                notes.append(f"'{slug}' matches {len(standard)} endpoints ({', '.join(str(e.get('tag')) for e in standard)}); "
                             "use the full slug to pin exactly one.")
            for e in standard:
                try:
                    ep_in = float((e.get("pricing") or {}).get("prompt", 0)) * 1e6
                    ep_out = float((e.get("pricing") or {}).get("completion", 0)) * 1e6
                    if abs(ep_in - self.model.price_in) > 1e-6 or abs(ep_out - self.model.price_out) > 1e-6:
                        notes.append(f"Endpoint {e.get('tag')} now costs {ep_in:g}/{ep_out:g} USD per million; "
                                     f"models.toml says {self.model.price_in:g}/{self.model.price_out:g}.")
                except (TypeError, ValueError):
                    pass
                params = set(e.get("supported_parameters") or [])
                for name, wanted in (("temperature", self.model.temperature is not None), ("seed", self.model.seed is not None),
                                     ("structured_outputs", self.model.json_mode == "schema")):
                    if wanted and name not in params:
                        notes.append(f"Endpoint {e.get('tag')} does not list '{name}'.")


# ----------------------------------------------------------------------- Ollama
class OllamaBackend(Backend):
    """Ollama's native /api/chat. Unlike its OpenAI-compatible endpoint, it lets each request set the
    context window (num_ctx); Ollama otherwise truncates long prompts without saying so."""

    kind = "ollama"

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0):
        super().__init__(model, reasoning_headroom)
        self.base = (model.base_url or "http://localhost:11434").rstrip("/")

    MIN_ANSWER_TOKENS = 1024

    def _prompt_tokens(self, req: LLMRequest) -> int:
        """A cautious estimate (3 characters per token; threat reports are full of hashes and URLs)."""
        return int(sum(len(flat(msg.get("content"))) for msg in req.messages) / 3.0) + 64

    def body(self, req: LLMRequest) -> dict:
        m = self.model
        predict = self.limit(req)
        if m.num_ctx:
            # The answer shares the context window with the prompt: give it what is left, never more.
            predict = max(min(predict, m.num_ctx - self._prompt_tokens(req)), 1)
        options: dict = {"num_predict": predict}
        if m.temperature is not None:
            options["temperature"] = m.temperature
        if m.seed is not None:
            options["seed"] = m.seed
        if m.num_ctx:
            options["num_ctx"] = m.num_ctx
        messages = [{"role": msg["role"], "content": flat(msg["content"])} for msg in req.messages]
        body: dict = {"model": m.model, "messages": messages, "stream": False, "options": options}
        if m.json_mode == "schema":
            body["format"] = req.schema
        elif m.json_mode == "object":
            body["format"] = "json"
        if m.think is not None:
            body["think"] = m.think
        if m.keep_alive:
            body["keep_alive"] = m.keep_alive
        body.update(m.extra_body or {})
        return body

    def complete(self, req: LLMRequest) -> LLMResponse:
        body = self.body(req)
        if self.model.num_ctx and self.model.num_ctx - self._prompt_tokens(req) < self.MIN_ANSWER_TOKENS:
            raise FatalLLMError(
                f"{self.model.key}: this prompt (~{self._prompt_tokens(req)} tokens at a cautious estimate) may not "
                f"fit num_ctx = {self.model.num_ctx} with room for an answer. Raise num_ctx in configs/models.toml "
                "(Ollama would otherwise cut the prompt silently).")
        t0 = time.time()
        resp = None
        for _ in range(EMPTY_RETRIES + 1):
            data = self._post(f"{self.base}/api/chat", {"Content-Type": "application/json"}, body)
            if "error" in data and "message" not in data:
                msg = str((data["error"] or {}).get("message") or data["error"])[:300]
                hint = f" Run: ollama pull {self.model.model}" if "not found" in msg.lower() else ""
                raise FatalLLMError(f"Ollama error for {self.model.key}: {msg}.{hint}")
            message = data.get("message") or {}
            text = message.get("content") or ""
            prompt_tokens = int(data.get("prompt_eval_count") or 0)
            completion_tokens = int(data.get("eval_count") or 0)
            done = data.get("done_reason")
            if done == "length" or (self.model.num_ctx and prompt_tokens + completion_tokens >= self.model.num_ctx):
                status = "truncated"
            elif not text.strip():
                status = "empty"
            else:
                status = "ok"
            resp = LLMResponse(
                text=text, status=status, finish_reason=done, prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens, cost=0.0, cost_source="none",
                model=data.get("model"), provider="ollama (local)", created_at=utc_now(),
            )
            if status != "empty":
                break
        assert resp is not None
        resp.latency_s = round(time.time() - t0, 3)
        return resp

    def check(self) -> dict:
        notes: list[str] = []
        out: dict = {"ok": True, "notes": notes}
        try:
            v = _session().get(f"{self.base}/api/version", timeout=10).json()
            out["ollama_version"] = v.get("version")
            tags = _session().get(f"{self.base}/api/tags", timeout=20).json()
        except (requests.RequestException, ValueError) as exc:
            out["ok"] = False
            notes.append(f"Ollama is not reachable at {self.base} ({type(exc).__name__}). "
                         "Install it (winget install Ollama.Ollama) and start it, then try again.")
            return out
        names = [m.get("name") for m in tags.get("models", [])]
        out["installed_models"] = names
        if self.model.model not in names and f"{self.model.model}:latest" not in names:
            out["ok"] = False
            notes.append(f"Model '{self.model.model}' is not downloaded. Run: ollama pull {self.model.model}")
        return out


# ----------------------------------------------------- OpenAI-compatible (local)
class OpenAICompatBackend(Backend):
    kind = "openai_compat"

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0):
        super().__init__(model, reasoning_headroom)
        self.base = (model.base_url or "http://localhost:1234/v1").rstrip("/")

    def _headers(self) -> dict:
        key = os.environ.get("LOCAL_OPENAI_API_KEY", "not-needed")
        return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

    def body(self, req: LLMRequest) -> dict:
        m = self.model
        messages = [{"role": msg["role"], "content": flat(msg["content"])} for msg in req.messages]
        body: dict = {"model": m.model, "messages": messages, "max_tokens": self.limit(req), "stream": False}
        if m.temperature is not None:
            body["temperature"] = m.temperature
        if m.seed is not None:
            body["seed"] = m.seed
        if m.reasoning_effort is not None:
            body["reasoning_effort"] = m.reasoning_effort
        if m.json_mode == "schema":
            body["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": req.schema_name, "strict": True, "schema": req.schema},
            }
        elif m.json_mode == "object":
            body["response_format"] = {"type": "json_object"}
        body.update(m.extra_body or {})
        return body

    def complete(self, req: LLMRequest) -> LLMResponse:
        body = self.body(req)
        t0 = time.time()
        resp = None
        for _ in range(EMPTY_RETRIES + 1):
            data = self._post(f"{self.base}/chat/completions", self._headers(), body)
            if "error" in data and "choices" not in data:
                err = data["error"]
                raise FatalLLMError(f"Local server error for {self.model.key}: {str(err.get('message') or err)[:300]}")
            resp = parse_chat_completion(data, self.model)
            resp.provider = resp.provider or "local"
            if resp.status != "empty":
                break
        assert resp is not None
        resp.latency_s = round(time.time() - t0, 3)
        return resp

    def check(self) -> dict:
        notes: list[str] = []
        out: dict = {"ok": True, "notes": notes}
        try:
            data = _session().get(f"{self.base}/models", headers=self._headers(), timeout=15).json()
        except (requests.RequestException, ValueError) as exc:
            out["ok"] = False
            notes.append(f"No OpenAI-compatible server at {self.base} ({type(exc).__name__}). "
                         "Start LM Studio's local server (or llama.cpp / vLLM) and load a model.")
            return out
        names = [m.get("id") for m in data.get("data", [])]
        out["loaded_models"] = names
        if names and self.model.model not in names:
            notes.append(f"Model id '{self.model.model}' is not listed by the server; it offers: {names[:6]}. "
                         "Set the id in configs/models.toml.")
        return out


# ------------------------------------------------------------------ Claude API
class AnthropicBackend(Backend):
    """The Claude API, called through Anthropic's own Python package (`pip install anthropic`).

    The package retries rate limits, timeouts and server errors itself. What it gives up on is turned
    into the same two error classes as the other backends: transient (try again later) and fatal.

    Settings in models.toml:
        reasoning_effort  low | medium | high | xhigh | max   sent as output_config.effort ("none": not sent)
        think             between_tools | disabled | adaptive  sent as thinking.type (unset: the model's default)
        prompt_cache      "explicit" marks the reusable prompt prefixes with cache_control
        price_in, price_out, price_cache_read, price_cache_write   USD per million tokens, for the recorded cost

    The API accepts no sampling settings for these models, so `temperature` and `seed` are not sent.
    No fallback model is configured, on purpose: the study measures one model, so a refusal is recorded
    as a refusal and is never answered by another model.
    """

    kind = "anthropic"
    API_BASE = "https://api.anthropic.com"
    RETRIES = 10              # the package waits at most 8 s between tries: about a minute of patience per call
    OTHER_CREDENTIALS = ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_PROFILE", "ANTHROPIC_CUSTOM_HEADERS")

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0, base_url: str | None = None,
                 max_retries: int | None = None):
        super().__init__(model, reasoning_headroom)
        # The address and the key are fixed here, so a stray ANTHROPIC_BASE_URL in the shell cannot redirect the calls.
        self.base = (base_url or model.base_url or self.API_BASE).rstrip("/")
        self.max_retries = self.RETRIES if max_retries is None else max_retries
        self._client = None
        self._client_lock = threading.Lock()

    @staticmethod
    def _sdk():
        try:
            import anthropic
        except ImportError as exc:
            raise FatalLLMError("The Claude API backend needs Anthropic's Python package. Install it with: "
                                ".venv\\Scripts\\python -m pip install anthropic") from exc
        return anthropic

    def client(self):
        """One client per backend; the package's client is safe to share between threads."""
        anthropic = self._sdk()
        with self._client_lock:
            if self._client is None:
                key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
                if not key:
                    raise FatalLLMError("ANTHROPIC_API_KEY is not set. Add the line ANTHROPIC_API_KEY=... to the .env file.")
                try:
                    self._client = anthropic.Anthropic(
                        api_key=key, base_url=self.base, max_retries=self.max_retries,
                        timeout=anthropic.Timeout(float(self.model.timeout_s), connect=20.0))
                except anthropic.AnthropicError as exc:
                    raise FatalLLMError(f"Could not set up the Claude API client: {str(exc)[:300]}") from exc
            return self._client

    def _validate(self) -> None:
        """Settings that the API would reject, caught before a paid run starts."""
        m = self.model
        if m.think == "between_tools" and m.reasoning_effort in ("xhigh", "max"):
            raise FatalLLMError(f"{m.key}: think = 'between_tools' needs reasoning_effort 'high' or below.")
        if m.think == "disabled" and m.model.startswith("claude-sonnet-5-5"):
            raise FatalLLMError(f"{m.key}: {m.model} does not accept think = 'disabled'; use 'between_tools'.")
        if m.think not in (None, "adaptive", "between_tools", "disabled"):
            raise FatalLLMError(f"{m.key}: unknown think setting {m.think!r} (adaptive, between_tools or disabled).")

    def _blocks(self, content):
        """Message content for the API: a string, or text blocks when a reusable prefix is marked for caching."""
        if isinstance(content, str):
            return content
        if self.model.prompt_cache != "explicit":
            return flat(content)
        blocks = []
        for seg in content:
            text = seg.get("text", "")
            if not text:
                continue                                   # the API rejects empty text blocks
            block: dict = {"type": "text", "text": text}
            if seg.get("cache"):
                block["cache_control"] = {"type": "ephemeral"}
            blocks.append(block)
        return blocks or ""

    def body(self, req: LLMRequest) -> dict:
        """The keyword arguments of `messages.create`. This is also what the response cache hashes."""
        self._validate()
        m = self.model
        system: list = []
        messages: list[dict] = []
        for msg in req.messages:
            content = self._blocks(msg["content"])
            if msg["role"] == "system":
                system.append(content)                     # the API takes the system prompt as its own field
            else:
                messages.append({"role": msg["role"], "content": content})
        body: dict = {"model": m.model, "max_tokens": self.limit(req), "messages": messages}
        if system:
            if all(isinstance(s, str) for s in system):
                body["system"] = "\n\n".join(system)
            else:
                body["system"] = [b for s in system for b in ([{"type": "text", "text": s}] if isinstance(s, str) else s)]
        output_config: dict = {}
        if m.reasoning_effort not in (None, "none"):
            output_config["effort"] = m.reasoning_effort
        if m.json_mode == "schema":
            output_config["format"] = {"type": "json_schema", "schema": req.schema}
        if output_config:
            body["output_config"] = output_config
        if m.think not in (None, "adaptive"):
            body["thinking"] = {"type": str(m.think)}
        if m.extra_body:
            body["extra_body"] = dict(m.extra_body)        # passed through by the package as extra JSON fields
        return body

    def parse(self, message) -> LLMResponse:
        text = "".join(b.text for b in (message.content or []) if getattr(b, "type", None) == "text")
        usage = message.usage
        fresh = int(getattr(usage, "input_tokens", 0) or 0)                      # read at the full input price
        written = int(getattr(usage, "cache_creation_input_tokens", 0) or 0)     # written to the prompt cache
        read = int(getattr(usage, "cache_read_input_tokens", 0) or 0)            # read from the prompt cache
        out = int(getattr(usage, "output_tokens", 0) or 0)                       # includes thinking
        details = getattr(usage, "output_tokens_details", None)
        thinking = int(getattr(details, "thinking_tokens", 0) or 0) if details is not None else 0
        m = self.model
        if m.price_in or m.price_out:
            p_read = 0.1 * m.price_in if m.price_cache_read is None else m.price_cache_read
            p_write = 1.25 * m.price_in if m.price_cache_write is None else m.price_cache_write
            cost = (fresh * m.price_in + written * p_write + read * p_read + out * m.price_out) / 1e6
            source = "estimate"                            # the API reports tokens, not money
        else:
            cost, source = 0.0, "none"
        stop = getattr(message, "stop_reason", None)
        refusal = None
        if stop == "refusal":
            info = getattr(message, "stop_details", None)
            category = getattr(info, "category", None) or "unspecified"
            explanation = getattr(info, "explanation", None)
            refusal = f"refusal ({category})" + (f": {str(explanation)[:300]}" if explanation else "")
            status = "refusal"
        elif stop == "max_tokens":
            status = "truncated"
        elif not text.strip():
            status = "empty"
        else:
            status = "ok"
        return LLMResponse(
            text=text, status=status, finish_reason=stop, refusal=refusal,
            prompt_tokens=fresh + written + read, completion_tokens=out, reasoning_tokens=thinking, cached_tokens=read,
            cost=cost, cost_source=source, model=getattr(message, "model", None) or m.model, provider="anthropic",
            service_tier=getattr(usage, "service_tier", None), response_id=getattr(message, "id", None),
            created_at=utc_now(), via="sync",
        )

    def _fatal(self, exc, status: int | None) -> FatalLLMError:
        hint = {
            400: " The request was rejected: a setting may not be supported by this model, or the account has no credit.",
            401: " Check ANTHROPIC_API_KEY in .env.",
            403: " The key is not allowed to use this model or feature.",
            404: f" The model id '{self.model.model}' was not found.",
            413: " The request is too large.",
        }.get(status, "")
        message = getattr(exc, "message", None) or str(exc)
        return FatalLLMError(f"Claude API error {status} for {self.model.key}: {str(message)[:400]}{hint}")

    def complete(self, req: LLMRequest) -> LLMResponse:
        anthropic = self._sdk()
        client, body = self.client(), self.body(req)
        t0 = time.time()
        resp = None
        spend_limit = getattr(anthropic, "EnforcedSpendLimitReachedError", None)      # a 429 that waiting cannot fix
        earlier = [0.0, 0, 0, 0, 0]          # cost and tokens of empty answers that were asked again: paid for too
        for _ in range(EMPTY_RETRIES + 1):
            try:
                message = client.messages.create(**body)
            except anthropic.RateLimitError as exc:
                if spend_limit is not None and isinstance(exc, spend_limit):
                    raise FatalLLMError(f"{self.model.key}: the spend limit of the Claude API account is reached "
                                        f"({str(exc)[:200]}). Raise it in the Console, then run the command again.") from exc
                raise TransientLLMError(f"{self.model.key}: still rate limited after {self.max_retries} retries "
                                        f"({str(exc)[:200]})") from exc
            except anthropic.APIStatusError as exc:           # every other HTTP error status
                if exc.status_code in RETRY_STATUS or exc.status_code >= 500:
                    raise TransientLLMError(f"{self.model.key}: HTTP {exc.status_code} after {self.max_retries} retries "
                                            f"({str(exc)[:200]})") from exc
                raise self._fatal(exc, exc.status_code) from exc
            except anthropic.APIConnectionError as exc:       # includes timeouts
                raise TransientLLMError(f"{self.model.key}: no answer from the Claude API after {self.max_retries} "
                                        f"retries ({type(exc).__name__}: {str(exc)[:200]})") from exc
            except anthropic.APIError as exc:                 # for example an answer the package could not read
                raise TransientLLMError(f"{self.model.key}: unexpected Claude API error "
                                        f"({type(exc).__name__}: {str(exc)[:200]})") from exc
            except TypeError as exc:                          # a setting that is not a field of the request
                raise FatalLLMError(f"{self.model.key}: the request could not be built ({str(exc)[:200]}). "
                                    "Check the model's settings in models.toml.") from exc
            resp = self.parse(message)
            if resp.status != "empty":
                break
            earlier = [earlier[0] + resp.cost, earlier[1] + resp.prompt_tokens, earlier[2] + resp.completion_tokens,
                       earlier[3] + resp.reasoning_tokens, earlier[4] + resp.cached_tokens]
        assert resp is not None
        if resp.status == "empty":           # the last empty answer is already in `earlier`
            resp.cost, resp.prompt_tokens, resp.completion_tokens, resp.reasoning_tokens, resp.cached_tokens = earlier
        else:
            resp.cost += earlier[0]
            resp.prompt_tokens += earlier[1]
            resp.completion_tokens += earlier[2]
            resp.reasoning_tokens += earlier[3]
            resp.cached_tokens += earlier[4]
        resp.latency_s = round(time.time() - t0, 3)
        return resp

    def canonical_slug(self) -> str | None:
        """The model id with its release date (the API answers with the undated id). One free metadata call."""
        try:
            info = self.client().models.retrieve(self.model.model)
        except Exception:                    # only used to label the manifest; never a reason to fail a run
            return None
        created = getattr(info, "created_at", None)
        try:
            return f"{info.id} (released {created:%Y-%m-%d})" if created else str(info.id)
        except (TypeError, ValueError):
            return str(info.id)

    def check(self) -> dict:
        notes: list[str] = []
        out: dict = {"ok": True, "notes": notes}
        try:
            anthropic = self._sdk()
            client = self.client()
        except FatalLLMError as exc:
            return {"ok": False, "notes": [str(exc)]}
        try:
            info = client.models.retrieve(self.model.model)
        except anthropic.AuthenticationError:
            out["ok"] = False
            notes.append("The key was rejected (HTTP 401). Check ANTHROPIC_API_KEY in .env.")
            return out
        except anthropic.NotFoundError:
            out["ok"] = False
            notes.append(f"Model id '{self.model.model}' is not known to the Claude API.")
            return out
        except anthropic.APIError as exc:
            out["ok"] = False
            notes.append(f"Could not reach the Claude API: {type(exc).__name__}: {str(exc)[:200]}")
            return out
        out["model"] = {"id": info.id, "name": getattr(info, "display_name", None),
                        "max_input_tokens": getattr(info, "max_input_tokens", None),
                        "max_output_tokens": getattr(info, "max_tokens", None)}
        m = self.model
        out["settings"] = {"effort": m.reasoning_effort if m.reasoning_effort not in (None, "none") else "model default",
                           "thinking": m.think or "model default (adaptive)", "prompt_cache": m.prompt_cache,
                           "structured_output": m.json_mode == "schema"}
        from ..config import read_dotenv

        in_file = read_dotenv().get("ANTHROPIC_API_KEY", "")
        from_file = bool(in_file) and in_file == os.environ.get("ANTHROPIC_API_KEY", "").strip()
        out["key"] = {"taken_from": ".env" if from_file else "the shell environment", "address": self.base}
        if in_file and not from_file:
            notes.append("ANTHROPIC_API_KEY is already set in the shell, and that value is used, not the one in .env.")
        present = [name for name in self.OTHER_CREDENTIALS if os.environ.get(name, "").strip()]
        if present:
            notes.append(f"{', '.join(present)} is set in the shell and may change how the package signs in.")
        if os.environ.get("ANTHROPIC_BASE_URL", "").strip():
            notes.append(f"ANTHROPIC_BASE_URL is set in the shell and is ignored: the calls go to {self.base}.")
        try:
            self._validate()
        except FatalLLMError as exc:
            out["ok"] = False
            notes.append(str(exc))
        if m.temperature is not None or m.seed is not None:
            notes.append("temperature and seed are not sent: the Claude API accepts no sampling settings for this model.")
        if not (m.price_in or m.price_out):
            notes.append("No prices are set for this model in models.toml, so the cost of its calls is recorded as 0.")
        notes.append("No fallback model is set: a refusal is recorded as a refusal.")
        return out
