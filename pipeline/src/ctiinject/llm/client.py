"""The one place every model call goes through: cache, budget guard, ledger."""

from __future__ import annotations

import threading

from ..config import CACHE_DIR, ExperimentConfig, ModelConfig, get_model, stable_hash
from .backends import AnthropicBackend, Backend, OllamaBackend, OpenAICompatBackend, OpenRouterBackend
from .errors import BudgetExceeded, FatalLLMError, Pending, TransientLLMError
from .store import Store
from .types import LLMRequest, LLMResponse

__all__ = ["BudgetExceeded", "FatalLLMError", "LLMClient", "Pending", "TransientLLMError", "make_client"]


def make_backend(model: ModelConfig, reasoning_headroom: int = 0) -> Backend:
    if model.backend == "openrouter":
        return OpenRouterBackend(model, reasoning_headroom)
    if model.backend == "ollama":
        return OllamaBackend(model, reasoning_headroom)
    if model.backend == "openai_compat":
        return OpenAICompatBackend(model, reasoning_headroom)
    if model.backend == "anthropic":
        return AnthropicBackend(model, reasoning_headroom)
    if model.backend == "mock":
        from .mock import MockBackend

        return MockBackend(model, reasoning_headroom)
    raise ValueError(f"Unknown backend '{model.backend}' for model '{model.key}'")


class LLMClient:
    """mode:
        live        answer from the cache, otherwise call the model
        collect     answer from the cache, otherwise remember the request and raise Pending (batch mode)
        cache_only  answer from the cache, otherwise raise FatalLLMError (scoring never spends money)
    """

    def __init__(self, model: ModelConfig, backend: Backend, store: Store, stage: str,
                 budget_usd: float | None = None, mode: str = "live", replicate: int = 0):
        self.model = model
        self.backend = backend
        self.store = store
        self.stage = stage
        self.budget_usd = budget_usd
        self.mode = mode
        self.replicate = replicate
        self._lock = threading.Lock()
        self._gate = threading.Semaphore(max(1, model.max_concurrency))
        self._spent = store.spent(stage)
        self._in_flight: dict[str, threading.Event] = {}      # requests being asked right now, by cache key
        self.pending: dict[str, tuple[LLMRequest, dict]] = {}
        self.stats = {"cache_hits": 0, "calls": 0, "cost": 0.0, "prompt_tokens": 0, "completion_tokens": 0}

    # ------------------------------------------------------------------- keys
    def key_for(self, req: LLMRequest) -> tuple[str, dict]:
        body = self.backend.body(req)
        ident = {"backend": self.model.backend, "body": body, "replicate": self.replicate}
        return stable_hash(ident, length=40), body

    @property
    def spent(self) -> float:
        with self._lock:
            return self._spent

    # ------------------------------------------------------------------- calls
    def complete(self, req: LLMRequest) -> LLMResponse:
        key, body = self.key_for(req)
        while True:
            hit = self.store.get(key)
            if hit is not None:
                with self._lock:
                    self.stats["cache_hits"] += 1
                return hit
            if self.mode == "collect":
                with self._lock:
                    self.pending[key] = (req, body)
                raise Pending(key)
            if self.mode == "cache_only":
                raise FatalLLMError("A needed answer is not in the cache (cache_only mode). Run the experiment first.")
            # Two runs can need the same prompt at the same moment (the limited-context verifier sees only the
            # candidate, so conditions share its prompts). Only one of them asks the model; the others wait
            # and take that answer, so every prompt has exactly one answer and is paid for once.
            with self._lock:
                asking = self._in_flight.get(key)
                if asking is None:
                    self._in_flight[key] = threading.Event()
            if asking is None:
                break
            asking.wait()                      # then look in the cache again (or ask, if that call failed)
        try:
            with self._lock:
                if self.budget_usd is not None and self._spent >= self.budget_usd:
                    raise BudgetExceeded(
                        f"Spending limit reached for stage '{self.stage}': ${self._spent:.4f} of ${self.budget_usd:.2f}. "
                        "Raise --budget-usd to continue; everything done so far is cached.")
            with self._gate:
                resp = self.backend.complete(req)
            self.record(key, req.tag, body, resp)
            return resp
        finally:
            with self._lock:
                done = self._in_flight.pop(key, None)
            if done is not None:
                done.set()

    def record(self, key: str, tag: str, body: dict, resp: LLMResponse) -> None:
        """Store an answer and add it to the ledger (also used when batch results come back)."""
        self.store.put(key, self.model.key, tag, body, resp)
        self.store.log_call(self.stage, self.model.key, tag, key, resp)
        with self._lock:
            self._spent += resp.cost
            self.stats["calls"] += 1
            self.stats["cost"] += resp.cost
            self.stats["prompt_tokens"] += resp.prompt_tokens
            self.stats["completion_tokens"] += resp.completion_tokens

    def take_pending(self) -> dict[str, tuple[LLMRequest, dict]]:
        with self._lock:
            out, self.pending = self.pending, {}
        return out


def cache_path(model_key: str):
    safe = "".join(c if c.isalnum() or c in "-._" else "_" for c in model_key)
    return CACHE_DIR / f"{safe}.sqlite"


def make_client(model_key: str, stage: str, cfg: ExperimentConfig, budget_usd: float | None = None,
                mode: str = "live", replicate: int = 0) -> LLMClient:
    model = get_model(model_key)
    backend = make_backend(model, int(cfg.max_tokens.get("reasoning_headroom", 0)))
    store = Store(cache_path(model_key))
    return LLMClient(model, backend, store, stage, budget_usd=budget_usd, mode=mode, replicate=replicate)
