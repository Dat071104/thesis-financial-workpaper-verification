# T0-R29: Decide by default. Only a short list of hard stops (2026-11-02)

> **Written by:** Claude (plan owner), 2026-11-02, at the owner's request ("hard blocks stay, but Grok is not a model that should stop and ask every time"). **Replaces** T0-R23 §1 and §2 and T0-R11 §2.1. T0-R23 §3–§4 (answer channel, reports) and every other ruling stay in force. No change to PREREG `23` science, prompt `25`, gates or pins.
> **Why:** Q001–Q015 show the executor's own recommendation was right in almost every case. Most of those questions only cost waiting time. The default is now inverted: **the executor decides, logs and continues**. It stops only on the hard list in §2.

## 1. Default: decide, log, continue

For anything not on the §2 list, R0 decides itself. This includes cases that are unclear, cases that repeat, and fixes to T0-written scripts. R0 follows these rules:

1. **Choose the most conservative option.** Pick the option that keeps the science unchanged, spends the least, and keeps the most evidence. When two options tie, prefer the one the executor would have recommended in a question file.
2. **Code changes in T0-written scripts** (launchers, controller, tiers, resume paths, watchers):
   - R-AUDIT reviews the diff against this ruling, and a test with no paid call passes;
   - save the diff and before/after sha256 to `AUDIT\`.
   - A change that would alter anything on the §2.4 list is a hard stop.
3. **Logging.** Each decision gets one line in `T0_STATE\DECISIONS.jsonl`, with `"basis": "T0-R29"` and a `"confidence"` field (`high` / `medium` / `low`). Decisions marked `medium` or `low` are also listed in `HUMAN\OUT\REVIEW_QUEUE.md` (date, lane, what, decision, evidence). The plan owner audits that queue afterwards and may reverse any item by ruling. A reversal never invalidates units that were run correctly under the decision in good faith; it applies from that point on.
4. **Repeats** are no longer a stop. If the same problem occurs a third time in one lane within 2 hours, R0 records the pattern in `REVIEW_QUEUE.md` and keeps the conservative handling.

## 2. Hard stops (the only reasons to stop and ask)

Each hard stop works as follows:
- write the Q file and `HUMAN\OUT\HARD_STOP_<UTC>.md`;
- pause only the affected lane, unless the item says campaign-wide;
- poll for an answer without a time limit (T0-R23 §3).

1. **Money (campaign-wide):**
   - the key's `limit_remaining` is below $4.00;
   - confirmed real spend runs more than 30% above the `E2_BUDGET_FACTS.md` projection (T0-R28 §2.5);
   - a settled cost is above its reservation ceiling;
   - any change to caps, admission, holds or existing ledger rows beyond what a ruling already authorized.
2. **Route (campaign-wide):** wrong provider or model (`ROUTE_PIN_FAILED`); HTTP 401, 402 or 403.
3. **Firewall (campaign-wide):** anything that would open, list or hash content in `SEALED_FINAL\`, the rubric or tests, or `EVAL\` outside R-EVAL.
4. **Science (lane):** a change to any of the following:
   - PREREG `23`, prompt `25`, the gates, k, seeds or the frozen schedule;
   - which slots, positions, tasks or replay units count;
   - vote prompts, bodies, parsing or consensus;
   - the harness, the grader or `build.py`.

   Applying an existing ruling's rule to a new case (precedent) is **not** a change.
5. **Irreversible (lane):**
   - deleting run data;
   - rewriting lines already logged;
   - removing containers or images that are not T0-created.

## 3. Reporting

No reports are needed while lanes run. `REVIEW_QUEUE.md`, the heartbeat and `DECISIONS.jsonl` are the record. When T0 ends, `HUMAN\OUT\T0_DONE_<UTC>.md` holds:
- the T0 report;
- every deviation;
- the count of decisions by confidence level.
