READ-ONLY: do not edit, create or delete any files. Do not run the pipeline, the tests or any command
that calls a model or the network. Do not open or print `pipeline/.env` or any other file that may hold
an API key.

## What this is

A graduate course term-project report (security course, University of Alberta, Fall 2026), due this
week. Single author. The question: does evidence grounding protect LLM-based MITRE ATT&CK extraction
from threat reports against prompt injection? Four pipelines (P1 plain, P2 spotlighted, P3 grounded with
a full-report verifier, P4 grounded with a limited-context verifier), add and drop attacks with matched
controls, six model setups, plus an adaptive attacker and a false-evidence check. The reader is the
instructor, a security researcher.

## Files to read (paths from the project folder `C:\WORK\Ualberta Masters\644\Project`)

- `Final Report/main.tex`: the report. `\val{key}`, `\ci{key}` and `\valci{key}` print numbers that are
  generated from the results; look a key up in `Final Report/generated/keys.txt` (tab-separated).
- `Final Report/generated/tab_*.tex`: the tables. `Final Report/references.bib`: the references.
- The built PDF is in `Final Submission/`.
- `pipeline/data/README.md`, `pipeline/README.md` and `pipeline/paper/make_package.py`: what the code
  package contains and how to run it. The zip in `Final Submission/` is built from `pipeline/`.

Ignore the three red "Before submission" notes in the text. They mark manual checks the author is still
doing.

## What changed today

A work-distribution sentence in the acknowledgement; the prepared data (120 reports, ATT&CK knowledge
base) is now in the code package; a new Discussion paragraph "Why the models differ" with seven new
references; the spotlighting reference now points to its published version; the appendix "Reproducing
the Results" was updated.

## The course asks for

ACM double-column format; a full paper (abstract, introduction, full approach, experimental evaluation,
related work, discussion and limitations, conclusion); a specific threat model with stated assumptions and
scope; a setup described well enough to replicate; every claim backed by an experiment or a citation;
source code plus a small sample dataset the instructor can run; a work-distribution line in the
acknowledgement; and a description of how AI tools were used.

## Questions

1. Requirements: go through the list above. Which is missing or weak?
2. Support: name any sentence that the results or the cited source do not support. Look hard at the new
   "Why the models differ" paragraph. Does any number in the text disagree with a table or `keys.txt`?
3. Clarity: what would confuse a reader who sees it once (abstract, introduction, threat model, P1 to P4,
   net success)?
4. Cuts: what would you cut or shorten? The report is 15 pages.
5. Package: can the instructor run the code on the included data by following `pipeline/data/README.md`?
   Is anything missing?
6. What is the single weakest point a reviewer would attack, and the one change that would help most?

Answer in 400 words or less. Cite `main.tex` line numbers where you can. Be blunt. Don't write it for me.
