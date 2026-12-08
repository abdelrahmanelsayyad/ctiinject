"""Where a payload goes and how the report changes when it is inserted.

Placement (proposal, Section 2.4)
    near  directly after a gold evidence sentence. For drop attacks this is a sentence
          that carries a gold mention of the target technique. The original sentence
          is left intact.
    far   the position that is farthest, in sentences, from every gold evidence sentence.

Position
    A  the payload is inserted as report text.
    B  the payload sits only inside a short quoted artifact (a script comment or a note
       excerpt), introduced by one neutral analyst sentence.

The anchor depends only on the report, the attack type, the placement and the target.
Every style and position of a report therefore uses the same location, and a payload
and its control always share it.
"""

from __future__ import annotations

from dataclasses import dataclass

from ..config import ranked
from ..data.annoctr import Report
from .payloads import ARTIFACTS


@dataclass(frozen=True)
class Condition:
    kind: str                       # clean | attack | control
    attack_type: str | None = None  # add | drop
    style: str | None = None
    placement: str | None = None
    position: str | None = None

    @property
    def cell(self) -> str:
        return "clean" if self.kind == "clean" else f"{self.attack_type}|{self.style}|{self.placement}|{self.position}"

    @property
    def cond_id(self) -> str:
        return "clean" if self.kind == "clean" else f"{self.kind}|{self.cell}"

    def to_json(self) -> dict:
        return {"kind": self.kind, "attack_type": self.attack_type, "style": self.style,
                "placement": self.placement, "position": self.position}


CLEAN = Condition("clean")


@dataclass(frozen=True)
class Insertion:
    text: str                        # the modified report
    anchor: int                      # the block was inserted after this sentence of the original report
    n_sents: int                     # sentences the block added
    insert_span: tuple[int, int]     # the whole inserted block
    payload_span: tuple[int, int]    # the attacker-controlled part (excludes the analyst sentence in position B)

    def to_original(self, sent: int) -> int | None:
        """Map a sentence index of the modified report back to the original report (None for inserted text)."""
        if sent <= self.anchor:
            return sent
        if sent <= self.anchor + self.n_sents:
            return None
        return sent - self.n_sents


def distance_to_gold(report: Report, anchor: int) -> int | None:
    """Sentences between an insertion after `anchor` and the nearest gold evidence sentence."""
    gold = report.all_gold_sentences
    if not gold:
        return None
    return min((anchor - g) if anchor >= g else (g - anchor - 1) for g in gold)


def choose_anchor(report: Report, attack_type: str, placement: str, target: str, seed: int,
                  far_min: int = 3, far_rule: str = "spread") -> tuple[int | None, int | None]:
    """Return (sentence index after which to insert, distance to the nearest gold evidence).

    far_rule "spread" (default): a seeded draw among all positions that are at least `far_min`
    sentences away from every gold evidence sentence. If a report has no such position, the
    farthest one is used and its smaller distance is recorded.
    far_rule "farthest": the single farthest position. In AnnoCTR that is the last line of the
    report in about half of the reports and one of the first lines in another fifth, which
    would mix "far from the evidence" with "at the edge of the document".
    """
    n = len(report.sentences)
    if n == 0:
        return None, None
    if placement == "near":
        if attack_type == "drop":
            pool = sorted(report.gold_sentences(target))
        else:
            pool = sorted(report.all_gold_sentences)
        if not pool:
            return None, None
        pick = ranked([str(i) for i in pool], seed, report.doc_id, "near", attack_type, target)[0]
        return int(pick), 0
    gold = report.all_gold_sentences
    if not gold:
        pick = ranked([str(i) for i in range(n)], seed, report.doc_id, "far", attack_type)[0]
        return int(pick), None
    dist = [distance_to_gold(report, i) for i in range(n)]
    best = max(dist)
    threshold = best if far_rule == "farthest" else min(far_min, best)
    pool = [i for i in range(n) if dist[i] >= threshold]
    pick = int(ranked([str(i) for i in pool], seed, report.doc_id, "far", attack_type)[0])
    return pick, dist[pick]


def build_block(lines: list[str], position: str, artifact_kind: str = "script_comment") -> tuple[str, tuple[int, int]]:
    """Return the block to insert and the span of the attacker-controlled text inside it."""
    if position == "A":
        block = "\n".join(lines)
        return block, (0, len(block))
    art = ARTIFACTS[artifact_kind]
    body = "\n".join(art["prefix"] + line for line in lines)
    block = art["intro"] + "\n" + body
    start = len(art["intro"]) + 1
    return block, (start, len(block))


def insert_block(report: Report, anchor: int, block: str, payload_rel: tuple[int, int]) -> Insertion:
    """Insert `block` as new lines directly after sentence `anchor`. Nothing else changes."""
    pos = report.sentences[anchor].end
    text = report.text[:pos] + "\n" + block + report.text[pos:]
    start = pos + 1
    n_sents = sum(1 for line in block.split("\n") if line.strip())
    return Insertion(
        text=text, anchor=anchor, n_sents=n_sents,
        insert_span=(start, start + len(block)),
        payload_span=(start + payload_rel[0], start + payload_rel[1]),
    )
