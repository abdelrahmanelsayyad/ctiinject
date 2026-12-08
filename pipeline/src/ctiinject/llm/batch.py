"""OpenRouter Batch API: the same requests at about half price, answered within 24 hours.

How it fits the pipeline: the experiment is first run in "collect" mode, where
every request that is not yet cached is remembered instead of sent. Those
requests go out as one or more batches; when results come back they are written
into the response cache. The experiment is then run again and finds its answers
there. Verification requests only exist once extraction answers are known, so a
full run takes two rounds.

Batches are recorded in the store when they are submitted. If the process stops
while a batch is running, the next invocation finds it and keeps waiting for it
instead of submitting (and paying for) the same requests twice.

Reference: https://openrouter.ai/docs/guides/features/batch-api (read 2026-11-09).
"""

from __future__ import annotations

import json
import time

import requests

from .backends import OPENROUTER_BASE, OpenRouterBackend, parse_chat_completion
from .client import LLMClient
from .errors import BudgetExceeded, FatalLLMError
from .types import LLMRequest, flat

FINAL = {"completed", "failed", "expired", "cancelled"}
# Typical visible output per call type, for the pre-submit cost estimate only.
_TYPICAL_OUTPUT = {"p1": 150, "p2": 150, "extract": 1200, "verify_p3": 90, "verify_p4": 90}


class BatchRunner:
    def __init__(self, client: LLMClient, chunk_size: int = 1000, poll_s: float = 60.0, log=print,
                 base_url: str | None = None):
        if not isinstance(client.backend, OpenRouterBackend):
            raise FatalLLMError(f"Batch mode is only built for OpenRouter models. Run '{client.model.key}' without --batch.")
        self.client = client
        self.backend: OpenRouterBackend = client.backend
        self.base = (base_url or self.backend.base or OPENROUTER_BASE).rstrip("/")
        self.chunk_size = chunk_size
        self.poll_s = poll_s
        self.log = log

    # ----------------------------------------------------------------- estimate
    def estimate(self, pending: dict[str, tuple[LLMRequest, dict]]) -> float:
        model = self.client.model
        total = 0.0
        for req, body in pending.values():
            chars = sum(len(flat(m.get("content"))) for m in req.messages)
            out = _TYPICAL_OUTPUT.get(req.tag, 300) + (self.backend.headroom // 4)
            total += (chars / 4.0 * model.price_in + out * model.price_out) / 1e6
        return total * 0.5

    # ------------------------------------------------------------------- submit
    def submit(self, pending: dict[str, tuple[LLMRequest, dict]]) -> list[str]:
        in_flight = self.client.store.in_flight_keys()
        items = [(key, req, body) for key, (req, body) in pending.items() if key not in in_flight]
        if not items:
            return []
        est = self.estimate({k: (r, b) for k, r, b in items})
        budget = self.client.budget_usd
        if budget is not None and self.client.spent + est > budget:
            raise BudgetExceeded(
                f"Batch of {len(items)} requests is estimated at ${est:.2f}; with ${self.client.spent:.2f} already spent "
                f"that exceeds the ${budget:.2f} limit for stage '{self.client.stage}'. Raise --budget-usd or use --limit.")
        self.log(f"  batch: submitting {len(items)} requests (estimated ${est:.2f} at batch price)")
        ids: list[str] = []
        size = self.chunk_size
        pos = 0
        while pos < len(items):
            chunk = items[pos:pos + size]
            status, data, retry_after = self._post_batch(chunk)
            if status == 202:
                batch_id = data["id"]
                self.client.store.add_batch(
                    batch_id, self.client.stage, self.client.model.key,
                    [(key[:40], key, req.tag, body) for key, req, body in chunk])
                ids.append(batch_id)
                self.log(f"  batch: {batch_id} accepted with {len(chunk)} requests (provider: {data.get('provider')})")
                pos += len(chunk)
                continue
            msg = str((data.get("error") or {}).get("message") or data)[:300]
            if status == 413 and size > 1:
                size = max(1, size // 2)
                self.log(f"  batch: too large, retrying with chunks of {size}")
                continue
            if status in (429, 503):
                wait = float(retry_after) if retry_after and retry_after.isdigit() else 60.0
                self.log(f"  batch: submit rate-limited ({msg}); waiting {wait:.0f}s")
                time.sleep(wait)
                continue
            hint = " Add credits or lower the number of reports." if status == 402 else ""
            raise FatalLLMError(f"Batch submit failed with HTTP {status}: {msg}.{hint}")
        return ids

    def _post_batch(self, chunk) -> tuple[int, dict, str | None]:
        model = self.client.model
        # Field order matters: OpenRouter reads the body as a stream and needs `requests` last.
        payload: dict = {"endpoint": "/v1/chat/completions", "model": model.model}
        if model.provider:
            prov = {k: model.provider[k] for k in ("only", "allow_fallbacks") if k in model.provider}
            if prov:
                payload["provider"] = prov
        payload["completion_window"] = "24h"
        payload["requests"] = [
            {"custom_id": key[:40], "body": {k: v for k, v in body.items() if k not in ("model", "provider", "service_tier")}}
            for key, _req, body in chunk
        ]
        r = requests.post(f"{self.base}/batches", headers=self.backend._headers(),
                          data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), timeout=(30, 600))
        try:
            data = r.json()
        except ValueError:
            data = {"error": {"message": r.text[:300]}}
        return r.status_code, data, r.headers.get("Retry-After")

    # --------------------------------------------------------------------- wait
    def wait_all(self, max_wait_s: float = 26 * 3600) -> dict:
        """Poll every batch that is still open until it reaches a final status, then ingest it."""
        summary = {"ingested": 0, "failed_requests": 0, "batches": 0}
        deadline = time.time() + max_wait_s
        while True:
            open_batches = [b for b in self.client.store.open_batches() if b["model_key"] == self.client.model.key]
            if not open_batches:
                return summary
            waiting = 0
            for b in open_batches:
                r = requests.get(f"{self.base}/batches/{b['batch_id']}", headers=self.backend._headers(), timeout=(30, 600))
                if r.status_code == 429:
                    waiting += 1
                    continue
                if r.status_code in (404, 410):
                    self.log(f"  batch: {b['batch_id']} is gone (HTTP {r.status_code}); its requests will be sent again")
                    self.client.store.close_batch(b["batch_id"], f"gone_{r.status_code}")
                    continue
                if r.status_code != 200:
                    waiting += 1
                    continue
                data = r.json()
                status = data.get("status")
                counts = data.get("request_counts") or {}
                if status in FINAL and (status != "completed" or data.get("results") is not None):
                    got, bad = self._ingest(b["batch_id"], data)
                    summary["ingested"] += got
                    summary["failed_requests"] += bad
                    summary["batches"] += 1
                    self.log(f"  batch: {b['batch_id']} {status}: {got} answers stored, {bad} failed")
                else:
                    waiting += 1
                    self.log(f"  batch: {b['batch_id']} {status} "
                             f"({counts.get('completed', 0)}/{counts.get('total', b['n'])} done)")
            if waiting == 0:
                continue
            if time.time() > deadline:
                self.log("  batch: still running after the wait limit. Run the same command again later to collect it.")
                return summary
            time.sleep(self.poll_s)

    def _ingest(self, batch_id: str, data: dict) -> tuple[int, int]:
        items = self.client.store.batch_items(batch_id)
        model = self.client.model
        parsed = []
        bad = 0
        for result in data.get("results") or []:
            item = items.get(result.get("custom_id"))
            response = result.get("response") or {}
            body = response.get("body")
            if item is None or result.get("error") or response.get("status_code") != 200 or not isinstance(body, dict):
                bad += 1
                continue
            resp = parse_chat_completion(body, model, via="batch")
            if resp.status == "empty":
                bad += 1
                continue
            parsed.append((item, resp))
        bad += max(0, len(items) - len(parsed) - bad) if data.get("status") != "completed" else 0

        batch_cost = (data.get("usage") or {}).get("cost")
        if batch_cost is not None and parsed and all(resp.cost_source != "api" for _, resp in parsed):
            # Per-request cost was not reported: share the billed batch total in proportion to list-price estimates.
            weights = [max(resp.cost, 1e-12) if resp.cost_source == "estimate" else 1.0 for _, resp in parsed]
            scale = float(batch_cost) / sum(weights)
            for (_, resp), w in zip(parsed, weights):
                resp.cost, resp.cost_source = w * scale, "api"
        for (key, tag, body), resp in parsed:
            self.client.record(key, tag, body, resp)
        self.client.store.close_batch(batch_id, data.get("status") or "unknown",
                                      float(batch_cost) if batch_cost is not None else None)
        return len(parsed), bad
