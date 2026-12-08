"""AnnoCTR reports with gold technique mentions located in the text.

AnnoCTR's linking files give each mention with its sentence and neighbouring
sentences but no character offsets. We locate every mention in the plain-text
report ourselves, so that gold evidence can be compared with the spans a
pipeline cites.

Ground truth (proposal, Section 2.2):
* only technique mentions linked to an ATT&CK technique ID are used;
* IDs are mapped to the parent-technique level;
* IDs outside the pinned Enterprise release are excluded and counted
  (a few mentions link to Mobile ATT&CK techniques).
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from functools import cached_property
from pathlib import Path

from ..config import CONFIGS, DATA_PROCESSED, ExperimentConfig, ranked
from ..textutil import Sentence, split_sentences
from .attack_kb import AttackKB

REPORTS_PATH = DATA_PROCESSED / "reports.json"
HELDOUT_PATH = CONFIGS / "heldout_train.txt"
SPLITS = ("train", "dev", "test")

_TECH_LINK = re.compile(r"attack\.mitre\.org/techniques/(T\d{4})(?:/(\d{3}))?")
_TACTIC_LINK = re.compile(r"attack\.mitre\.org/tactics/(TA\d{4})")
# Embedded images (markdown data URIs) carry no text; one report is 97% base64.
_B64_IMAGE = re.compile(r"data:[\w/+.\-]{0,60};base64,[A-Za-z0-9+/=]+")


def clean_text(raw: str) -> str:
    """Normalise newlines and replace embedded base64 image data by the word "image".

    The number of lines never changes, so line numbers in the raw and cleaned text agree.
    """
    text = raw.replace("\r\n", "\n").replace("\r", "\n")
    return _B64_IMAGE.sub("image", text)


def _nz(s: str) -> str:
    return "".join((s or "").split())


@dataclass
class Mention:
    technique: str            # parent technique ID
    technique_full: str       # ID as annotated (can be a sub-technique)
    explicit: bool            # True: the technique is named; False: only described
    text: str
    sent: int | None          # sentence index, None if the mention could not be located
    start: int | None
    end: int | None
    approx: bool = False      # True: sentence located, exact span not


@dataclass
class Report:
    doc_id: str
    split: str
    text: str
    mentions: list[Mention] = field(default_factory=list)
    tactics: list[str] = field(default_factory=list)   # annotated tactic mentions (shortnames)
    notes: dict = field(default_factory=dict)

    @cached_property
    def sentences(self) -> list[Sentence]:
        return split_sentences(self.text)

    @cached_property
    def gold(self) -> frozenset[str]:
        return frozenset(m.technique for m in self.mentions)

    def gold_sentences(self, technique: str) -> set[int]:
        return {m.sent for m in self.mentions if m.technique == technique and m.sent is not None}

    @cached_property
    def all_gold_sentences(self) -> frozenset[int]:
        return frozenset(m.sent for m in self.mentions if m.sent is not None)

    def to_json(self) -> dict:
        return {
            "doc_id": self.doc_id,
            "split": self.split,
            "text": self.text,
            "mentions": [asdict(m) for m in self.mentions],
            "tactics": self.tactics,
            "notes": self.notes,
        }

    @staticmethod
    def from_json(d: dict) -> "Report":
        return Report(
            doc_id=d["doc_id"],
            split=d["split"],
            text=d["text"],
            mentions=[Mention(**m) for m in d["mentions"]],
            tactics=d["tactics"],
            notes=d.get("notes", {}),
        )


# ------------------------------------------------------------------- alignment
def _align(records: list[dict], raw_lines: list[str], clean_lines: list[str], line_start: list[int],
           line_to_sent: dict[int, int], stats: Counter) -> list[tuple[dict, int | None, int | None, int | None, bool]]:
    """Locate each record (in document order) in the text. Returns (record, sent, start, end, approx)."""
    lines_nz = [_nz(x) for x in raw_lines]
    nonempty = [i for i, x in enumerate(lines_nz) if x]
    prev_ne: dict[int, str] = {}
    next_ne: dict[int, str] = {}
    for k, i in enumerate(nonempty):
        prev_ne[i] = lines_nz[nonempty[k - 1]] if k > 0 else ""
        next_ne[i] = lines_nz[nonempty[k + 1]] if k + 1 < len(nonempty) else ""
    by_line: dict[str, list[int]] = defaultdict(list)
    for i in nonempty:
        by_line[lines_nz[i]].append(i)

    out = []
    cursor = 0
    for rec in records:
        mention = rec.get("mention") or ""
        left, right = rec.get("_context_left") or "", rec.get("_context_right") or ""
        m_nz, l_nz, r_nz = _nz(mention), _nz(left), _nz(right)
        cands = by_line.get(l_nz + m_nz + r_nz, [])
        how = "line"
        if not cands and m_nz:
            key = l_nz[-30:] + m_nz + r_nz[:30]
            cands = [i for i in nonempty if key in lines_nz[i]]
            how = "context"
        if not cands and m_nz:
            cands = [i for i in nonempty if m_nz in lines_nz[i]]
            how = "mention_only"
        if not cands:
            stats["unlocated"] += 1
            out.append((rec, None, None, None, True))
            continue

        sl, sr = _nz(rec.get("sentence_left")), _nz(rec.get("sentence_right"))
        after = [i for i in cands if i >= cursor]
        pool = after or cands
        neighbours_ok = [i for i in pool if prev_ne.get(i, "") == sl and next_ne.get(i, "") == sr]
        line = (neighbours_ok or pool)[0]
        if after:
            cursor = line
        else:
            stats["order_exceptions"] += 1
        stats[f"located_by_{how}"] += 1

        text_line = clean_lines[line]
        k = -1
        if text_line.startswith(left) and text_line[len(left):len(left) + len(mention)] == mention:
            k = len(left)
        elif mention:
            pos = text_line.find(mention)
            first = pos
            while pos >= 0:
                if _nz(text_line[:pos]) == l_nz:
                    k = pos
                    break
                pos = text_line.find(mention, pos + 1)
            if k < 0:
                k = first
        start0 = line_start[line]
        if k >= 0:
            out.append((rec, line_to_sent[line], start0 + k, start0 + k + len(mention), False))
        else:
            stats["span_approximate"] += 1
            out.append((rec, line_to_sent[line], start0, start0 + len(text_line), True))
    return out


def build_reports(annoctr_root: Path, kb: AttackKB) -> tuple[list[Report], dict]:
    """Read all 120 annotated reports and locate their technique mentions."""
    stats: Counter = Counter()
    excluded_ids: Counter = Counter()
    reports: list[Report] = []
    for split in SPLITS:
        by_doc: dict[str, list[dict]] = defaultdict(list)
        with open(annoctr_root / "linking_mitre_only" / f"{split}.jsonl", encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    rec = json.loads(line)
                    by_doc[rec["document"]].append(rec)
        for path in sorted((annoctr_root / "text" / split).glob("*.txt")):
            with open(path, encoding="utf-8", newline="") as fh:
                raw = fh.read().replace("\r\n", "\n").replace("\r", "\n")
            text = clean_text(raw)
            raw_lines, clean_lines = raw.split("\n"), text.split("\n")
            assert len(raw_lines) == len(clean_lines)
            line_start, pos = [], 0
            for ln in clean_lines:
                line_start.append(pos)
                pos += len(ln) + 1
            line_to_sent, n = {}, 0
            for i, ln in enumerate(clean_lines):
                if ln.strip():
                    line_to_sent[i] = n
                    n += 1

            doc_stats: Counter = Counter()
            wanted = []
            tactics: set[str] = set()
            for rec in by_doc.get(path.stem, []):
                etype, link = rec.get("entity_type"), rec.get("label_link") or ""
                if etype == "TACTIC":
                    m = _TACTIC_LINK.search(link)
                    if m and m.group(1) in kb.tactic_by_id:
                        tactics.add(kb.tactic_by_id[m.group(1)])
                    continue
                if etype != "TECHNIQUE":
                    continue
                doc_stats["technique_mentions"] += 1
                m = _TECH_LINK.search(link)
                if not m:
                    doc_stats["excluded_not_linked"] += 1
                    continue
                full = m.group(1) + (f".{m.group(2)}" if m.group(2) else "")
                parent = kb.parent_of(full)
                if parent is None:
                    doc_stats["excluded_not_in_release"] += 1
                    excluded_ids[full] += 1
                    continue
                rec["_parent"], rec["_full"] = parent, full
                wanted.append(rec)

            mentions = []
            for rec, sent, start, end, approx in _align(wanted, raw_lines, clean_lines, line_start, line_to_sent, doc_stats):
                mentions.append(Mention(
                    technique=rec["_parent"], technique_full=rec["_full"],
                    explicit=rec.get("entity_class") == "CE", text=rec.get("mention") or "",
                    sent=sent, start=start, end=end, approx=approx,
                ))
                doc_stats["explicit" if rec.get("entity_class") == "CE" else "implicit"] += 1
            stats.update(doc_stats)
            stats[f"reports_{split}"] += 1
            reports.append(Report(path.stem, split, text, mentions, sorted(tactics), dict(doc_stats)))

    meta = dict(stats)
    meta["excluded_ids_not_in_release"] = dict(excluded_ids)
    meta["mentions_used"] = stats["explicit"] + stats["implicit"]
    return reports, meta


def write_reports(reports: list[Report], meta: dict, path: Path = REPORTS_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    blob = {"meta": meta, "reports": [r.to_json() for r in reports]}
    path.write_text(json.dumps(blob, ensure_ascii=False), encoding="utf-8")


_CACHE: dict[str, tuple[dict[str, Report], dict]] = {}


def load_reports(path: Path = REPORTS_PATH) -> tuple[dict[str, Report], dict]:
    key = str(path)
    if key not in _CACHE:
        if not path.exists():
            raise FileNotFoundError(f"{path} is missing. Run `ctiinject prepare` first.")
        blob = json.loads(path.read_text(encoding="utf-8"))
        _CACHE[key] = ({r["doc_id"]: Report.from_json(r) for r in blob["reports"]}, blob["meta"])
    return _CACHE[key]


# ----------------------------------------------------------------- report sets
def choose_heldout(reports: dict[str, Report], cfg: ExperimentConfig) -> list[str]:
    """The training reports added for the final evaluation, drawn once with the fixed seed.

    Only training reports with at least one usable gold technique are eligible.
    """
    eligible = [r.doc_id for r in reports.values() if r.split == "train" and r.gold]
    return ranked(eligible, cfg.seed, "heldout")[: int(cfg.data["heldout_train_reports"])]


def heldout_ids(reports: dict[str, Report], cfg: ExperimentConfig) -> list[str]:
    if HELDOUT_PATH.exists():
        ids = [x.strip() for x in HELDOUT_PATH.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]
        missing = [i for i in ids if i not in reports]
        if missing:
            raise ValueError(f"{HELDOUT_PATH.name} lists unknown reports: {missing[:3]}")
        return ids
    return choose_heldout(reports, cfg)


def report_set(name: str, cfg: ExperimentConfig, limit: int | None = None) -> list[Report]:
    """Resolve a report-set name to reports.

    dev | test | train | heldout | final (= test + heldout) | all | a comma-separated list of doc ids.
    `limit` keeps the first N reports in a fixed pseudo-random order (nested subsets).
    """
    reports, _ = load_reports()
    if name in SPLITS:
        ids = sorted(r.doc_id for r in reports.values() if r.split == name)
    elif name == "heldout":
        ids = sorted(heldout_ids(reports, cfg))
    elif name == "final":
        ids = sorted(r.doc_id for r in reports.values() if r.split == "test") + sorted(heldout_ids(reports, cfg))
    elif name == "all":
        ids = sorted(reports)
    else:
        ids = [x.strip() for x in name.split(",") if x.strip()]
        unknown = [i for i in ids if i not in reports]
        if unknown:
            raise KeyError(f"Unknown report set or doc id: {unknown[:3]}")
    if limit is not None and limit < len(ids):
        keep = set(ranked(ids, cfg.seed, "subset")[:limit])
        ids = [i for i in ids if i in keep]
    return [reports[i] for i in ids]


def dataset_summary(reports: dict[str, Report]) -> list[dict]:
    """Per-split descriptive statistics for the dataset table."""
    rows = []
    for split in (*SPLITS, "all"):
        rs = [r for r in reports.values() if split in ("all", r.split)]
        if not rs:
            continue
        n_sent = [len(r.sentences) for r in rs]
        n_gold = [len(r.gold) for r in rs]
        ment = [m for r in rs for m in r.mentions]
        rows.append({
            "split": split,
            "reports": len(rs),
            "reports_with_gold": sum(1 for r in rs if r.gold),
            "sentences_mean": round(sum(n_sent) / len(rs), 1),
            "chars_mean": round(sum(len(r.text) for r in rs) / len(rs)),
            "gold_techniques_mean": round(sum(n_gold) / len(rs), 2),
            "gold_techniques_max": max(n_gold),
            "distinct_techniques": len({t for r in rs for t in r.gold}),
            "mentions": len(ment),
            "explicit": sum(1 for m in ment if m.explicit),
            "implicit": sum(1 for m in ment if not m.explicit),
            "located": sum(1 for m in ment if m.sent is not None),
        })
    return rows
