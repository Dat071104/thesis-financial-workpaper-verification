# B0 runbook

Work only in `D:\GRADUATION_THESIS\d4-build`, on `build/sol-dev`. The original main checkout stays on main. No evaluator test, rubric, criterion verdict, credential file, PILOT artifact or FINAL artifact is needed. `tests/` here contains only builder-authored synthetic tests.

The recorded Python interpreter is `.venv\Scripts\python.exe` (3.14.4). Package and LibreOffice versions are in TOOLING_PROVENANCE.json. Use workspace-local TEMP/TMP:

```powershell
$env:TEMP = (Resolve-Path -LiteralPath 'build\tmp').Path
$env:TMP = $env:TEMP
$env:PYTHONPATH = 'src'
```

For tests, choose a new temporary directory inside build/ and verify its resolved path before passing it to pytest, because pytest can clean its base directory:

```powershell
$testTemp = [IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'build\pytest-new-run'))
if (-not $testTemp.StartsWith((Get-Location).Path + '\build\')) { throw 'Invalid test boundary' }
.\.venv\Scripts\python.exe -m pytest --basetemp $testTemp -q
```

Run only the already certified DEV export with a new output folder:

```powershell
.\.venv\Scripts\python.exe -m d4.cli.suite --receipt build/EXPORT_RECEIPT_B0.json --output build/DEV_NEW_MOCK_RUN --soffice build/tooling/lo747/LibreOffice/program/soffice.com --cache build/recalc_dev_cache
```

This command uses canned mocks only. Its MOCK_FRESH files are synthetic mutations for exercising the pipeline, not new independent FRESH draws. The source W0 files remain immutable. B3_FIX_CHECK and test ledgers are diagnostics; simulated transport costs must never enter the real experiment ledger.

`build/verify_boundaries.py` checks network/key boundaries in source. `build/validate_synthetic.py` runs only fake outcomes, saves its declared assumptions and raw simulation counts, and opens no evaluator input. `build/verify_b3_dev.py` verifies planted arithmetic faults on certified DEV workbooks. No command in this runbook starts PhaseB1.

Before B1, the owner must fund the D4-BUILD key with its $20 hard limit, T0 must provide its audited E2 DEV export, and Claude must not have ruled G2 NO-GO. The builder must enter the fresh export context and pin T0's exact provider/model/effort/token settings. Stop admission at $16. No fallback model/provider/route is allowed. Official FAB review/FRESH harness integration and actual DEV cost calibration remain B1 work.

The independent partner writes black-box tests and the demo. Do not send the partner evaluator criteria, scores or grading packets from this build. PARAMS_SNAPSHOT_B0 is input to the combined SV2 pre-grade snapshot; it is not a claim that the missing partner file list has already been certified.
