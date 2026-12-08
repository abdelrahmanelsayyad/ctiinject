param([string]$Pptx, [string]$Spec, [string]$Pdf = "", [string]$PngDir = "")
# Turns the shape names written by build_final.py into PowerPoint animations, sets the slide transitions from
# spec.json, saves the deck, and optionally exports a PDF and one PNG per slide.
# Name format of an animated shape: A|step|order|effect|mode|delay|duration
#   step 0 plays on slide entry; step n is the n-th click. The first shape of a step starts it; the others
#   follow "with" or "after" the previous one. PowerPoint is closed afterwards only if this script started it.
$ErrorActionPreference = "Stop"
$effects = @{ fade = 10; float = 39; zoom = 48; appear = 1; wipeup = 22; wiperight = 22; wipedown = 22; wipeleft = 22 }
# Wipe "from" side: msoAnimDirectionDown (3) is saved as presetSubtype 4 = from the bottom (bars grow upward),
# msoAnimDirectionLeft (4) as presetSubtype 8 = from the left (text is revealed left to right).
$dirs = @{ wipeup = 3; wiperight = 4; wipedown = 1; wipeleft = 2 }
$durs = @{ fade = 0.5; float = 0.6; zoom = 0.5; appear = 0.0; wipeup = 0.7; wiperight = 0.7; wipedown = 0.7; wipeleft = 0.7 }
$trans = @{ morph = 3954; fade = 3849; push = 3855 }
$specList = Get-Content $Spec -Raw -Encoding UTF8 | ConvertFrom-Json
$wasRunning = @(Get-Process | Where-Object { $_.ProcessName -eq 'POWERPNT' }).Count -gt 0
$app = New-Object -ComObject PowerPoint.Application
try {
    $p = $app.Presentations.Open($Pptx, 0, 0, 0)
    $report = @()
    foreach ($s in $p.Slides) {
        $seq = $s.TimeLine.MainSequence
        for ($i = $seq.Count; $i -ge 1; $i--) { $seq.Item($i).Delete() }
        $items = @()
        foreach ($sh in $s.Shapes) {
            if ($sh.Name -like "A|*") {
                $f = $sh.Name.Split("|")
                $items += [pscustomobject]@{ Shape = $sh; Step = [int]$f[1]; Order = [int]$f[2]; Effect = $f[3]; Mode = $f[4];
                                             Delay = [double]::Parse($f[5], [Globalization.CultureInfo]::InvariantCulture);
                                             Dur = [double]::Parse($f[6], [Globalization.CultureInfo]::InvariantCulture) }
            }
        }
        $items = @($items | Sort-Object Step, Order)
        $prev = -1
        $clicks = 0
        foreach ($it in $items) {
            if ($it.Step -ne $prev) {
                if ($it.Step -eq 0) { $trig = 3 } else { $trig = 1; $clicks++ }
            } elseif ($it.Mode -eq "after") { $trig = 3 } else { $trig = 2 }
            $e = $seq.AddEffect($it.Shape, $effects[$it.Effect], 0, $trig)
            if ($dirs.ContainsKey($it.Effect)) { $e.EffectParameters.Direction = $dirs[$it.Effect] }
            $d = if ($it.Dur -gt 0) { $it.Dur } else { $durs[$it.Effect] }
            if ($d -gt 0) { $e.Timing.Duration = $d }
            if ($it.Delay -gt 0) { $e.Timing.TriggerDelayTime = $it.Delay }
            $prev = $it.Step
        }
        $t = $specList[$s.SlideIndex - 1]
        $s.SlideShowTransition.EntryEffect = $trans[$t.kind]
        $s.SlideShowTransition.Duration = [double]$t.seconds
        $report += "{0,2}: {1,-5} {2,3} effects, {3} clicks" -f $s.SlideIndex, $t.kind, $seq.Count, $clicks
    }
    $p.Save()
    if ($PngDir) {
        if (Test-Path $PngDir) { Get-ChildItem $PngDir -File | Remove-Item -Force -Confirm:$false }
        else { New-Item -ItemType Directory -Force $PngDir | Out-Null }
        $p.Export($PngDir, "PNG", 1920, 1080)
    }
    if ($Pdf) { $p.SaveAs($Pdf, 32) }
    $p.Close()
    $report
}
finally {
    if (-not $wasRunning) { $app.Quit() }
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
