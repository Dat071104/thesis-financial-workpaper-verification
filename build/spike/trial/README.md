# Run 2 Part E trial package

Q3 fixed `TRIAL_MANIFEST.json` to 100 CR-06 DEV packs: five strata of 20 nondegenerate `SOLVED_MATCH` packs. `TRIAL_MANIFEST_A1_FALLBACK.json` preserves the Run 1 original-selection manifest as a record; E-3 retired that fallback. The public packs are rebuilt locally with `python -m d4s2.part_e_trial`; gold stays in the ignored `private/` tree.

Q4 added `SCORING_RULES.md`, `PREPARER_PROMPT.md`, and a config template. Dat fills actual model IDs, first-party provider order, identical reasoning settings, and current prices in Q5. The template's `REPLACE` fields and zero prices block live mode. No paid call has been made.

The runner writes every reservation to the shared ignored `spike_out/part_e/ledger.jsonl` and flushes it before a call. Results and usage are flushed immediately afterward. The configured cap applies to all reservations in that ledger, including retries and previous run directories. Resume an interrupted run with the **same** output directory and the same config, prompt, and ledger. A call with an uncertain outcome is left pending and never repeated automatically; reconcile it before interpreting the pilot.

Fake mode exercises the 200 planned slots without network access and requires `--ledger-path` pointing away from the live pilot ledger. For example, use `--out-dir spike_out/part_e/fake_run_new --ledger-path spike_out/part_e/fake_ledger.jsonl`. Live mode also requires `GATE R2 PASSED` in `GATES.md` and Dat's written GO, acknowledged with `--paid-go`. The paid pilot remains blocked until both exist.

For the approved live smoke test, Dat uses the completed Q5 config, the normal live ledger, one output directory, and `--max-new-calls 2`. This caps reservations in that run at two, including retries; repeating the same flag on resume cannot add more. After inspecting those responses, Dat resumes with the **same** output directory and config, omitting `--max-new-calls`; the existing run ID and ledger continue. On non-retryable HTTP errors (including 400–404), the runner logs the status and a short redacted body, writes no result, and stops. A fresh corrected run may retry a pair only if all its prior attempts ended in such a rejection. HTTP 408, 429 and 5xx get one retry after 20 seconds. See `Q4_R2_FIX_TEST_LOG.txt` for offline verification.

AI use: Codex assisted Pai with Q4 runner, scorer, documentation, and mock tests; Pai reviews and commits the work.
