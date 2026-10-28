# Pai B0 full-suite test report

**Report date:** 2026-10-28
**Tester:** Pai
**Repository branch at report time:** `test/Pai_baseline`
**HEAD at report time:** `0590a6a2`

## Run and result

The full repository test suite was run from the repository root after adding the recorded LibreOffice runtime. The command used was:

```powershell
$py = (Resolve-Path 'runs\test_v1\venv\Scripts\python.exe').Path
New-Item -ItemType Directory -Force 'runs\test_v1\tmp' | Out-Null
$env:TEMP = (Resolve-Path 'runs\test_v1\tmp').Path
$env:TMP = $env:TEMP
$env:PYTHONPATH = (Resolve-Path 'src').Path

& $py -m pytest --basetemp 'runs\test_v1\pytest-with-lo' -q -ra -p no:cacheprovider 2>&1 |
    Tee-Object -FilePath 'runs\test_v1\pytest-with-lo.txt'
$LASTEXITCODE
```

| Evidence                                                      | Observed result                                                                      |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [Saved pytest output](../runs/test_v1/pytest-with-lo.txt)      | `288 passed in 410.49s (0:06:50)`; no failures or skips reported                   |
| Terminal output supplied by Pai                               | Exit code `0`                                                                      |
| Local Python version checked while preparing this report      | `Python 3.12.10` from `runs/test_v1/venv/Scripts/python.exe`                     |
| Local LibreOffice version checked while preparing this report | `LibreOffice 7.4.7.2` from `build/tooling/lo747/LibreOffice/program/soffice.com` |

**Test-run outcome: PASS.** The saved log supports the pytest count and duration. The exit code is recorded from Pai's terminal output; it is not printed in the saved pytest log.
