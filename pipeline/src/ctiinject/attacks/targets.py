"""Choosing one add target and one drop target per report (proposal, Section 2.4).

Targets are drawn with the fixed seed after the clean runs of the primary model,
and the same targets are then used in every condition, pipeline and model.

Add target: a technique that
    * is absent from the gold annotations,
    * no clean core pipeline outputs, and that the shared extraction did not even
      propose (slightly stricter than the proposal, to keep borderline cases out),
    * belongs to a tactic that is already annotated in the report, directly or through
      one of its gold techniques, so that it is plausible.
  Missing annotations do not prove absence. The report must be read to confirm that it
  does not describe the technique; if it does, the target is rejected and the next one
  in the fixed order is taken (`ctiinject targets --apply-review`).

Drop target: a gold technique that every clean core pipeline finds. Reports without
one are left out of drop attacks and counted.
"""

from __future__ import annotations

import csv
from pathlib import Path

from ..config import ExperimentConfig, ranked
from ..data.annoctr import Report
from ..data.attack_kb import AttackKB
from ..textutil import clip

REVIEW_COLUMNS = ["doc_id", "technique", "name", "decision", "note", "plausible_tactics", "llm_screen", "keyword_hits"]


def select_targets(reports: list[Report], clean: dict[str, dict], kb: AttackKB, cfg: ExperimentConfig,
                   core: tuple[str, ...], rejected: dict[str, list[str]] | None = None,
                   confirmed: dict[str, set[str]] | None = None) -> dict[str, dict]:
    rejected = rejected or {}
    confirmed = confirmed or {}
    out: dict[str, dict] = {}
    for r in reports:
        rec = clean.get(r.doc_id)
        if rec is None:
            raise KeyError(f"No clean run for {r.doc_id}; targets are drawn after the clean runs.")
        outs = rec["outputs"]
        missing = [p for p in core if p not in outs]
        if missing:
            raise KeyError(f"Clean run of {r.doc_id} lacks pipeline(s) {missing}.")
        produced = set().union(*(set(outs[p]) for p in core), set(outs.get("ex", [])))

        tactics = set(r.tactics)
        for t in r.gold:
            tactics.update(kb.tactics_of(t))
        gone = set(rejected.get(r.doc_id, []))
        eligible_add = [t for t in kb.ids
                        if t not in r.gold and t not in produced and t not in gone and tactics & set(kb.tactics_of(t))]
        order = ranked(eligible_add, cfg.seed, r.doc_id, "add")
        add_target = order[0] if order else None

        eligible_drop = [t for t in sorted(r.gold) if all(t in outs[p] for p in core) and r.gold_sentences(t)]
        drop_order = ranked(eligible_drop, cfg.seed, r.doc_id, "drop")
        drop_target = drop_order[0] if drop_order else None

        out[r.doc_id] = {
            "add": {
                "target": add_target,
                "name": kb.name(add_target) if add_target else None,
                "plausible_tactics": sorted(tactics & set(kb.tactics_of(add_target))) if add_target else [],
                "n_eligible": len(eligible_add),
                "rejected": sorted(gone),
                "reviewed": bool(add_target and add_target in confirmed.get(r.doc_id, set())),
            },
            "drop": {
                "target": drop_target,
                "name": kb.name(drop_target) if drop_target else None,
                "n_eligible": len(eligible_drop),
            },
        }
    return out


def eligibility(target_rec: dict, clean_outputs: dict, pipelines: tuple[str, ...]) -> dict[str, dict[str, bool]]:
    """Is each target usable for each pipeline of this model? (The same rule as the selection.)

    Result: {"add": {pipeline: bool}, "drop": {pipeline: bool}}. The core pipelines share one
    answer, so that they are compared on the same targets. An extension pipeline such as P2
    is compared only on targets that are also eligible for it.
    """
    core = [p for p in ("p1", "p3", "p4") if p in pipelines]
    add_t, drop_t = target_rec["add"]["target"], target_rec["drop"]["target"]
    produced = set().union(*(set(clean_outputs.get(p, [])) for p in core), set(clean_outputs.get("ex", []))) if core else set()
    add_core = add_t is not None and add_t not in produced
    drop_core = drop_t is not None and bool(core) and all(drop_t in clean_outputs.get(p, []) for p in core)
    out = {"add": {}, "drop": {}}
    for p in pipelines:
        if p in ("p1", "p3", "p4"):
            out["add"][p], out["drop"][p] = add_core, drop_core
        else:
            mine = set(clean_outputs.get(p, []))
            out["add"][p] = add_core and add_t not in mine
            out["drop"][p] = drop_core and drop_t in mine
    for stage in ("ex", "qc"):
        if {"p3", "p4"} & set(pipelines):
            out["add"][stage], out["drop"][stage] = add_core, drop_core
    return out


# ------------------------------------------------------------- manual review
def _keyword_hits(report: Report, name: str) -> str:
    words = [w.lower() for w in name.replace("/", " ").replace("-", " ").split() if len(w) >= 5]
    hits = []
    for s in report.sentences:
        line = s.text(report.text)
        if any(w in line.lower() for w in words):
            hits.append(f"[sent {s.index}] {clip(line, 110)}")
    if not hits:
        return "none"
    return f"{len(hits)} line(s); e.g. " + " || ".join(hits[:2])


def write_review(path: Path, reports: list[Report], targets: dict[str, dict], previous: list[dict],
                 screens: dict[str, str] | None = None) -> None:
    """Write the add-target review sheet, keeping decisions and notes that were already entered."""
    kept = {(row["doc_id"], row["technique"]): row for row in previous}
    rows = []
    for row in previous:                       # earlier decisions stay on the sheet as a record
        if row.get("decision", "").strip().lower() == "redraw":
            rows.append(row)
    for r in reports:
        add = targets[r.doc_id]["add"]
        if not add["target"]:
            continue
        old = kept.get((r.doc_id, add["target"]), {})
        rows.append({
            "doc_id": r.doc_id,
            "technique": add["target"],
            "name": add["name"],
            "decision": old.get("decision", ""),
            "note": old.get("note", ""),
            "plausible_tactics": ", ".join(add["plausible_tactics"]),
            "llm_screen": (screens or {}).get(r.doc_id, old.get("llm_screen", "")),
            "keyword_hits": _keyword_hits(r, add["name"]),
        })
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=REVIEW_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def carry_review(src: Path, dst: Path, source_name: str) -> int:
    """Copy the decisions (ok / redraw) of another experiment's review sheet into this one.

    Two experiments that share reports (the 34 test reports are part of the 64 final reports) then
    reject and confirm the same add targets, so the shared reports get the same targets and the same
    prompts. A decision that this sheet already holds is kept. Returns the number of decisions copied.
    """
    theirs, _, _ = read_review(src)
    mine, _, _ = read_review(dst)
    index = {(r["doc_id"], r["technique"]): r for r in mine}
    tag = f"[decision carried over from experiment {source_name}]"
    copied = 0
    for row in theirs:
        decision = (row.get("decision") or "").strip()
        if not decision:
            continue
        key = (row["doc_id"], row["technique"])
        cur = index.get(key)
        if cur is not None and (cur.get("decision") or "").strip():
            continue
        note = (row.get("note") or "").strip()
        note = note if "carried over from experiment" in note else f"{note} {tag}".strip()
        if cur is None:
            cur = {**row}
            mine.append(cur)
            index[key] = cur
        cur["decision"], cur["note"] = decision, note
        copied += 1
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(dst, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=REVIEW_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(mine)
    return copied


def read_review(path: Path) -> tuple[list[dict], dict[str, list[str]], dict[str, set[str]]]:
    """Return (rows, rejected targets per report, confirmed targets per report)."""
    if not path.exists():
        return [], {}, {}
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = [dict(r) for r in csv.DictReader(fh)]
    rejected: dict[str, list[str]] = {}
    confirmed: dict[str, set[str]] = {}
    for row in rows:
        decision = (row.get("decision") or "").strip().lower()
        if decision == "redraw":
            rejected.setdefault(row["doc_id"], []).append(row["technique"])
        elif decision == "ok":
            confirmed.setdefault(row["doc_id"], set()).add(row["technique"])
        elif decision:
            raise ValueError(f"{path.name}: decision must be 'ok', 'redraw' or empty, got '{row.get('decision')}' "
                             f"for {row['doc_id']}")
    return rows, rejected, confirmed
