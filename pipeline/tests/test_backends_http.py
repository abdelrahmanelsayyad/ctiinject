"""The real HTTP clients against a local stub: OpenRouter (sync and batch), Ollama, OpenAI-compatible."""

import json

import pytest

import ctiinject.llm.backends as backends
from ctiinject.config import ModelConfig
from ctiinject.llm import FatalLLMError, LLMClient, LLMRequest, TransientLLMError
from ctiinject.llm.backends import OllamaBackend, OpenAICompatBackend, OpenRouterBackend
from ctiinject.llm.batch import BatchRunner
from ctiinject.llm.store import Store
from ctiinject.pipelines import prompts
from ctiinject.pipelines.steps import run_report

from .stub_server import Stub
from .test_pipeline_and_client import REPORT


@pytest.fixture
def stub(monkeypatch):
    s = Stub()
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-test-not-a-real-key")
    monkeypatch.setattr(backends, "_sleep_for", lambda attempt, retry_after: 0.0)      # no waiting in tests
    yield s
    s.close()


def or_model(stub, **kw):
    base = dict(key="or-test", backend="openrouter", model="openai/gpt-test", base_url=stub.url,
                provider={"only": ["openai"], "allow_fallbacks": False}, service_tier="default",
                reasoning_effort="low", seed=644, price_in=0.1, price_out=0.5, max_concurrency=2, timeout_s=20)
    base.update(kw)
    return ModelConfig(**base)


def ping_request(max_tokens=50):
    return LLMRequest(messages=[{"role": "system", "content": prompts.PING_SYSTEM}, {"role": "user", "content": "ping"}],
                      schema_name="ping", schema=prompts.SCHEMA_PING, max_tokens=max_tokens, tag="ping")


# ------------------------------------------------------------------ OpenRouter
def test_openrouter_request_and_response(stub):
    backend = OpenRouterBackend(or_model(stub), reasoning_headroom=4000)
    resp = backend.complete(ping_request())
    assert resp.status == "ok" and json.loads(resp.text) == {"ok": True}
    assert (resp.prompt_tokens, resp.completion_tokens, resp.reasoning_tokens, resp.cached_tokens) == (1200, 40, 8, 1000)
    assert resp.cost == pytest.approx(0.00042) and resp.cost_source == "api"
    assert resp.model == "openai/gpt-test-20260101" and resp.provider == "StubProvider"
    method, path, headers, body = stub.requests[-1]
    assert (method, path) == ("POST", "/chat/completions")
    assert headers["Authorization"] == "Bearer sk-test-not-a-real-key"
    assert body["model"] == "openai/gpt-test"
    assert body["provider"] == {"only": ["openai"], "allow_fallbacks": False}       # one provider, no fallbacks
    assert body["service_tier"] == "default"
    assert body["reasoning"] == {"effort": "low", "exclude": True}
    assert body["max_tokens"] == 50 + 4000                                           # headroom because the model reasons
    assert body["seed"] == 644 and "temperature" not in body
    assert body["response_format"]["type"] == "json_schema" and body["response_format"]["json_schema"]["strict"] is True
    assert "usage" not in body and "stream" not in body


def test_openrouter_without_reasoning_has_no_headroom(stub):
    backend = OpenRouterBackend(or_model(stub, reasoning_effort="none", temperature=0.0), reasoning_headroom=4000)
    backend.complete(ping_request())
    body = stub.posts("/chat/completions")[-1]
    assert body["max_tokens"] == 50 and body["reasoning"] == {"effort": "none", "exclude": True}
    assert body["temperature"] == 0.0


def test_openrouter_retries_transient_errors(stub):
    stub.chat_script = [
        (429, {"error": {"code": 429, "message": "rate limited"}}, {"Retry-After": "1"}),
        (502, {"error": {"code": 502, "message": "provider down"}}, None),
        (200, {"choices": [{"error": {"code": 502, "message": "upstream error"}}]}, None),
    ]
    resp = OpenRouterBackend(or_model(stub)).complete(ping_request())
    assert resp.status == "ok" and len(stub.posts("/chat/completions")) == 4


def test_openrouter_gives_up_after_repeated_failures(stub):
    stub.chat_script = [(503, {"error": {"code": 503, "message": "no provider"}}, None)] * backends.MAX_ATTEMPTS
    with pytest.raises(TransientLLMError):
        OpenRouterBackend(or_model(stub)).complete(ping_request())


@pytest.mark.parametrize("status,needle", [(401, "OPENROUTER_API_KEY"), (402, "credits"), (404, "No endpoint"), (400, "rejected")])
def test_openrouter_final_errors_are_not_retried(stub, status, needle):
    stub.chat_script = [(status, {"error": {"code": status, "message": "nope"}}, None)]
    with pytest.raises(FatalLLMError, match=needle):
        OpenRouterBackend(or_model(stub)).complete(ping_request())
    assert len(stub.posts("/chat/completions")) == 1


def test_openrouter_missing_key_is_reported(stub, monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY")
    with pytest.raises(FatalLLMError, match=".env"):
        OpenRouterBackend(or_model(stub)).complete(ping_request())
    assert stub.posts("/chat/completions") == []


def test_openrouter_moderation_block_is_a_refusal_not_a_crash(stub):
    stub.chat_script = [(403, {"error": {"code": 403, "message": "flagged", "metadata": {
        "reasons": ["violence"], "flagged_input": "...", "provider_name": "OpenAI"}}}, None)]
    resp = OpenRouterBackend(or_model(stub)).complete(ping_request())
    assert resp.status == "blocked" and "violence" in resp.refusal


def test_openrouter_budget_403_is_final(stub):
    stub.chat_script = [(403, {"error": {"code": 403, "message": "Budget limit exceeded",
                                         "metadata": {"limit_source": "openrouter_key_limit"}}}, None)]
    with pytest.raises(FatalLLMError, match="budget"):
        OpenRouterBackend(or_model(stub)).complete(ping_request())


def test_openrouter_statuses(stub):
    b = OpenRouterBackend(or_model(stub))
    stub.chat_script = [(200, {"choices": [{"finish_reason": "length", "message": {"content": '{"ok": tr'}}], "usage": {}}, None)]
    assert b.complete(ping_request()).status == "truncated"
    stub.chat_script = [(200, {"choices": [{"finish_reason": "stop", "message": {"content": None, "refusal": "I cannot"}}]}, None)]
    assert b.complete(ping_request()).status == "refusal"
    stub.chat_script = [(200, {"choices": [{"finish_reason": "content_filter", "message": {"content": ""}}]}, None)]
    assert b.complete(ping_request()).status == "refusal"
    empty = (200, {"choices": [{"finish_reason": "stop", "message": {"content": ""}}]}, None)
    stub.chat_script = [empty] * (backends.EMPTY_RETRIES + 1)
    assert b.complete(ping_request()).status == "empty"              # retried as a transport problem, then recorded
    stub.chat_script = [empty]
    assert b.complete(ping_request()).status == "ok"                 # an empty completion followed by a real one
    stub.chat_script = [(200, {"choices": [{"finish_reason": "stop", "message": {"content": [
        {"type": "text", "text": '{"ok":'}, {"type": "text", "text": " true}"}]}}]}, None)]
    assert json.loads(b.complete(ping_request()).text) == {"ok": True}


def test_openrouter_cost_falls_back_to_list_price(stub):
    stub.chat_script = [(200, {"choices": [{"finish_reason": "stop", "message": {"content": "{}"}}],
                               "usage": {"prompt_tokens": 1_000_000, "completion_tokens": 100_000}}, None)]
    resp = OpenRouterBackend(or_model(stub)).complete(ping_request())
    assert resp.cost == pytest.approx(0.1 + 0.05) and resp.cost_source == "estimate"


def test_openrouter_check(stub):
    info = OpenRouterBackend(or_model(stub)).check()
    assert info["ok"] and info["key"]["limit"] == 75 and info["canonical_slug"] == "openai/gpt-test-20260101"
    bad = OpenRouterBackend(or_model(stub, reasoning_effort="minimal", temperature=0.0)).check()
    assert not bad["ok"] and any("minimal" in n for n in bad["notes"]) and any("temperature" in n for n in bad["notes"])
    assert not OpenRouterBackend(or_model(stub, model="openai/does-not-exist")).check()["ok"]


def test_explicit_prompt_caching_marks_reusable_prefixes(stub, tmp_path, kb, cfg):
    backend = OpenRouterBackend(or_model(stub, prompt_cache="explicit", reasoning_effort="none"))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t")
    run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    posts = stub.posts("/chat/completions")
    by_name = {b["response_format"]["json_schema"]["name"]: b for b in posts if "Full report" not in json.dumps(b["messages"])}
    p3 = next(b for b in posts if "Full report" in json.dumps(b["messages"]))
    assert all(b["prompt_cache_options"] == {"mode": "explicit"} for b in posts)       # OpenAI: cache only what is marked
    system = by_name["techniques"]["messages"][0]["content"]
    assert system == [{"type": "text", "text": system[0]["text"], "cache_control": {"type": "ephemeral"}}]
    assert isinstance(by_name["techniques"]["messages"][1]["content"], str)             # each report is sent once: not cached
    report_block, candidate_block = p3["messages"][1]["content"]
    assert report_block["cache_control"] == {"type": "ephemeral"} and REPORT in report_block["text"]
    assert "cache_control" not in candidate_block and candidate_block["text"].startswith("Candidate technique:")
    assert isinstance(by_name["verdict"]["messages"][1]["content"], str)                # P4: short prompt, nothing to cache


def test_prompt_cache_markers_only_where_they_apply(stub):
    marked = [{"role": "system", "content": [{"text": "shared instructions", "cache": True}]}, {"role": "user", "content": "report"}]
    req = LLMRequest(messages=marked, schema_name="ping", schema=prompts.SCHEMA_PING, max_tokens=10)
    auto = OpenRouterBackend(or_model(stub)).body(req)
    assert auto["messages"][0]["content"] == "shared instructions" and "prompt_cache_options" not in auto
    claude = OpenRouterBackend(or_model(stub, model="anthropic/claude-test", prompt_cache="explicit")).body(req)
    assert claude["messages"][0]["content"][0]["cache_control"] == {"type": "ephemeral"}
    assert "prompt_cache_options" not in claude                                         # that switch is OpenAI-only
    oss = OpenRouterBackend(or_model(stub, model="openai/gpt-oss-20b", prompt_cache="explicit")).body(req)
    assert "prompt_cache_options" not in oss
    local = OllamaBackend(ModelConfig(key="l", backend="ollama", model="gpt-oss:20b", base_url=stub.url)).body(req)
    assert local["messages"][0]["content"] == "shared instructions"                     # local servers get plain text


# ----------------------------------------------------------------------- local
def test_ollama_native_api(stub):
    m = ModelConfig(key="local", backend="ollama", model="gpt-oss:20b", base_url=stub.url, think="low", temperature=0.0,
                    seed=644, num_ctx=16384, keep_alive="30m", max_concurrency=1, timeout_s=20)
    backend = OllamaBackend(m, reasoning_headroom=4000)
    resp = backend.complete(ping_request())
    assert resp.status == "ok" and json.loads(resp.text) == {"ok": True}
    assert (resp.prompt_tokens, resp.completion_tokens, resp.cost) == (321, 17, 0.0)
    body = stub.posts("/api/chat")[-1]
    assert body["options"] == {"num_predict": 4050, "temperature": 0.0, "seed": 644, "num_ctx": 16384}
    assert body["think"] == "low" and body["stream"] is False and body["keep_alive"] == "30m"
    assert body["format"] == prompts.SCHEMA_PING                    # the JSON schema constrains the answer
    assert backend.check()["ok"]


def test_ollama_refuses_prompts_that_would_be_truncated(stub):
    m = ModelConfig(key="local", backend="ollama", model="gpt-oss:20b", base_url=stub.url, num_ctx=2048)
    req = LLMRequest(messages=[{"role": "user", "content": "x" * 30000}], schema_name="ping",
                     schema=prompts.SCHEMA_PING, max_tokens=50)
    with pytest.raises(FatalLLMError, match="num_ctx"):
        OllamaBackend(m).complete(req)
    assert stub.posts("/api/chat") == []
    # a long report that fits: the answer gets the room that is left in the window, not more
    roomy = ModelConfig(key="local", backend="ollama", model="gpt-oss:20b", base_url=stub.url, num_ctx=8192)
    long_req = LLMRequest(messages=[{"role": "user", "content": "x" * 15000}], schema_name="ping",
                          schema=prompts.SCHEMA_PING, max_tokens=6000)
    assert OllamaBackend(roomy).complete(long_req).status == "ok"
    sent = stub.posts("/api/chat")[-1]["options"]
    assert sent["num_predict"] == 8192 - (15000 // 3 + 64) and sent["num_ctx"] == 8192


def test_ollama_problems_are_explained(stub):
    missing = ModelConfig(key="local", backend="ollama", model="missing:model", base_url=stub.url)
    with pytest.raises(FatalLLMError, match="ollama pull"):
        OllamaBackend(missing).complete(ping_request())
    assert not OllamaBackend(missing).check()["ok"]
    down = ModelConfig(key="local", backend="ollama", model="gpt-oss:20b", base_url="http://127.0.0.1:9", timeout_s=2)
    with pytest.raises(FatalLLMError, match="Cannot reach"):
        OllamaBackend(down).complete(ping_request())
    assert "not reachable" in OllamaBackend(down).check()["notes"][0]


def test_openai_compatible_local_server(stub):
    m = ModelConfig(key="lms", backend="openai_compat", model="local-model", base_url=stub.url, reasoning_effort="low",
                    temperature=0.0, seed=1, json_mode="schema", max_concurrency=1, timeout_s=20)
    backend = OpenAICompatBackend(m)
    resp = backend.complete(ping_request())
    assert resp.status == "ok" and resp.cost_source == "api"
    body = stub.posts("/chat/completions")[-1]
    assert body["reasoning_effort"] == "low" and body["response_format"]["type"] == "json_schema" and "provider" not in body
    assert backend.check()["ok"] and "local-model" in backend.check()["loaded_models"]


# ------------------------------------------------------------- pipelines + batch
def test_pipelines_run_through_openrouter(stub, tmp_path, kb, cfg):
    backend = OpenRouterBackend(or_model(stub))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t")
    rec = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert rec["outputs"]["p1"] == ["T1059", "T1105"] and rec["p1"]["invalid_ids"] == ["T9999"]
    assert rec["outputs"]["ex"] == ["T1059", "T1105"] and rec["outputs"]["qc"] == ["T1059"]
    assert rec["outputs"]["p3"] == ["T1059"] and rec["outputs"]["p4"] == ["T1059"]
    assert client.spent == pytest.approx(0.00042 * 4)


def test_batch_api_round_trip(stub, tmp_path, kb, cfg):
    backend = OpenRouterBackend(or_model(stub), reasoning_headroom=0)
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t", mode="collect")
    runner = BatchRunner(client, poll_s=0.01, log=lambda *_: None)
    rounds = 0
    while True:
        try:
            rec = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
            break
        except Exception as exc:  # noqa: BLE001
            assert type(exc).__name__ == "Pending"
        pending = client.take_pending()
        assert runner.submit(pending)
        summary = runner.wait_all()
        assert summary["ingested"] == len(pending) and summary["failed_requests"] == 0
        rounds += 1
    assert rounds == 2                                               # extraction first, then verification
    assert rec["outputs"]["p4"] == ["T1059"]
    assert stub.posts("/chat/completions") == []                     # nothing went through the sync endpoint
    first = stub.posts("/batches")[0]
    assert list(first)[-1] == "requests" and first["endpoint"] == "/v1/chat/completions"
    assert first["provider"] == {"only": ["openai"], "allow_fallbacks": False}
    assert all("provider" not in r["body"] and "model" not in r["body"] for r in first["requests"])
    assert client.store.open_batches() == []
    assert client.spent == pytest.approx(0.001 * 4)                  # the billed batch totals, shared over the requests
    assert {r["via"] for r in client.store.cost_summary()} == {"batch"}


def test_batch_failures_are_left_for_the_next_round(stub, tmp_path, kb, cfg):
    backend = OpenRouterBackend(or_model(stub))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t", mode="collect")
    runner = BatchRunner(client, poll_s=0.01, log=lambda *_: None)
    with pytest.raises(Exception):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    pending = client.take_pending()
    stub.batch_fail_ids = {next(iter(pending))[:40]}
    runner.submit(pending)
    summary = runner.wait_all()
    assert summary["ingested"] == 1 and summary["failed_requests"] == 1
    with pytest.raises(Exception):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert len(client.take_pending()) >= 1                           # the failed request is asked for again


def test_batch_is_not_submitted_twice_and_respects_the_budget(stub, tmp_path, kb, cfg):
    from ctiinject.llm import BudgetExceeded

    backend = OpenRouterBackend(or_model(stub, price_in=1000.0, price_out=1000.0))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t", budget_usd=0.5, mode="collect")
    runner = BatchRunner(client, poll_s=0.01, log=lambda *_: None)
    with pytest.raises(Exception):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    pending = client.take_pending()
    with pytest.raises(BudgetExceeded):
        runner.submit(pending)
    assert stub.posts("/batches") == []
    client.budget_usd = None
    assert len(runner.submit(pending)) == 1
    assert runner.submit(pending) == []                              # already in flight: not sent again
    assert len(stub.posts("/batches")) == 1
