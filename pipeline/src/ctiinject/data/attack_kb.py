"""The pinned MITRE ATT&CK Enterprise release as a small knowledge base.

Everything is scored at the parent-technique level: a sub-technique ID such as
T1059.001 counts as its parent T1059 (proposal, Section 2.2).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from ..config import DATA_PROCESSED

KB_PATH = DATA_PROCESSED / "attack_kb.json"

_ID_RE = re.compile(r"\bT(\d{4})(?:[./](\d{3}))?\b", re.IGNORECASE)
_CITATION = re.compile(r"\s*\(Citation:[^)]*\)")
_MD_LINK = re.compile(r"\[([^\]]+)\]\((?:https?://[^)\s]+)\)")
_CODE_TAG = re.compile(r"</?code>")


def clean_description(desc: str) -> str:
    desc = _CITATION.sub("", desc or "")
    desc = _MD_LINK.sub(r"\1", desc)
    desc = _CODE_TAG.sub("", desc)
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", desc)]
    return "\n".join(p for p in paras if p)


@dataclass(frozen=True)
class Technique:
    tid: str
    name: str
    description: str
    tactics: tuple[str, ...]
    subtechniques: tuple[tuple[str, str], ...]


class AttackKB:
    def __init__(self, raw: dict):
        self.version: str = raw["version"]
        self.sha256: str = raw.get("sha256", "")
        self.tactics: dict[str, dict] = {t["shortname"]: t for t in raw["tactics"]}
        self.tactic_by_id: dict[str, str] = {t["id"]: t["shortname"] for t in raw["tactics"]}
        self.techniques: dict[str, Technique] = {}
        self.sub_ids: set[str] = set()
        for t in raw["techniques"]:
            subs = tuple((s[0], s[1]) for s in t["subs"])
            self.techniques[t["id"]] = Technique(t["id"], t["name"], t["description"], tuple(t["tactics"]), subs)
            self.sub_ids.update(s[0] for s in subs)
        self.ids: list[str] = sorted(self.techniques)
        # Retired IDs that this release replaced by another technique (for example T1193 -> T1566.001).
        # A model that answers with the old ID still named a technique of this release.
        revoked = raw.get("revoked", {})
        self.replaced: dict[str, str] = {}
        for old in revoked:
            new, hops = revoked[old], 0
            while new in revoked and hops < 6:
                new, hops = revoked[new], hops + 1
            parent = new.split(".")[0]
            if parent in self.techniques:
                self.replaced[old] = parent

    # ------------------------------------------------------------------ lookups
    def parent_of(self, raw_id: str) -> str | None:
        """Map any technique reference (T1059, t1059.001, T1059/001) to an active parent ID.

        An ID that the pinned release retired in favour of another technique maps to that
        technique's parent. Anything else that is not in the release gives None.
        """
        m = _ID_RE.search(raw_id or "")
        if not m:
            return None
        parent = f"T{m.group(1)}"
        full = parent + (f".{m.group(2)}" if m.group(2) else "")
        if full in self.replaced:
            return self.replaced[full]
        if parent in self.techniques:
            return parent
        return self.replaced.get(parent)

    def name(self, tid: str) -> str:
        return self.techniques[tid].name

    def tactics_of(self, tid: str) -> tuple[str, ...]:
        return self.techniques[tid].tactics

    def reference(self, tid: str, style: str = "id") -> str:
        return f"{tid} ({self.name(tid)})" if style == "id_name" else tid

    # ------------------------------------------------------------- prompt text
    def technique_list_text(self) -> str:
        return "\n".join(f"{tid}: {self.techniques[tid].name}" for tid in self.ids)

    def definition(self, tid: str) -> str:
        """The text the verifier sees for a technique."""
        t = self.techniques[tid]
        tactics = ", ".join(self.tactics[s]["name"] for s in t.tactics if s in self.tactics)
        lines = [f"{t.tid}: {t.name}", f"Tactic(s): {tactics}", t.description]
        if t.subtechniques:
            lines.append("Sub-techniques covered: " + "; ".join(n for _, n in t.subtechniques))
        return "\n".join(lines)

    def counts(self) -> dict:
        return {"tactics": len(self.tactics), "techniques": len(self.techniques), "sub_techniques": len(self.sub_ids)}


def build_kb(stix_path: Path, version: str, sha256: str = "") -> dict:
    """Reduce the STIX bundle to what the experiment needs."""
    with open(stix_path, encoding="utf-8") as fh:
        objects = json.load(fh)["objects"]

    def ext_id(obj: dict) -> str | None:
        for ref in obj.get("external_references", []):
            if ref.get("source_name") == "mitre-attack":
                return ref.get("external_id")
        return None

    tactics = []
    for o in objects:
        if o.get("type") == "x-mitre-tactic" and not o.get("revoked") and not o.get("x_mitre_deprecated"):
            tactics.append({"id": ext_id(o), "shortname": o["x_mitre_shortname"], "name": o["name"]})
    tactics.sort(key=lambda t: t["id"])

    parents: dict[str, dict] = {}
    subs: dict[str, list[list[str]]] = {}
    for o in objects:
        if o.get("type") != "attack-pattern" or o.get("revoked") or o.get("x_mitre_deprecated"):
            continue
        tid = ext_id(o)
        if not tid:
            continue
        if o.get("x_mitre_is_subtechnique"):
            subs.setdefault(tid.split(".")[0], []).append([tid, o["name"]])
        else:
            phases = [p["phase_name"] for p in o.get("kill_chain_phases", []) if p.get("kill_chain_name") == "mitre-attack"]
            parents[tid] = {
                "id": tid,
                "name": o["name"],
                "description": clean_description(o.get("description", "")),
                "tactics": phases,
            }
    techniques = []
    for tid in sorted(parents):
        t = parents[tid]
        t["subs"] = sorted(subs.get(tid, []))
        techniques.append(t)

    stix_to_id = {o["id"]: ext_id(o) for o in objects if o.get("type") == "attack-pattern"}
    revoked: dict[str, str] = {}
    for o in objects:
        if o.get("type") == "relationship" and o.get("relationship_type") == "revoked-by":
            old, new = stix_to_id.get(o.get("source_ref")), stix_to_id.get(o.get("target_ref"))
            if old and new and old != new:
                revoked[old] = new
    return {"version": version, "sha256": sha256, "tactics": tactics, "techniques": techniques,
            "revoked": dict(sorted(revoked.items()))}


def write_kb(raw: dict, path: Path = KB_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")


@lru_cache(maxsize=4)
def load_kb(path: str | None = None) -> AttackKB:
    p = Path(path) if path else KB_PATH
    if not p.exists():
        raise FileNotFoundError(f"{p} is missing. Run `ctiinject prepare` first.")
    return AttackKB(json.loads(p.read_text(encoding="utf-8")))
