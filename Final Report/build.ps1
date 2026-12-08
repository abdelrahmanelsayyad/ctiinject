param([switch]$NoPackage, [switch]$Quick)
# Rebuilds everything that is submitted, in one step:
#   1. numbers, tables and figures from the score tables (pipeline\paper\build_assets.py)
#   2. main.pdf with MiKTeX (pdflatex, bibtex, pdflatex, pdflatex)
#   3. the copy of the PDF and the two archives in "Final Submission"
# Run it from any folder:   powershell -ExecutionPolicy Bypass -File build.ps1
#   -Quick      one pdflatex pass only (enough after a small change of text)
#   -NoPackage  build the PDF and stop

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$project = Split-Path -Parent $here
$pipeline = Join-Path $project "pipeline"
$submit = Join-Path $project "Final Submission"
$py = Join-Path $pipeline ".venv\Scripts\python.exe"
$bin = Join-Path $env:LOCALAPPDATA "Programs\MiKTeX\miktex\bin\x64"
if (-not (Test-Path $py)) { "The Python environment is missing: $py"; exit 1 }
if (-not (Test-Path (Join-Path $bin "pdflatex.exe"))) { "MiKTeX is not installed at $bin"; exit 1 }

"=== 1. numbers, tables, figures"
& $py (Join-Path $pipeline "paper\build_assets.py") --out $here --check (Join-Path $here "main.tex")
if ($LASTEXITCODE -ne 0) { "build_assets.py failed (exit $LASTEXITCODE). Nothing else was done."; exit 1 }

"=== 2. PDF"
$env:PATH = "$bin;$env:PATH"
Push-Location $here
try {
    $steps = if ($Quick) { @("pdflatex") } else { @("pdflatex", "bibtex", "pdflatex", "pdflatex") }
    foreach ($s in $steps) {
        if ($s -eq "bibtex") { & (Join-Path $bin "bibtex.exe") main | Out-Null }
        else { & (Join-Path $bin "pdflatex.exe") -interaction=nonstopmode -file-line-error main.tex | Out-Null }
        "{0}: exit {1}" -f $s, $LASTEXITCODE
    }
    $log = Get-Content main.log
    $errors = @($log | Select-String -Pattern "^(!|.*\.tex:\d+: )")
    $undefined = @($log | Select-String -Pattern "Citation .* undefined|Reference .* undefined|multiply defined")
    $overfull = @($log | Select-String -Pattern "^Overfull \\[hv]box")
    $missing = @($log | Select-String -Pattern "\[missing: ")
    "errors: {0}   undefined references: {1}   overfull boxes: {2}   missing numbers: {3}" -f $errors.Count, $undefined.Count, $overfull.Count, $missing.Count
    ($errors + $undefined + $overfull + $missing) | Select-Object -First 30 | ForEach-Object { "  " + $_.Line }
    $log | Select-String -Pattern "^Output written" | ForEach-Object { $_.Line }
    $notes = (Select-String -Path main.tex -Pattern "^[^%]*\\todonote\{" | Measure-Object).Count
    "red notes that are still in the text: $notes"
}
finally { Pop-Location }
if ($errors.Count -gt 0 -or $missing.Count -gt 0) { "The PDF has errors. The submission folder was not changed."; exit 1 }
if ($NoPackage) { exit 0 }

"=== 3. submission folder"
New-Item -ItemType Directory -Force $submit | Out-Null
Copy-Item (Join-Path $here "main.pdf") (Join-Path $submit "ElSayyad_CMPUT644_Final_Report.pdf") -Force
"copied the PDF"
& $py (Join-Path $pipeline "paper\make_package.py") --latex $here --out (Join-Path $submit "ElSayyad_CMPUT644_Report_LaTeX.zip")
if ($LASTEXITCODE -ne 0) { "the LaTeX archive was not written"; exit 1 }
& $py (Join-Path $pipeline "paper\make_package.py") --out (Join-Path $submit "ElSayyad_CMPUT644_Source.zip")
if ($LASTEXITCODE -ne 0) { "the source archive was not written"; exit 1 }
Get-ChildItem $submit | ForEach-Object { "{0,-44} {1,12:N0} bytes  {2}" -f $_.Name, $_.Length, $_.LastWriteTime }
