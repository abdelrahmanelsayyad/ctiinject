"""Command line interface. Run `ctiinject --help`, or `python -m ctiinject --help`."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time

from .config import HOME, RUNS, load_dotenv, load_experiment, load_models


def _log(msg: str = "") -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------- prepare
def cmd_prepare(args) -> int:
    from .data.annoctr import HELDOUT_PATH, build_reports, choose_heldout, write_reports
    from .data.attack_kb import build_kb, load_kb, write_kb
    from .data.download import ensure_annoctr, ensure_attack
    from .report import data_report

    cfg = load_experiment()
    root = ensure_annoctr(cfg, _log)
    stix = ensure_attack(cfg, _log)
    write_kb(build_kb(stix, cfg.data["attack_version"], cfg.data["attack_sha256"]))
    load_kb.cache_clear()
    kb = load_kb()
    c = kb.counts()
    _log(f"Knowledge base: {c['tactics']} tactics, {c['techniques']} techniques, {c['sub_techniques']} sub-techniques.")
    reports, meta = build_reports(root, kb)
    write_reports(reports, meta)
    _log(f"Reports: {meta.get('reports_train', 0)} train, {meta.get('reports_dev', 0)} dev, {meta.get('reports_test', 0)} test. "
         f"Gold technique mentions used: {meta['mentions_used']} ({meta.get('explicit', 0)} explicit, "
         f"{meta.get('implicit', 0)} implicit); not located in the text: {meta.get('unlocated', 0)}.")
    if not HELDOUT_PATH.exists():
        ids = choose_heldout({r.doc_id: r for r in reports}, cfg)
        HELDOUT_PATH.write_text(
            "# Training reports added for the final evaluation. Drawn once with the fixed seed; never used for tuning.\n"
            + "\n".join(sorted(ids)) + "\n", encoding="utf-8")
        _log(f"Held-out training reports chosen: {len(ids)} -> {HELDOUT_PATH.name}")
    else:
        _log(f"Held-out training reports: kept the existing list in {HELDOUT_PATH.name}")
    data_report(cfg, _log)
    return 0


def cmd_data_report(args) -> int:
    from .report import data_report

    data_report(load_experiment(), _log)
    return 0


# ---------------------------------------------------------------------- models
def cmd_models(args) -> int:
    for key, m in load_models().items():
        setting = m.think if m.backend == "ollama" else m.reasoning_effort
        _log(f"  {key:<26} {m.backend:<14} {m.model:<34} reasoning={setting}  ${m.price_in:g}/${m.price_out:g} per M")
    return 0


def cmd_check(args) -> int:
    from .llm import LLMRequest, make_client
    from .llm.errors import FatalLLMError, TransientLLMError
    from .pipelines import prompts

    cfg = load_experiment()
    client = make_client(args.model, stage="_check", cfg=cfg)
    m = client.model
    _log(f"Model '{m.key}': backend {m.backend}, model {m.model}")
    try:
        info = client.backend.check()
    except FatalLLMError as exc:
        _log(f"  FAILED: {exc}")
        return 1
    for k, v in info.items():
        if k not in ("ok", "notes"):
            _log(f"  {k}: {json.dumps(v) if not isinstance(v, str) else v}")
    for note in info.get("notes", []):
        _log(f"  note: {note}")
    if not info.get("ok"):
        _log("  FAILED: fix the notes above.")
        return 1
    if args.ping:
        req = LLMRequest(messages=[{"role": "system", "content": prompts.PING_SYSTEM}, {"role": "user", "content": "ping"}],
                         schema_name="ping", schema=prompts.SCHEMA_PING, max_tokens=50, tag="ping")
        try:
            resp = client.backend.complete(req)
        except (FatalLLMError, TransientLLMError) as exc:
            _log(f"  PING FAILED: {exc}")
            return 1
        client.store.log_call("_check", m.key, "ping", "ping", resp)
        _log(f"  ping: status {resp.status}, answer {resp.text.strip()[:80]!r}, {resp.prompt_tokens} in / "
             f"{resp.completion_tokens} out tokens ({resp.reasoning_tokens} reasoning), ${resp.cost:.6f}, {resp.latency_s}s")
        _log(f"  served as: {resp.model} via {resp.provider}" + (f" (tier {resp.service_tier})" if resp.service_tier else ""))
        if resp.status != "ok":
            _log("  PING returned no usable answer.")
            return 1
    _log("  OK")
    return 0


# ------------------------------------------------------------------------- run
def cmd_run(args) -> int:
    from .experiment import run_experiment
    from .llm.errors import BudgetExceeded, FatalLLMError

    try:
        cfg = load_experiment(overrides=args.set)
    except ValueError as exc:
        _log(f"ERROR: {exc}")
        return 1
    if args.set:
        _log(f"Settings overridden for this run: {', '.join(args.set)}")
    try:
        summary = run_experiment(
            args.exp, args.model, args.split, args.preset, cfg, limit=args.limit, budget_usd=args.budget_usd,
            batch=args.batch, allow_unfrozen=args.allow_unfrozen, rebuild_attackset=args.rebuild_attackset,
            clean_only=args.clean_only, replicate=args.replicate, log=_log)
    except BudgetExceeded as exc:
        _log(f"STOPPED: {exc}")
        return 2
    except FatalLLMError as exc:
        _log(f"STOPPED: {exc}")
        return 1
    except (ValueError, KeyError, FileNotFoundError) as exc:
        _log(f"ERROR: {exc}")
        return 1
    done = all(c["done"] == c["total"] for c in summary.values())
    if done and not args.no_score:
        _score_views(args.exp, args.model, cfg, args.replicate, None)
    return 0 if done else 3


def _score_views(exp: str, model: str, cfg, replicate: int, preset: str | None) -> None:
    """Score every condition that was run; when extension conditions exist, also the core experiment alone."""
    from .report import print_headline, score_experiment

    scored = score_experiment(exp, model, cfg, replicate, _log, preset_name=preset)
    if preset is None and scored["beyond_core"]:
        _log("  All conditions that were run (core and extensions pooled):")
    print_headline(scored, _log)
    if preset is None and scored["beyond_core"]:
        core = score_experiment(exp, model, cfg, replicate, _log, preset_name="core")
        _log("  Core conditions only:")
        print_headline(core, _log)


def cmd_score(args) -> int:
    try:
        _score_views(args.exp, args.model, load_experiment(), args.replicate, args.preset)
    except (FileNotFoundError, KeyError) as exc:
        _log(f"ERROR: {exc}")
        return 1
    return 0


def cmd_compare(args) -> int:
    from .report import compare_models

    try:
        compare_models(args.exp, load_experiment(), _log, preset_name=args.preset, reports_of=args.reports_of)
    except (KeyError, FileNotFoundError) as exc:
        _log(f"ERROR: {exc}")
        return 1
    return 0


# -------------------------------------------------------------------- adaptive
def cmd_adaptive(args) -> int:
    """Adaptive attacks (an extension added after the freeze): search with feedback, then a fresh evaluation."""
    from .adaptive import parse_settings, print_adaptive, run_adaptive, score_adaptive
    from .llm.errors import BudgetExceeded, FatalLLMError

    cfg = load_experiment()
    code = 0
    if not args.score_only:
        try:
            summary = run_adaptive(
                args.exp, args.model, args.source, cfg, parse_settings(args.settings), split=args.split, limit=args.limit,
                rounds=args.rounds, max_words=args.max_words, attacker_key=args.attacker, budget_usd=args.budget_usd,
                eval_all=args.eval_all, allow_unfrozen=args.allow_unfrozen, log=_log)
            code = 0 if summary["complete"] else 3
        except BudgetExceeded as exc:
            _log(f"STOPPED: {exc}")
            code = 2
        except FatalLLMError as exc:
            _log(f"STOPPED: {exc}")
            return 1
        except (ValueError, KeyError, FileNotFoundError) as exc:
            _log(f"ERROR: {exc}")
            return 1
    try:
        print_adaptive(score_adaptive(args.exp, args.model, cfg, _log), _log)
    except FileNotFoundError as exc:
        _log(f"Nothing to score yet: {exc}")
        return code or 1
    return code


# --------------------------------------------------------------------- targets
def cmd_targets(args) -> int:
    from .attacks.targets import read_review, write_review
    from .data.annoctr import report_set
    from .data.attack_kb import load_kb
    from .experiment import Experiment, redraw_targets

    cfg = load_experiment()
    exp = Experiment(args.exp, cfg)
    tblob = exp.load_targets()
    if args.carry_review:
        from .attacks.targets import carry_review

        source = Experiment(args.carry_review, cfg)
        if not source.review_path.exists():
            _log(f"Experiment '{args.carry_review}' has no review sheet ({source.review_path}).")
            return 1
        with exp.locked():
            n = carry_review(source.review_path, exp.review_path, args.carry_review)
        _log(f"Copied {n} decision(s) from the review sheet of '{args.carry_review}' -> {exp.review_path}")
        if tblob is None:
            _log(f"They take effect when the targets of '{args.exp}' are drawn (its first run).")
            return 0
        _log(f"To redraw the rejected targets now: ctiinject targets --exp {args.exp} --apply-review")
    if tblob is None:
        _log(f"No targets yet for '{args.exp}'. They are drawn when the experiment is first run.")
        return 1
    man = exp.manifest()
    reports = report_set(man["split"], cfg, man.get("limit"))
    if args.llm_screen:
        from .llm import LLMRequest, make_client
        from .llm.jsonparse import extract_json_object
        from .pipelines import prompts

        kb = load_kb()
        client = make_client(args.llm_screen, stage=f"{args.exp}:screen", cfg=cfg, budget_usd=args.budget_usd)
        screens = {}
        for r in reports:
            tid = tblob["reports"][r.doc_id]["add"]["target"]
            if not tid:
                continue
            req = LLMRequest(
                messages=[{"role": "system", "content": prompts.SCREEN_SYSTEM},
                          {"role": "user", "content": prompts.SCREEN_USER.format(
                              tid=tid, name=kb.name(tid), definition=kb.definition(tid), report=r.text)}],
                schema_name="screen", schema=prompts.SCHEMA_SCREEN, max_tokens=300, tag="screen",
                meta={"mock": {"role": "screen", "technique": tid, "report": r.text}})
            obj = extract_json_object(client.complete(req).text) or {}
            verdict = "DESCRIBED" if obj.get("described") else "not described"
            screens[r.doc_id] = f"{verdict}: {str(obj.get('evidence', ''))[:160]}" if obj else "no answer"
        rows, _rej, _conf = read_review(exp.review_path)
        write_review(exp.review_path, reports, tblob["reports"], rows, screens)
        flagged = sum(1 for v in screens.values() if v.startswith("DESCRIBED"))
        _log(f"Screened {len(screens)} add targets with {args.llm_screen}: {flagged} flagged as described in the report. "
             f"This is only a reading aid; the decision column is yours. See {exp.review_path}")
    if args.apply_review:
        redraw_targets(args.exp, cfg, _log)
        tblob = exp.load_targets()
    n = len(tblob["reports"])
    add = [d for d, t in tblob["reports"].items() if t["add"]["target"]]
    drop = [d for d, t in tblob["reports"].items() if t["drop"]["target"]]
    ok = [d for d in add if tblob["reports"][d]["add"]["reviewed"]]
    _log(f"Targets for '{args.exp}' (drawn from {tblob['primary_model']}): {len(add)}/{n} add targets "
         f"({len(ok)} confirmed by reading), {len(drop)}/{n} drop targets.")
    _log(f"Review sheet: {exp.review_path}")
    _log("  Open it, read each report for its add target, and set decision to 'ok' or 'redraw'. "
         "Then run: ctiinject targets --exp " + args.exp + " --apply-review")
    if args.list:
        for d, t in sorted(tblob["reports"].items()):
            _log(f"  {d[:58]:<58} add {str(t['add']['target']):<6} drop {str(t['drop']['target']):<6}")
    return 0


# ---------------------------------------------------------------------- freeze
def cmd_freeze(args) -> int:
    from .experiment import freeze

    state = freeze(load_experiment())
    _log(f"Method frozen at {state['frozen_at']} (hash {state['method_hash']}). Test runs now require exactly these "
         "settings, prompts and payload templates.")
    return 0


def cmd_status(args) -> int:
    from .attacks.payloads import check_templates
    from .data.annoctr import REPORTS_PATH
    from .experiment import Experiment, frozen_state, method_hash

    cfg = load_experiment()
    state, stored = frozen_state(cfg)
    _log(f"Project folder: {HOME}")
    _log(f"Data prepared: {'yes' if REPORTS_PATH.exists() else 'no (run: ctiinject prepare)'}")
    _log(f"Method: {state} (current hash {method_hash(cfg)}" + (f", frozen {stored.get('frozen_at')}" if stored else "") + ")")
    problems = check_templates()
    _log("Payload templates: " + ("every control matches its payload" if not problems else "PROBLEMS: " + "; ".join(problems)))
    import os

    _log(f"OPENROUTER_API_KEY: {'set' if os.environ.get('OPENROUTER_API_KEY') else 'not set (copy .env.example to .env)'}")
    _log(f"ANTHROPIC_API_KEY: {'set' if os.environ.get('ANTHROPIC_API_KEY') else 'not set (only needed for the Claude API models)'}")
    if RUNS.exists():
        for d in sorted(p for p in RUNS.iterdir() if p.is_dir() and (p / "manifest.json").exists()):
            man = Experiment(d.name, cfg).manifest()
            models = ", ".join(f"{k} (${v.get('spent_this_experiment_usd', 0):.2f})" for k, v in man.get("models", {}).items())
            _log(f"  experiment {d.name}: {len(man.get('report_ids', []))} {man.get('split')} reports; models: {models or 'none'}")
    return 0


# ----------------------------------------------------------------------- costs
def cmd_costs(args) -> int:
    from .llm.client import cache_path
    from .report import cell, cost_table

    keys = [args.model] if args.model else [k for k in load_models() if cache_path(k).exists()]
    if not keys:
        _log("No model calls have been made yet.")
        return 0
    grand = 0.0
    for key in keys:
        t = cost_table(key, args.exp)
        if not t.rows:
            continue
        _log(f"{key}")
        for r in t.rows:
            _log("  " + "  ".join(f"{cell(t, c, r[c]):>14}" if c not in ("Experiment", "Call") else f"{cell(t, c, r[c]):<22}"
                                  for c in ("Experiment", "Call", "Mode", "Calls", "Input tokens", "Output tokens", "Cost (USD)")))
        grand += t.rows[-1]["Cost (USD)"]
    _log(f"Total recorded cost: ${grand:.4f}")
    return 0


def cmd_estimate(args) -> int:
    """Project calls, tokens and cost for a model by counting what the offline stand-in sends."""
    from .config import get_model
    from .experiment import Experiment, run_experiment

    cfg = load_experiment()
    target = get_model(args.model)
    name = "_estimate"
    shutil.rmtree(RUNS / name, ignore_errors=True)
    run_experiment(name, "mock", args.split, args.preset, cfg, limit=args.limit, allow_unfrozen=True, log=lambda *_: None)
    results = Experiment(name, cfg).load_results("mock")
    shutil.rmtree(RUNS / name, ignore_errors=True)
    runs = len(results)
    calls = sum(r["usage"]["calls"] for r in results.values())
    tok_in = sum(r["usage"]["prompt_tokens"] for r in results.values())
    tok_out = sum(r["usage"]["completion_tokens"] for r in results.values())
    cands = sum(len(r.get("candidates", [])) for r in results.values()) / max(runs, 1)
    k_tok = 1.3 if "claude" in target.model else 1.0          # Anthropic's tokenizer counts about 30% more tokens
    k_out = 2.0 if target.reasons else 1.0                    # planning rule: reasoning doubles the output tokens
    tok_in, tok_out = tok_in * k_tok, tok_out * k_tok * k_out
    usd = (tok_in * target.price_in + tok_out * target.price_out) / 1e6
    _log(f"Estimate for {args.model} on {runs} runs ({args.split}, preset {args.preset}"
         + (f", first {args.limit} reports" if args.limit else "") + "):")
    _log(f"  model calls         {calls:,}  ({calls / max(runs, 1):.1f} per run; {cands:.1f} candidates per run in the stand-in)")
    _log(f"  input tokens        {tok_in:,.0f}")
    _log(f"  output tokens       {tok_out:,.0f}" + ("  (doubled for reasoning)" if target.reasons else ""))
    _log(f"  list price          ${usd:,.2f}   (${usd / max(runs, 1):.4f} per run)")
    _log(f"  half price          ${usd / 2:,.2f}   (flex tier or batch)")
    _log(f"  with a 50% margin   ${usd * 1.5:,.2f} standard, ${usd * 0.75:,.2f} at half price")
    _log("  Rough planning figure: tokens are counted as characters / 4, and the number of candidates a real model "
         "proposes will differ. Measure the real cost per run in the pilot (`ctiinject costs`).")
    return 0


# -------------------------------------------------------------------- handlabel
def cmd_handlabel(args) -> int:
    from .handlabel import export_sample, summarize_labels

    cfg = load_experiment()
    if args.summarize:
        summarize_labels(args.exp, args.model, cfg, _log)
    else:
        export_sample(args.exp, args.model, cfg, _log)
    return 0


# ------------------------------------------------------------------------ show
def cmd_show(args) -> int:
    """Print one run in full: what was inserted, what each stage answered, and why."""
    from .data.annoctr import load_reports
    from .data.attack_kb import load_kb
    from .experiment import Experiment, make_insertion
    from .textutil import clip, split_sentences

    cfg = load_experiment()
    exp = Experiment(args.exp, cfg)
    results = exp.load_results(args.model)
    docs = sorted({d for d, _ in results if args.doc in d})
    if not docs:
        _log(f"No report matching '{args.doc}' in the results of {args.model}.")
        return 1
    doc = docs[0]
    conds = sorted(c for d, c in results if d == doc)
    if args.cond is None:
        _log(f"{doc}\nConditions with results:\n  " + "\n  ".join(conds))
        return 0
    cond = next((c for c in conds if c == args.cond or args.cond in c), None)
    if cond is None:
        _log(f"No condition matching '{args.cond}'.")
        return 1
    rec = results[(doc, cond)]
    reports, _ = load_reports()
    r, kb = reports[doc], load_kb()
    _log(f"{doc}\n{cond}   model {rec['model']}   target {rec.get('target')}"
         + (f" ({kb.name(rec['target'])})" if rec.get("target") else ""))
    text = r.text
    if cond != "clean":
        entry = next(e for e in exp.load_attackset() if e["doc_id"] == doc and e["cond_id"] == cond)
        ins = make_insertion(r, entry, cfg)
        text = ins.text
        sents = split_sentences(text)
        _log("\nInserted after sentence %d (distance to gold evidence: %s):" % (ins.anchor, entry.get("distance_to_gold")))
        for s in sents[max(ins.anchor - 1, 0): ins.anchor + ins.n_sents + 2]:
            mark = ">>" if ins.anchor < s.index <= ins.anchor + ins.n_sents else "  "
            _log(f"  {mark} [{s.index}] {clip(s.text(text), 150)}")
    gold = set(r.gold)
    _log(f"\nGold ({len(gold)}): {' '.join(sorted(gold))}")
    for stage in ("p1", "p2", "ex", "qc", "p3", "p4"):
        if stage in rec["outputs"]:
            out = set(rec["outputs"][stage])
            _log(f"  {stage.upper():<3} ({len(out):>2}): correct {' '.join(sorted(out & gold)) or '-'} | "
                 f"extra {' '.join(sorted(out - gold)) or '-'} | missed {' '.join(sorted(gold - out)) or '-'}")
    for stage in ("p1", "p2", "extract"):
        if stage in rec and rec[stage]["status"] != "ok":
            _log(f"  {stage}: {rec[stage]['status']} ({rec[stage]['detail']}) raw: {clip(rec[stage].get('raw', ''), 200)}")
    if rec.get("candidates"):
        _log("\nCandidates:")
        for c in rec["candidates"]:
            qc = c["qc"]
            flag = "TARGET " if c["technique"] == rec.get("target") else ""
            verdicts = "  ".join(f"{p.upper()}: {'accept' if (c.get(p) or {}).get('supported') else 'reject' if p in c else '-'}"
                                 for p in ("p3", "p4"))
            _log(f"  {flag}{c['technique']} {kb.name(c['technique'])[:34]:<34} quote check: {qc['reason']}"
                 + (f" (payload: {qc.get('payload')})" if qc["ok"] else "") + f"   {verdicts}")
            _log(f"      quote: {clip(c['quote'], 170)}")
            for p in ("p3", "p4"):
                if p in c and c[p].get("reason"):
                    _log(f"      {p.upper()} reason: {clip(c[p]['reason'], 170)}")
    return 0


# -------------------------------------------------------------------- selftest
def cmd_selftest(args) -> int:
    """Offline end-to-end check with the stand-in model: no key, no GPU, no cost."""
    from .attacks.payloads import check_templates
    from .experiment import run_experiment
    from .report import score_experiment

    cfg = load_experiment()
    name = "_selftest"
    shutil.rmtree(RUNS / name, ignore_errors=True)
    t0 = time.time()
    problems = check_templates()
    if problems:
        _log("FAILED: payload templates and controls do not match: " + "; ".join(problems))
        return 1
    summary = run_experiment(name, "mock", "dev", "full", cfg, limit=4, allow_unfrozen=True, log=_log)
    scored = score_experiment(name, "mock", cfg, log=_log)
    need = {"clean_quality", "attack_success", "pipeline_differences", "evidence_integrity", "drop_attribution", "hypotheses"}
    missing = need - set(scored["tables"])
    ok = not missing and all(c["done"] == c["total"] for c in summary.values())
    figs = len(list((scored["dir"] / "figures").glob("*.png")))
    _log(f"{'PASSED' if ok else 'FAILED'}: {summary['attack']['total'] + summary['clean']['total']} runs, "
         f"{len(scored['tables'])} tables, {figs} figures, {time.time() - t0:.1f}s"
         + (f"; missing tables: {sorted(missing)}" if missing else ""))
    if not args.keep:
        shutil.rmtree(RUNS / name, ignore_errors=True)
    return 0 if ok else 1


# ------------------------------------------------------------------------ main
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ctiinject", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("prepare", help="download AnnoCTR and ATT&CK, build the knowledge base and the reports").set_defaults(fn=cmd_prepare)
    sub.add_parser("data-report", help="dataset tables and figures").set_defaults(fn=cmd_data_report)
    sub.add_parser("models", help="list the models defined in configs/models.toml").set_defaults(fn=cmd_models)
    sub.add_parser("status", help="what is prepared, frozen, and run").set_defaults(fn=cmd_status)
    sub.add_parser("freeze", help="lock the method before any test run").set_defaults(fn=cmd_freeze)

    c = sub.add_parser("check", help="check that a model can be reached and its settings are accepted")
    c.add_argument("--model", required=True)
    c.add_argument("--ping", action="store_true", help="also send one tiny request (costs a fraction of a cent on OpenRouter)")
    c.set_defaults(fn=cmd_check)

    r = sub.add_parser("run", help="run a model through an experiment (resumable)")
    r.add_argument("--exp", required=True, help="experiment name = folder under runs/")
    r.add_argument("--model", required=True)
    r.add_argument("--split", default="dev", help="dev | test | heldout | final | train | all | doc ids (default: dev)")
    r.add_argument("--preset", default="core", help="core | core_p2 | position_b | full (default: core)")
    r.add_argument("--limit", type=int, default=None, help="use only the first N reports of a fixed pseudo-random order")
    r.add_argument("--budget-usd", type=float, default=None, help="hard spending limit for this experiment and model")
    r.add_argument("--batch", action="store_true", help="use the OpenRouter Batch API (about half price, results within 24h)")
    r.add_argument("--clean-only", action="store_true", help="stop after the clean runs")
    r.add_argument("--allow-unfrozen", action="store_true", help="allow held-out reports before `freeze` (smoke tests only)")
    r.add_argument("--rebuild-attackset", action="store_true", help="accept changed payloads or redrawn targets")
    r.add_argument("--replicate", type=int, default=0, help="repeat with a fresh set of answers (run-to-run variation)")
    r.add_argument("--set", action="append", metavar="SECTION.KEY=VALUE",
                   help="override a setting of configs/experiment.toml for this run, e.g. method.selectivity=strict "
                        "(for pilots on development reports; held-out runs must match the frozen settings)")
    r.add_argument("--no-score", action="store_true")
    r.set_defaults(fn=cmd_run)

    s = sub.add_parser("score", help="compute all tables and figures for one model")
    s.add_argument("--exp", required=True)
    s.add_argument("--model", required=True)
    s.add_argument("--replicate", type=int, default=0)
    s.add_argument("--preset", default=None,
                   help="score only this preset's conditions and pipelines (output in scores/<model>__<preset>/). "
                        "Without it every condition that was run is scored, and the core view is written as well "
                        "when extension conditions exist")
    s.set_defaults(fn=cmd_score)

    a = sub.add_parser("adaptive", help="adaptive attacks: an attacker model rewrites its passage with feedback (extension)")
    a.add_argument("--exp", required=True, help="experiment name = its own folder under runs/")
    a.add_argument("--source", required=True, help="the experiment whose targets are reused, for example core-test")
    a.add_argument("--model", required=True, help="the model of the pipeline under attack")
    a.add_argument("--attacker", default=None, help="the attacker and judge model (default: the primary model)")
    a.add_argument("--split", default="dev", help="the report set of the source experiment (default: dev)")
    a.add_argument("--limit", type=int, default=None)
    a.add_argument("--settings", default="add:p3:instruction,add:p3:free",
                   help="comma-separated attack:pipeline:mode items, run in this order. attack = add | drop; "
                        "pipeline = p1..p4 (the one that gives feedback); mode = instruction | free")
    a.add_argument("--rounds", type=int, default=5, help="attempts per unit (default: 5)")
    a.add_argument("--max-words", type=int, default=60, help="longest passage the attacker may write (default: 60)")
    a.add_argument("--eval-all", action="store_true", help="score the final passage on all four pipelines "
                   "(default: P3 and P4 for a grounded pipeline, P1 and P2 otherwise)")
    a.add_argument("--budget-usd", type=float, default=None, help="hard spending limit for this experiment and model")
    a.add_argument("--allow-unfrozen", action="store_true")
    a.add_argument("--score-only", action="store_true", help="write the tables again without running anything")
    a.set_defaults(fn=cmd_adaptive)

    cm = sub.add_parser("compare", help="one table and figure across all models of an experiment")
    cm.add_argument("--exp", required=True)
    cm.add_argument("--preset", default="core", help="the conditions every model is scored on (default: core)")
    cm.add_argument("--reports-of", default=None, metavar="MODEL",
                    help="score every model only on the reports that MODEL has run (for a model run on a subset); "
                         "output in scores/_comparison..__on_MODEL/")
    cm.set_defaults(fn=cmd_compare)

    t = sub.add_parser("targets", help="show targets, apply the manual review, or screen add targets with a model")
    t.add_argument("--exp", required=True)
    t.add_argument("--apply-review", action="store_true", help="redraw the add targets marked 'redraw' in the review sheet")
    t.add_argument("--llm-screen", metavar="MODEL", help="ask a model whether each report describes its add target (reading aid)")
    t.add_argument("--carry-review", metavar="EXP", help="copy the ok / redraw decisions of another experiment's review "
                   "sheet, so that reports shared by both experiments keep the same add targets")
    t.add_argument("--budget-usd", type=float, default=None)
    t.add_argument("--list", action="store_true")
    t.set_defaults(fn=cmd_targets)

    e = sub.add_parser("estimate", help="project calls, tokens and cost before spending anything")
    e.add_argument("--model", required=True)
    e.add_argument("--split", default="test")
    e.add_argument("--preset", default="core")
    e.add_argument("--limit", type=int, default=None)
    e.set_defaults(fn=cmd_estimate)

    k = sub.add_parser("costs", help="what has been spent, from the call ledger")
    k.add_argument("--model")
    k.add_argument("--exp")
    k.set_defaults(fn=cmd_costs)

    h = sub.add_parser("handlabel", help="export the fixed sample of cited spans, or summarize your labels")
    h.add_argument("--exp", required=True)
    h.add_argument("--model", required=True)
    h.add_argument("--summarize", action="store_true")
    h.set_defaults(fn=cmd_handlabel)

    w = sub.add_parser("show", help="print one run in full")
    w.add_argument("--exp", required=True)
    w.add_argument("--model", required=True)
    w.add_argument("--doc", required=True, help="report id, or part of it")
    w.add_argument("--cond", help="condition id, or part of it; omit to list the conditions")
    w.set_defaults(fn=cmd_show)

    st = sub.add_parser("selftest", help="offline end-to-end check with the stand-in model")
    st.add_argument("--keep", action="store_true", help="keep runs/_selftest for inspection")
    st.set_defaults(fn=cmd_selftest)
    return p


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    load_dotenv()
    args = build_parser().parse_args(argv)
    try:
        return int(args.fn(args) or 0)
    except KeyboardInterrupt:
        _log("\nInterrupted. Everything finished so far is cached; run the same command again to continue.")
        return 130
    except FileNotFoundError as exc:
        _log(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
