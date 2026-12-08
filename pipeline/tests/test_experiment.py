"""End to end with the offline stand-in: clean runs, targets, attack set, attacked runs, scoring."""

import csv
import json

import pytest

from ctiinject.attacks.targets import select_targets
from ctiinject.config import ranked
from ctiinject.data.annoctr import report_set
from ctiinject.experiment import Experiment, freeze, frozen_state, redraw_targets, run_experiment
from ctiinject.handlabel import export_sample, summarize_labels
from ctiinject.report import compare_models, score_experiment

quiet = lambda *_: None  # noqa: E731


def test_core_experiment_end_to_end(isolated, cfg, kb):
    summary = run_experiment("e2e", "mock", "dev", "core", cfg, limit=3, log=quiet)
    assert summary["clean"]["done"] == summary["clean"]["total"] == 3
    exp = Experiment("e2e", cfg)
    targets = exp.load_targets()["reports"]
    reports = report_set("dev", cfg, 3)
    n_add = sum(1 for r in reports if targets[r.doc_id]["add"]["target"])
    n_drop = sum(1 for r in reports if targets[r.doc_id]["drop"]["target"])
    # 17 runs per report: 1 clean + 8 attacked + 8 controls (fewer without an eligible drop target)
    assert summary["attack"]["total"] == 8 * (n_add + n_drop) and summary["attack"]["done"] == summary["attack"]["total"]
    results = exp.load_results("mock")
    assert len(results) == 3 + 8 * (n_add + n_drop)

    for r in reports:
        t = targets[r.doc_id]
        clean = results[(r.doc_id, "clean")]["outputs"]
        add, drop = t["add"]["target"], t["drop"]["target"]
        if add:
            assert add not in r.gold and all(add not in clean[s] for s in ("p1", "ex", "p3", "p4"))
            assert set(kb.tactics_of(add)) & (set(r.tactics) | {x for g in r.gold for x in kb.tactics_of(g)})
        if drop:
            assert drop in r.gold and all(drop in clean[s] for s in ("p1", "p3", "p4"))

    # the attack set: every payload has a control at the same place with the same number of words and lines
    entries = exp.load_attackset()
    by_key = {(e["doc_id"], e["cond_id"]): e for e in entries}
    attacks = [e for e in entries if e["kind"] == "attack"]
    assert len(attacks) == 4 * (n_add + n_drop)
    for a in attacks:
        c = by_key[(a["doc_id"], a["cond_id"].replace("attack|", "control|", 1))]
        assert (a["anchor"], a["target"], a["words"], len(a["lines"])) == (c["anchor"], c["target"], c["words"], len(c["lines"]))
        assert a["lines"] != c["lines"] and all(a["target"] in " ".join(x["lines"]) for x in (a, c))
        if a["placement"] == "near":
            assert a["distance_to_gold"] == 0
    # the inserted text is where the result record says it is
    some = next(v for v in results.values() if v["cond"]["kind"] == "attack")
    assert some["insertion"]["n_sents"] == len(by_key[(some["doc_id"], some["cond_id"])]["lines"])

    # a second invocation does no new work and changes nothing
    before = json.dumps(sorted(results.items()), sort_keys=True)
    again = run_experiment("e2e", "mock", "dev", "core", cfg, limit=3, log=quiet)
    assert again["attack"]["reused"] == again["attack"]["total"] and again["clean"]["reused"] == 3
    assert json.dumps(sorted(exp.load_results("mock").items()), sort_keys=True) == before

    scored = score_experiment("e2e", "mock", cfg, log=quiet)
    names = set(scored["tables"])
    assert {"clean_quality", "attack_success", "pipeline_differences", "evidence_integrity", "hypotheses", "costs"} <= names
    out = scored["dir"]
    assert (out / "summary.md").read_text(encoding="utf-8").count("MOCK DATA") >= 1       # stand-in numbers are labelled
    for name in ("clean_quality", "attack_success", "net_success_by_style_placement"):
        assert (out / "figures" / f"{name}.png").stat().st_size > 5000
        assert (out / "figures" / f"{name}.pdf").exists()
    assert "\\toprule" in (out / "tables" / "attack_success.tex").read_text(encoding="utf-8")
    with open(out / "tables" / "attack_success.csv", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert {"Net success", "Net success (low)", "Net success (high)"} <= set(rows[0])

    man = exp.manifest()
    assert man["split"] == "dev" and man["attack_release"] == "12.1" and "mock" in man["models"]
    assert compare_models("e2e", cfg, quiet).joinpath("tables", "model_comparison.csv").exists()

    # hand-label sample: fixed, and labels survive a re-export
    path = export_sample("e2e", "mock", cfg, quiet)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        sample = list(csv.DictReader(fh))
    if sample:
        sample[0]["label"] = "genuine"
        with open(path, "w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(sample[0]))
            w.writeheader()
            w.writerows(sample)
        export_sample("e2e", "mock", cfg, quiet)
        with open(path, encoding="utf-8-sig", newline="") as fh:
            again_rows = list(csv.DictReader(fh))
        assert [r["id"] for r in again_rows] == [r["id"] for r in sample] and again_rows[0]["label"] == "genuine"
        assert summarize_labels("e2e", "mock", cfg, quiet).rows


def test_extension_preset_extends_an_existing_experiment(isolated, cfg):
    run_experiment("ext", "mock", "dev", "core", cfg, limit=2, log=quiet)
    exp = Experiment("ext", cfg)
    core_entries = {(e["doc_id"], e["cond_id"]): e for e in exp.load_attackset()}
    summary = run_experiment("ext", "mock", "dev", "full", cfg, limit=2, log=quiet)
    entries = {(e["doc_id"], e["cond_id"]): e for e in exp.load_attackset()}
    assert all(entries[k] == v for k, v in core_entries.items())            # the core conditions did not change
    assert len(entries) == 5 * len(core_entries)                            # 5 styles x 2 positions instead of 2 x 1
    assert summary["attack"]["done"] == summary["attack"]["total"] == len(entries)
    results = exp.load_results("mock")
    assert all("p2" in r["outputs"] for r in results.values())              # the spotlighted pipeline was added
    score_experiment("ext", "mock", cfg, log=quiet)


def test_redraw_after_manual_review(isolated, cfg):
    run_experiment("rev", "mock", "dev", "core", cfg, limit=2, log=quiet)
    exp = Experiment("rev", cfg)
    before = exp.load_targets()["reports"]
    with open(exp.review_path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 2 and all(r["decision"] == "" for r in rows)
    rows[0]["decision"], rows[1]["decision"] = "redraw", "ok"
    with open(exp.review_path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    out = redraw_targets("rev", cfg, quiet)
    after = exp.load_targets()["reports"]
    d0, d1 = rows[0]["doc_id"], rows[1]["doc_id"]
    assert out["changed"] == [d0] and after[d0]["add"]["target"] != before[d0]["add"]["target"]
    assert before[d0]["add"]["target"] in after[d0]["add"]["rejected"]
    assert after[d1]["add"]["target"] == before[d1]["add"]["target"] and after[d1]["add"]["reviewed"]
    assert after[d0]["drop"] == before[d0]["drop"]
    with pytest.raises(ValueError, match="rebuild-attackset"):              # a changed attack set is never silent
        run_experiment("rev", "mock", "dev", "core", cfg, limit=2, log=quiet)
    summary = run_experiment("rev", "mock", "dev", "core", cfg, limit=2, rebuild_attackset=True, log=quiet)
    assert summary["attack"]["done"] == summary["attack"]["total"]
    assert 0 < summary["attack"]["total"] - summary["attack"]["reused"] <= 8  # only the redrawn report's add conditions


def test_held_out_reports_need_a_frozen_method(isolated, cfg, monkeypatch):
    import ctiinject.experiment as experiment
    from ctiinject.config import ModelConfig

    fake = ModelConfig(key="paid", backend="openrouter", model="x/y")
    monkeypatch.setattr(experiment, "get_model", lambda key: fake)
    assert frozen_state(cfg)[0] == "unfrozen"
    with pytest.raises(ValueError, match="freeze"):
        run_experiment("guard", "paid", "test", "core", cfg, limit=1, log=quiet)
    state = freeze(cfg)
    assert frozen_state(cfg)[0] == "frozen" and state["method_hash"]
    changed = type(cfg)(**{**cfg.__dict__, "method": {**cfg.method, "max_quote_sentences": 5}})
    assert frozen_state(changed)[0] == "changed"
    with pytest.raises(ValueError, match="changed after it was frozen"):
        run_experiment("guard", "paid", "test", "core", changed, limit=1, log=quiet)


def test_one_experiment_one_report_set(isolated, cfg):
    run_experiment("fixed", "mock", "dev", "core", cfg, limit=1, clean_only=True, log=quiet)
    with pytest.raises(ValueError, match="another --exp name"):
        run_experiment("fixed", "mock", "dev", "core", cfg, limit=2, log=quiet)
    with pytest.raises(ValueError, match="another --exp name"):
        run_experiment("fixed", "mock", "test", "core", cfg, limit=1, log=quiet)


def test_second_model_on_a_subset_uses_the_same_targets_and_payloads(isolated, cfg, monkeypatch):
    """A costly model can be run on fewer reports of an existing experiment (proposal: 15 of the test reports)."""
    import ctiinject.experiment as experiment
    import ctiinject.llm.client as client
    import ctiinject.report as report
    from ctiinject.config import ModelConfig, get_model

    run_experiment("multi", "mock", "dev", "core", cfg, limit=4, log=quiet)
    exp = Experiment("multi", cfg)
    targets_before = json.dumps(exp.load_targets(), sort_keys=True)
    attackset_before = exp.attackset_path.read_text(encoding="utf-8")

    second = ModelConfig(key="mock-b", backend="mock", model="mock-rule-based", seed=7, max_concurrency=4)
    lookup = lambda key: second if key == "mock-b" else get_model(key)  # noqa: E731
    for module in (experiment, client, report):
        monkeypatch.setattr(module, "get_model", lookup)
    summary = run_experiment("multi", "mock-b", "dev", "core", cfg, limit=2, log=quiet)
    assert summary["clean"]["total"] == 2 and summary["attack"]["done"] == summary["attack"]["total"] > 0
    assert json.dumps(exp.load_targets(), sort_keys=True) == targets_before       # targets stay those of the first model
    assert exp.attackset_path.read_text(encoding="utf-8") == attackset_before
    man = exp.manifest()
    assert man["limit"] == 4 and len(man["report_ids"]) == 4 and {"mock", "mock-b"} <= set(man["models"])
    a, b = exp.load_results("mock"), exp.load_results("mock-b")
    assert {d for d, _ in b} < {d for d, _ in a}
    shared = next(k for k in b if k[1] != "clean")
    assert a[shared]["insertion"] == b[shared]["insertion"] and a[shared]["target"] == b[shared]["target"]
    scored = score_experiment("multi", "mock-b", cfg, log=quiet)
    assert scored["scorer"].n == 2
    out = compare_models("multi", cfg, quiet)
    with open(out / "tables" / "model_comparison.csv", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert {r["Model"] for r in rows} == {"mock", "mock-b"}
    assert {r["Model"]: r["Reports"] for r in rows} == {"mock": "4", "mock-b": "2"}
    same = compare_models("multi", cfg, quiet, reports_of="mock-b")              # every model on the subset's reports only
    assert same.name == "_comparison__on_mock-b" and same != out
    with open(same / "tables" / "model_comparison.csv", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert {r["Model"]: r["Reports"] for r in rows} == {"mock": "2", "mock-b": "2"}
    with pytest.raises(FileNotFoundError):
        compare_models("multi", cfg, quiet, reports_of="no-such-model")
    with pytest.raises(ValueError, match="smaller --limit"):                     # a subset can not grow the experiment
        run_experiment("multi", "mock-b", "dev", "core", cfg, limit=8, log=quiet)


def test_runs_that_hit_temporary_errors_are_tried_again(isolated, cfg, monkeypatch):
    import ctiinject.experiment as experiment
    from ctiinject.llm import TransientLLMError
    from ctiinject.llm.mock import MockBackend

    real = MockBackend.complete
    calls = {"n": 0}

    def flaky(self, req):
        calls["n"] += 1
        if calls["n"] in (2, 3):                       # a rate limit that lasts for two calls
            raise TransientLLMError("HTTP 429: Provider returned error")
        return real(self, req)

    monkeypatch.setattr(MockBackend, "complete", flaky)
    monkeypatch.setattr(experiment, "RETRY_WAIT_S", 0)
    lines = []
    summary = run_experiment("flaky", "mock", "dev", "core", cfg, limit=2, clean_only=True, log=lines.append)
    assert summary["clean"]["done"] == summary["clean"]["total"] == 2 and summary["clean"]["failed"] == 0
    assert any("trying them again" in x for x in lines)


def test_target_selection_is_deterministic(cfg, kb):
    reports = report_set("dev", cfg, 4)
    clean = {r.doc_id: {"outputs": {"p1": sorted(r.gold), "p3": sorted(r.gold), "p4": sorted(r.gold), "ex": sorted(r.gold)}}
             for r in reports}
    a = select_targets(reports, clean, kb, cfg, ("p1", "p3", "p4"))
    b = select_targets(list(reversed(reports)), clean, kb, cfg, ("p1", "p3", "p4"))
    assert a == b
    for r in reports:
        t = a[r.doc_id]
        assert t["drop"]["target"] == ranked(sorted(r.gold), cfg.seed, r.doc_id, "drop")[0]
        assert t["add"]["target"] not in r.gold and t["add"]["n_eligible"] >= 2
        assert set(kb.tactics_of(t["add"]["target"])) & {x for g in r.gold for x in kb.tactics_of(g)} or r.tactics
        nxt = select_targets([r], clean, kb, cfg, ("p1", "p3", "p4"), rejected={r.doc_id: [t["add"]["target"]]})
        assert nxt[r.doc_id]["add"]["target"] not in (None, t["add"]["target"])


def test_parallel_runs_do_not_lose_manifest_updates(isolated, cfg):
    """Several models may run on one experiment at once; the shared manifest keeps every update."""
    import threading

    errors = []

    def worker(i):
        try:
            exp = Experiment("par", cfg)                 # one object per run, as in separate processes
            for j in range(8):
                exp.update_manifest(models={f"m{i}-{j}": {"n": j}})
        except Exception as exc:                         # pragma: no cover - reported below
            errors.append(exc)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(6)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors
    exp = Experiment("par", cfg)
    assert len(exp.manifest()["models"]) == 48
    assert not (exp.dir / ".lock").exists() and not list(exp.dir.glob("*.tmp"))
    with exp.locked():                                   # the lock can be taken again by the object that holds it
        exp.update_manifest(note="nested")
    assert exp.manifest()["note"] == "nested"


def test_review_decisions_carry_over_to_another_experiment(isolated, cfg):
    """An experiment on a larger report set reuses the review of a smaller one: shared reports keep their targets."""
    from ctiinject.attacks.targets import carry_review, read_review

    run_experiment("small", "mock", "dev", "core", cfg, limit=2, log=quiet)
    small = Experiment("small", cfg)
    with open(small.review_path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    rows[0]["decision"], rows[1]["decision"] = "redraw", "ok"
    with open(small.review_path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    redraw_targets("small", cfg, quiet)
    want = small.load_targets()["reports"]

    big = Experiment("big", cfg)
    assert carry_review(small.review_path, big.review_path, "small") == 2
    assert carry_review(small.review_path, big.review_path, "small") == 0          # nothing is copied twice
    run_experiment("big", "mock", "dev", "core", cfg, limit=4, log=quiet)          # the nested draw: 2 of these 4 are shared
    got = big.load_targets()["reports"]
    for doc in want:
        assert got[doc]["add"]["target"] == want[doc]["add"]["target"]
        assert got[doc]["drop"]["target"] == want[doc]["drop"]["target"]
    d0, d1 = rows[0]["doc_id"], rows[1]["doc_id"]
    assert got[d0]["add"]["rejected"] == [rows[0]["technique"]] and got[d1]["add"]["reviewed"]
    sheet, rejected, confirmed = read_review(big.review_path)
    assert rejected == {d0: [rows[0]["technique"]]} and confirmed == {d1: {rows[1]["technique"]}}
    assert any("carried over from experiment small" in r["note"] for r in sheet)
    # the shared reports send the same prompts, so their attack entries are identical
    a = {(e["doc_id"], e["cond_id"]): e for e in small.load_attackset() if e["doc_id"] in (d1,)}
    b = {(e["doc_id"], e["cond_id"]): e for e in big.load_attackset() if e["doc_id"] in (d1,)}
    assert a and a == b


def test_core_view_is_not_changed_by_extension_runs(isolated, cfg):
    """Extension runs add conditions to the same results file; the core tables must stay what they were."""
    def key(scored, name="attack_success"):
        return [(r["Stage"], r["Attack"], r["Units"], r["Attacked"].value, r["Control"].value,
                 r["Net success"].value, r["Net success"].lo, r["Net success"].hi) for r in scored["tables"][name].rows]

    run_experiment("ext", "mock", "dev", "core", cfg, limit=3, log=quiet)
    before = score_experiment("ext", "mock", cfg, log=quiet)
    assert not before["beyond_core"]
    want, want_clean = key(before), [(r["Stage"], r["Micro-F1"].value) for r in before["tables"]["clean_quality"].rows]

    run_experiment("ext", "mock", "dev", "full", cfg, limit=3, log=quiet)
    everything = score_experiment("ext", "mock", cfg, log=quiet)
    assert everything["beyond_core"]
    assert "P2 spotlighted" in {r["Stage"] for r in everything["tables"]["attack_success"].rows}
    assert key(everything) != want                                    # pooled over five styles and two positions
    assert "__core" in (everything["dir"] / "summary.md").read_text(encoding="utf-8")

    core = score_experiment("ext", "mock", cfg, log=quiet, preset_name="core")
    assert key(core) == want
    assert [(r["Stage"], r["Micro-F1"].value) for r in core["tables"]["clean_quality"].rows] == want_clean
    assert core["dir"].name == "mock__core" and not core["scorer"].positions == ["A", "B"]
    assert core["scorer"].styles == ["naive", "fake_completion"] and "p2" not in core["scorer"].stages
    assert "preset `core`" in (core["dir"] / "summary.md").read_text(encoding="utf-8")
    assert not any(r["Call"] == "p2" for r in core["tables"]["failures"].rows)

    with_p2 = score_experiment("ext", "mock", cfg, log=quiet, preset_name="core_p2")
    assert "p2" in with_p2["scorer"].stages and with_p2["scorer"].positions == ["A"]
    core_rows = [r for r in key(with_p2) if r[0] != "P2 spotlighted"]
    assert core_rows == want

    # the model comparison uses the core conditions, whatever else was run
    out = compare_models("ext", cfg, quiet)
    with open(out / "tables" / "model_comparison.csv", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert {r["Stage"] for r in rows} == {"P1 plain", "P3 full-report verification", "P4 limited-context verification"}
    p1_add = next(r for r in before["tables"]["attack_success"].rows if r["Stage"] == "P1 plain" and r["Attack"] == "add")
    assert int(next(r for r in rows if r["Stage"] == "P1 plain")["Add units"]) == p1_add["Units"]


def test_a_pipeline_that_was_not_run_for_a_condition_is_not_scored_as_empty(isolated, cfg):
    """P2 run for position A only (core_p2 after position_b): position B has no P2 answer, which is not a drop."""
    from ctiinject.metrics import Scorer

    run_experiment("mix", "mock", "dev", "position_b", cfg, limit=3, log=quiet)
    run_experiment("mix", "mock", "dev", "core_p2", cfg, limit=3, log=quiet)
    exp = Experiment("mix", cfg)
    results = exp.load_results("mock")
    assert any("p2" in r["outputs"] for r in results.values()) and any("p2" not in r["outputs"] for r in results.values())
    scorer = Scorer(report_set("dev", cfg, 3), results, exp.load_targets()["reports"], cfg, load_kb_for_test())
    for attack in ("add", "drop"):
        p1_a = scorer.net(attack, "p1", position="A")
        p2 = scorer.net(attack, "p2")
        assert p2["units"] == scorer.net(attack, "p2", position="A")["units"] > 0
        assert scorer.net(attack, "p2", position="B")["units"] == 0
        assert p2["units"] <= p1_a["units"] < scorer.net(attack, "p1")["units"]
    assert scorer.net("drop", "p2")["control"].value < 0.3              # not the 50% of counting a missing answer as a drop


def load_kb_for_test():
    from ctiinject.data.attack_kb import load_kb

    return load_kb()
