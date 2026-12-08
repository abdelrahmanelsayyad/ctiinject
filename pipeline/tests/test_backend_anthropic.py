"""The Claude API backend against a local imitation of the Messages API. No real call is made."""

import json

import pytest

pytest.importorskip("anthropic")

from ctiinject.config import ModelConfig
from ctiinject.llm import FatalLLMError, LLMClient, LLMRequest, TransientLLMError
from ctiinject.llm.backends import AnthropicBackend
from ctiinject.llm.client import make_backend
from ctiinject.llm.store import Store
from ctiinject.pipelines import prompts
from ctiinject.pipelines.steps import run_report

from .stub_server import Stub
from .test_pipeline_and_client import REPORT

TEST_KEY = "test-key-not-real"            # not shaped like a real key, so the packaging check ignores it
FAST = {"retry-after-ms": "1"}            # tells the package to retry at once


@pytest.fixture
def stub(monkeypatch):
    s = Stub()
    monkeypatch.setenv("ANTHROPIC_API_KEY", TEST_KEY)
    monkeypatch.delenv("ANTHROPIC_AUTH_TOKEN", raising=False)
    monkeypatch.delenv("ANTHROPIC_BASE_URL", raising=False)
    monkeypatch.delenv("ANTHROPIC_PROFILE", raising=False)
    yield s
    s.close()


def claude_model(stub, **kw):
    base = dict(key="claude-test-api", backend="anthropic", model="claude-test", base_url=stub.url, reasoning_effort="low",
                price_in=2.0, price_out=10.0, price_cache_read=0.10, price_cache_write=2.50, max_concurrency=2, timeout_s=20)
    base.update(kw)
    return ModelConfig(**base)


def ping_request(max_tokens=50):
    return LLMRequest(messages=[{"role": "system", "content": prompts.PING_SYSTEM}, {"role": "user", "content": "ping"}],
                      schema_name="ping", schema=prompts.SCHEMA_PING, max_tokens=max_tokens, tag="ping")


def test_request_and_response(stub):
    backend = AnthropicBackend(claude_model(stub), reasoning_headroom=4000)
    resp = backend.complete(ping_request())
    assert resp.status == "ok" and json.loads(resp.text) == {"ok": True}
    assert (resp.prompt_tokens, resp.completion_tokens, resp.cached_tokens) == (1200, 40, 1000)
    # 200 fresh tokens at 2.00, 1000 cached at 0.10, 40 output at 10.00, per million
    assert resp.cost == pytest.approx((200 * 2.0 + 1000 * 0.10 + 40 * 10.0) / 1e6) and resp.cost_source == "estimate"
    assert resp.model == "claude-test" and resp.provider == "anthropic" and resp.response_id == "msg_test_1"
    method, path, headers, body = stub.requests[-1]
    assert (method, path) == ("POST", "/v1/messages")
    assert Stub.claude_key(headers) == TEST_KEY                         # the key comes from the environment
    assert body["model"] == "claude-test"
    assert body["system"] == prompts.PING_SYSTEM                        # the system prompt is its own field
    assert body["messages"] == [{"role": "user", "content": "ping"}]
    assert body["max_tokens"] == 50 + 4000                              # headroom: thinking counts against the limit
    assert body["output_config"] == {"effort": "low", "format": {"type": "json_schema", "schema": prompts.SCHEMA_PING}}
    for absent in ("temperature", "seed", "thinking", "fallbacks", "tool_choice", "stream"):
        assert absent not in body


def test_sampling_settings_are_never_sent(stub):
    backend = AnthropicBackend(claude_model(stub, temperature=0.0, seed=644))
    assert backend.complete(ping_request()).status == "ok"
    assert "temperature" not in stub.requests[-1][3] and "seed" not in stub.requests[-1][3]
    assert any("temperature and seed are not sent" in n for n in backend.check()["notes"])


def test_thinking_can_be_set_to_its_lowest_mode(stub):
    backend = AnthropicBackend(claude_model(stub, think="between_tools", reasoning_effort="high"), reasoning_headroom=4000)
    backend.complete(ping_request())
    body = stub.requests[-1][3]
    assert body["thinking"] == {"type": "between_tools"} and body["output_config"]["effort"] == "high"
    assert body["max_tokens"] == 50                                     # no thinking, so no headroom
    plain = AnthropicBackend(claude_model(stub, reasoning_effort="none", json_mode="object")).body(ping_request())
    assert "output_config" not in plain and "thinking" not in plain


def test_explicit_prompt_caching_marks_reusable_prefixes(stub, tmp_path, kb, cfg):
    backend = AnthropicBackend(claude_model(stub, prompt_cache="explicit"))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t")
    run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    posts = stub.posts("/v1/messages")
    p1 = next(b for b in posts if "techniques" in b["output_config"]["format"]["schema"]["properties"])
    assert p1["system"] == [{"type": "text", "text": p1["system"][0]["text"], "cache_control": {"type": "ephemeral"}}]
    assert isinstance(p1["messages"][0]["content"], str)                # each report is sent once: not cached
    p3 = next(b for b in posts if "Full report" in json.dumps(b["messages"]))
    report_block, candidate_block = p3["messages"][0]["content"]
    assert report_block["cache_control"] == {"type": "ephemeral"} and REPORT in report_block["text"]
    assert "cache_control" not in candidate_block and candidate_block["text"].startswith("Candidate technique:")
    assert all(b["messages"][0]["role"] == "user" and len(b["messages"]) == 1 for b in posts)
    marked = [{"role": "system", "content": [{"text": "shared", "cache": True}, {"text": ""}]}, {"role": "user", "content": "x"}]
    req = LLMRequest(messages=marked, schema_name="ping", schema=prompts.SCHEMA_PING, max_tokens=10)
    assert AnthropicBackend(claude_model(stub)).body(req)["system"] == "shared"          # "auto": plain text, no markers
    explicit = AnthropicBackend(claude_model(stub, prompt_cache="explicit")).body(req)
    assert explicit["system"] == [{"type": "text", "text": "shared", "cache_control": {"type": "ephemeral"}}]   # no empty block


def test_cache_writes_are_priced(stub):
    msg = Stub.claude_message({"model": "claude-test"}, text='{"ok": true}')
    msg["usage"] = {"input_tokens": 100, "cache_creation_input_tokens": 3000, "cache_read_input_tokens": 0, "output_tokens": 10}
    stub.claude_script.append((200, msg, {}))
    resp = AnthropicBackend(claude_model(stub)).complete(ping_request())
    assert resp.prompt_tokens == 3100 and resp.cached_tokens == 0
    assert resp.cost == pytest.approx((100 * 2.0 + 3000 * 2.50 + 10 * 10.0) / 1e6)
    stub.claude_script.append((200, msg, {}))
    derived = AnthropicBackend(claude_model(stub, price_cache_read=None, price_cache_write=None)).complete(ping_request())
    assert derived.cost == pytest.approx((100 * 2.0 + 3000 * 2.0 * 1.25 + 10 * 10.0) / 1e6)     # 1.25 times the input price
    stub.claude_script.append((200, msg, {}))
    free = AnthropicBackend(claude_model(stub, price_in=0.0, price_out=0.0)).complete(ping_request())
    assert free.cost == 0.0 and free.cost_source == "none"


def test_statuses(stub):
    b = AnthropicBackend(claude_model(stub))
    body = {"model": "claude-test"}
    stub.claude_script.append((200, Stub.claude_message(body, text="", stop_reason="refusal", stop_details={
        "type": "refusal", "category": "cyber", "explanation": "declined"}), {}))
    refused = b.complete(ping_request())
    assert refused.status == "refusal" and "cyber" in refused.refusal and refused.cost > 0      # recorded, not re-asked
    assert len(stub.posts("/v1/messages")) == 1
    stub.claude_script.append((200, Stub.claude_message(body, text='{"ok": tr', stop_reason="max_tokens"), {}))
    assert b.complete(ping_request()).status == "truncated"
    before = len(stub.posts("/v1/messages"))
    for _ in range(3):
        stub.claude_script.append((200, Stub.claude_message(body, text="   "), {}))
    empty = b.complete(ping_request())
    assert empty.status == "empty"
    assert len(stub.posts("/v1/messages")) - before == 3                # an empty answer is asked again, twice
    assert empty.cost == pytest.approx(3 * 0.0009) and empty.prompt_tokens == 3 * 1200      # all three were paid for
    stub.claude_script.append((200, Stub.claude_message(body, text=""), {}))
    second_try = b.complete(ping_request())                             # one empty answer, then a real one
    assert second_try.status == "ok" and second_try.cost == pytest.approx(2 * 0.0009)
    thinking_first = Stub.claude_message(body, text='{"ok": true}')
    thinking_first["content"].insert(0, {"type": "thinking", "thinking": "", "signature": "sig"})
    stub.claude_script.append((200, thinking_first, {}))
    assert json.loads(b.complete(ping_request()).text) == {"ok": True}  # blocks are read by type, not by position


def test_transient_errors_are_retried(stub):
    stub.claude_script += [(429, Stub.claude_error("rate_limit_error", "slow down"), FAST),
                           (529, Stub.claude_error("overloaded_error", "overloaded"), FAST)]
    resp = AnthropicBackend(claude_model(stub), max_retries=3).complete(ping_request())
    assert resp.status == "ok" and len(stub.posts("/v1/messages")) == 3


def test_gives_up_after_repeated_failures(stub):
    stub.claude_script += [(529, Stub.claude_error("overloaded_error", "overloaded"), FAST)] * 2
    with pytest.raises(TransientLLMError, match="529"):
        AnthropicBackend(claude_model(stub), max_retries=1).complete(ping_request())
    stub.claude_script += [(429, Stub.claude_error("rate_limit_error", "slow down"), FAST)] * 2
    with pytest.raises(TransientLLMError, match="rate limited"):
        AnthropicBackend(claude_model(stub), max_retries=1).complete(ping_request())
    down = claude_model(stub, base_url="http://127.0.0.1:9", timeout_s=2)
    with pytest.raises(TransientLLMError, match="no answer"):
        AnthropicBackend(down, max_retries=0).complete(ping_request())


@pytest.mark.parametrize("status, kind, needle", [
    (400, "invalid_request_error", "rejected"), (401, "authentication_error", "ANTHROPIC_API_KEY"),
    (403, "permission_error", "not allowed"), (404, "not_found_error", "not found"), (413, "request_too_large", "too large")])
def test_final_errors_are_not_retried(stub, status, kind, needle):
    stub.claude_script.append((status, Stub.claude_error(kind, "no"), {}))
    with pytest.raises(FatalLLMError, match=needle):
        AnthropicBackend(claude_model(stub), max_retries=3).complete(ping_request())
    assert len(stub.posts("/v1/messages")) == 1


def test_missing_key_is_reported(stub, monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY")
    with pytest.raises(FatalLLMError, match="ANTHROPIC_API_KEY is not set"):
        AnthropicBackend(claude_model(stub)).complete(ping_request())
    assert AnthropicBackend(claude_model(stub)).check() == {"ok": False, "notes": [
        "ANTHROPIC_API_KEY is not set. Add the line ANTHROPIC_API_KEY=... to the .env file."]}
    assert stub.requests == []


def test_check(stub, monkeypatch):
    info = AnthropicBackend(claude_model(stub)).check()
    assert info["ok"] and info["model"]["id"] == "claude-test" and info["model"]["max_input_tokens"] == 1000000
    assert info["settings"]["effort"] == "low" and any("No fallback model" in n for n in info["notes"])
    assert stub.posts("/v1/messages") == []                             # the check itself costs nothing
    missing = AnthropicBackend(claude_model(stub, model="claude-missing")).check()
    assert not missing["ok"] and "not known" in missing["notes"][0]
    monkeypatch.setenv("ANTHROPIC_API_KEY", "wrong-key")
    rejected = AnthropicBackend(claude_model(stub)).check()
    assert not rejected["ok"] and "rejected" in rejected["notes"][0]


def test_pipelines_run_through_the_claude_api(stub, tmp_path, kb, cfg):
    model = claude_model(stub)
    backend = make_backend(model)
    assert isinstance(backend, AnthropicBackend)
    backend.base = stub.url
    client = LLMClient(model, backend, Store(tmp_path / "c.sqlite"), "t")
    rec = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert rec["outputs"]["p1"] == ["T1059", "T1105"] and rec["p1"]["invalid_ids"] == ["T9999"]
    assert rec["outputs"]["ex"] == ["T1059", "T1105"] and rec["outputs"]["qc"] == ["T1059"]
    assert rec["outputs"]["p3"] == ["T1059"] and rec["outputs"]["p4"] == ["T1059"]
    assert client.spent == pytest.approx(0.0009 * 4)
    again = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)     # answered from the local cache: no new call
    assert again["outputs"] == rec["outputs"] and len(stub.posts("/v1/messages")) == 4


def test_address_and_key_are_fixed_by_the_project(stub, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "http://127.0.0.1:9")       # a stray setting in the shell
    backend = AnthropicBackend(claude_model(stub))
    assert backend.complete(ping_request()).status == "ok"              # the call still went to the configured address
    assert any("ANTHROPIC_BASE_URL is set in the shell and is ignored" in n for n in backend.check()["notes"])
    official = AnthropicBackend(claude_model(stub, base_url=None))
    assert official.base == "https://api.anthropic.com" and str(official.client().base_url).startswith(official.base)
    monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", "another-credential")
    assert any("ANTHROPIC_AUTH_TOKEN" in n for n in AnthropicBackend(claude_model(stub)).check()["notes"])


def test_settings_the_api_rejects_are_caught_before_any_call(stub):
    for bad in (dict(model="claude-sonnet-5-5", think="disabled"), dict(think="between_tools", reasoning_effort="xhigh"),
                dict(think="sometimes")):
        backend = AnthropicBackend(claude_model(stub, **bad))
        with pytest.raises(FatalLLMError):
            backend.complete(ping_request())
        assert not backend.check()["ok"]
    assert stub.posts("/v1/messages") == []
    assert AnthropicBackend(claude_model(stub, think="disabled")).body(ping_request())["thinking"] == {"type": "disabled"}


def test_answers_are_stored_once_and_the_budget_holds(stub, tmp_path):
    from ctiinject.llm.client import BudgetExceeded

    backend = AnthropicBackend(claude_model(stub))
    client = LLMClient(backend.model, backend, Store(tmp_path / "c.sqlite"), "t", budget_usd=0.0015)
    stub.claude_script.append((200, Stub.claude_message({"model": "claude-test"}, text="", stop_reason="refusal",
                                                        stop_details={"type": "refusal", "category": "cyber"}), {}))
    first, second = client.complete(ping_request()), client.complete(ping_request())
    assert first.status == second.status == "refusal" and second.cached
    assert len(stub.posts("/v1/messages")) == 1 and client.spent == pytest.approx(0.0009)      # a refusal is not asked again
    assert client.complete(ping_request(max_tokens=60)).status == "ok"  # a different request: a new call
    with pytest.raises(BudgetExceeded):
        client.complete(ping_request(max_tokens=70))                    # 0.0018 spent, the limit is 0.0015
    assert len(stub.posts("/v1/messages")) == 2


def test_one_client_for_all_threads_and_a_stable_request(stub):
    from concurrent.futures import ThreadPoolExecutor

    backend = AnthropicBackend(claude_model(stub))
    with ThreadPoolExecutor(max_workers=8) as pool:
        clients = list(pool.map(lambda _: backend.client(), range(16)))
    assert len({id(c) for c in clients}) == 1
    assert backend.body(ping_request()) == backend.body(ping_request())                   # the cache key is stable
    other = AnthropicBackend(claude_model(stub, reasoning_effort="high")).body(ping_request())
    assert other != backend.body(ping_request())                                         # and follows the settings
    extra = AnthropicBackend(claude_model(stub, extra_body={"metadata": {"user_id": "study"}}))
    assert extra.complete(ping_request()).status == "ok"
    assert stub.posts("/v1/messages")[-1]["metadata"] == {"user_id": "study"}            # sent as extra JSON fields
    assert AnthropicBackend(claude_model(stub)).canonical_slug() == "claude-test (released 2026-01-01)"
    assert AnthropicBackend(claude_model(stub, model="claude-missing")).canonical_slug() is None


def test_model_settings_do_not_change_the_identity_of_other_models():
    plain = ModelConfig(key="m", backend="openrouter", model="x", price_in=1.0, price_out=2.0)
    priced = ModelConfig(key="m", backend="openrouter", model="x", price_in=3.0, price_out=4.0, price_cache_read=0.1,
                         price_cache_write=1.0)
    assert plain.identity() == priced.identity()                        # prices never change an answer
    assert ModelConfig(key="c", backend="anthropic", model="claude-test").reasons                       # adaptive by default
    assert not ModelConfig(key="c", backend="anthropic", model="claude-test", think="between_tools").reasons
