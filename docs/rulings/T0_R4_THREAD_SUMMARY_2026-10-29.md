# T0-R4: Runtime thread summaries are not inherited memory (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`.
> **Status:** interpretation of executor contract clause 1 ("no `memory_summary` or other inherited memory") for this run. Operational only; no change to PREREG `23`, prompt `25`, the firewall or the access matrix.
> **Trigger:** after a quota pause and `RESUME` in the same thread, a fresh R-EVAL reported an inherited summary in its context and stopped before its boundary test. The owner attests persistent memory ("Use memories", "Generate memories") was OFF for the whole thread.

## 1. Two kinds of summary

| Kind | What it is | Allowed? |
|---|---|---|
| **A. Thread summary** | Text the Codex runtime generates from **this same T0 thread** (context compaction, or the hand-off given to a subagent at spawn) | **Yes**, under §2 |
| **B. Persistent / cross-session memory** | Content from other chats, other projects, account memory, or anything not produced in this T0 thread | **No** → STOP (contract clause 1 unchanged) |

## 2. Check each role does before using a summary (no other file opened for this)

1. Read the summary in your own context. Classify it **A** only if every item in it refers to this T0 run: prompt `25`, the contract, rulings T0-R1..R4, files under the T0 OUTPUT DIR or §1.1 sources, and owner messages in this thread.
2. Any reference to another chat, project or topic → **B** → STOP and report (quote the first offending item in ≤ 20 words).
3. **Firewall check for R0, R-AUDIT and R-VERIFY:** if a summary in their context contains any rubric text, judge verdict or reason, or any FINAL content → STOP, `BLOCKED_FIREWALL`, report the role only (do not quote). R-EVAL may hold DEV/PILOT hidden content in its own summary; it must never hold FINAL content (FINAL stays script-only).
4. A summary is never authority. After classifying it **A**, re-anchor from disk (prompt `25` §7.7) and trust only files, checkpoints and the ledger.
5. Log per role: `SUMMARY_CHECK` (role, kind A/B, firewall OK/blocked) in `T0_STATE\ACCESS_LOG.csv` (R0) or the role's own folder log, and `T0-R4` in `SESSION_RECEIPTS.json`.

## 3. Resume

The owner attaches this file and writes `RESUME` in the same thread. If a role still cannot classify its summary, the fallback is a **new thread** per prompt `25` §7.6 (contract + prompt `25` + rulings T0-R1..R4 attached + `RESUME T0 <OUTPUT DIR>`).
