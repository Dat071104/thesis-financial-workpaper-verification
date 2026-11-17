# SUBMIT_LABELS.ps1 - owner only. Checks label files and hands them in to the T0 executor.
# Usage (PowerShell):  & "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\deliverables\team\grading_tool\SUBMIT_LABELS.ps1"
# What it does:
#   1. Looks for LABELS_<packet>_SV1.csv / _SV2.csv in your Downloads folder and in HUMAN\IN.
#   2. Checks FORMAT only (header, rows, ids, PASS/FAIL/UNSURE, whole minutes). It never reads any answer key
#      and never opens the content of Pai's labels for you to see.
#   3. Copies valid files from Downloads into HUMAN\IN (never overwrites a file already handed in).
#   4. When a round is complete and not yet scored, creates LABELS_READY.flag; then tell Claude, who gives the executor command.
#   Round 2 (T0-R35): labels are copied in only after the Study 1 addendum is frozen (PC-7). Round 2 never raises
#   the flag here: it goes lock -> reconcile together -> finalize (round2_reconcile.py), and finalize raises the flag.

$REPO = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification"
$H   = "$REPO\runs\FAB_D4_T0_2026-10-29\HUMAN"
$DL  = Join-Path $env:USERPROFILE "Downloads"
$IN  = Join-Path $H "IN"
$ADD = "$REPO\docs\plan\38_STUDY1_ADDENDUM.md"
$ADDSHA = "$REPO\docs\plan\38_STUDY1_ADDENDUM.sha256"
$ADD38B = "$REPO\docs\plan\38b_STUDY1_BREAK_CONFIRMATION.md"
$ADD38BSHA = "$REPO\docs\plan\38b_STUDY1_BREAK_CONFIRMATION.sha256"
$R2PY = "$REPO\runs\FAB_D4_T0_2026-10-29\T0_STATE\round2_reconcile.py"
$B38PY = "$REPO\runs\FAB_D4_T0_2026-10-29\T0_STATE\b38_reconcile.py"

function Test-AddendumFrozen {
  if (-not (Test-Path $ADD) -or -not (Test-Path $ADDSHA)) { return $false }
  $want = ((Get-Content $ADDSHA -TotalCount 1) -split '\s+')[0].ToLower()
  return ($want -eq (Get-FileHash $ADD -Algorithm SHA256).Hash.ToLower())
}
$addFrozen = Test-AddendumFrozen

function Test-38bPlanFrozen {
  if (-not (Test-Path $ADD38B) -or -not (Test-Path $ADD38BSHA)) { return $false }
  $want = ((Get-Content $ADD38BSHA -TotalCount 1) -split '\s+')[0].ToLower()
  return ($want -eq (Get-FileHash $ADD38B -Algorithm SHA256).Hash.ToLower())
}
$b38PlanFrozen = Test-38bPlanFrozen

function Test-Labels($f, $t) {
  $err = @()
  if ((Get-Content $f -TotalCount 1) -ne (Get-Content $t -TotalCount 1)) { $err += "header changed" }
  $rows = @(Import-Csv $f); $tr = @(Import-Csv $t)
  if ($rows.Count -ne $tr.Count) { $err += "rows: $($rows.Count), expected $($tr.Count)" }
  $labelCols = @($tr[0].PSObject.Properties.Name | Where-Object { $_ -like 'label*' -or $_ -like '*_label' })
  $hasMinutes = $tr.Count -gt 0 -and ($tr[0].PSObject.Properties.Name -contains 'minutes')
  for ($i = 0; $i -lt [Math]::Min($rows.Count, $tr.Count); $i++) {
    $r = $rows[$i]
    if ($r.item_id -ne $tr[$i].item_id -or $r.grader_id -ne $tr[$i].grader_id) { $err += "row $($i+1): item_id/grader_id changed" }
    foreach ($col in $labelCols) { if ($r.$col -cnotin @('PASS','FAIL','UNSURE')) { $err += "$($r.item_id): $col is empty or invalid" } }
    if ($hasMinutes -and ($r.minutes -notmatch '^[1-9][0-9]*$')) { $err += "$($r.item_id): minutes invalid" }
  }
  return ,$err
}

$rounds = [ordered]@{ "Round 38b" = @("B38"); "Round 1 (calibration)" = @("CALIB"); "Round 1b (calibration retake)" = @("CALIBR"); "Round 2 (Packets A and B)" = @("G1C","G2") }
# A round whose result file exists has been scored already; it never raises the flag again.
$scored = @{ "Round 1 (calibration)" = (Join-Path $H "OUT\CALIB_RESULT.json"); "Round 1b (calibration retake)" = (Join-Path $H "OUT\CALIBR_RESULT.json"); "Round 2 (Packets A and B)" = (Join-Path $H "RECONCILE\RECONCILE_RESULT.json"); "Round 38b" = (Join-Path $H "RECONCILE_38B\RECONCILE_RESULT.json") }
$status = @{}
Write-Host ""
foreach ($pk in "CALIB","CALIBR","G1C","G2","B38") {
  foreach ($sv in "SV1","SV2") {
    $name = "LABELS_${pk}_${sv}.csv"; $tpl = Join-Path $H "OUT\$pk\LABELS_TEMPLATE_$sv.csv"
    $inF = Join-Path $IN $name; $dlF = Join-Path $DL $name
    if (-not (Test-Path $tpl)) { $status["$pk$sv"] = $null; continue }
    if (Test-Path $inF) {
      $e = Test-Labels $inF $tpl
      if ($e.Count -eq 0) { $status["$pk$sv"] = $true; Write-Host "  OK      $name (already in HUMAN\IN)" -ForegroundColor Green }
      else { $status["$pk$sv"] = $false; Write-Host "  ERROR   $name in HUMAN\IN:" -ForegroundColor Red; $e | Select-Object -First 8 | ForEach-Object { Write-Host "          $_" } }
      if (Test-Path $dlF) { Write-Host "          (a copy in Downloads was NOT used: the file in HUMAN\IN is already handed in)" -ForegroundColor DarkGray }
    } elseif ((Test-Path $dlF) -and (($pk -in @("G1C","G2") -and -not $addFrozen) -or ($pk -eq "B38" -and -not $b38PlanFrozen))) {
      $status["$pk$sv"] = $null
      if ($pk -eq "B38") { Write-Host "  WAIT    $name is in Downloads, NOT copied: the 38b plan is not frozen. Keep the file; the owner will tell you when." -ForegroundColor Yellow }
      else { Write-Host "  WAIT    $name is in Downloads, NOT copied: the Study 1 addendum is not frozen yet (PC-7). Keep the file; Claude tells you when." -ForegroundColor Yellow }
    } elseif (Test-Path $dlF) {
      $e = Test-Labels $dlF $tpl
      if ($e.Count -eq 0) { Copy-Item $dlF $inF; $status["$pk$sv"] = $true; Write-Host "  OK      $name (copied from Downloads to HUMAN\IN)" -ForegroundColor Green }
      else { $status["$pk$sv"] = $false; Write-Host "  ERROR   $name in Downloads, NOT copied:" -ForegroundColor Red; $e | Select-Object -First 8 | ForEach-Object { Write-Host "          $_" } }
    } else { $status["$pk$sv"] = $null; Write-Host "  missing $name" -ForegroundColor DarkGray }
  }
}

Write-Host ""
$flag = Join-Path $IN "LABELS_READY.flag"
$ready = $null
foreach ($r in $rounds.Keys) {
  $need = foreach ($pk in $rounds[$r]) { "${pk}SV1"; "${pk}SV2" }
  $ok = @($need | Where-Object { $status[$_] -eq $true }).Count
  $isScored = $scored.Contains($r) -and (Test-Path $scored[$r])
  Write-Host ("  {0}: {1} of {2} files ready{3}" -f $r, $ok, $need.Count, $(if ($isScored) { " (already scored)" } else { "" }))
  if ($ok -eq $need.Count -and -not $isScored) { $ready = $r }
}
Write-Host ""
if ($ready -eq "Round 38b") {
  $locked = Test-Path (Join-Path $H "RECONCILE_38B\LOCK.json")
  if (-not $locked) {
    Write-Host "  NEXT (38b): lock the two independent files. Run in PowerShell:" -ForegroundColor Yellow
    Write-Host ('    C:\Python314\python.exe -I "' + $B38PY + '" lock')
  } else {
    Write-Host "  NEXT (38b): complete HUMAN\RECONCILE_38B\WORKSHEET_B38.csv together, then run:" -ForegroundColor Yellow
    Write-Host ('    C:\Python314\python.exe -I "' + $B38PY + '" finalize')
  }
  Write-Host "  38b does not create LABELS_READY.flag." -ForegroundColor Yellow
} elseif ($ready -eq "Round 2 (Packets A and B)") {
  $locked = Test-Path (Join-Path $H "RECONCILE\LOCK.json")
  if (-not $locked) {
    Write-Host "  NEXT (round 2, wave 2a): lock the four independent files. Run in PowerShell:" -ForegroundColor Yellow
    Write-Host "    C:\Python314\python.exe -I `"$R2PY`" lock"
    Write-Host "  Then send Claude the printed output. Do not discuss any item before the lock." -ForegroundColor Yellow
  } else {
    Write-Host "  NEXT (round 2, wave 2b): reconcile together in HUMAN\RECONCILE\WORKSHEET_G1C.csv and WORKSHEET_G2.csv (T0-R35 s4), then run:" -ForegroundColor Yellow
    Write-Host "    C:\Python314\python.exe -I `"$R2PY`" finalize"
  }
} elseif ($ready) {
  if (-not (Test-Path $flag)) { New-Item $flag -ItemType File | Out-Null; Write-Host "  Created LABELS_READY.flag" -ForegroundColor Green }
  else { Write-Host "  LABELS_READY.flag already exists" }
  Write-Host "  NEXT ($ready): tell Claude the files are in; Claude gives the executor command." -ForegroundColor Yellow
} else {
  Write-Host "  Not complete yet. Put the missing files in Downloads (or HUMAN\IN) and run this again." -ForegroundColor Yellow
}
Write-Host ""
