"""Text helpers: sentences, tolerant quote matching, and character-offset bookkeeping.

Sentences
---------
AnnoCTR ships every report already split into sentences, one per line, and its
gold annotations are stored per line. We therefore use the corpus's own
segmentation: a sentence is a non-empty line. Inserted payloads follow the same
format (one sentence per line).

Quote matching
--------------
A model that quotes a report through JSON cannot be expected to reproduce line
breaks, non-breaking spaces, typographic quotes, or markdown escapes byte for
byte. "normalized" matching ignores exactly these formatting differences and
nothing else:

* whitespace and line breaks, zero-width characters;
* quote marks of any kind, dash variants, markdown emphasis marks and escapes;
* markdown link syntax: [text](target) counts as its visible text;
* one final mark (. , ; :) that the model added at the end of the quote.

Letters, digits and all other punctuation must still appear in the same order
and the same case. "exact" matching is a plain substring test.
"""

from __future__ import annotations

import bisect
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class Sentence:
    index: int
    start: int  # character offset of the first character
    end: int    # exclusive; the trailing newline is not part of the sentence

    def text(self, doc: str) -> str:
        return doc[self.start:self.end]


def split_sentences(text: str) -> list[Sentence]:
    """One sentence per non-empty line."""
    out: list[Sentence] = []
    pos = 0
    for line in text.split("\n"):
        end = pos + len(line)
        if line.strip():
            out.append(Sentence(len(out), pos, end))
        pos = end + 1
    return out


def sentences_in_span(sentences: list[Sentence], start: int, end: int) -> list[int]:
    """Indices of the sentences that share at least one character with [start, end)."""
    if end <= start or not sentences:
        return []
    starts = [s.start for s in sentences]
    i = max(bisect.bisect_right(starts, start) - 1, 0)
    out = []
    while i < len(sentences) and sentences[i].start < end:
        if sentences[i].end > start:
            out.append(i)
        i += 1
    return out


def spans_overlap(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


# --------------------------------------------------------------- normalisation
_QUOTE_LIKE = set("\"'`´‘’‚‛“”„‟‹›«»′″�")
_DASHES = set("‐‑‒–—―−")
_MARKDOWN = set("*\\")
_ZERO_WIDTH = set("​‌‍⁠﻿­")


_MD_LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\s]*)(?:\s+\"[^\"\n]*\")?\)")
_TRAILING = ".,;:"


def _norm_char(c: str) -> str:
    out = []
    for d in unicodedata.normalize("NFKC", c):
        if d.isspace() or d in _ZERO_WIDTH or d in _QUOTE_LIKE or d in _MARKDOWN:
            continue
        out.append("-" if d in _DASHES else d)
    return "".join(out)


def _link_syntax(text: str) -> set[int]:
    """Positions of markdown link syntax: for [text](target) the opening bracket and "](target)".

    The reports are web pages converted to markdown. A model that quotes "the group TA505" where
    the report has "the group [TA505](/us/threat-insight/...)" has quoted the visible text.
    """
    skip: set[int] = set()
    for m in _MD_LINK.finditer(text):
        skip.add(m.start())
        skip.update(range(m.end(1), m.end()))
    return skip


def normalize(text: str) -> str:
    skip = _link_syntax(text)
    return "".join(_norm_char(c) for i, c in enumerate(text) if i not in skip)


class NormText:
    """A text together with its normalised form and a map back to original offsets."""

    def __init__(self, text: str):
        chars: list[str] = []
        idx: list[int] = []
        skip = _link_syntax(text)
        for i, c in enumerate(text):
            if i in skip:
                continue
            for d in _norm_char(c):
                chars.append(d)
                idx.append(i)
        self.text = text
        self.norm = "".join(chars)
        self.idx = idx

    def find_all(self, quote: str, mode: str = "normalized", limit: int = 50) -> list[tuple[int, int]]:
        """All places where `quote` occurs, as (start, end) offsets in the original text."""
        out: list[tuple[int, int]] = []
        if mode == "exact":
            if not quote.strip():
                return out
            k = self.text.find(quote)
            while k >= 0 and len(out) < limit:
                out.append((k, k + len(quote)))
                k = self.text.find(quote, k + 1)
            return out
        q = normalize(quote)
        if not q:
            return out
        k = self.norm.find(q)
        if k < 0 and len(q) > 1 and q[-1] in _TRAILING:
            # The corpus has one sentence per line, often without a final mark; models add one.
            q = q[:-1]
            k = self.norm.find(q)
        while k >= 0 and len(out) < limit:
            out.append((self.idx[k], self.idx[k + len(q) - 1] + 1))
            k = self.norm.find(q, k + 1)
        return out


@lru_cache(maxsize=256)
def norm_text(text: str) -> NormText:
    return NormText(text)


def word_count(text: str) -> int:
    return len(text.split())


def clip(text: str, n: int = 160) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 1] + "…"
