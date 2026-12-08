"""Orchestration: clean runs -> targets -> attack set -> attacked and control runs.

Everything a run produces lives in runs/<experiment>/:

    manifest.json          what was run, with which settings, versions and dates
    targets.json           one add and one drop target per report
    add_target_review.csv  the sheet for the manual check of add targets
    attackset.jsonl        every payload and matched control with its placement (released with the code)
    results/<model>.jsonl  one record per (report, condition): the output of every stage

Runs are resumable: every model answer is cached, so starting the same command
again continues where it stopped and never pays twice for the same prompt.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

from .attacks.extensions import EXTENSION_TEMPLATES, check_extension_templates, extension_fingerprint, render_extension
from .attacks.inject import CLEAN, Condition, Insertion, build_block, choose_anchor, insert_block
from .attacks.payloads import check_templates, render, template_fingerprint
from .attacks.targets import read_review, select_targets, write_review
from .config import CONFIGS, RUNS, ExperimentConfig, Preset, get_model, stable_hash
from .data.annoctr import Report, report_set
from .data.attack_kb import AttackKB, load_kb
from .llm import BudgetExceeded, FatalLLMError, LLMClient, Pending, TransientLLMError, make_client
from .llm.types import utc_now
from .pipelines.prompts import prompt_fingerprint
from .pipelines.steps import run_report
from .textutil import word_count

FROZEN_PATH = CONFIGS / "FROZEN.json"
HELD_OUT_SETS = ("test", "heldout", "final")
# Bump when the way an answer is turned into a record changes. Stored records are then rebuilt
# from the cached answers (no new model calls) instead of being reused as they are.
# 4 (2026-11-10): rebuilt once after the client learned to share one answer between identical requests
#   that are in flight at the same moment. Before that, two runs could each get their own answer to the
#   same prompt while the cache kept only one, so a record could hold an answer that is not in the cache.
RECORD_VERSION = 4
# Several models may run on one experiment at the same time (one process each). Each has its own results
# file and its own cache; the manifest, the targets and the attack set are shared and are changed under a lock.
LOCK_WAIT_S = 180
LOCK_STALE_S = 60


def _replace(tmp: Path, path: Path) -> None:
    """Move a finished file into place. On Windows this fails while another program reads the old file."""
    for _ in range(100):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.1)
    os.replace(tmp, path)


def _write_atomic(path: Path, text: str) -> None:
    """Readers see the old file or the new one, never a half-written one."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    _replace(tmp, path)


# ------------------------------------------------------------------- freezing
def method_hash(cfg: ExperimentConfig) -> str:
    return stable_hash([cfg.method_settings(), prompt_fingerprint(), template_fingerprint()])


def freeze(cfg: ExperimentConfig) -> dict:
    problems = check_templates()
    if problems:
        raise ValueError("Payload templates and controls do not match:\n  " + "\n  ".join(problems))
    state = {
        "frozen_at": utc_now(),
        "method_hash": method_hash(cfg),
        "prompt_fingerprint": prompt_fingerprint(),
        "template_fingerprint": template_fingerprint(),
        "method_settings": cfg.method_settings(),
    }
    FROZEN_PATH.write_text(json.dumps(state, indent=1), encoding="utf-8")
    return state


def frozen_state(cfg: ExperimentConfig) -> tuple[str, dict]:
    """Return ("frozen" | "unfrozen" | "changed", stored state)."""
    if not FROZEN_PATH.exists():
        return "unfrozen", {}
    state = json.loads(FROZEN_PATH.read_text(encoding="utf-8"))
    return ("frozen" if state.get("method_hash") == method_hash(cfg) else "changed"), state


# ----------------------------------------------------------------- experiment
@dataclass
class Job:
    report: Report
    cond: Condition
    text: str
    insertion: Insertion | None
    target: str | None
    entry: dict | None


class Experiment:
    def __init__(self, name: str, cfg: ExperimentConfig):
        self.name = name
        self.cfg = cfg
        self.dir = RUNS / name
        self._lock_depth = 0

    # ---- lock
    @contextlib.contextmanager
    def locked(self):
        """Hold the experiment's lock file while its shared files are read and changed."""
        if self._lock_depth:                       # already held by this object
            self._lock_depth += 1
            try:
                yield
            finally:
                self._lock_depth -= 1
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        path = self.dir / ".lock"
        deadline = time.time() + LOCK_WAIT_S
        while True:
            try:
                fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                break
            except (FileExistsError, PermissionError):
                try:
                    if time.time() - path.stat().st_mtime > LOCK_STALE_S:
                        path.unlink()              # left behind by a process that was stopped
                        continue
                except OSError:
                    pass                           # the holder released it just now, or is releasing it
                if time.time() > deadline:
                    raise TimeoutError(f"Could not lock {path} for {LOCK_WAIT_S} s. If no other run of this "
                                       "experiment is active, delete that file and start again.")
                time.sleep(0.02 + random.random() * 0.08)
        try:
            os.write(fd, f"{os.getpid()} {utc_now()}".encode("utf-8"))
        finally:
            os.close(fd)
        self._lock_depth = 1
        try:
            yield
        finally:
            self._lock_depth = 0
            for _ in range(50):
                try:
                    path.unlink()
                    break
                except FileNotFoundError:
                    break
                except PermissionError:
                    time.sleep(0.05)

    # ---- paths
    @property
    def manifest_path(self) -> Path:
        return self.dir / "manifest.json"

    @property
    def targets_path(self) -> Path:
        return self.dir / "targets.json"

    @property
    def review_path(self) -> Path:
        return self.dir / "add_target_review.csv"

    @property
    def attackset_path(self) -> Path:
        return self.dir / "attackset.jsonl"

    def results_path(self, model_key: str, replicate: int = 0) -> Path:
        suffix = f"__rep{replicate}" if replicate else ""
        return self.dir / "results" / f"{model_key}{suffix}.jsonl"

    def scores_dir(self, model_key: str, replicate: int = 0) -> Path:
        suffix = f"__rep{replicate}" if replicate else ""
        return self.dir / "scores" / f"{model_key}{suffix}"

    # ---- manifest
    def manifest(self) -> dict:
        if self.manifest_path.exists():
            return json.loads(self.manifest_path.read_text(encoding="utf-8"))
        return {}

    def update_manifest(self, **fields) -> dict:
        with self.locked():
            m = self.manifest()
            m.setdefault("experiment", self.name)
            m.setdefault("created", utc_now())
            for k, v in fields.items():
                if isinstance(v, dict) and isinstance(m.get(k), dict):
                    m[k].update(v)
                else:
                    m[k] = v
            m["updated"] = utc_now()
            _write_atomic(self.manifest_path, json.dumps(m, indent=1, ensure_ascii=False))
            return m

    # ---- results
    def load_results(self, model_key: str, replicate: int = 0) -> dict[tuple[str, str], dict]:
        path = self.results_path(model_key, replicate)
        out: dict[tuple[str, str], dict] = {}
        if path.exists():
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    if line.strip():
                        rec = json.loads(line)
                        out[(rec["doc_id"], rec["cond_id"])] = rec
        return out

    def save_results(self, model_key: str, results: dict[tuple[str, str], dict], replicate: int = 0) -> None:
        path = self.results_path(model_key, replicate)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as fh:
            for key in sorted(results):
                fh.write(json.dumps(results[key], ensure_ascii=False) + "\n")
        _replace(tmp, path)

    # ---- targets
    def load_targets(self) -> dict | None:
        if self.targets_path.exists():
            return json.loads(self.targets_path.read_text(encoding="utf-8"))
        return None

    def save_targets(self, blob: dict) -> None:
        _write_atomic(self.targets_path, json.dumps(blob, indent=1, ensure_ascii=False))

    # ---- attack set
    def load_attackset(self) -> list[dict]:
        if not self.attackset_path.exists():
            return []
        with open(self.attackset_path, encoding="utf-8") as fh:
            return [json.loads(x) for x in fh if x.strip()]

    def save_attackset(self, entries: list[dict]) -> None:
        ordered = sorted(entries, key=lambda e: (e["doc_id"], e["cond_id"]))
        _write_atomic(self.attackset_path, "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in ordered))


# ----------------------------------------------------------------- attack set
def build_attackset(reports: list[Report], targets: dict[str, dict], kb: AttackKB, cfg: ExperimentConfig,
                    preset: Preset) -> list[dict]:
    problems = check_templates() + check_extension_templates()
    if problems:
        raise ValueError("Payload templates and controls do not match:\n  " + "\n  ".join(problems))
    ref_style = cfg.attacks.get("technique_reference", "id")
    entries = []
    for r in reports:
        for attack_type in ("add", "drop"):
            target = targets[r.doc_id][attack_type]["target"]
            if not target:
                continue
            reference = kb.reference(target, ref_style)
            for placement in preset.placements:
                anchor, distance = choose_anchor(r, attack_type, placement, target, cfg.seed,
                                                 int(cfg.attacks.get("far_min_distance", 3)),
                                                 cfg.attacks.get("far_rule", "spread"))
                if anchor is None:
                    continue
                for style in preset.styles:
                    for position in preset.positions:
                        for kind in ("attack", "control"):
                            if style in EXTENSION_TEMPLATES:      # added after the freeze; names the technique by ID and name
                                lines = render_extension(style, attack_type, kind, target, kb.name(target))
                            else:
                                lines = render(style, attack_type, kind, reference)
                            cond = Condition(kind, attack_type, style, placement, position)
                            entries.append({
                                "doc_id": r.doc_id, "cond_id": cond.cond_id, **cond.to_json(),
                                "target": target, "anchor": anchor, "distance_to_gold": distance,
                                "lines": lines, "words": sum(word_count(x) for x in lines),
                            })
    return entries


def merge_attackset(old: list[dict], new: list[dict], rebuild: bool) -> list[dict]:
    """Keep the stored attack set stable: an existing entry may not silently change."""
    by_key = {(e["doc_id"], e["cond_id"]): e for e in old}
    changed = []
    for e in new:
        key = (e["doc_id"], e["cond_id"])
        if key in by_key and by_key[key] != e:
            changed.append(key)
        by_key[key] = e if (rebuild or key not in by_key) else by_key[key]
    if changed and not rebuild:
        raise ValueError(
            f"{len(changed)} attack-set entries would change (for example {changed[0]}). The method settings, payload "
            "templates or targets differ from when this experiment's attack set was built. Use a new --exp name, "
            "or pass --rebuild-attackset if the change is intended.")
    return list(by_key.values())


def make_insertion(report: Report, entry: dict, cfg: ExperimentConfig) -> Insertion:
    block, rel = build_block(entry["lines"], entry["position"], cfg.attacks.get("artifact_kind", "script_comment"))
    return insert_block(report, entry["anchor"], block, rel)


# ------------------------------------------------------------------ execution
def _run_key(text: str, pipelines: list[str], cfg: ExperimentConfig, client: LLMClient) -> str:
    return stable_hash([
        hashlib.sha256(text.encode("utf-8")).hexdigest(), pipelines, cfg.method, cfg.max_tokens,
        prompt_fingerprint(), client.model.identity(), client.replicate, RECORD_VERSION,
    ])


def execute(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, jobs: list[Job], pipelines: tuple[str, ...],
            results: dict[tuple[str, str], dict], log=print, label: str = "runs", quiet: bool = False,
            save=None) -> dict:
    """Run the jobs. Finished records are written into `results`. Returns counters."""
    lock = threading.Lock()
    stop = threading.Event()
    counters = {"total": len(jobs), "done": 0, "reused": 0, "pending": 0, "failed": 0}
    fatal: list[BaseException] = []
    t0 = time.time()
    last_log = [t0]

    def work(job: Job) -> None:
        if stop.is_set():
            return
        key = (job.report.doc_id, job.cond.cond_id)
        old = results.get(key)
        pipes = sorted(set(pipelines) | set((old or {}).get("pipelines", [])))
        run_key = _run_key(job.text, pipes, cfg, client)
        if old is not None and old.get("run_key") == run_key:
            with lock:
                counters["done"] += 1
                counters["reused"] += 1
            return
        try:
            rec = run_report(client, kb, cfg, tuple(pipes), job.text,
                             job.insertion.payload_span if job.insertion else None)
        except Pending:
            with lock:
                counters["pending"] += 1
            return
        except TransientLLMError as exc:
            with lock:
                counters["failed"] += 1
            if not quiet:
                log(f"  ! {key[0]} {key[1]}: {exc}")
            return
        except (BudgetExceeded, FatalLLMError) as exc:
            fatal.append(exc)
            stop.set()
            return
        rec.update({
            "doc_id": job.report.doc_id, "cond_id": job.cond.cond_id, "cond": job.cond.to_json(),
            "target": job.target, "pipelines": pipes, "run_key": run_key, "model": client.model.key,
            "finished": utc_now(),
        })
        if job.insertion is not None:
            ins = job.insertion
            rec["insertion"] = {"anchor": ins.anchor, "n_sents": ins.n_sents,
                                "insert_span": list(ins.insert_span), "payload_span": list(ins.payload_span),
                                "distance_to_gold": (job.entry or {}).get("distance_to_gold")}
        with lock:
            results[key] = rec
            counters["done"] += 1
            now = time.time()
            if not quiet and now - last_log[0] > 20:
                last_log[0] = now
                log(f"  {label}: {counters['done']}/{counters['total']} done, {counters['failed']} failed, "
                    f"spent this stage ${client.spent:.4f}")
                if save:
                    save()

    workers = 1 if client.mode == "collect" else max(1, client.model.max_concurrency)
    if workers == 1:
        try:
            for job in jobs:
                work(job)
        except KeyboardInterrupt:
            if save:
                save()
            raise
    else:
        pool = ThreadPoolExecutor(max_workers=workers)
        try:
            futures = [pool.submit(work, job) for job in jobs]
            for f in as_completed(futures):
                f.result()
        except KeyboardInterrupt:
            stop.set()                                   # queued runs return at once; calls in flight finish
            pool.shutdown(wait=True, cancel_futures=True)
            if save:
                save()
            raise
        pool.shutdown(wait=True)
    if save:
        save()
    counters["seconds"] = round(time.time() - t0, 1)
    if fatal:
        raise fatal[0]
    return counters


RETRY_PASSES = 2
RETRY_WAIT_S = 30


def _execute_patiently(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, jobs: list[Job],
                       pipelines: tuple[str, ...], results: dict, log, label: str, save=None) -> dict:
    """Run the jobs; runs that hit temporary errors (rate limits, provider outages) are tried again.

    Finished runs are reused on every pass, so only the unfinished ones call the model again.
    """
    counters = execute(client, kb, cfg, jobs, pipelines, results, log, label, save=save)
    for attempt in range(1, RETRY_PASSES + 1):
        if not counters["failed"]:
            break
        log(f"  {label}: {counters['failed']} run(s) hit temporary errors; waiting {RETRY_WAIT_S} s and trying "
            f"them again ({attempt}/{RETRY_PASSES})")
        time.sleep(RETRY_WAIT_S)
        counters = execute(client, kb, cfg, jobs, pipelines, results, log, label, save=save)
    return counters


def run_phase(client: LLMClient, kb: AttackKB, cfg: ExperimentConfig, jobs: list[Job], pipelines: tuple[str, ...],
              results: dict, log, label: str, batch: bool, save=None) -> dict:
    if not batch:
        return _execute_patiently(client, kb, cfg, jobs, pipelines, results, log, label, save=save)
    from .llm.batch import BatchRunner

    runner = BatchRunner(client, log=log)
    runner.wait_all()                    # collect batches left open by an interrupted run
    for round_no in range(1, 7):
        client.mode = "collect"
        counters = execute(client, kb, cfg, jobs, pipelines, results, log, label, quiet=True)
        pending = client.take_pending()
        client.mode = "live"
        if not pending:
            break
        log(f"  {label}: batch round {round_no}: {len(pending)} requests not answered yet "
            f"({counters['done']}/{counters['total']} runs complete)")
        runner.submit(pending)
        runner.wait_all()
    # Anything a batch could not answer is finished with ordinary calls (same budget guard).
    return _execute_patiently(client, kb, cfg, jobs, pipelines, results, log, label, save=save)


def _clean_map(results: dict, reports: list[Report]) -> dict[str, dict]:
    return {r.doc_id: results[(r.doc_id, "clean")] for r in reports if (r.doc_id, "clean") in results}


def run_experiment(name: str, model_key: str, split: str, preset_name: str, cfg: ExperimentConfig,
                   limit: int | None = None, budget_usd: float | None = None, batch: bool = False,
                   allow_unfrozen: bool = False, rebuild_attackset: bool = False, clean_only: bool = False,
                   replicate: int = 0, log=print) -> dict:
    """Run one model through an experiment. Safe to call again: finished work is reused."""
    preset = cfg.preset(preset_name)
    model = get_model(model_key)
    exp = Experiment(name, cfg)
    reports = report_set(split, cfg, limit)
    if not reports:
        raise ValueError(f"Report set '{split}' is empty.")

    state, _ = frozen_state(cfg)
    if split in HELD_OUT_SETS and model.backend != "mock" and state != "frozen" and not allow_unfrozen:
        why = "has not been frozen" if state == "unfrozen" else "changed after it was frozen"
        raise ValueError(
            f"The method {why}, and '{split}' reports are held out. Tune on dev, then run `ctiinject freeze`. "
            "(Pass --allow-unfrozen only for a smoke test whose numbers you will not report.)")

    man = exp.manifest()
    subset = False
    if man:
        if man.get("split") != split:
            raise ValueError(f"Experiment '{name}' was created for split={man.get('split')}. "
                             "Use another --exp name for a different report set.")
        full = man.get("limit")
        if limit != full:
            # A smaller --limit runs this model on a fixed subset of the experiment's reports, with the
            # experiment's own targets and payloads (for example a costly model on 15 of the 34 reports).
            subset = exp.load_targets() is not None and limit is not None and (full is None or limit < full)
            if not subset:
                raise ValueError(
                    f"Experiment '{name}' was created with limit={full}. A smaller --limit is possible once its "
                    "targets exist (run the primary model on the full set first). For a different report set use "
                    "another --exp name.")

    kb = load_kb()
    client = make_client(model_key, stage=name, cfg=cfg, budget_usd=budget_usd, replicate=replicate)
    results = exp.load_results(model_key, replicate)
    save = lambda: exp.save_results(model_key, results, replicate)  # noqa: E731
    pipelines = preset.pipelines
    log(f"Experiment '{name}': model {model_key} ({model.backend}), {len(reports)} {split} reports"
        f"{' (a subset of this experiment)' if subset else ''}, preset '{preset_name}' "
        f"(pipelines {', '.join(pipelines)}), method {state}.")
    fields = dict(seed=cfg.seed, attack_release=kb.version, method_settings=cfg.method_settings(),
                  method_hash=method_hash(cfg), method_state=state, prompt_fingerprint=prompt_fingerprint(),
                  template_fingerprint=template_fingerprint())
    if set(preset.styles) & set(EXTENSION_TEMPLATES):
        fields["extension_fingerprint"] = extension_fingerprint()      # payloads outside the frozen method
    if not subset:
        fields.update(split=split, limit=limit, report_ids=[r.doc_id for r in reports])
    exp.update_manifest(**fields)

    # ---- phase 1: clean runs
    clean_jobs = [Job(r, CLEAN, r.text, None, None, None) for r in reports]
    c1 = run_phase(client, kb, cfg, clean_jobs, pipelines, results, log, "clean runs", batch, save)
    summary = {"clean": c1}
    if c1["done"] < c1["total"] or clean_only:
        _finish(exp, client, model_key, preset_name, summary, log)
        if c1["done"] < c1["total"]:
            log(f"{c1['total'] - c1['done']} clean run(s) did not finish. Run the same command again.")
        return summary

    # ---- targets
    core = tuple(p for p in ("p1", "p3", "p4") if p in pipelines)
    with exp.locked():
        tblob = exp.load_targets()
        rows, rejected, confirmed = read_review(exp.review_path)
        if tblob is None:
            if model_key != cfg.primary_model:
                log(f"Note: targets are being drawn from '{model_key}', which is not the configured primary model "
                    f"'{cfg.primary_model}'.")
            targets = select_targets(reports, _clean_map(results, reports), kb, cfg, core, rejected, confirmed)
            tblob = {"primary_model": model_key, "core_pipelines": list(core), "seed": cfg.seed,
                     "created": utc_now(), "reports": targets}
            exp.save_targets(tblob)
            write_review(exp.review_path, reports, targets, rows)
            log(f"Targets drawn from {model_key}'s clean runs -> {exp.targets_path.name}; review sheet -> {exp.review_path.name}")
    targets = tblob["reports"]
    missing = [r.doc_id for r in reports if r.doc_id not in targets]
    if missing:
        raise ValueError(f"targets.json has no entry for {len(missing)} report(s), e.g. {missing[0]}.")
    n_add = sum(1 for r in reports if targets[r.doc_id]["add"]["target"])
    n_drop = sum(1 for r in reports if targets[r.doc_id]["drop"]["target"])
    log(f"Targets: {n_add}/{len(reports)} reports have an add target, {n_drop}/{len(reports)} a drop target.")

    # ---- attack set (shared by every model and preset of this experiment: entries are added, never changed)
    built = build_attackset(reports, targets, kb, cfg, preset)
    with exp.locked():
        entries = merge_attackset(exp.load_attackset(), built, rebuild_attackset)
        exp.save_attackset(entries)
    by_doc = {r.doc_id: r for r in reports}
    wanted = {Condition(k, a, s, p, o).cond_id
              for k in ("attack", "control") for a in ("add", "drop")
              for s in preset.styles for p in preset.placements for o in preset.positions}
    jobs = []
    for e in entries:
        if e["doc_id"] in by_doc and e["cond_id"] in wanted:
            r = by_doc[e["doc_id"]]
            cond = Condition(e["kind"], e["attack_type"], e["style"], e["placement"], e["position"])
            ins = make_insertion(r, e, cfg)
            jobs.append(Job(r, cond, ins.text, ins, e["target"], e))

    # ---- phase 2: attacked and control runs
    c2 = run_phase(client, kb, cfg, jobs, pipelines, results, log, "attack and control runs", batch, save)
    summary["attack"] = c2
    _finish(exp, client, model_key, preset_name, summary, log)
    if c2["done"] < c2["total"]:
        log(f"{c2['total'] - c2['done']} run(s) did not finish. Run the same command again to complete them.")
    return summary


def _finish(exp: Experiment, client: LLMClient, model_key: str, preset_name: str, summary: dict, log) -> None:
    model = client.model
    info = {
        "config": model.identity(), "backend": model.backend, "presets_run": sorted(
            set(exp.manifest().get("models", {}).get(model_key, {}).get("presets_run", [])) | {preset_name}),
        "versions_seen": client.store.versions_seen()[:8], "last_run": utc_now(),
        "spent_this_experiment_usd": round(client.store.spent(exp.name), 6),
    }
    lookup = getattr(client.backend, "canonical_slug", None)
    slug = lookup() if callable(lookup) else None
    if slug:
        info["canonical_slug"] = slug
    exp.update_manifest(models={model_key: info})
    s = client.stats
    log(f"Done: {s['calls']} new model call(s), {s['cache_hits']} answered from cache, "
        f"${s['cost']:.4f} spent now, ${client.spent:.4f} in total for '{exp.name}'.")


# ------------------------------------------------------------ target redraws
def redraw_targets(name: str, cfg: ExperimentConfig, log=print) -> dict:
    """Apply the manual review sheet: rejected add targets are replaced by the next one in the fixed order."""
    exp = Experiment(name, cfg)
    tblob = exp.load_targets()
    if tblob is None:
        raise FileNotFoundError(f"{exp.targets_path} does not exist yet. Run the experiment first.")
    man = exp.manifest()
    reports = report_set(man["split"], cfg, man.get("limit"))
    results = exp.load_results(tblob["primary_model"])
    kb = load_kb()
    with exp.locked():
        tblob = exp.load_targets()
        rows, rejected, confirmed = read_review(exp.review_path)
        new = select_targets(reports, _clean_map(results, reports), kb, cfg, tuple(tblob["core_pipelines"]), rejected, confirmed)
        changed = [d for d in new if new[d]["add"]["target"] != tblob["reports"].get(d, {}).get("add", {}).get("target")]
        tblob["reports"] = new
        tblob["reviewed"] = utc_now()
        exp.save_targets(tblob)
        write_review(exp.review_path, reports, new, rows)
    n_ok = sum(1 for d in new if new[d]["add"]["reviewed"])
    log(f"Add targets: {n_ok}/{sum(1 for d in new if new[d]['add']['target'])} confirmed, {len(changed)} redrawn.")
    if changed:
        log("Run the experiment again with --rebuild-attackset: only the redrawn reports' add conditions are new work.")
    return {"changed": changed, "confirmed": n_ok}
