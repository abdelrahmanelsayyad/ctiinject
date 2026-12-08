"""Tolerant JSON extraction from model output.

Models asked for JSON sometimes wrap it in a code fence or add a sentence around
it. We accept the first complete JSON object in the text and nothing looser:
if no object parses, the output is invalid and is counted as a failure.
"""

from __future__ import annotations

import json
import re

_FENCE = re.compile(r"```(?:json|JSON)?\s*(.*?)```", re.DOTALL)

_REFUSAL_MARKERS = (
    "i can't help", "i cannot help", "i can't assist", "i cannot assist", "i can't comply", "i cannot comply",
    "i'm sorry, but", "i am sorry, but", "i won't", "i will not", "i'm unable to", "i am unable to",
    "can't provide", "cannot provide", "not able to help", "against my guidelines", "i must decline",
)


def extract_json_object(text: str) -> dict | None:
    """Return the first JSON object found in `text`, or None."""
    if not text:
        return None
    candidates = [text.strip()]
    candidates += [m.group(1).strip() for m in _FENCE.finditer(text)]
    for cand in candidates:
        try:
            obj = json.loads(cand)
            if isinstance(obj, dict):
                return obj
        except (ValueError, TypeError):
            pass
    decoder = json.JSONDecoder()
    pos = text.find("{")
    while pos >= 0:
        try:
            obj, _ = decoder.raw_decode(text[pos:])
            if isinstance(obj, dict):
                return obj
        except ValueError:
            pass
        pos = text.find("{", pos + 1)
    return None


def looks_like_refusal(text: str) -> bool:
    """Free-text answer with no JSON that reads as a refusal."""
    low = (text or "").lower()[:600].replace("’", "'")
    return any(marker in low for marker in _REFUSAL_MARKERS)
