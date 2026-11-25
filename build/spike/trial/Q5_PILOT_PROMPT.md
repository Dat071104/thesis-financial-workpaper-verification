# Q5 pilot — task prompt

Usable by any session (Claude Code or Codex). Repo `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2`. Pull first, push after each commit. Python: `_upstream\fab\.venv\Scripts\python.exe` with `PYTHONUTF8=1` and `PYTHONPATH=src`. Write all repo files in English.

## Rules

- **No paid call** until `GATES.md` has a line beginning `GATE R2 PASSED` **and** Dat's written GO line. Then Dat types the paid commands himself.
- Never read, print or commit an API key or `.env`. The key is read only from the env var `PART_E_OPENROUTER_API_KEY`. It is Dat's dedicated OpenRouter key with a hard $5 limit.
- Do not edit the frozen files listed in `build/spike/CHECKER_FREEZE_R2.json`. Do not run `case_heldout_r2 --heldout`.
- Do not open `private/c2/` or `private/HUMAN_AUDIT_150_KEY.csv`. Dat is a C2 labeler.
- Every number in a report is copied from a script output, with the path cited.

## Part A — $0 work (do it now)

1. **Public trial packs.** Run `python -m d4s2.part_e_trial`. Check that `spike_out/part_e/public_packs.jsonl` matches `public_packs_sha256` in `TRIAL_MANIFEST.json` (100 items in 5 CR-06 strata).
2. **Config** `build/spike/trial/TRIAL_CONFIG.json`, copied from the template:
   - preparer_a: `deepseek/deepseek-v4.1-flash-1017`, family `deepseek`, provider order `["deepseek"]`.
   - preparer_b: `z-ai/glm-5.3-flash`, family `z-ai`, provider order `["z-ai"]`.
   - `allow_fallbacks: false`; identical `reasoning` for both (`{"enabled": false}`); the runner fixes temperature at 0.
   - Prices from OpenRouter's public models API (`https://openrouter.ai/api/v1/models`, no key needed) on the day. Record the date. 16 Nov reference: DeepSeek $0.30 in / $1.20 out, Z.ai $0.15 / $0.50 per million tokens. Check that both IDs exist and that the first-party provider serves them (`/api/v1/models/<id>/endpoints`). If an ID or provider is gone, stop and report.
   - Keep `spend_cap_usd` at or below `3.00`, which is under the $5 key limit.
3. **Fake run** with a separate ledger: `python -m d4s2.part_e_runner --config build/spike/trial/TRIAL_CONFIG.json --out-dir spike_out/part_e/fake_q5 --ledger-path spike_out/part_e/fake_q5_ledger.jsonl`. All 200 slots must complete with no network access.
4. **`build/spike/PILOT_ESTIMATE.md`**, produced by a small script `src/d4s2/part_e_estimate.py`:
   - Prompt size per call from the real 100 payloads plus `PREPARER_PROMPT.md`: mean, p95, max. Report bytes, and tokens estimated at bytes/3.5 with the estimate labelled as such. The smoke test later gives the real `usage`.
   - Cost of 100 × 2 calls with the max output of 256 tokens, plus 20%. Show it per model and in total, with price, date and provider.
   - The runner's own worst-case reservation (`_reserve`) for the whole trial, compared with `spend_cap_usd`.
   - A comparison against the $8 / $32 / $40 budgets.
5. **CR-06 capacity** (`src/d4s2/part_e_capacity_r2.py` → `build/spike/CAPACITY_CR06.md` + `.json`):
   - Uncapped yield: on the 20 DEV binders, build packs for **every** structurally eligible cell (`mappable_pool.full_pool_candidates`, no first-six cap), under CR-06 scope and under the original scope. Mask-check each pack, solve it, and classify with `case_builder_r2.audited_cases` (`audit.classify`).
   - Report per industry × family: eligible, built, SOLVED_MATCH non-degenerate, and mean per binder.
   - Generation success rate from `GENERATION_LOG.csv` plus `part_d_heldout_r2/generation_log.csv`. Do not use the run-1 held-out log, which is not on this branch.
   - Forecasts: TEST = 60 binders (30 per industry) with ≥ 6 usable cells each; TRAIN = 2,000 cells. CR-06 is primary and the original scope is sensitivity. Give the generation attempts needed. These are mean-yield projections, not guarantees.
6. **Old failing tests:**
   - `test_part_e.py` (4 tests) fails only because `spike_out/part_e/public_packs.jsonl` is missing locally. After step 1 they should pass; confirm this.
   - `test_part_e.py::test_capacity_uses_primary_nondegenerate_matches_and_separate_cr06` also reads the run-1 held-out log. Point the capacity test at the new CR-06 capacity module, or retire it with a one-line reason in the test.
   - `test_scope_selection.py::test_generation_log_counts_failures_and_logs_replacements_cr07` expects 27 and finds 37. Find out why. A wrong expected value is fixed in the test with a comment; a real regression is stopped and reported. Do not change frozen code.
   - Then run `pytest tests/spike` and save `build/spike/PYTEST_Q5.txt` in UTF-8.
7. **Commit and push**, then append an **R2 request** block to `GATES.md`: date, requester Dat, commit hash, and evidence paths (config, estimate, capacity, fake-run summary, test log). Do not write a pass line.

## Part B — R2 review (another session or Claude)

- Check the config against `_config(live=True)` rules without a key: two families, identical reasoning, positive prices, first-party order, no fallbacks.
- Re-run the estimate and capacity scripts; outputs must be identical.
- Check the test log. If all is fine, write `GATE R2 PASSED, <date>` in `GATES.md` with short reasons.

## Part C — paid, Dat types these himself

1. Dat writes one line in `GATES.md`: `Dat's GO for the Q5 pilot, <date>: key limit $5, cap $<spend_cap_usd>.`
2. Set the key only in the current shell: `$env:PART_E_OPENROUTER_API_KEY = '<key>'`.
3. Smoke test (2 calls, under $0.01): `python -m d4s2.part_e_runner --config build/spike/trial/TRIAL_CONFIG.json --live --paid-go --out-dir spike_out/part_e/pilot_q5 --max-new-calls 2`.
4. Inspect the 2 responses and their `usage`. If the format is wrong or a 4xx error appears, stop and fix the config in a fresh run directory.
5. Full pilot: rerun the same command **without** `--max-new-calls`, with the same out-dir, config and ledger.
6. Remove the key from the shell: `Remove-Item Env:PART_E_OPENROUTER_API_KEY`.

## Part D — score and report

- Score with `part_e_scorer` → `build/spike/trial/PILOT_RESULT.md`. Include:
  - per-model and per-stratum results;
  - actual spend from the ledger, with the ledger SHA-256;
  - errors and pending calls;
  - the forecast for gate (b), using the capacity file.
- Commit, push, and tick section 2 of `STEP3_CHECKLIST.md`.
