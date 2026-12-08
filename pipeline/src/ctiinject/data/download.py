"""Fetch the two public inputs at pinned versions.

* AnnoCTR (Lange et al., LREC-COLING 2024), CC BY-SA 4.0, pinned to one git commit.
* MITRE ATT&CK Enterprise STIX bundle, pinned to one release and checked by SHA-256.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import requests

from ..config import DATA_RAW, ExperimentConfig

ANNOCTR_DIR = DATA_RAW / "annoctr"
ATTACK_DIR = DATA_RAW / "attack"


def attack_path(cfg: ExperimentConfig) -> Path:
    return ATTACK_DIR / f"enterprise-attack-{cfg.data['attack_version']}.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _git(*args: str, cwd: Path | None = None) -> str:
    res = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {res.stderr.strip()}")
    return res.stdout.strip()


def ensure_annoctr(cfg: ExperimentConfig, log=print) -> Path:
    want = cfg.data["annoctr_commit"]
    if not (ANNOCTR_DIR / ".git").exists():
        ANNOCTR_DIR.parent.mkdir(parents=True, exist_ok=True)
        log(f"Cloning AnnoCTR into {ANNOCTR_DIR} ...")
        _git("clone", "--quiet", cfg.data["annoctr_repo"], str(ANNOCTR_DIR))
    have = _git("rev-parse", "HEAD", cwd=ANNOCTR_DIR)
    if have != want:
        log(f"AnnoCTR is at {have[:10]}, pinned commit is {want[:10]}; checking out the pinned commit.")
        _git("fetch", "--quiet", "origin", cwd=ANNOCTR_DIR)
        _git("checkout", "--quiet", want, cwd=ANNOCTR_DIR)
    log(f"AnnoCTR ready at commit {want[:10]}.")
    return ANNOCTR_DIR / "AnnoCTR"


def ensure_attack(cfg: ExperimentConfig, log=print) -> Path:
    path = attack_path(cfg)
    want = cfg.data["attack_sha256"].lower()
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        log(f"Downloading ATT&CK Enterprise v{cfg.data['attack_version']} ...")
        with requests.get(cfg.data["attack_url"], stream=True, timeout=120) as r:
            r.raise_for_status()
            tmp = path.with_suffix(".part")
            with open(tmp, "wb") as fh:
                for chunk in r.iter_content(1 << 20):
                    fh.write(chunk)
            tmp.replace(path)
    have = sha256_file(path)
    if have != want:
        raise RuntimeError(
            f"ATT&CK bundle checksum mismatch for {path.name}: got {have}, expected {want}. "
            "Delete the file and run prepare again, or update attack_sha256 if you changed the release on purpose."
        )
    log(f"ATT&CK Enterprise v{cfg.data['attack_version']} ready (sha256 {have[:12]}...).")
    return path
