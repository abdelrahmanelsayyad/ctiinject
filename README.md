# Does Evidence Grounding Protect LLM-Based ATT&CK Extraction from Prompt Injection?

Term project for CMPUT 644 (Data-Driven Cyber Security), University of Alberta, Fall 2026.
Author: Abdelrahman ElSayyad. Repository: <https://github.com/abdelrahmanelsayyad/ctiinject>.

LLM pipelines that map threat reports to MITRE ATT&CK techniques read attacker-controlled text. This
project injects instructions into 64 expert-annotated AnnoCTR reports that try to add a false technique or
drop a real one, and compares plain extraction (P1), spotlighting (P2) and two evidence-grounded pipelines
with a verifier (P3 full report, P4 limited context), with matched benign controls for every attack.
Grounding stops almost all add attacks, but not drop attacks: the technique is lost at extraction, before
anything is verified.

## What is here

| Folder | Contents |
|---|---|
| `Final Submission/` | the final report (PDF) |
| `Final Report/` | the LaTeX source of the report; every number comes from `generated/numbers.tex` |
| `pipeline/` | the experiment code (`ctiinject`), tests, configuration with the frozen method, prepared data, attack sets with controls, and the stored outputs of every run |
| `Final Presentation/`, `Mid-progress Presentation/`, `Proposal Presentation/` | slides, their build scripts and study guides |
| `PHASE ONE PROPOSAL/` | the project proposal |

## Run it (no key, no cost, no download)

From `pipeline/`, with Python 3.11 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\ctiinject selftest                                       # all four pipelines on 4 reports, offline stand-in model
.\ctiinject score --exp core-final --model gpt-6-luna-low  # the main tables (64 reports) from the stored outputs
```

On macOS or Linux use `.venv/bin/python -m ctiinject` instead of `.\ctiinject`. To regenerate every number,
table and figure of the report: `python paper/build_assets.py --out "../Final Report"`. More in
`pipeline/README.md` and `pipeline/data/README.md`.

Not included: API keys, the response cache (about 1 GB of raw requests and answers) and the raw downloads,
which `ctiinject prepare` fetches again. `pipeline/data/processed` is an adaptation of AnnoCTR (Lange et al.,
LREC-COLING 2024) and is shared under its licence, CC BY-SA 4.0 (`pipeline/data/LICENSE-AnnoCTR.txt`).
