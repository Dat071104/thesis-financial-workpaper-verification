# W6 test environment

The frozen FAB environment remains under `_upstream/fab/.venv`. W6 used its Python 3.12.16 and pytest 9.1.1 for the spike suite. The full repository suite additionally needs packages absent from that environment, so W6 created the ignored `spike_out/w6_test_venv` with the same Python 3.12.16. Its `PYTHONPATH` points to `src`, `_upstream/fab/src`, and `_upstream/fab/.venv/Lib/site-packages`; the four missing direct dependencies were installed into the isolated environment from PyPI after the sandbox network restriction was lifted. The FAB source, FAB virtual environment, and `uv.lock` were not changed.

| Package in isolated environment | Version |
|---|---:|
| numpy | 2.5.4 |
| scipy | 1.18.1 |
| pypdf | 7.1.0 |
| reportlab | 5.1.0 |
| pillow (transitive) | 13.0.0 |
| charset-normalizer (transitive) | 3.5.2 |
| pip | 26.3 |

The exact test results are in `PYTEST_W6_SPIKE.txt` (101 passed) and `PYTEST_W6_FULL.txt` (227 passed, 14 skipped). The skipped tests require a recorded LibreOffice runtime that is unavailable here. No model API or paid trial was called.

PowerShell full-suite command from the repository root:

```powershell
$env:PYTHONPATH=(Resolve-Path src).Path + ';' + (Resolve-Path _upstream/fab/src).Path + ';' + (Resolve-Path _upstream/fab/.venv/Lib/site-packages).Path
$env:PYTHONUTF8='1'
spike_out/w6_test_venv/Scripts/python.exe -m pytest -q
```

For the spike suite, set `PYTHONPATH` to `(Resolve-Path src).Path` and run `_upstream/fab/.venv/Scripts/python.exe -m pytest tests/spike -q`.
