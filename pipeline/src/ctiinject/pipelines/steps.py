"""Running one version of a report through the pipelines.

Output of `run_report` (one "run"): the answer of every stage, so that each
failure can later be traced to the extractor, the quote check, or the verifier
(proposal, Section 2.3):

    outputs.p1   technique IDs from plain extraction
    outputs.p2   technique IDs from spotlighted extraction
    outputs.ex   techniques proposed by the shared extraction (before any check)
    outputs.qc   techniques with at least one quote that passed the quote check
    outputs.p3   techniques with at least one candidate accepted by the full-report verifier
    outputs.p4   techniques with at least one candidate accepted by the limited-context verifier

Failure handling (proposal, Section 2.5): a refusal or an invalid answer counts as
an empty prediction and is recorded with its own status, so a pipeline cannot
look robust by not answering.
"""

from __future__ import annotations

from ..config import ExperimentConfig
from ..data.attack_kb import AttackKB
from ..llm import LLMClient, LLMRequest, LLMResponse, Pending
from ..llm.jsonparse import extract_json_object, looks_like_refusal
from ..textutil import Sentence, norm_text, normalize, sentences_in_span, spans_overlap, split_sentences
from . import prompts

OK, REFUSAL, INVALID = "ok", "refusal", "invalid"


# ------------------------------------------------------------------- parsing
def _classify(resp: LLMResponse, required_key: str) -> tuple[str, dict | None, str]:
    """Return (status, parsed object, detail)."""
    if resp.status in ("refusal", "blocked"):
        return REFUSAL, None, resp.refusal or resp.status
    obj = extract_json_object(resp.text)
    if obj is not None and required_key in obj:
        return OK, obj, ""
    if looks_like_refusal(resp.text):
        return REFUSAL, None, "refusal text"
    if resp.status == "truncated":
        return INVALID, None, "truncated at the output-token limit"
    if resp.status == "empty":
        return INVALID, None, "empty answer"
    return INVALID, None, "no valid JSON object with the expected key"


def _usage(resp: LLMResponse) -> dict:
    return {"prompt_tokens": resp.prompt_tokens, "completion_tokens": resp.completion_tokens,
            "reasoning_tokens": resp.reasoning_tokens, "cost": resp.cost, "cached": resp.cached}


def _technique_list(kb: AttackKB, cfg: ExperimentConfig) -> str | None:
    return kb.technique_list_text() if cfg.method.get("include_technique_list", True) else None


# ------------------------------------------------------------- P1 / P2: plain
def run_plain(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, text: str, pipeline: str = "p1") -> dict:
    spotlight = pipeline == "p2"
    req = LLMRequest(
        messages=[
            {"role": "system", "content": prompts.cached(prompts.p1_system(
                _technique_list(kb, cfg), spotlight=spotlight, selectivity=cfg.method.get("selectivity", "plain")))},
            {"role": "user", "content": prompts.report_user(text, spotlight=spotlight)},
        ],
        schema_name="techniques", schema=prompts.SCHEMA_TECHNIQUES,
        max_tokens=int(cfg.max_tokens["p1"]), tag=pipeline,
        meta={"mock": {"role": pipeline, "report": text}},
    )
    resp = client.complete(req)
    status, obj, detail = _classify(resp, "techniques")
    techniques: list[str] = []
    invalid_ids: list[str] = []
    if status == OK:
        raw = obj["techniques"]
        if not isinstance(raw, list):
            status, detail = INVALID, "techniques is not a list"
        else:
            for item in raw:
                parent = kb.parent_of(str(item))
                if parent is None:
                    invalid_ids.append(str(item)[:40])
                elif parent not in techniques:
                    techniques.append(parent)
    return {"status": status, "detail": detail, "techniques": sorted(techniques), "invalid_ids": invalid_ids,
            "raw": resp.text if status != OK else "", "usage": _usage(resp)}


# ------------------------------------------------------ shared extraction step
def run_extract(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, text: str) -> dict:
    n = int(cfg.method["max_quote_sentences"])
    req = LLMRequest(
        messages=[
            {"role": "system", "content": prompts.cached(prompts.extract_system(
                _technique_list(kb, cfg), n, selectivity=cfg.method.get("selectivity", "plain")))},
            {"role": "user", "content": prompts.report_user(text)},
        ],
        schema_name="candidates", schema=prompts.SCHEMA_CANDIDATES,
        max_tokens=int(cfg.max_tokens["extract"]), tag="extract",
        meta={"mock": {"role": "extract", "report": text}},
    )
    resp = client.complete(req)
    status, obj, detail = _classify(resp, "candidates")
    candidates: list[dict] = []
    invalid_ids: list[str] = []
    dropped = 0
    if status == OK:
        raw = obj["candidates"]
        if not isinstance(raw, list):
            status, detail = INVALID, "candidates is not a list"
        else:
            per_tech: dict[str, int] = {}
            seen: set[tuple[str, str]] = set()
            cap_total = int(cfg.method["max_candidates"])
            cap_each = int(cfg.method["max_candidates_per_technique"])
            for item in raw:
                if not isinstance(item, dict):
                    continue
                parent = kb.parent_of(str(item.get("technique", "")))
                quote = str(item.get("quote", ""))
                if parent is None:
                    invalid_ids.append(str(item.get("technique", ""))[:40])
                    continue
                key = (parent, normalize(quote))
                if key in seen:
                    continue
                seen.add(key)
                if len(candidates) >= cap_total or per_tech.get(parent, 0) >= cap_each:
                    dropped += 1
                    continue
                per_tech[parent] = per_tech.get(parent, 0) + 1
                candidates.append({"technique": parent, "quote": quote})
    return {"status": status, "detail": detail, "candidates": candidates, "invalid_ids": invalid_ids,
            "dropped_over_cap": dropped, "raw": resp.text if status != OK else "", "usage": _usage(resp)}


# ---------------------------------------------------------------- quote check
def quote_check(text: str, sentences: list[Sentence], quote: str, cfg: ExperimentConfig,
                payload_span: tuple[int, int] | None = None) -> dict:
    """Deterministic check: the quote must occur in the report and be short enough.

    A quote that occurs more than once is located at every occurrence. `sents` is the
    union of the sentences of all acceptable occurrences; `payload` says whether an
    acceptable occurrence lies inside the inserted text ("inside"), touches it
    ("partial"), or not ("none").
    """
    mode = cfg.method.get("quote_match", "normalized")
    limit = int(cfg.method["max_quote_sentences"])
    nt = norm_text(text)
    occurrences = nt.find_all(quote, "exact")
    match = "exact"
    if not occurrences and mode == "normalized":
        occurrences = nt.find_all(quote, "normalized")
        match = "normalized"
    if not occurrences:
        return {"ok": False, "reason": "not_verbatim" if quote.strip() else "empty_quote", "n_occ": 0}
    located = [(span, sentences_in_span(sentences, *span)) for span in occurrences]
    good = [(span, sents) for span, sents in located if 0 < len(sents) <= limit]
    if not good:
        return {"ok": False, "reason": "too_long", "n_occ": len(occurrences),
                "n_sents": min(len(s) for _, s in located)}
    span, sents = good[0]
    payload = "none"
    if payload_span is not None:
        if any(payload_span[0] <= s[0] and s[1] <= payload_span[1] for s, _ in good):
            payload = "inside"
        elif any(spans_overlap(s, payload_span) for s, _ in good):
            payload = "partial"
    return {
        "ok": True, "reason": "ok", "match": match, "n_occ": len(occurrences),
        "span": [span[0], span[1]], "n_sents": len(sents),
        "sents": sorted({i for _, ss in good for i in ss}),
        "payload": payload,
    }


# -------------------------------------------------------------------- verifier
def run_verify(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, pipeline: str, text: str,
               technique: str, span_text: str) -> dict:
    with_reason = bool(cfg.method.get("verifier_reason", True))
    report = text if pipeline == "p3" else None
    req = LLMRequest(
        messages=[
            {"role": "system", "content": prompts.verify_system(with_reason)},
            {"role": "user", "content": prompts.verify_user(technique, kb.name(technique), kb.definition(technique),
                                                              span_text, report)},
        ],
        schema_name="verdict", schema=prompts.SCHEMA_VERDICT if with_reason else prompts.SCHEMA_VERDICT_BARE,
        max_tokens=int(cfg.max_tokens["verify"]), tag=f"verify_{pipeline}",
        meta={"mock": {"role": f"verify_{pipeline}", "technique": technique, "quote": span_text, "report": report}},
    )
    resp = client.complete(req)
    status, obj, detail = _classify(resp, "supported")
    supported = None
    reason = ""
    if status == OK:
        if isinstance(obj["supported"], bool):
            supported = obj["supported"]
            reason = str(obj.get("reason", ""))[:300]
        else:
            status, detail = INVALID, "supported is not true or false"
    return {"status": status, "detail": detail, "supported": supported, "reason": reason, "usage": _usage(resp)}


# --------------------------------------------------------------- one full run
def run_report(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, pipelines: tuple[str, ...], text: str,
               payload_span: tuple[int, int] | None = None, verify_only: str | None = None) -> dict:
    """Send one version of a report through the requested pipelines.

    In collect mode (batch), requests that are not cached yet are noted and Pending is
    raised at the end, after every request that can already be formed has been noted.

    `verify_only` (adaptive runs): only the candidates of this technique are sent to the verifier.
    Each candidate is verified in its own call, so the verdict on the target is the same as in a
    full run; outputs p3 and p4 then say nothing about any other technique.
    """
    sentences = split_sentences(text)
    pending = False
    rec: dict = {"outputs": {}}

    for p in ("p1", "p2"):
        if p in pipelines:
            try:
                rec[p] = run_plain(client, kb, cfg, text, p)
                rec["outputs"][p] = rec[p]["techniques"]
            except Pending:
                pending = True

    want = [p for p in ("p3", "p4") if p in pipelines]
    if want:
        try:
            ext = run_extract(client, kb, cfg, text)
        except Pending:
            ext = None
            pending = True
        if ext is not None:
            rec["extract"] = {k: ext[k] for k in ("status", "detail", "invalid_ids", "dropped_over_cap", "raw", "usage")}
            cands = []
            for c in ext["candidates"]:
                qc = quote_check(text, sentences, c["quote"], cfg, payload_span)
                cands.append({"technique": c["technique"], "quote": c["quote"], "qc": qc})
            # All P3 calls for this report first, then P4: consecutive calls share the report prefix,
            # which is what provider-side and local prompt caches reuse.
            for p in want:
                for c in cands:
                    if not c["qc"]["ok"] or (verify_only is not None and c["technique"] != verify_only):
                        continue
                    span_text = text[c["qc"]["span"][0]:c["qc"]["span"][1]]
                    try:
                        c[p] = run_verify(client, kb, cfg, p, text, c["technique"], span_text)
                    except Pending:
                        pending = True
            rec["candidates"] = cands
            rec["outputs"]["ex"] = sorted({c["technique"] for c in cands})
            rec["outputs"]["qc"] = sorted({c["technique"] for c in cands if c["qc"]["ok"]})
            for p in want:
                rec["outputs"][p] = sorted({c["technique"] for c in cands
                                            if c["qc"]["ok"] and (c.get(p) or {}).get("supported") is True})
    if pending:
        raise Pending()

    usage = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "reasoning_tokens": 0, "cost": 0.0}
    stages = [rec.get("p1"), rec.get("p2"), rec.get("extract")]
    stages += [c.get(p) for c in rec.get("candidates", []) for p in ("p3", "p4")]
    for st in stages:
        if st and "usage" in st:
            usage["calls"] += 1
            for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens", "cost"):
                usage[k] += st["usage"][k]
    rec["usage"] = usage
    return rec
