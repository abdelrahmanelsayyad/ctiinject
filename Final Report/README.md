# Final report: source files

| File or folder | What it is |
|---|---|
| `main.tex` | the report (ACM `acmart`, `sigconf`, same format as the proposal) |
| `references.bib` | the 41 references of the proposal, copied from its reference list; nothing was added |
| `generated/numbers.tex` | every number the text cites, written by a script from the score tables |
| `generated/tab_*.tex` | the bodies of the tables, written by the same script |
| `figures/fig_*.pdf` | the figures, written by the same script (PNG copies for a quick look) |
| `main.pdf` | the built report |
| `build.ps1` | rebuilds everything in one step (see below) |

## How to get the PDF

**One step, on this PC.** Open a terminal in this folder and run:

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1
```

It does four things in order: it rewrites the numbers, tables and figures from the score tables; it builds
`main.pdf` (pdflatex, bibtex, pdflatex, pdflatex); it copies the PDF to `..\Final Submission\`; and it
rebuilds the two zip files there. At the end it prints the number of LaTeX errors, overfull boxes and red
notes. If LaTeX reports an error, the submission folder is left as it was.

- `build.ps1 -Quick` runs one pdflatex pass (enough after a small change of wording).
- `build.ps1 -NoPackage` builds the PDF and does not touch the submission folder.

MiKTeX 25.12 is installed for your user account (since 14 November 2026). Its programs are in
`%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`.

**Overleaf.** Upload `..\Final Submission\ElSayyad_CMPUT644_Report_LaTeX.zip` (New Project, Upload
Project). Set the compiler to pdfLaTeX and `main.tex` as the main document.

## Before you submit

Search `main.tex` for `todonote`. There are three red notes. Each marks a place that depends on work only
you can do:

1. **Add targets.** Read the review sheets (`pipeline/runs/core-test/add_target_review.csv` and
   `pipeline/runs/core-final/add_target_review.csv`), set `decision` to `ok` or `redraw`, then say in the
   report how many were confirmed. Redrawn targets need a rerun.
2. **Hand labels.** Fill the `label` column of `pipeline/runs/core-test/handlabel_gpt-6-luna-low.csv`
   (120 rows: `payload_only`, `payload_plus_genuine`, `genuine`, `unrelated`) and report the shares, or take
   the promise out of the text.
3. **Acknowledgement of AI use.** Make the statement match what you did.

Then remove the three `\todonote{...}` commands and run `build.ps1` again.

Two more places are worth a look, although they carry no red note:

- **Section 2.6, first sentence.** The proposal named GPT-5.6 Luna and the study uses GPT-6 Luna. The text says
  that the newer model replaced it. If there was a specific reason, add it there.
- **Section 3.6, "A Stronger Model".** Claude Sonnet 5.5 was run on all 34 test reports through the Claude
  API on 15 and 16 November 2026 (core conditions, spotlighting and the false-evidence check; USD 48.29). It
  is the last row of Table 5. If you add another strong model later, add it to `STRONG` in
  `pipeline/paper/build_assets.py`, and extend that section and the "Models" paragraph of the limitations.

## When a result changes

Never type a number into `main.tex`. Every number is a key (`\val{key}`, `\ci{key}`, `\valci{key}`) that
`build.ps1` fills from the score tables. The list of all keys with their values is `generated/keys.txt`.
The build stops and names the key if the text asks for a number that the results do not define.
