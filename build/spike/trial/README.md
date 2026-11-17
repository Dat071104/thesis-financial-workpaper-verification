# Run 2 Part E trial package

Q3 fixed `TRIAL_MANIFEST.json` to 100 CR-06 DEV packs: five strata of 20 nondegenerate `SOLVED_MATCH` packs. `TRIAL_MANIFEST_A1_FALLBACK.json` preserves the Run 1 original-selection manifest for the advisor's A1 decision. The public packs are rebuilt locally with `python -m d4s2.part_e_trial`; gold stays in the ignored `private/` tree.

Q4 added `SCORING_RULES.md`, `PREPARER_PROMPT.md`, and a config template. Dat fills actual model IDs, first-party provider order, identical reasoning settings, and current prices in Q5. The template's `REPLACE` fields and zero prices block live mode. No paid call has been made.

The runner writes every reservation to the shared ignored `spike_out/part_e/ledger.jsonl` and flushes it before a call. Results and usage are flushed immediately afterward. The configured cap applies to all reservations in that ledger, including retries and previous run directories. Resume an interrupted run with the **same** output directory and the same config, prompt, and ledger. A call with an uncertain outcome is left pending and never repeated automatically; reconcile it before interpreting the pilot.

Fake mode exercises the 200 planned slots without network access. Live mode also requires `GATE R2 PASSED` in `GATES.md` and Dat's written GO, acknowledged with `--paid-go`. The paid pilot remains blocked until both exist. `Q4_MOCK_TEST_LOG.txt` records the UTF-8 mock-test result. The old capacity test still needs the absent Run 1 primary audit file; Dat owns the Run 2 capacity revision in Q5.

AI use: Codex assisted Pai with Q4 runner, scorer, documentation, and mock tests; Pai reviews and commits the work.
