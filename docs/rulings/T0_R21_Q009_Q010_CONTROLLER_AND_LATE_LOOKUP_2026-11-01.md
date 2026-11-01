# T0-R21: Answers to Q009 (S5 controller scope) and Q010 (PRE-2 late generation records) (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 14:55. **Answers:** `Q009_20261101T061323Z`, `Q010_20261101T064452Z`. No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds, schedules or vote logic.
> **State checked (14:49):** S = 1.30552212, F = 0, H = 23.70384238; slots 0/69; PRE-2 0/23 units, 8 paid calls all settled on OpenAI and the pinned model; PRE-1 recheck MATCH twice; S7 replays running (95 done), 0 HTTP 429.

## 1. Q009: Option 2

1. R0 edits `RUN\s5_controller.py` once:
   - remove `pid_alive`;
   - limit `harness_text` to the recorder file `model_call_receipts.jsonl` plus the captured `fab` stdout and stderr.
2. Save the new sha256 and the diff to `AUDIT\S5_CONTROLLER.md`, re-run the dry run with no paid call, and have R-AUDIT review it against T0-R19 §2.3.
   - **IN_SCOPE** → dispatch S5 without another question.
   - **OUT_OF_SCOPE** → AGENT-lane STOP and ask.
3. Log `DEVIATIONS.md` MINOR.

## 2. Q010: Option 2, plus how the 8 positions are scored

1. **Late-record wait (resume path and lookup only).** R-EVAL changes the PRE-2 driver's generation lookup so that HTTP 404 is retried every 30 to 60 seconds for up to 10 minutes. Only after that does the driver raise `ReconciliationPending` as it does now.
   - This matches prompt `25` §7.5: a not-found id is checked again at least 10 minutes later before any ceiling settlement.
   - A FOUND record is settled through the existing path.
   - A wrong provider or model means STOP `ROUTE_PIN_FAILED`.
   - Nothing else changes: prompts, bodies, pins, parsing, consensus, the 272k check, the retry layer, live-error handling and `fatal()`.
2. **The 8 settled positions** (L00003079, 081, 083, 085, 091, 093, 095, 097):
   - **verdict text stored in the journal or cache** → use it, and do not resend;
   - **no stored verdict text** → the call counts as one consumed attempt for that position. The resumed pass gives it exactly one retry (ledger kind `retry`), the same rule as T0-R16. If that retry fails, the position has no valid vote under `23` §2.
   - If the resume path cannot do this without a further change, extend the T0-R16 generic rule from "settled 408" to "settled with no stored verdict". That is within this ruling's scope.
   - Report how many of the 8 had stored text.
3. **Before relaunching:**
   - save the diff with before/after sha256 to `AUDIT\T0R21_LOOKUP_PATCH.diff`;
   - run a synthetic-journal test with no paid call (a delayed 404 then FOUND → settled with no raise; settled with no verdict → one retry);
   - R-AUDIT review;
   - `DEVIATIONS.md` MINOR;
   - then read `/api/v1/key` and relaunch the same launcher. Its sha256 must be unchanged; the patch lives in the driver or resume path, not the launcher.
4. If the generation lookup still returns 404 after the 10-minute wait on **3 or more positions within one hour**, that is an EVAL-lane STOP. It points to an OpenRouter-side problem, not late records.

## 3. Standing rule: narrowing fixes after an R-AUDIT scope finding

When R-AUDIT finds a script written under a ruling OUT_OF_SCOPE, and the fix **only removes or narrows** code (it deletes unused code, reads fewer files, writes fewer paths, makes fewer calls), the author may make that fix. R-AUDIT re-reviews it, and if it is IN_SCOPE the unit continues. Log it MINOR; no question file is needed. A fix that adds behavior still needs a ruling.
