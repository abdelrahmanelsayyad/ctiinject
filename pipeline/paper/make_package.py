"""Pack the source code and the results for submission.

    python paper/make_package.py --out "<folder>/ElSayyad_CMPUT644_Source.zip"
    python paper/make_package.py --latex "<report folder>" --out "<folder>/ElSayyad_CMPUT644_Report_LaTeX.zip"

The second form packs the LaTeX source of the report (text, references, generated numbers and tables,
figures) so that it can be uploaded to Overleaf.

What goes in: the code, the tests, the configuration with the frozen method, the runbook, the prepared
data (`data/processed`: the 120 reports and the ATT&CK knowledge base, about 2 MB, with their licence), the
call and cost totals (`runs/cost_summary.json`, in place of the ledgers in `runs/cache`), and
for every experiment its manifest, targets, review sheet, attack set with controls, score tables, figures,
the adaptive attempts and the stored outputs of every run (so every table can be rebuilt without a model
call or a download).

What stays out: `.env` (the API key), the Python environment, the response cache (1 GB of raw requests
and answers) and the raw downloads in `data/raw` (`ctiinject prepare` fetches them again).

The script refuses to write the archive if any file in it looks like it holds an API key.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
TOP = ["README.md", "PILOT_PROTOCOL.md", "pyproject.toml", "requirements.txt", ".env.example", ".gitignore", "ctiinject.cmd"]
FOLDERS = ["src", "tests", "configs", "paper"]
DATA = ["data/README.md", "data/LICENSE-AnnoCTR.txt", "data/processed/reports.json", "data/processed/attack_kb.json"]
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".venv", "cache", "_tmp"}
SKIP_NAMES = {".env", ".lock"}
SKIP_SUFFIXES = {".pyc", ".sqlite", ".sqlite-shm", ".sqlite-wal", ".tmp"}
KEY = re.compile(rb"sk-or-v1-[0-9a-f]{16,}|sk-ant-[A-Za-z0-9_-]{16,}|sk-[A-Za-z0-9]{32,}")


def wanted(path: Path) -> bool:
    rel = path.relative_to(HOME)
    if any(part in SKIP_DIRS or part.startswith("_tmp") or part.endswith(".egg-info") for part in rel.parts):
        return False
    return path.name not in SKIP_NAMES and path.suffix not in SKIP_SUFFIXES


def collect() -> list[Path]:
    files = [HOME / name for name in TOP if (HOME / name).exists()]
    missing = [name for name in DATA if not (HOME / name).exists()]
    if missing:
        raise SystemExit("prepared data missing (run `ctiinject prepare`): " + ", ".join(missing))
    files += [HOME / name for name in DATA]
    for folder in FOLDERS:
        files += [p for p in sorted((HOME / folder).rglob("*")) if p.is_file() and wanted(p)]
    runs = HOME / "runs"
    if (runs / "cost_summary.json").exists():
        files.append(runs / "cost_summary.json")  # call and cost totals, in place of the ledgers in runs/cache
    for exp in sorted(p for p in runs.iterdir() if p.is_dir() and p.name != "cache" and not p.name.startswith("_")):
        files += [p for p in sorted(exp.rglob("*")) if p.is_file() and wanted(p)]
    return files


def collect_report(folder: Path) -> list[Path]:
    """The files that LaTeX needs to build the report: the text, the references, the generated numbers and tables, the figures."""
    files = [folder / name for name in ("main.tex", "references.bib")]
    missing = [p for p in files if not p.exists()]
    if missing:
        raise SystemExit("not a report folder, missing: " + ", ".join(p.name for p in missing))
    files += sorted((folder / "generated").glob("*.tex"))
    files += sorted((folder / "figures").glob("*.pdf"))
    files += sorted((folder / "figures").glob("*.tex"))   # Figure 1 is drawn in TikZ
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-results", action="store_true", help="leave out runs/*/results (the stored outputs of every run)")
    ap.add_argument("--latex", metavar="FOLDER", help="pack the LaTeX source of the report in FOLDER instead of the code")
    args = ap.parse_args(argv)
    if args.latex:
        base = Path(args.latex).resolve()
        files = collect_report(base)
        prefix = Path()
    else:
        base = HOME
        files = collect()
        prefix = Path("pipeline")
        if args.no_results:
            files = [p for p in files if "results" not in p.relative_to(HOME).parts]
    leaks = [p for p in files if KEY.search(p.read_bytes())]
    if leaks:
        print("STOPPED: these files look like they hold an API key:\n  " + "\n  ".join(str(p) for p in leaks))
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in files:
            zf.write(p, (prefix / p.relative_to(base)).as_posix())
            total += p.stat().st_size
    print(f"{len(files)} files, {total / 1e6:.1f} MB before compression -> {out} ({out.stat().st_size / 1e6:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
