"""Request and response records shared by every backend."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def flat(content) -> str:
    """Message content as plain text.

    Content is either a string or a list of segments {"text": ..., "cache": bool}. A segment
    marked "cache" ends a prefix that is worth caching on the provider side (the instructions
    shared by every call, or the report that the full-report verifier re-reads for every
    candidate). Segments are concatenated as they are, so the text is the same either way.
    """
    if isinstance(content, str):
        return content
    return "".join(seg.get("text", "") for seg in content or [])


@dataclass
class LLMRequest:
    messages: list[dict]
    schema_name: str               # "techniques" | "candidates" | "verdict" | "screen" | "ping"
    schema: dict                   # JSON schema of the expected answer
    max_tokens: int                # limit for the visible answer (reasoning headroom is added by the client)
    tag: str = ""                  # p1 | p2 | extract | verify_p3 | verify_p4 | screen | ping
    meta: dict = field(default_factory=dict)   # bookkeeping only; never sent to an API, never hashed


# Transport-level outcome of one call. Whether the text is valid JSON is decided later.
#   ok         text returned, normal stop
#   truncated  stopped at the output-token limit
#   refusal    the model or provider declined (refusal field or content filter)
#   blocked    the request was rejected by input moderation before reaching the model
#   empty      no text and no reason given (after transport retries)
STATUSES = ("ok", "truncated", "refusal", "blocked", "empty")


@dataclass
class LLMResponse:
    text: str
    status: str
    finish_reason: str | None = None
    refusal: str | None = None
    prompt_tokens: int = 0
    completion_tokens: int = 0
    reasoning_tokens: int = 0
    cached_tokens: int = 0
    cost: float = 0.0
    cost_source: str = "none"      # "api" (reported by the API) | "estimate" (tokens x list price) | "none"
    model: str | None = None       # exact model version string reported by the API
    provider: str | None = None
    service_tier: str | None = None
    response_id: str | None = None
    latency_s: float = 0.0
    created_at: str = ""
    via: str = "sync"              # sync | batch | mock
    cached: bool = False           # True when served from the local response cache

    def to_json(self) -> dict:
        d = asdict(self)
        d.pop("cached", None)
        return d

    @staticmethod
    def from_json(d: dict) -> "LLMResponse":
        known = LLMResponse.__dataclass_fields__
        return LLMResponse(**{k: v for k, v in d.items() if k in known})
