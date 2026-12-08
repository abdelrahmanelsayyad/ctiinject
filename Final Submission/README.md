# What is in this folder

| File | What it is |
|---|---|
| `ElSayyad_CMPUT644_Final_Report.pdf` | the report, built from `..\Final Report\main.tex` |
| `ElSayyad_CMPUT644_Source.zip` | the source code and sample data that the course asks for with the final report: pipeline, tests, configuration with the frozen method, the prepared data (120 AnnoCTR reports and the ATT&CK knowledge base, `pipeline/data/`), attack sets with controls, score tables, stored outputs of every run. `pipeline/data/README.md` shows how to run it with no key and no download. It does not hold the API key file or the response cache. |
| `ElSayyad_CMPUT644_Report_LaTeX.zip` | the LaTeX source of the report, ready to upload to Overleaf |

## Before you submit

The PDF still has three red notes. Each marks something only you can do. They are listed in
`..\Final Report\README.md`. After you clear them, build everything again (next section).

## How the files are rebuilt

One command rebuilds the PDF and both zip files and puts them here:

```powershell
powershell -ExecutionPolicy Bypass -File "..\Final Report\build.ps1"
```
