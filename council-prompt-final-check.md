READ-ONLY: do not edit, create or delete any files. Do not run the pipeline, the tests or any command
that calls a model or the network. Do not open or print `pipeline/.env` or any other file that may hold
an API key.

## What this is

A graduate course term-project report (security course, University of Alberta, Fall 2026), due in five
days. Single author. The question: does evidence grounding protect LLM-based MITRE ATT&CK extraction
from threat reports against prompt injection? Four pipelines (P1 plain, P2 spotlighted, P3 grounded with
a full-report verifier, P4 grounded with a limited-context verifier), add and drop attacks with matched
controls, six model setups, plus an adaptive attacker and a false-evidence check. The reader is the
instructor, a security researcher. This is the final check before submission.

## Files to read (paths from the project folder `C:\WORK\Ualberta Masters\644\Project`)

- `Final Report/main.tex`: the report. `\val{key}`, `\ci{key}` and `\valci{key}` print numbers that are
  generated from the results; look a key up in `Final Report/generated/keys.txt` (tab-separated).
- `Final Report/generated/tab_*.tex`: the tables. `Final Report/figures/fig_pipeline.tex`: Figure 1
  (TikZ). `Final Report/references.bib`: the references.
- The built PDF: `Final Submission/ElSayyad_CMPUT644_Final_Report.pdf` (15 pages).
- Your earlier review of this report and what was done about it: `council-round1.md`.

## What changed since your last review

- The points marked "fixed" in `council-round1.md` were applied.
- The three red "Before submission" notes are gone: the hand check of the add targets and the
  hand-labelled sample of cited spans are now stated as not done.
- Figure 1 is new (a TikZ pipeline diagram).
- The code is public on GitHub; the link is in contribution (3) and in the appendix "Reproducing the
  Results".
- Repeated and bookkeeping text was trimmed (16 to 15 pages).
- The acknowledgement was rewritten: a work-distribution line and a shorter statement of how AI tools
  were used.

## Questions

1. Errors: any number in the text that disagrees with a table or `keys.txt`, any contradiction between
   sections, any broken reference, caption or figure.
2. Support: any sentence that the results or the cited source do not support.
3. Clarity: what would confuse a reader who sees it once?
4. Cuts: anything still repeated or not needed?
5. Course requirements: ACM double column; a full paper (abstract, introduction, approach, evaluation,
   related work, discussion and limitations, conclusion); a threat model with assumptions and scope; a
   setup described well enough to replicate; every claim backed by an experiment or a citation; code
   and a small sample dataset; a work-distribution line; a description of how AI tools were used.
   Anything missing or weak?
6. If you could change one thing before submission, what would it be?

Answer in 400 words or less. Cite `main.tex` line numbers where you can. Be blunt. Don't write it for me.
