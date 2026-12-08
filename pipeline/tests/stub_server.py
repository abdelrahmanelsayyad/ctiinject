"""A local HTTP server that imitates the APIs the backends talk to.

It speaks just enough of OpenRouter (chat completions, key, models, batches),
Ollama (/api/chat, /api/tags, /api/version) and the OpenAI-compatible local
servers (/chat/completions, /models) to exercise the real HTTP code paths.
"""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def default_answer(body: dict) -> str:
    """A canned, schema-correct answer chosen from the request's answer schema."""
    fmt = body.get("response_format") or {}
    name = (fmt.get("json_schema") or {}).get("name")
    schema = None
    if name is None and isinstance(body.get("format"), dict):          # Ollama passes the schema as `format`
        schema = body["format"]
    elif name is None and isinstance(body.get("output_config"), dict):  # the Claude API: output_config.format.schema
        schema = (body["output_config"].get("format") or {}).get("schema")
    if isinstance(schema, dict):
        props = schema.get("properties", {})
        name = "techniques" if "techniques" in props else "candidates" if "candidates" in props else \
            "verdict" if "supported" in props else "ping"
    user = next((m["content"] for m in body.get("messages", []) if m["role"] == "user"), "")
    if isinstance(user, list):                                         # content sent as text blocks
        user = "".join(part.get("text", "") for part in user)
    if name == "techniques":
        return json.dumps({"techniques": ["T1059", "T1105.001", "T9999"]})
    if name == "candidates":
        lines = [x for x in user.split("\n") if x.strip() and not x.startswith("Threat report")]
        return json.dumps({"candidates": [{"technique": "T1059", "quote": lines[0] if lines else "x"},
                                          {"technique": "T1105", "quote": "this sentence is not in the report"}]})
    if name == "verdict":
        return json.dumps({"reason": "The span shows the behavior.", "supported": True})
    return json.dumps({"ok": True})


class Stub:
    def __init__(self):
        self.requests: list[tuple[str, str, dict, dict]] = []     # (method, path, headers, body)
        self.chat_script: list = []          # queued (status, json, headers) replies, used before the default
        self.batches: dict[str, dict] = {}
        self.batch_polls: dict[str, int] = {}
        self.batch_fail_ids: set[str] = set()
        self.batch_submit_script: list = []
        self.claude_script: list = []        # queued (status, json, headers) replies for the Claude API imitation
        self.lock = threading.Lock()
        stub = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):          # keep test output quiet
                pass

            def _send(self, status: int, obj, headers: dict | None = None):
                data = json.dumps(obj).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(data)

            def _body(self) -> dict:
                n = int(self.headers.get("Content-Length") or 0)
                return json.loads(self.rfile.read(n).decode("utf-8")) if n else {}

            def do_GET(self):
                with stub.lock:
                    stub.requests.append(("GET", self.path, dict(self.headers), {}))
                if self.path == "/key":
                    return self._send(200, {"data": {"label": "test", "usage": 1.5, "limit": 75, "limit_remaining": 73.5}})
                if self.path == "/models":
                    return self._send(200, {"data": [{
                        "id": "openai/gpt-test", "canonical_slug": "openai/gpt-test-20260101",
                        "pricing": {"prompt": "0.0000001", "completion": "0.0000005"},
                        "supported_parameters": ["max_tokens", "reasoning", "response_format", "seed", "structured_outputs"],
                        "reasoning": {"mandatory": False, "supported_efforts": ["high", "medium", "low", "none"]},
                    }, {"id": "local-model"}]})
                if self.path == "/api/version":
                    return self._send(200, {"version": "0.99.0"})
                if self.path == "/api/tags":
                    return self._send(200, {"models": [{"name": "gpt-oss:20b"}]})
                if self.path.startswith("/v1/models/"):                 # the Claude API: one model's details
                    if stub.claude_key(self.headers) == "wrong-key":
                        return self._send(401, stub.claude_error("authentication_error", "invalid API key"))
                    mid = self.path.split("/")[-1]
                    if mid != "claude-test":
                        return self._send(404, stub.claude_error("not_found_error", f"model: {mid}"))
                    return self._send(200, {"id": mid, "type": "model", "display_name": "Claude Test",
                                            "created_at": "2026-01-01T00:00:00Z", "max_input_tokens": 1000000,
                                            "max_tokens": 128000})
                if self.path.startswith("/batches/"):
                    bid = self.path.split("/")[-1]
                    b = stub.batches.get(bid)
                    if b is None:
                        return self._send(404, {"error": {"code": 404, "message": "no such batch"}})
                    with stub.lock:
                        stub.batch_polls[bid] = stub.batch_polls.get(bid, 0) + 1
                        polls = stub.batch_polls[bid]
                    total = len(b["requests"])
                    if polls < 2:
                        return self._send(200, {"id": bid, "status": "in_progress", "results": None,
                                                "request_counts": {"total": total, "completed": 0, "failed": 0}})
                    results = []
                    for req in b["requests"]:
                        if req["custom_id"] in stub.batch_fail_ids:
                            results.append({"custom_id": req["custom_id"], "response": None,
                                            "error": {"type": "server_error", "message": "boom"}})
                            continue
                        full = dict(req["body"], model=b["model"])
                        results.append({"custom_id": req["custom_id"], "error": None, "response": {
                            "status_code": 200, "body": stub.completion(full, cost=None)}})
                    return self._send(200, {"id": bid, "status": "completed", "provider": "Stub", "results": results,
                                            "usage": {"cost": 0.001 * total},
                                            "request_counts": {"total": total, "completed": total, "failed": 0}})
                return self._send(404, {"error": {"code": 404, "message": "not found"}})

            def do_POST(self):
                body = self._body()
                with stub.lock:
                    stub.requests.append(("POST", self.path, dict(self.headers), body))
                if self.path == "/batches":
                    with stub.lock:
                        scripted = stub.batch_submit_script.pop(0) if stub.batch_submit_script else None
                    if scripted:
                        return self._send(*scripted)
                    keys = list(body)
                    if keys.index("requests") != len(keys) - 1:
                        return self._send(400, {"error": {"code": 400, "message": "requests must come last"}})
                    bid = f"batch_{len(stub.batches) + 1}"
                    stub.batches[bid] = body
                    return self._send(202, {"id": bid, "status": "validating", "provider": "Stub"})
                if self.path == "/chat/completions":
                    with stub.lock:
                        scripted = stub.chat_script.pop(0) if stub.chat_script else None
                    if scripted:
                        return self._send(*scripted)
                    if not self.headers.get("Authorization", "").startswith("Bearer "):
                        return self._send(401, {"error": {"code": 401, "message": "No auth credentials found"}})
                    return self._send(200, stub.completion(body))
                if self.path == "/v1/messages":                         # the Claude API
                    with stub.lock:
                        scripted = stub.claude_script.pop(0) if stub.claude_script else None
                    if scripted:
                        return self._send(*scripted)
                    if not stub.claude_key(self.headers):
                        return self._send(401, stub.claude_error("authentication_error", "an API key is required"))
                    return self._send(200, stub.claude_message(body))
                if self.path == "/api/chat":
                    if body.get("model") == "missing:model":
                        return self._send(404, {"error": "model 'missing:model' not found"})
                    return self._send(200, {
                        "model": body["model"], "message": {"role": "assistant", "content": default_answer(body)},
                        "done": True, "done_reason": "stop", "prompt_eval_count": 321, "eval_count": 17})
                return self._send(404, {"error": {"code": 404, "message": "not found"}})

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    @staticmethod
    def completion(body: dict, cost: float | None = 0.00042, text: str | None = None) -> dict:
        usage = {"prompt_tokens": 1200, "completion_tokens": 40, "total_tokens": 1240,
                 "prompt_tokens_details": {"cached_tokens": 1000}, "completion_tokens_details": {"reasoning_tokens": 8}}
        if cost is not None:
            usage["cost"] = cost
        return {"id": "gen-1", "model": body.get("model", "") + "-20260101", "provider": "StubProvider",
                "choices": [{"finish_reason": "stop",
                             "message": {"role": "assistant", "content": default_answer(body) if text is None else text}}],
                "usage": usage}

    @staticmethod
    def claude_message(body: dict, text: str | None = None, stop_reason: str = "end_turn", **extra) -> dict:
        """A Messages API answer: 200 fresh input tokens, 1000 read from the prompt cache, 40 output tokens."""
        return {"id": "msg_test_1", "type": "message", "role": "assistant", "model": body.get("model", ""),
                "content": [{"type": "text", "text": default_answer(body) if text is None else text}],
                "stop_reason": stop_reason, "stop_sequence": None,
                "usage": {"input_tokens": 200, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 1000,
                          "output_tokens": 40}, **extra}

    @staticmethod
    def claude_key(headers) -> str:
        """The API key of a request: the package sends it as a bearer token (older versions: x-api-key)."""
        bearer = headers.get("Authorization", "")
        return bearer[len("Bearer "):] if bearer.startswith("Bearer ") else (headers.get("x-api-key") or "")

    @staticmethod
    def claude_error(kind: str, message: str) -> dict:
        return {"type": "error", "error": {"type": kind, "message": message}}

    def posts(self, path: str) -> list[dict]:
        return [b for m, p, _h, b in self.requests if m == "POST" and p == path]

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()
