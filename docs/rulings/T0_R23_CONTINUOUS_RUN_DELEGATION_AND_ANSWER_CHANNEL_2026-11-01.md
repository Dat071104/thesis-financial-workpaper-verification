# T0-R23: Continuous run. Delegated decisions and a file answer channel (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 16:40, at the owner's request ("run without stopping for every answer"). No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds or the frozen schedule. Amends T0-R11 §2 (stop-and-ask) and §5 (reporting).
> **Why:** Q004–Q011 were all of a few repeating kinds (transient provider behavior, scope of a ruling-authorized script, tooling collisions, service restarts). Each one cost hours of waiting for the owner to relay text. This ruling (a) lets the executor decide those kinds itself and log them for audit, and (b) replaces relaying with a file channel the plan owner answers directly.

## 1. Delegated decisions: decide, log, continue (no question file)

R0 may decide the following itself. Each decision gets one `DEVIATIONS.md` line tagged `[T0-R23 §1.<n>]` and one `T0_STATE\DECISIONS.jsonl` line. That line holds: ts, lane, item, what happened, the decision, evidence paths, and cost effect. The plan owner audits these afterwards and may reverse any of them by ruling.

1. **Transient provider behavior:**
   - 408, 429, 5xx;
   - connection resets;
   - late generation records (404 that later resolves).

   Apply the existing retry and wait rules (T0-R15, T0-R21 §2, prompt `25` §7.3/§7.5). Extend a wait only up to 30 minutes in total.
2. **Service lifecycle:** restarting the ledger service, the container broker or a lane worker after a runtime cap, a crash or a machine restart, when no paid unit is in flight. If a unit was in flight, use the normal resume procedure.
3. **Narrowing fixes** (T0-R21 §3) to any script written under a ruling, with an R-AUDIT re-review. This includes serializing work that collides on a shared path or resource (fewer concurrent processes, never more).
4. **Resume-path fixes in T0-written scripts.** Allowed only when all three hold:
   - the fix makes a resumed unit skip work that is already settled or stored, or count a consumed attempt correctly under `23` §2 and the T0-R16 generic rule;
   - it does not change prompts, bodies, pins, parsing, consensus, OVERSIZE/272k, the retry limit or `fatal()` for live 401/402/403;
   - R-AUDIT reviews the diff and a test with no paid call passes.
5. **Void attempts caused by T0 tooling** (as in T0-R22 §2). Allowed only when all three hold:
   - the cause is a defect in a T0-written script, or an executor interrupt;
   - the cause is decided before any output of that attempt is read;
   - no artifact was accepted.

   Use the same handling as T0-R22 §2. Costs stay in the ledger.
6. **Unreadable files in ruling-added integrity checks** (T0-R20 §4).
7. **New output and log paths** for a new pass (T0-R18 §3).
8. **Lane-local ordering:** what to work on next inside a lane, and moving to the next registered step when a step finishes.
9. **Precedent (r2):** a case that is materially the same as one an earlier T0 ruling already decided. It must match on the same cause, the same kind of component and the same fix, and the fix must not touch any §2 item. Apply that ruling's decision and cite it in the `DECISIONS.jsonl` line (`precedent: T0-R<nn>`). Examples:
   - another settled call with no stored verdict → T0-R16/T0-R21 retry rule;
   - another prepare-stage collision → T0-R22 serialize and void;
   - another unreadable file in an added check → T0-R20.

   If you are unsure whether the match holds, it does not: ask.

## 2. Still STOP and ask (unchanged, campaign-wide or lane-local as T0-R19 §3)

1. **Money:**
   - any hard-cap or admission rule;
   - a stage hold that cannot cover the next reservation;
   - a spend mismatch confirmed under T0-R19 §4;
   - a settled cost above its ceiling;
   - any proposal to correct a ledger row or borrow across holds.
2. **Route:** wrong provider or model (`ROUTE_PIN_FAILED`); 401/402/403.
3. **Firewall:** anything that touches `SEALED_FINAL\`, the rubric or tests, or `EVAL\` outside R-EVAL, even indirectly.
4. **Science:**
   - any change to PREREG `23`, prompt `25`, gates, k, seeds, the schedule, or which slots, positions or tasks are counted;
   - any change to vote logic, prompts or bodies;
   - any change to the harness, the grader or `build.py`;
   - anything that adds behavior to a script.
5. **Unclear:** the case does not clearly fit a §1 item, or two rules conflict.
6. **Repeats:** the same §1 item has fired 3 times in one lane within 2 hours. That points to a real problem, not a transient one.

## 3. Answer channel (replaces relaying)

1. **When R0 must ask:** it writes the `Q<nnn>` file as now, and keeps working every lane the question does not hold (T0-R19 §3).
2. **The plan owner answers inside the Q file.** It appends:
   ```
   ## Answer
   ANSWER_ID: T0-R<nn>
   Source: docs\rulings\<file>.md
   Recorded by: plan owner (Claude), <UTC>
   ```
   It commits the ruling in the repo.
3. **R0 checks every open Q file** at each unit boundary, and **at least every 5 minutes** while any lane is held. It uses a short polling command (no busy loop; sleeps of 60 to 300 seconds).
4. **When an `## Answer` appears,** R0:
   - verifies that the Source file exists in `docs\rulings\` and is committed (`git log -- <file>`);
   - appends `Acknowledged by R0 <UTC>`;
   - applies the ruling.

   A pasted message from the owner remains valid too. If the two ever conflict, STOP and ask.
5. **R0 ends its turn only when** every lane is blocked or finished **and** no answer has arrived after **3 hours** of polling. Then it writes a combined report to `HUMAN\OUT\` and stops.

## 4. Reporting

The T0-R19 §6 / T0-R20 §5 / T0-R22 §4 reports go to `HUMAN\OUT\REPORT_<UTC>.md`. Writing them does not stop work. The heartbeat stays as T0-R19 §3.4, plus a count of `DECISIONS.jsonl` lines since the last heartbeat.
