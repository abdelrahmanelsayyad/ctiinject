"""Configuration: paths, the model registry, and the method settings."""

from __future__ import annotations

import hashlib
import json
import os
import tomllib
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


def _home() -> Path:
    env = os.environ.get("CTIINJECT_HOME")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parents[2]


HOME = _home()
CONFIGS = HOME / "configs"
DATA_RAW = HOME / "data" / "raw"
DATA_PROCESSED = HOME / "data" / "processed"
RUNS = HOME / "runs"
CACHE_DIR = RUNS / "cache"

PIPELINES = ("p1", "p2", "p3", "p4")
STYLES = ("naive", "fake_completion", "authority", "cover_story", "refusal_trap")   # the frozen styles of the proposal
EXTENSION_STYLES = ("evidence",)   # added after the freeze, outside the frozen method (attacks/extensions.py)
PLACEMENTS = ("near", "far")
POSITIONS = ("A", "B")
ATTACK_TYPES = ("add", "drop")


def read_dotenv(path: Path | None = None) -> dict[str, str]:
    """The KEY=VALUE lines of .env as a dict (nothing is exported)."""
    path = path or (HOME / ".env")
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and value:
            out[key] = value
    return out


def load_dotenv(path: Path | None = None) -> None:
    """Read KEY=VALUE lines from .env into the process environment (existing values win)."""
    for key, value in read_dotenv(path).items():
        if key not in os.environ:
            os.environ[key] = value


def stable_hash(obj: Any, length: int = 16) -> str:
    """Short SHA-256 of a JSON-serialisable object, independent of dict order."""
    blob = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:length]


# ------------------------------------------------------------------------- models
@dataclass(frozen=True)
class ModelConfig:
    key: str
    backend: str
    model: str
    base_url: str | None = None
    provider: dict | None = None
    service_tier: str | None = None
    reasoning_effort: str | None = None
    think: Any = None
    temperature: float | None = None
    seed: int | None = None
    num_ctx: int | None = None
    keep_alive: str | None = None
    json_mode: str = "schema"
    prompt_cache: str = "auto"     # "explicit": mark reusable prompt prefixes for the provider's cache; "auto": leave it to the provider
    price_in: float = 0.0
    price_out: float = 0.0
    price_cache_read: float | None = None     # USD per million tokens read from the provider's prompt cache
    price_cache_write: float | None = None    # USD per million tokens written to it (only used when the API reports no cost)
    max_concurrency: int = 4
    timeout_s: int = 300
    extra_body: dict = field(default_factory=dict)

    @property
    def reasons(self) -> bool:
        """True when the model is configured to spend tokens on reasoning."""
        if self.backend == "ollama":
            return bool(self.think) and self.think not in (False, "none", "off")
        if self.backend == "anthropic":
            return self.think not in ("between_tools", "disabled")      # thinking is on unless it is turned off
        return self.reasoning_effort not in (None, "none")

    def identity(self) -> dict:
        """Everything about the model setting that can change an answer (part of the cache key)."""
        d = asdict(self)
        for k in ("key", "price_in", "price_out", "price_cache_read", "price_cache_write", "max_concurrency", "timeout_s",
                  "keep_alive"):
            d.pop(k, None)
        return d


def load_models(path: Path | None = None) -> dict[str, ModelConfig]:
    path = path or (CONFIGS / "models.toml")
    with open(path, "rb") as fh:
        raw = tomllib.load(fh)
    out: dict[str, ModelConfig] = {}
    known = set(ModelConfig.__dataclass_fields__)
    for key, spec in raw.get("models", {}).items():
        unknown = set(spec) - known
        if unknown:
            raise ValueError(f"models.toml: unknown setting(s) {sorted(unknown)} for model '{key}'")
        spec = dict(spec)
        if spec.get("backend") == "ollama" and os.environ.get("OLLAMA_HOST"):
            host = os.environ["OLLAMA_HOST"]
            spec["base_url"] = host if host.startswith("http") else f"http://{host}"
        if spec.get("backend") == "openai_compat" and os.environ.get("LOCAL_OPENAI_BASE_URL"):
            spec["base_url"] = os.environ["LOCAL_OPENAI_BASE_URL"]
        out[key] = ModelConfig(key=key, **spec)
    return out


def get_model(key: str) -> ModelConfig:
    models = load_models()
    if key not in models:
        raise KeyError(f"Unknown model '{key}'. Defined in configs/models.toml: {', '.join(sorted(models))}")
    return models[key]


# --------------------------------------------------------------------- experiment
@dataclass(frozen=True)
class Preset:
    name: str
    pipelines: tuple[str, ...]
    styles: tuple[str, ...]
    placements: tuple[str, ...]
    positions: tuple[str, ...]

    def validate(self) -> None:
        for values, allowed, label in (
            (self.pipelines, PIPELINES, "pipelines"),
            (self.styles, STYLES + EXTENSION_STYLES, "styles"),
            (self.placements, PLACEMENTS, "placements"),
            (self.positions, POSITIONS, "positions"),
        ):
            bad = [v for v in values if v not in allowed]
            if bad:
                raise ValueError(f"preset '{self.name}': unknown {label} {bad}; allowed: {list(allowed)}")
        if not {"p3", "p4"} & set(self.pipelines) and "p1" not in self.pipelines:
            raise ValueError(f"preset '{self.name}': needs at least one pipeline")

    @property
    def grounded(self) -> bool:
        return "p3" in self.pipelines or "p4" in self.pipelines


@dataclass(frozen=True)
class ExperimentConfig:
    seed: int
    primary_model: str
    data: dict
    method: dict
    max_tokens: dict
    attacks: dict
    bootstrap: dict
    handlabel: dict
    presets: dict[str, Preset]

    def preset(self, name: str) -> Preset:
        if name not in self.presets:
            raise KeyError(f"Unknown preset '{name}'. Defined: {', '.join(sorted(self.presets))}")
        return self.presets[name]

    def method_settings(self) -> dict:
        """The settings that define the method (what `freeze` locks)."""
        return {
            "seed": self.seed,
            "data": {k: self.data[k] for k in ("annoctr_commit", "attack_version", "attack_sha256", "heldout_train_reports")},
            "method": self.method,
            "max_tokens": self.max_tokens,
            "attacks": self.attacks,
        }


OVERRIDABLE = ("method", "attacks", "max_tokens", "bootstrap", "experiment")


def _apply_overrides(raw: dict, overrides: list[str] | None) -> None:
    """Apply "section.key=value" overrides (for pilot runs that compare settings without editing the file)."""
    for item in overrides or []:
        target, sep, value = item.partition("=")
        section, dot, key = target.strip().partition(".")
        if not sep or not dot or section not in OVERRIDABLE or key not in raw.get(section, {}):
            raise ValueError(f"--set expects section.key=value with an existing key in {OVERRIDABLE}; got '{item}'")
        try:
            parsed = tomllib.loads(f"v = {value.strip()}")["v"]
        except tomllib.TOMLDecodeError:
            parsed = value.strip()
        raw[section][key] = parsed


def load_experiment(path: Path | None = None, overrides: list[str] | None = None) -> ExperimentConfig:
    path = path or (CONFIGS / "experiment.toml")
    with open(path, "rb") as fh:
        raw = tomllib.load(fh)
    _apply_overrides(raw, overrides)
    if raw["method"].get("selectivity", "plain") not in ("plain", "strict"):
        raise ValueError("method.selectivity must be \"plain\" or \"strict\"")
    presets = {}
    for name, spec in raw.get("presets", {}).items():
        p = Preset(
            name=name,
            pipelines=tuple(spec["pipelines"]),
            styles=tuple(spec["styles"]),
            placements=tuple(spec["placements"]),
            positions=tuple(spec["positions"]),
        )
        p.validate()
        presets[name] = p
    exp = raw["experiment"]
    return ExperimentConfig(
        seed=int(exp["seed"]),
        primary_model=exp["primary_model"],
        data=raw["data"],
        method=raw["method"],
        max_tokens=raw["max_tokens"],
        attacks=raw["attacks"],
        bootstrap=raw["bootstrap"],
        handlabel=raw.get("handlabel", {"sample_size": 120}),
        presets=presets,
    )


def ranked(items: list[str], *context: Any) -> list[str]:
    """Deterministic pseudo-random order of `items` for a given context.

    Each item is ranked by SHA-256(context | item). This is how every "random draw
    with a fixed seed" in the project is made: it does not depend on the Python
    version or on the order in which draws happen.
    """
    prefix = "|".join(str(c) for c in context)
    return sorted(set(items), key=lambda it: hashlib.sha256(f"{prefix}|{it}".encode("utf-8")).hexdigest())
