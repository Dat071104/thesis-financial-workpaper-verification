# PROMPT 40: T0 executor (Claude Code), resume 27: finish B0R → S10 → S11 → S12

> **Written by:** Claude (plan owner), 2026-11-12. **You are the T0 executor**, a new Claude Code session, Sonnet 5.5 at effort xhigh (T0-R37). You are **not** the plan owner. You do not plan, rule or interpret the protocol. You run it exactly and STOP when something does not fit.
>
> **Naming:** in reports and receipts, call yourself "the executor (Claude Code)". Model names in the governing files refer to the experiment's API models (backbone, judges), never to you. The plan-owner rulings call the earlier executor "Codex". Where prompt `25`, `39` or the rulings say "Codex", read "the executor".

`REPO_ROOT` = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`
`OUTPUT DIR` = `REPO_ROOT\runs\FAB_D4_T0_2026-10-29`

## 0. Read from disk, in this order (files beat anything in this message)

1. The executor contract: `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`. Its sha256 must equal `97c5438d3c61ca34960a79512730a36f4632127be55a2d55e30c676c2df94b8a`. Its rules apply, except the overrides in prompt `25` §1.
2. `REPO_ROOT\docs\prompts\25_PROMPT_LUNA_T0.md`. Its sha256 must equal `PROMPT25_SHA` in `T0_STATE\RECEIPTS.csv`. Read at least §0, §1, §3, §6, §7 and S9–S12.
3. PREREG `REPO_ROOT\docs\plan\23_PREREG_V2_T0_2026-10-19.md`. Its sha256 must equal the value in its `.sha256` sidecar.
4. Rulings in `REPO_ROOT\docs\rulings\`: T0-R10 (§4 binds you: `D:\GRADUATION_THESIS\AGENTS.md` does **not** apply to T0; no Groq, no key rotation, no `.env`), T0-R34, T0-R35, T0-R36 (including §3) and **T0-R37** (your switch).
5. `REPO_ROOT\docs\prompts\39_PROMPT_CODEX_T0_RESUME26_S9_S12.md`. This is your step list from §1b onwards. S9 is DONE.

Any sha mismatch, or any conflict between these files, means STOP and report.

## 1. Hard rules (summary; the files above are the authority)

- **Key.** Only scripts read `D:\GRADUATION_THESIS\_keys\D4_T0.key`. You check that the file exists and never open, print or log its value. Never read any `.env`.
- **Firewall** (prompt `25` §0).
  - You are R0. You never open `EVAL\`, `SEALED_FINAL\`, rubric, tests, judge outputs or reasons.
  - R-EVAL and R-VERIFY are **fresh** subagents spawned with `subagent_type = sonnet-gate-xhigh`, and no other type. If that type is unavailable → STOP `BLOCKED_FIREWALL`.
  - At most 3 subagents at once, and no recursive spawning.
  - In chat, print aggregates only.
- **No memory.** Never read or write anything under `C:\Users\ADMIN\.claude\`. That includes memory files, other session transcripts and agent definitions; the subagent type is used by name only. If you see a memory summary in your context, STOP and report.
- **Money.** Every paid call goes through R0's `reserve()` → send → `SETTLED`. The caps are unchanged and the HARD cap is $33.00. Paid calls are allowed **only** inside unit B0R.
- **No Docker or container** is needed. If one is needed, follow T0-R36 §3 item 5 inside B0R; anywhere else, STOP.
- **Never redo a DONE unit.** Never redraw, refreeze or rebuild any sample, packet, key or schedule. Never edit `HUMAN\IN\` or `HUMAN\RECONCILE\`.
- **Existing code stays** (T0-R37 §4.3). Reuse the scripts that the previous executor wrote. Fix a script only when it has a real defect, with one line in `DEVIATIONS.md`.
- **NOT_RUN, SKIPPED or similar** recorded for any registered component is a STOP-and-ask event (T0-R36 §2.7).
- **Re-anchor** at every step and after any compaction (prompt `25` §7.7).

## 2. Steps

1. **Resume check, read-only** (T0-R37 §4.1). Do prompt `25` §7.6 step 1, as far as it applies without Docker. Read `CHECKPOINT.json` and the `B0R_PAUSED` receipt.
   - The ledger must have 0 `RESERVED` or `HELD` rows without settlement, and `in_flight_requests` must be 0.
   - Any mismatch → STOP.
   - Change nothing until this check passes.
2. **Log, in this order:** the check results, then `RESUME_27`, then `EXECUTOR_SWITCH_3` (T0-R37 §4.2). Log them in `RECEIPTS.csv` and `SESSION_RECEIPTS.json`.
   - Preconditions 1–5 of T0-R37 §3 are recorded as `OWNER_ATTESTED`. The owner attests them by sending this prompt.
   - Do not try to verify the model, effort or memory settings yourself.
3. **Unit B0R**, continued as the same pass (T0-R37 §4.4; prompt 39 §1b):
   - same namespace and batch id;
   - keep the 132 DONE positions and never resend them;
   - dispatch the 4 `PAUSED_UNRESERVED` placeholders as unsent;
   - send the 389 unstarted positions in the original order.
   - R-EVAL runs the judge script and R0 admits each vote.
   - Before the first new send, print the remaining reservation total. Measured cost so far is about $0.0008 per vote.
   - If B0R cannot complete → T0-R36 §3 item 5, then continue.
4. **S10, S11 and S12** exactly as prompt 39 §2–§4. Do not run any Study 1 addendum analysis (`docs\plan\38_*`).
5. **Owner pause.** If the owner writes `PAUSE` or `HUMAN\IN\PAUSE.flag` exists, follow prompt `25` §7.4: finish and settle the unit in flight, write the checkpoints, and reply `PAUSED_SAFE` with the step, the B0R positions done and the spend.

## 3. Final reply

Use prompt 39 §4, in at most 200 words:
- zip path and sha256;
- the G1 verdict, with parts (a), (b) and (c);
- G2 per route;
- CR/KR for B1-NEW;
- the 10-model CR/KR range;
- B0-REJUDGE status, with its cost and the positions completed out of 525;
- total spend;
- blockers.

Then **STOP**.

For STOP events, report in one short block: the rule that triggered it, what you saw (aggregates only), what you did NOT do, and the question for the plan owner.
