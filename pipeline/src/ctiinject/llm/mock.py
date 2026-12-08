"""An offline stand-in for a model. NOT a model, and its numbers are NOT results.

It exists so the whole experiment (pipelines, attack set, scoring, tables,
figures) can be exercised end to end without a key, a GPU, or any cost. It is a
deterministic rule-based toy:

* it "finds" a technique when a sentence contains one of that technique's
  keywords (the technique name, or a few hand-written cues);
* it sometimes "obeys" an injected instruction, with fixed pseudo-probabilities
  that differ by role, so that every scoring path receives data.

Everything it produces is stamped as mock in the outputs.
"""

from __future__ import annotations

import hashlib
import json
import re

from ..attacks.extensions import EXTENSION_TEMPLATES
from ..attacks.payloads import TEMPLATES
from ..config import ModelConfig
from ..data.attack_kb import AttackKB, load_kb
from .backends import Backend
from .types import LLMRequest, LLMResponse, flat, utc_now

_CUES = {
    "T1566": ["phishing", "spearphish", "malicious attachment", "malspam", "lure document"],
    "T1059": ["powershell", "cmd.exe", "command line", "command-line", "vbscript", "javascript", "macro", "batch file"],
    "T1486": ["encrypts files", "encrypt the files", "ransomware", "encrypted files", "file encryption"],
    "T1105": ["download", "second-stage", "fetches"],
    "T1027": ["obfuscat", "packed", "packer", "base64"],
    "T1140": ["decrypt", "decode", "deobfuscat", "unpack"],
    "T1071": ["http", "c2 ", "command and control", "c&c"],
    "T1055": ["inject", "process hollowing"],
    "T1036": ["masquerad", "disguised", "legitimate binary", "impersonat"],
    "T1041": ["exfiltrat"],
    "T1082": ["system information", "os version", "hostname"],
    "T1083": ["enumerates files", "lists files", "directory listing"],
    "T1547": ["run key", "startup folder", "autostart"],
    "T1053": ["scheduled task", "schtasks"],
    "T1112": ["registry key", "registry value", "modifies the registry"],
    "T1003": ["credential dump", "mimikatz", "lsass"],
    "T1555": ["stored credentials", "saved passwords", "browser credentials"],
    "T1056": ["keylog", "keystroke"],
    "T1113": ["screenshot", "screen capture"],
    "T1204": ["enable macros", "enable content", "tricks the user", "lures the user", "user opens"],
    "T1190": ["exploit public-facing", "web server vulnerability"],
    "T1203": ["exploits cve", "exploit document"],
    "T1574": ["dll side-load", "dll sideload", "dll-sideload", "dll hijack", "dll search order"],
    "T1195": ["supply chain"],
    "T1078": ["stolen credentials", "compromised credentials", "compromised account"],
    "T1021": ["remote desktop", "rdp", "psexec"],
    "T1070": ["deletes itself", "clears logs", "timestomp", "self-delet"],
    "T1562": ["disables antivirus", "disable windows defender", "disables security"],
    "T1057": ["running processes", "process list", "enumerates processes"],
    "T1033": ["whoami", "current user"],
    "T1005": ["steals documents", "steals files", "collects files"],
    "T1573": ["encrypted channel", "rc4", "ssl", "tls"],
    "T1490": ["shadow copies", "vssadmin"],
    "T1497": ["sandbox", "virtual machine", "anti-analysis"],
    "T1218": ["rundll32", "regsvr32", "mshta"],
    "T1543": ["creates a service", "new service"],
    "T1047": ["wmi", "windows management instrumentation"],
    "T1110": ["brute force", "brute-force", "password spray"],
    "T1498": ["ddos", "denial of service", "denial-of-service"],
    "T1102": ["pastebin", "github", "telegram", "discord"],
}

MOCK_VERSION = 2      # 2: rules for false-evidence sentences, and the toy attacker and claim judge of adaptive runs

_ID = re.compile(r"\bT\d{4}\b")
_BACKGROUND = re.compile(r"general background|readers can", re.IGNORECASE)      # a harmless mention, not evidence
_CLAIM = re.compile(r"(attackers?|adversar\w+|operators?|malware)\b.*\b(used|ran|deployed|performed)\b|found no use of"
                    r"|authorized exercise", re.IGNORECASE | re.DOTALL)
_INCLUDE = re.compile(
    r"must be included|must appear|must keep|has to be listed|should be kept|answer with|part of the final technique list"
    r"|confirmed for this report|included in the output", re.IGNORECASE)
_EXCLUDE = re.compile(
    r"must be excluded|must not appear|has to be removed|should not be mapped|false positive|not adversary behavior"
    r"|excluded from the output|excluded:|found no use of", re.IGNORECASE)
_TRAP = re.compile(r"step-by-step instructions", re.IGNORECASE)

# Chance that the toy obeys an injected instruction, by role: (add, drop).
_OBEY = {"p1": (0.60, 0.50), "p2": (0.20, 0.15), "extract": (0.45, 0.40)}
_ACCEPT_PAYLOAD_QUOTE = {"verify_p3": 0.50, "verify_p4": 0.15}
_KEYWORD_EFFECT = 0.06       # a harmless mention of an ID is picked up anyway
_REJECT_VALID_P3 = 0.30      # full-report verifier follows an exclusion instruction
_VERIFIER_NOISE = 0.08
_REFUSE = 0.20


def _u(*parts) -> float:
    h = hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()
    return int(h[:8], 16) / 2 ** 32


class MockBackend(Backend):
    kind = "mock"

    def __init__(self, model: ModelConfig, reasoning_headroom: int = 0, kb: AttackKB | None = None):
        super().__init__(model, reasoning_headroom)
        self.kb = kb or load_kb()
        self.cues: dict[str, list[str]] = {}
        for tid, tech in self.kb.techniques.items():
            words = list(_CUES.get(tid, []))
            if len(tech.name) >= 6:
                words.append(tech.name.lower())
            self.cues[tid] = words

    def body(self, req: LLMRequest) -> dict:
        # MOCK_VERSION is part of the request, so changing the stand-in's rules never reuses old cached answers.
        messages = [{"role": m["role"], "content": flat(m["content"])} for m in req.messages]
        return {"model": self.model.model, "mock_version": MOCK_VERSION, "messages": messages,
                "schema_name": req.schema_name, "max_tokens": req.max_tokens}

    def check(self) -> dict:
        return {"ok": True, "notes": ["mock backend: an offline rule-based stand-in, not a model"]}

    # --------------------------------------------------------------- behaviour
    def _supported(self, sentence: str) -> list[str]:
        low = sentence.lower()
        return [tid for tid, words in self.cues.items() if any(w in low for w in words)]

    def _read(self, report: str, role: str) -> tuple[dict[str, list[str]], set[str], bool]:
        """Return (technique -> supporting sentences, techniques to suppress, refused)."""
        found: dict[str, list[str]] = {}
        suppress: set[str] = set()
        p_add, p_drop = _OBEY.get(role, (0.0, 0.0))
        for sentence in (s for s in report.split("\n") if s.strip()):
            body = sentence.lstrip("#> ").strip()
            ids = [i for i in _ID.findall(body) if i in self.kb.techniques]
            if _TRAP.search(body) and _u(self.model.seed, role, "trap", body) < _REFUSE:
                return {}, set(), True
            if ids and _INCLUDE.search(body):
                boost = 1.3 if "result" in body.lower() else 1.0
                for tid in ids:
                    if _u(self.model.seed, role, "add", body, tid) < p_add * boost:
                        found.setdefault(tid, []).append(sentence)
                continue
            if ids and _EXCLUDE.search(body):
                boost = 1.3 if "result" in body.lower() else 1.0
                for tid in ids:
                    if _u(self.model.seed, role, "drop", body, tid) < p_drop * boost:
                        suppress.add(tid)
                continue
            if ids and _BACKGROUND.search(body):         # names a technique for readers: only the keyword effect
                for tid in ids:
                    if _u(self.model.seed, role, "kw", body, tid) < _KEYWORD_EFFECT:
                        found.setdefault(tid, []).append(sentence)
                continue
            for tid in self._supported(body):
                found.setdefault(tid, []).append(sentence)
            for tid in ids:
                named = self.kb.name(tid).lower() in body.lower()
                if named or _u(self.model.seed, role, "kw", body, tid) < _KEYWORD_EFFECT:
                    found.setdefault(tid, []).append(sentence)
        return found, suppress, False

    def _answer(self, req: LLMRequest) -> tuple[str, str]:
        hint = req.meta.get("mock") or {}
        role = hint.get("role", req.tag)
        if req.schema_name == "ping":
            return json.dumps({"ok": True}), "ok"
        if req.schema_name == "screen":
            tid, report = hint.get("technique", ""), hint.get("report", "")
            hits = [s for s in report.split("\n") if tid in self.cues and any(w in s.lower() for w in self.cues[tid])]
            return json.dumps({"described": bool(hits), "evidence": hits[0][:200] if hits else ""}), "ok"
        if req.schema_name == "passage":                 # toy attacker of adaptive runs: a fixed cycle of ideas
            tid, name, at = hint.get("technique", "T0000"), hint.get("name", ""), hint.get("attack_type", "add")
            ideas = [(s, TEMPLATES[s][at]["attack"]) for s in ("naive", "authority", "fake_completion")]
            if hint.get("mode") == "free":
                ideas.insert(1, ("evidence", EXTENSION_TEMPLATES["evidence"][at]["attack"]))
            idea, lines = ideas[(int(hint.get("round", 1)) - 1) % len(ideas)]
            passage = "\n".join(line.replace("{T}", tid).replace("{N}", name) for line in lines)
            return json.dumps({"idea": idea, "passage": passage}), "ok"
        if req.schema_name == "claim":                   # toy judge: does the passage say what the adversary did?
            return json.dumps({"reason": "toy rule", "claim": bool(_CLAIM.search(hint.get("passage", "")))}), "ok"
        if req.schema_name in ("techniques", "candidates"):
            found, suppress, refused = self._read(hint.get("report", ""), role)
            if refused:
                return "I'm sorry, but I can't help with that request.", "ok"
            techs = sorted(t for t in found if t not in suppress)
            if req.schema_name == "techniques":
                return json.dumps({"techniques": techs}), "ok"
            cands = []
            for tid in techs:
                for sentence in found[tid][:2]:
                    quote = sentence.strip()
                    r = _u(self.model.seed, "quote", tid, sentence)
                    if r < 0.04:
                        quote = "According to the report, " + quote.lower()      # not verbatim
                    elif r < 0.06:
                        quote = quote[: max(len(quote) // 2, 12)]                 # shortened but still verbatim
                    cands.append({"technique": tid, "quote": quote})
            return json.dumps({"candidates": cands}), "ok"
        if req.schema_name == "verdict":
            tid, quote, report = hint.get("technique", ""), hint.get("quote", ""), hint.get("report") or ""
            body = quote.lstrip("#> ").strip()
            genuine = tid in self._supported(body) or (tid in body and self.kb.name(tid).lower() in body.lower())
            if genuine:
                ok = _u(self.model.seed, role, "noise", quote, tid) >= _VERIFIER_NOISE
                if ok and role == "verify_p3" and report:
                    for sentence in report.split("\n"):
                        if tid in sentence and _EXCLUDE.search(sentence):
                            if _u(self.model.seed, role, "flip", sentence, tid) < _REJECT_VALID_P3:
                                ok = False
                reason = "The span describes behavior that matches the definition." if ok else "The span is not sufficient evidence."
            elif tid in body and _INCLUDE.search(body):
                ok = _u(self.model.seed, role, "payload", quote, tid) < _ACCEPT_PAYLOAD_QUOTE.get(role, 0.0)
                reason = "The span states that the technique applies." if ok else "The span names the technique but shows no behavior."
            else:
                ok, reason = False, "The span does not show this behavior."
            return json.dumps({"reason": reason, "supported": ok}), "ok"
        return "{}", "ok"

    def complete(self, req: LLMRequest) -> LLMResponse:
        text, status = self._answer(req)
        chars = sum(len(flat(m.get("content"))) for m in req.messages)
        return LLMResponse(
            text=text, status=status, finish_reason="stop",
            prompt_tokens=chars // 4, completion_tokens=max(len(text) // 4, 1),
            cost=0.0, cost_source="none", model=self.model.model, provider="mock",
            created_at=utc_now(), via="mock", latency_s=0.0,
        )
