# P-GEN-1 Part A — retained world and DEV generation

**Recorded:** 2026-11-12T15:19:12+07:00  
**Status:** PASS for Part A only. This is not the overall P-GEN-1 outcome.

## Source and implementation

- FAB source: `modus-audit/financial-audit-bench` at `fc8a5cc76f71c399a93b91ac7d0290ee188a356c`.
- `src/d4s2/gen_keep.py` runs the same six pinned FAB stages and calls FAB's manifest writer. On success it moves `sampled_world/`, `validation/`, and `planning/Financial Audit Planning Inputs.json` to `private/<industry>_<seed>/` instead of deleting them. It refuses existing output/private destinations.
- No FAB source file or `src/d4/` file was edited. `git diff --exit-code -- src/d4` passed.
- `_upstream/`, `spike_out/`, and `private/` are Git-ignored.

## Checks and results

| Requirement | Result | Evidence |
|---|---|---|
| Stock versus wrapper, three seeds × two industries | PASS: delivered file lists, manifest fields/artifact paths, and all supported visible artifact values matched | `tests/spike/test_gen_keep.py`; `7 passed in 461.43s` |
| Repeatability | PASS: repeated seed `7100000` gave the same `sampled_world.json` SHA-256 in both industries | `tests/spike/test_gen_keep.py` |
| No private files left in delivered binder | PASS for tested binders | `tests/spike/test_gen_keep.py` |
| 20 DEV binders, 10 per industry | PASS; all 20 rows verified by a second command run without regeneration | `build/spike/WORLD_MANIFEST_DEV.csv` |
| Generation time | Manufacturing mean 36.464 s (25.964–58.823); staffing mean 23.693 s (17.561–30.625) | `build/spike/WORLD_MANIFEST_DEV.csv` |

The CSV records seed, industry, run ID, four retained-file/tree hashes, seconds, and delivered artifact count. Its SHA-256 after generation was `87BA1CADDA55D7870996FDAC8DB1EA9AE174D9F89A3B77F9361FEC461D421EDF`. Private worlds and generated binders are local only.

## Reproduce

From the `d4-spike` root in PowerShell:

```powershell
$env:PYTHONPATH = (Resolve-Path 'src').Path
& '_upstream\fab\.venv\Scripts\python.exe' -m pytest 'tests\spike\test_gen_keep.py' -q -ra -x -p no:cacheprovider --basetemp 'spike_out\pytest-part-a-full'
& '_upstream\fab\.venv\Scripts\python.exe' -m d4s2.part_a
```

The DEV command verifies existing binders and manifest hashes on a repeat invocation. The pytest command needs a new `--basetemp` path if rerun because pytest may replace its previous temporary directory.

## Scope

This verifies generator equivalence and world retention. Exact-answer templates and displayed-pack solvability are **Part B and Part C** and have not been claimed here. The held-out checker seed range was not used.
