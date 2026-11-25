# Q5 paid pilot — executor prompt (Codex or any session without memory)

Paste this whole file as the first message.

## Context

- Repo `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2`. **Do not run any git command.** The folder is a linked worktree whose git metadata is outside your writable area, and Claude syncs the branch and commits for you.
- Read `build/spike/STEP3_CHECKLIST.md` (rules and status) and `build/spike/trial/README.md` (runner behaviour).
- Gate R2 passed on 25 Nov and Dat's GO line is in `build/spike/GATES.md`. The $0 preparation is done: config `build/spike/trial/TRIAL_CONFIG.json`, `build/spike/PILOT_ESTIMATE.md` (expected $0.17, worst case $0.48, runner cap $3.00) and `build/spike/CAPACITY_CR06.md`.
- Python: `_upstream\fab\.venv\Scripts\python.exe`, with `$env:PYTHONUTF8='1'; $env:PYTHONPATH='src'`.
- `D:\GRADUATION_THESIS\AGENTS.md` (Groq key rotation) does **not** apply to this project.

## Hard rules

1. The key lives **outside the repo** in `D:\D4SpikeENV\openrouter_pilot.env`, as one line `PART_E_OPENROUTER_API_KEY=<key>`. Never print, `cat`, `Get-Content` to output, log, echo, copy or commit it, and never read any other `.env`. Each shell call starts fresh, so load the key **in the same command** as every step that needs it (the key check, the runner), with this prefix:
   ```powershell
   $env:PART_E_OPENROUTER_API_KEY = ((Get-Content 'D:\D4SpikeENV\openrouter_pilot.env' | Where-Object { $_ -match '^PART_E_OPENROUTER_API_KEY=' }) -split '=', 2)[1].Trim(); $env:PYTHONUTF8='1'; $env:PYTHONPATH='src';
   ```
   If the file or the line is missing, stop and ask Dat. To confirm it loaded, print only `[bool]$env:PART_E_OPENROUTER_API_KEY`.
2. Use exactly the commands below. Do not edit `TRIAL_CONFIG.json`, the runner, the scorer, the prompt, or any file listed in `build/spike/CHECKER_FREEZE_R2.json`.
3. Never delete or edit `spike_out/part_e/ledger.jsonl` or the run directory. A run is resumed only with the same `--out-dir` and config.
4. Never open `private/c2/` or `private/HUMAN_AUDIT_150_KEY.csv`.
5. **The runner's built-in retry policy is authorized**, as reviewed at gate R2: one automatic retry after 20 s on HTTP 408, 429 and 5xx, and an automatic stop with no result on other 4xx such as 400–404. Do not add retries of your own, and do not rerun the command after the runner stops on an error. Stop and report if the runner stops on an error, if any call is pending or uncertain, if spend exceeds $0.50, or if the model or provider in a response does not match the config.

## Steps

1. **Pre-flight ($0).**
   - Check that `spike_out/part_e/public_packs.jsonl` exists. If it does not, run `python -m d4s2.part_e_trial` and confirm its SHA-256 equals `public_packs_sha256` in `build/spike/trial/TRIAL_MANIFEST.json`.
   - The key check below is also the **network check**. If it fails because of the sandbox (no network, DNS or connection error), stop **before** the runner and tell Dat to allow network access for this session. Never start the runner without confirmed network access, because a blocked call can leave a pending ledger entry.
   - Check the key's own limit without printing the key: send a GET to `https://openrouter.ai/api/v1/key` with the bearer header. Record only `limit`, `usage` and `limit_remaining`. Stop if `limit` is null or above 5, unless Dat has written in `GATES.md` that a larger limit is accepted.
2. **Smoke test (2 calls):**
   `python -m d4s2.part_e_runner --config build/spike/trial/TRIAL_CONFIG.json --live --paid-go --out-dir spike_out/part_e/pilot_q5 --max-new-calls 2`
   - Check `spike_out/part_e/pilot_q5/responses.jsonl`. There must be 2 rows, both with HTTP success and non-empty content, and `usage` present with prompt and completion token counts.
   - Score them: `python -m d4s2.part_e_scorer --responses spike_out/part_e/pilot_q5/responses.jsonl --out-prefix spike_out/part_e/SMOKE_Q5`. Both must be scorable, meaning any outcome other than `INVALID_OUTPUT` caused by transport.
   - Compare the real `prompt_tokens` with the estimate in `PILOT_ESTIMATE.md`. If either call cost more than 3× the estimate per call, stop and report.
3. **Full pilot.** Run the **same** command without `--max-new-calls`. The runner resumes the same run and stops at 200 calls or at the cap.
4. **Score:** `python -m d4s2.part_e_scorer --responses spike_out/part_e/pilot_q5/responses.jsonl --out-prefix build/spike/trial/PILOT_SCORE`
5. **`build/spike/trial/PILOT_RESULT.md`.** Every number must come from a file, with its path. Include:
   - the run ID, the config, prompt and public-pack SHA-256 (from `STARTED.json`), and `RUN_SUMMARY.json`;
   - completed, pending and failed calls, and HTTP errors;
   - actual spend from the ledger and from the key's `usage` before and after, with the SHA-256 of `ledger.jsonl`;
   - the outcome counts per model × stratum (5 strata: manufacturing COPY / AGGREGATE / ARITHMETIC, staffing COPY / AGGREGATE) over the five outcomes in `SCORING_RULES.md`;
   - **Gate (b) forecast.**
     1. Per stratum, take the WRONG_VALUE rate per model. WRONG_VALUE is the only usable wrong draft.
     2. Take the capped CR-06 usable cells per binder for that stratum: the nondegenerate SOLVED_MATCH packs in `build/spike/part_d_dev_r2/pack_funnel.csv` (selection `cr06`), divided by 10 binders.
     3. Expected usable targets = Σ over strata of (rate × cells per binder × 30 binders of that industry), per model and averaged.
     4. Compare with the required ≥ 40. Show the formula and a binomial 95% interval for each rate. This is a projection, not a guarantee.
   - limitations: 20 items per stratum, DEV packs, and one run per model.
6. **Finish.**
   - Run `pytest tests/spike/test_part_e.py tests/spike/test_part_e_q4.py`.
   - Write the ledger SHA-256 into `PILOT_RESULT.md`. Do not commit anything: Claude reviews, then commits `PILOT_RESULT.md` and `PILOT_SCORE.*`. The ledger and the responses stay under the ignored `spike_out/`.
   - Tick section 2 of `STEP3_CHECKLIST.md` in the file only.
   - Report to Dat in chat: spend, the gate (b) number, and anything that deviated. Claude double-checks before R4.
7. Remind Dat that the key file `D:\D4SpikeENV\openrouter_pilot.env` stays outside the repo. Dat may delete it, or revoke the key on OpenRouter, after the pilot.
