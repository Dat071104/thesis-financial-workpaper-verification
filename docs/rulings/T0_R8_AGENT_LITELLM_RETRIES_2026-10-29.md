# T0-R8: LiteLLM retries inside agent runs (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Clarifies prompt `25` §3 and PREREG `23` §2, §7.1; no change to gates, caps or steps.
> **Trigger:** executor question: the working-copy harness makes LiteLLM retry, so one reservation may cover several HTTP attempts; T0-R6 forbids harness changes without a ruling.

## 1. Ruling: no harness change; the retry rule is per layer

- **Do not disable or change the LiteLLM retries.** The harness is fixed by PREREG `23` §1 (registered patches 1–3 plus the recorder; "no other changes"). E0 ran with the same retries, and every condition (B1-NEW, FRESH, FRESH-s2) gets the same harness, so the contrast stays clean. A retry-disable override would be an unregistered fifth change.
- **"One retry layer, at most 2 HTTP attempts" applies to judge vote positions** (`23` §2; toolchain fix (d) in prompt `25`). It does not apply to the model calls inside an agent run.
- **The agent unit is the run.** One `RESERVED` row per run at the $1.50 ceiling (`23` §7.1). All HTTP attempts inside the run, LiteLLM retries included, are covered by that reservation. `--max-model-calls 200` still bounds the run. The registered agent retry stays: one whole-run retry of the same slot, only if there is no artifact, under a **new** reservation.

## 2. Settling an agent run

1. Settle by the sum of the costs of **every** `generation_id` in the recorder JSONL for that run, via `/api/v1/generation`.
2. If the recorder shows any attempt without a `generation_id` (timeout, dropped connection, unknown outcome) → settle that run at the ceiling, `SETTLED_CEILING` ($1.50). This is conservative.
3. Any 401/402/403 in the recorder or harness log → STOP the campaign (prompt `25` §3), whatever LiteLLM did.
4. If a settled run is above $1.50 → STOP and report (the ceiling is wrong; no further agent reservations until a ruling).

## 3. Log

- `DEVIATIONS.md`: none needed (clarification, no change). Record "T0-R8 applied" in `SESSION_RECEIPTS.json`.
