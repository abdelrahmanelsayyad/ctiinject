"""SQLite store: the response cache, the call ledger, and batch bookkeeping.

One file per model key (runs/cache/<model>.sqlite).

* responses  every distinct request is answered once; reruns are free and resumable,
             and two conditions that send an identical prompt share one answer.
* calls      one row per API call with tokens and cost: the spending ledger.
* batches    OpenRouter batch jobs in flight, so an interrupted run can pick them up.

Request bodies are kept (compressed) next to each answer as the audit trail of
exactly what was sent.
"""

from __future__ import annotations

import json
import sqlite3
import threading
import zlib
from pathlib import Path

from .types import LLMResponse, utc_now

_SCHEMA = """
CREATE TABLE IF NOT EXISTS responses (
    key TEXT PRIMARY KEY, model_key TEXT, tag TEXT, body BLOB, response TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS calls (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, stage TEXT, model_key TEXT, tag TEXT, key TEXT,
    via TEXT, status TEXT, prompt_tokens INTEGER, completion_tokens INTEGER, reasoning_tokens INTEGER,
    cached_tokens INTEGER, cost REAL, cost_source TEXT, latency_s REAL, model TEXT, provider TEXT);
CREATE TABLE IF NOT EXISTS batches (
    batch_id TEXT PRIMARY KEY, stage TEXT, model_key TEXT, status TEXT, created_at TEXT,
    n INTEGER, finished_at TEXT, cost REAL);
CREATE TABLE IF NOT EXISTS batch_items (
    batch_id TEXT, custom_id TEXT, key TEXT, tag TEXT, body BLOB, PRIMARY KEY (batch_id, custom_id));
CREATE INDEX IF NOT EXISTS calls_stage ON calls (stage);
"""


def _pack(obj: dict) -> bytes:
    return zlib.compress(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 6)


def _unpack(blob: bytes) -> dict:
    return json.loads(zlib.decompress(blob).decode("utf-8"))


class Store:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self._lock = threading.RLock()
        self._db = sqlite3.connect(str(path), check_same_thread=False, timeout=60)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.execute("PRAGMA synchronous=NORMAL")
        self._db.executescript(_SCHEMA)
        self._db.commit()

    def close(self) -> None:
        with self._lock:
            self._db.close()

    # ---------------------------------------------------------------- responses
    def get(self, key: str) -> LLMResponse | None:
        with self._lock:
            row = self._db.execute("SELECT response FROM responses WHERE key = ?", (key,)).fetchone()
        if row is None:
            return None
        resp = LLMResponse.from_json(json.loads(row[0]))
        resp.cached = True
        return resp

    def get_body(self, key: str) -> dict | None:
        with self._lock:
            row = self._db.execute("SELECT body FROM responses WHERE key = ?", (key,)).fetchone()
        return _unpack(row[0]) if row and row[0] is not None else None

    def put(self, key: str, model_key: str, tag: str, body: dict, resp: LLMResponse) -> None:
        with self._lock:
            self._db.execute(
                "INSERT OR REPLACE INTO responses (key, model_key, tag, body, response, created_at) VALUES (?,?,?,?,?,?)",
                (key, model_key, tag, _pack(body), json.dumps(resp.to_json(), ensure_ascii=False), utc_now()),
            )
            self._db.commit()

    def count_responses(self) -> int:
        with self._lock:
            return self._db.execute("SELECT COUNT(*) FROM responses").fetchone()[0]

    # ------------------------------------------------------------------- ledger
    def log_call(self, stage: str, model_key: str, tag: str, key: str, resp: LLMResponse) -> None:
        with self._lock:
            self._db.execute(
                "INSERT INTO calls (ts, stage, model_key, tag, key, via, status, prompt_tokens, completion_tokens,"
                " reasoning_tokens, cached_tokens, cost, cost_source, latency_s, model, provider)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (utc_now(), stage, model_key, tag, key, resp.via, resp.status, resp.prompt_tokens,
                 resp.completion_tokens, resp.reasoning_tokens, resp.cached_tokens, resp.cost, resp.cost_source,
                 resp.latency_s, resp.model, resp.provider),
            )
            self._db.commit()

    def spent(self, stage: str | None = None) -> float:
        with self._lock:
            if stage is None:
                row = self._db.execute("SELECT COALESCE(SUM(cost), 0) FROM calls").fetchone()
            else:
                row = self._db.execute("SELECT COALESCE(SUM(cost), 0) FROM calls WHERE stage = ?", (stage,)).fetchone()
        return float(row[0])

    def cost_summary(self) -> list[dict]:
        with self._lock:
            rows = self._db.execute(
                "SELECT stage, tag, via, COUNT(*), SUM(prompt_tokens), SUM(completion_tokens), SUM(reasoning_tokens),"
                " SUM(cached_tokens), SUM(cost), MIN(ts), MAX(ts) FROM calls GROUP BY stage, tag, via ORDER BY stage, tag"
            ).fetchall()
        cols = ("stage", "tag", "via", "calls", "prompt_tokens", "completion_tokens", "reasoning_tokens",
                "cached_tokens", "cost", "first", "last")
        return [dict(zip(cols, r)) for r in rows]

    def versions_seen(self) -> list[dict]:
        """Exact model version and provider strings reported by the API, with call counts and dates."""
        with self._lock:
            rows = self._db.execute(
                "SELECT model, provider, COUNT(*), MIN(ts), MAX(ts) FROM calls GROUP BY model, provider ORDER BY 3 DESC"
            ).fetchall()
        return [dict(zip(("model", "provider", "calls", "first", "last"), r)) for r in rows]

    # ------------------------------------------------------------------ batches
    def add_batch(self, batch_id: str, stage: str, model_key: str, items: list[tuple[str, str, str, dict]]) -> None:
        """items: (custom_id, cache key, tag, request body)."""
        with self._lock:
            self._db.execute(
                "INSERT OR REPLACE INTO batches (batch_id, stage, model_key, status, created_at, n) VALUES (?,?,?,?,?,?)",
                (batch_id, stage, model_key, "submitted", utc_now(), len(items)),
            )
            self._db.executemany(
                "INSERT OR REPLACE INTO batch_items (batch_id, custom_id, key, tag, body) VALUES (?,?,?,?,?)",
                [(batch_id, cid, key, tag, _pack(body)) for cid, key, tag, body in items],
            )
            self._db.commit()

    def open_batches(self) -> list[dict]:
        with self._lock:
            rows = self._db.execute(
                "SELECT batch_id, stage, model_key, status, created_at, n FROM batches WHERE finished_at IS NULL ORDER BY created_at"
            ).fetchall()
        return [dict(zip(("batch_id", "stage", "model_key", "status", "created_at", "n"), r)) for r in rows]

    def batch_items(self, batch_id: str) -> dict[str, tuple[str, str, dict]]:
        with self._lock:
            rows = self._db.execute("SELECT custom_id, key, tag, body FROM batch_items WHERE batch_id = ?", (batch_id,)).fetchall()
        return {cid: (key, tag, _unpack(body)) for cid, key, tag, body in rows}

    def in_flight_keys(self) -> set[str]:
        with self._lock:
            rows = self._db.execute(
                "SELECT i.key FROM batch_items i JOIN batches b ON b.batch_id = i.batch_id WHERE b.finished_at IS NULL"
            ).fetchall()
        return {r[0] for r in rows}

    def close_batch(self, batch_id: str, status: str, cost: float | None = None) -> None:
        with self._lock:
            self._db.execute("UPDATE batches SET status = ?, finished_at = ?, cost = ? WHERE batch_id = ?",
                             (status, utc_now(), cost, batch_id))
            self._db.commit()
