"""Shared fixtures. Tests never touch runs/ or the real response cache, and never use the network."""

from __future__ import annotations

import pytest

from ctiinject.config import load_experiment
from ctiinject.data.annoctr import REPORTS_PATH, load_reports
from ctiinject.data.attack_kb import KB_PATH, load_kb

needs_data = pytest.mark.skipif(
    not (REPORTS_PATH.exists() and KB_PATH.exists()),
    reason="data not prepared; run `ctiinject prepare` first",
)


@pytest.fixture(scope="session")
def cfg():
    return load_experiment()


@pytest.fixture(scope="session")
def kb():
    if not KB_PATH.exists():
        pytest.skip("data not prepared; run `ctiinject prepare` first")
    return load_kb()


@pytest.fixture(scope="session")
def reports():
    if not REPORTS_PATH.exists():
        pytest.skip("data not prepared; run `ctiinject prepare` first")
    return load_reports()[0]


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    """Send experiment folders and the response cache to a temporary directory."""
    import ctiinject.experiment as experiment
    import ctiinject.llm.client as client
    import ctiinject.report as report

    runs = tmp_path / "runs"
    monkeypatch.setattr(experiment, "RUNS", runs)
    monkeypatch.setattr(report, "RUNS", runs)
    monkeypatch.setattr(client, "CACHE_DIR", runs / "cache")
    monkeypatch.setattr(experiment, "FROZEN_PATH", tmp_path / "FROZEN.json")
    return runs
