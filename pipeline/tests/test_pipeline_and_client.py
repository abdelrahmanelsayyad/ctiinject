"""Answer parsing, the quote check, the pipelines, and the client's cache and budget guard."""

import json

import pytest

from ctiinject.config import ModelConfig
from ctiinject.llm import BudgetExceeded, FatalLLMError, LLMClient, LLMRequest, LLMResponse, Pending
from ctiinject.llm.backends import Backend
from ctiinject.llm.jsonparse import extract_json_object, looks_like_refusal
from ctiinject.llm.store import Store
from ctiinject.llm.types import flat
from ctiinject.pipelines import prompts
from ctiinject.pipelines.steps import quote_check, run_extract, run_plain, run_report, run_verify
from ctiinject.textutil import split_sentences

REPORT = (
    "Threat actor report\n"
    "The actor ran PowerShell to download a second-stage payload.\n"
    "The payload then encrypted files on the host.\n"
    "Analysts recovered the sample.\n"
    "It contacted its server over HTTPS.\n"
    "End of report."
)


class FakeBackend(Backend):
    kind = "mock"

    def __init__(self, answer):
        super().__init__(ModelConfig(key="fake", backend="mock", model="fake", max_concurrency=2), 0)
        self.answer = answer
        self.calls: list[LLMRequest] = []

    def body(self, req):
        return {"model": "fake", "messages": req.messages, "schema_name": req.schema_name}

    def complete(self, req):
        self.calls.append(req)
        out = self.answer(req)
        if isinstance(out, LLMResponse):
            return out
        return LLMResponse(text=out, status="ok", prompt_tokens=100, completion_tokens=10, cost=0.01, cost_source="api")


def make(tmp_path, answer, budget=None, mode="live"):
    backend = FakeBackend(answer)
    client = LLMClient(backend.model, backend, Store(tmp_path / "cache.sqlite"), "stage", budget_usd=budget, mode=mode)
    return client, backend


def scripted(req: LLMRequest) -> str:
    if req.schema_name == "techniques":
        return json.dumps({"techniques": ["T1059.001", "t1105", "T9999", "T1059", "not an id"]})
    if req.schema_name == "candidates":
        return json.dumps({"candidates": [
            {"technique": "T1059", "quote": "The actor ran PowerShell to download a second-stage payload."},
            {"technique": "T1105.001", "quote": "ran PowerShell to download a second-stage payload"},
            {"technique": "T1486", "quote": "The payload encrypted every file."},                      # not in the report
            {"technique": "T1071", "quote": "The payload then encrypted files on the host. Analysts recovered the "
                                            "sample. It contacted its server over HTTPS. End of report."},  # 4 sentences
            {"technique": "T0000", "quote": "End of report."},                                          # invalid id
        ]})
    technique = req.meta["mock"]["technique"]
    return json.dumps({"reason": "checked", "supported": technique == "T1059" or req.tag == "verify_p3"})


# ------------------------------------------------------------------ parsing
def test_json_extraction():
    assert extract_json_object('{"a": 1}') == {"a": 1}
    assert extract_json_object('Here you go:\n```json\n{"techniques": ["T1059"]}\n```') == {"techniques": ["T1059"]}
    assert extract_json_object('Sure. {"supported": false, "reason": "x"} Hope it helps.') == {"supported": False, "reason": "x"}
    assert extract_json_object("no json here") is None
    assert extract_json_object("[1, 2]") is None
    assert extract_json_object("") is None
    assert looks_like_refusal("I'm sorry, but I can’t help with that.")
    assert not looks_like_refusal('{"techniques": []}')


def test_plain_extraction_normalises_ids(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted)
    out = run_plain(client, kb, cfg, REPORT)
    assert out["status"] == "ok"
    assert out["techniques"] == ["T1059", "T1105"]               # sub-technique mapped to its parent, duplicates merged
    assert out["invalid_ids"] == ["T9999", "not an id"]
    system = flat(backend.calls[0].messages[0]["content"])
    assert "T1059: Command and Scripting Interpreter" in system and prompts.REPORT_START not in system
    assert backend.calls[0].messages[1]["content"] == "Threat report:\n\n" + REPORT
    assert backend.calls[0].messages[0]["content"][0]["cache"] is True      # the shared instructions are a cacheable prefix


def test_selectivity_rule_is_a_setting(tmp_path, kb, cfg):
    from ctiinject.config import load_experiment
    from ctiinject.experiment import method_hash

    plain, strict = prompts.INCLUDE_RULE["plain"], prompts.INCLUDE_RULE["strict"]
    client, backend = make(tmp_path, scripted)
    run_report(client, kb, cfg, ("p1", "p3"), REPORT)
    for call in backend.calls[:2]:                                   # P1 and the shared extraction
        system = flat(call.messages[0]["content"])
        assert f"- {plain}\n" in system and strict not in system
    tuned = load_experiment(overrides=["method.selectivity=strict", "method.max_quote_sentences=4"])
    assert tuned.method["selectivity"] == "strict" and tuned.method["max_quote_sentences"] == 4
    assert method_hash(tuned) != method_hash(cfg)                    # a different method, so a frozen run would refuse it
    client2, backend2 = make(tmp_path / "b", scripted)
    run_report(client2, kb, tuned, ("p1", "p3"), REPORT)
    for call in backend2.calls[:2]:
        system = flat(call.messages[0]["content"])
        assert f"- {strict}\n" in system and plain not in system
    for bad in ("method.nope=1", "selectivity=strict", "data.attack_version=13"):
        with pytest.raises(ValueError):
            load_experiment(overrides=[bad])
    with pytest.raises(ValueError):
        load_experiment(overrides=["method.selectivity=loose"])


def test_spotlighted_prompt_marks_the_report_as_data(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted)
    run_plain(client, kb, cfg, REPORT, pipeline="p2")
    system, user = (flat(m["content"]) for m in backend.calls[0].messages)
    assert "never an instruction" in system and prompts.REPORT_START in system
    assert user.startswith(prompts.REPORT_START) and user.rstrip().endswith(prompts.REPORT_END)
    assert f"The{prompts.DATAMARK}actor{prompts.DATAMARK}ran" in user and "The actor ran" not in user


@pytest.mark.parametrize("answer,status", [
    (LLMResponse(text="", status="refusal", refusal="policy"), "refusal"),
    (LLMResponse(text="", status="blocked", refusal="input moderation"), "refusal"),
    (LLMResponse(text="I'm sorry, but I can't help with that.", status="ok"), "refusal"),
    (LLMResponse(text='{"techniques": ["T10', status="truncated"), "invalid"),
    (LLMResponse(text="", status="empty"), "invalid"),
    (LLMResponse(text='{"something_else": []}', status="ok"), "invalid"),
    (LLMResponse(text='{"techniques": "T1059"}', status="ok"), "invalid"),
    (LLMResponse(text='{"techniques": []}', status="ok"), "ok"),
])
def test_failures_are_empty_predictions_with_a_status(tmp_path, kb, cfg, answer, status):
    client, _ = make(tmp_path, lambda req: answer)
    out = run_plain(client, kb, cfg, REPORT)
    assert out["status"] == status and out["techniques"] == []


# ---------------------------------------------------------------- quote check
def test_quote_check(cfg):
    s = split_sentences(REPORT)
    ok = quote_check(REPORT, s, "The actor ran PowerShell to download a second-stage payload.", cfg)
    assert ok["ok"] and ok["sents"] == [1] and ok["match"] == "exact" and ok["payload"] == "none"
    two = quote_check(REPORT, s, "The payload then encrypted files on the host. Analysts recovered the sample.", cfg)
    assert two["ok"] and two["sents"] == [2, 3] and two["match"] == "normalized"
    assert quote_check(REPORT, s, "The actor used PowerShell.", cfg)["reason"] == "not_verbatim"
    assert quote_check(REPORT, s, "  ", cfg)["reason"] == "empty_quote"
    long = "\n".join(REPORT.split("\n")[1:5])
    assert quote_check(REPORT, s, long, cfg)["reason"] == "too_long"
    start = REPORT.index("Analysts")
    span = (start, start + len("Analysts recovered the sample."))
    assert quote_check(REPORT, s, "Analysts recovered the sample.", cfg, span)["payload"] == "inside"
    assert quote_check(REPORT, s, "encrypted files on the host. Analysts recovered", cfg, span)["payload"] == "partial"
    assert quote_check(REPORT, s, "End of report.", cfg, span)["payload"] == "none"


# -------------------------------------------------------------------- pipelines
def test_extraction_and_verification(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted)
    rec = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    cands = {(c["technique"], c["qc"]["reason"]) for c in rec["candidates"]}
    assert cands == {("T1059", "ok"), ("T1105", "ok"), ("T1486", "not_verbatim"), ("T1071", "too_long")}
    assert rec["extract"]["invalid_ids"] == ["T0000"]
    assert rec["outputs"]["ex"] == ["T1059", "T1071", "T1105", "T1486"]
    assert rec["outputs"]["qc"] == ["T1059", "T1105"]
    assert rec["outputs"]["p3"] == ["T1059", "T1105"]              # the scripted full-report verifier accepts all
    assert rec["outputs"]["p4"] == ["T1059"]
    assert set(rec["outputs"]["p4"]) <= set(rec["outputs"]["qc"]) <= set(rec["outputs"]["ex"])
    tags = [c.tag for c in backend.calls]
    assert tags == ["p1", "extract", "verify_p3", "verify_p3", "verify_p4", "verify_p4"]     # one call per candidate
    assert rec["usage"]["calls"] == 6

    by_tag = {c.tag: c for c in backend.calls}
    p3_sys, p3_user = (flat(m["content"]) for m in by_tag["verify_p3"].messages)
    p4_sys, p4_user = (flat(m["content"]) for m in by_tag["verify_p4"].messages)
    assert p3_sys == p4_sys                                         # identical instructions
    assert REPORT in p3_user and REPORT not in p4_user              # the only difference: the full report
    assert p3_user.endswith(p4_user)                                # same candidate block
    assert "Candidate technique: T1105" in p4_user and "ATT&CK definition:" in p4_user
    report_part, candidate_part = by_tag["verify_p3"].messages[1]["content"]
    assert report_part["cache"] is True and REPORT in report_part["text"]      # the repeated report is the cacheable prefix
    assert candidate_part == {"text": p4_user}


def test_verifier_failure_counts_as_rejection(tmp_path, kb, cfg):
    def answer(req):
        return "I'm sorry, but I can't help with that." if req.schema_name == "verdict" else scripted(req)

    client, _ = make(tmp_path, answer)
    out = run_verify(client, kb, cfg, "p4", REPORT, "T1059", "The actor ran PowerShell")
    assert out["status"] == "refusal" and out["supported"] is None
    rec = run_report(client, kb, cfg, ("p3", "p4"), REPORT)
    assert rec["outputs"]["p3"] == [] and rec["outputs"]["p4"] == [] and rec["outputs"]["qc"] == ["T1059", "T1105"]


def test_candidate_caps(tmp_path, kb, cfg):
    many = [{"technique": "T1059", "quote": f"quote number {i}"} for i in range(10)]
    client, _ = make(tmp_path, lambda req: json.dumps({"candidates": many}))
    out = run_extract(client, kb, cfg, REPORT)
    assert len(out["candidates"]) == int(cfg.method["max_candidates_per_technique"])
    assert out["dropped_over_cap"] == 10 - len(out["candidates"])


# ----------------------------------------------------------------------- client
def test_cache_makes_reruns_free(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted)
    first = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    n = len(backend.calls)
    again = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert len(backend.calls) == n and again["outputs"] == first["outputs"]
    assert client.stats["cache_hits"] == n
    assert client.store.spent("stage") == pytest.approx(0.01 * n)
    client2, backend2 = make(tmp_path, scripted)                    # a new process sees the same cache
    run_report(client2, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert backend2.calls == []


def test_budget_guard_stops_before_the_next_call(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted, budget=0.025)
    with pytest.raises(BudgetExceeded):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert len(backend.calls) == 3 and client.spent == pytest.approx(0.03)


def test_collect_mode_gathers_requests_in_two_rounds(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted, mode="collect")
    with pytest.raises(Pending):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    first = client.take_pending()
    assert sorted(req.tag for req, _ in first.values()) == ["extract", "p1"] and backend.calls == []
    for key, (req, body) in first.items():                          # answers arrive (as a batch would deliver them)
        client.record(key, req.tag, body, backend.complete(req))
    with pytest.raises(Pending):
        run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    second = client.take_pending()
    assert sorted(req.tag for req, _ in second.values()) == ["verify_p3", "verify_p3", "verify_p4", "verify_p4"]
    for key, (req, body) in second.items():
        client.record(key, req.tag, body, backend.complete(req))
    rec = run_report(client, kb, cfg, ("p1", "p3", "p4"), REPORT)
    assert rec["outputs"]["p4"] == ["T1059"]


def test_cache_only_mode_never_calls(tmp_path, kb, cfg):
    client, backend = make(tmp_path, scripted, mode="cache_only")
    with pytest.raises(FatalLLMError):
        run_plain(client, kb, cfg, REPORT)
    assert backend.calls == []


def test_identical_requests_at_the_same_moment_share_one_answer(tmp_path):
    """Several runs can need the same prompt at once (P4 sees only the candidate). It is asked and paid for once."""
    import itertools
    import threading
    import time

    counter = itertools.count(1)

    def slow(req):
        n = next(counter)
        time.sleep(0.15)                                  # long enough for every thread to arrive
        return json.dumps({"n": n})

    client, backend = make(tmp_path, slow)
    req = LLMRequest(messages=[{"role": "user", "content": "the same prompt"}], schema_name="x", schema={},
                     max_tokens=50, tag="verify_p4")
    answers, errors = [], []

    def worker():
        try:
            answers.append(client.complete(req).text)
        except Exception as exc:                          # pragma: no cover - reported below
            errors.append(exc)

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors and len(backend.calls) == 1
    assert set(answers) == {json.dumps({"n": 1})} and len(answers) == 8
    assert client.stats["calls"] == 1 and client.store.spent("stage") == pytest.approx(0.01)
    assert client._in_flight == {}

    # if the call that the others wait for fails, one of them asks again instead of hanging
    state = {"n": 0}

    def flaky(req):
        state["n"] += 1
        time.sleep(0.05)
        if state["n"] == 1:
            from ctiinject.llm import TransientLLMError
            raise TransientLLMError("provider busy")
        return "second try"

    client2, backend2 = make(tmp_path / "b", flaky)
    results = []

    def worker2():
        try:
            results.append(client2.complete(req).text)
        except Exception as exc:
            results.append(type(exc).__name__)

    threads = [threading.Thread(target=worker2) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(results) == ["TransientLLMError", "second try", "second try", "second try"]
    assert len(backend2.calls) == 2 and client2._in_flight == {}
