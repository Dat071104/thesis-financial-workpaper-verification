# Pai mock demo

This CLI uses the repository's synthetic workbooks and a synthetic source file. It makes no API call and does not read FAB evaluator data. The `supported` mock is a canned, evidence-backed example; its repair is a demonstration, not a measured result.

From the repository root in PowerShell:

```powershell
$py = (Resolve-Path 'runs\test_v1\venv\Scripts\python.exe').Path
$env:PYTHONPATH = (Resolve-Path 'src').Path
& $py -m d4.demo ask 'What is Cash 2024?'
& $py -m d4.demo verify
```

`ask` displays matching excerpts with file, sheet, and cell or line. It does not invent an answer. `verify` runs the EIR pipeline with LibreOffice 7.4.7.2 and a scripted mock. It prints the new run directory under `runs/demo/` and writes:

- `workbook.xlsx`: new output workbook; the original W0 is hash-checked and never overwritten.
- `decisions.json`: complete machine-readable block decisions.
- `summary.txt`: location, before value, fresh candidate, resulting value, decision, and cited source per block.
- `mock_calls.json`: mock session records.
- `demo_run.json`: synthetic provenance and input/output hashes.
- `approval_log.jsonl`: initially empty; each human review action appends a dated entry.

After reviewing a run, record your action using the path printed by `verify`:

```powershell
& $py -m d4.demo review --run-dir 'runs\demo\<run-name>' --actor Pai --action approve --note 'Reviewed synthetic demo output'
```

`approve`, `reject`, and `escalate` are supported. Approval is blocked for an escalated or failed run, and the command verifies the saved workbook hash before logging an action. Logging approval records a human review; it does not change the workbook or certify real-world correctness.

Use `verify --mock-mode abstain` to see the conservative no-repair path. The resulting `ACCEPT_SCOPED` label, if shown, means only that no unresolved difference remains in the compared scope; it does not certify that W0 is correct. The demo run directory must be new and inside `runs/demo/`; `runs/` is Git-ignored.

On Windows, keep run paths short. If LibreOffice returns `INFRA_FAIL` / `RECALC_NO_WORKBOOK`, the demo keeps W0 unchanged and blocks approval; inspect the saved summary and retry into a new short directory under `runs/demo/`.
