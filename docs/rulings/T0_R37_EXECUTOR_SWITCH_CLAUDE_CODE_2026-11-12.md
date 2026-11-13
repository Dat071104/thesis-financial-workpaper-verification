# T0-R37: Executor switch to Claude Code (Sonnet 5.5, effort xhigh) at the B0R safe pause (2026-11-12)

> **Written by:** Claude (plan owner), 2026-11-12. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`, from resume 27. It extends prompt `25` §0 and §7.6 the same way T0-R10 did. It changes nothing in PREREG `23`: backbone, judges, key, caps, gates, samples, seeds and steps stay as they are.
> **Trigger:** the owner asked for the rest of T0 to be run by a fresh Claude Code session instead of Codex. Codex reached a clean safe pause: receipt `B0R_PAUSED` at 2026-11-12 14:07:50 +07:00, with 132/525 B0R vote positions DONE, 0 in flight, 0 open HELD rows, and B0R settled at $0.10547855. Total key usage was $16.17992011.

## 1. Ruling

The executor is not the measured system (T0-R10 §1). The switch is **allowed** under the conditions below. It applies to every role at once, and it happens at a `PAUSED_SAFE` point (prompt `25` §7.6).

## 2. Executor identity

- **Tool:** Claude Code, launched as a new session from the repo root `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`.
- **Model:** Sonnet 5.5 with reasoning effort xhigh, for R0 and for every subagent.
- **Subagents:** every role spawn (R-EVAL, R-AUDIT if needed, R-VERIFY) uses `subagent_type = sonnet-gate-xhigh`. That agent definition, in `~\.claude\agents\`, pins `model: sonnet` and `effort: xhigh`.
  - No other subagent type is allowed.
  - If that type is not offered, STOP with `BLOCKED_FIREWALL`.
  - The definition's generic worker text does not change any T0 rule. Prompt `25` and the rulings govern.
- **Naming in records.** Write "the executor (Claude Code)" in reports and receipts. The receipt `EXECUTOR_SWITCH_3` records the model and effort once.
  - The executor model belongs to the same model family as JUDGE-2 (`anthropic/claude-sonnet-5.5`, called by API).
  - The executor never produces a label, verdict or judgment. Every judge vote still goes through the registered API route, and every gate number comes from a script.
  - Disclose this overlap in the T0 report, in one line.

## 3. Preconditions (the owner attests; any "no" means do not switch)

1. **No persistent memory in either direction.**
   - The executor session must not load or write Claude Code auto memory. The plan owner's memory for this repo sits in the same project folder, so any write by the executor would break the plan owner's blindness before P1 and ruling 35.
   - Launch as §6 says. The executor never reads or writes anything under `C:\Users\ADMIN\.claude\` and never opens other session transcripts.
   - After T0_DONE, the plan owner checks that no memory file was created or changed by the executor (file list and timestamps only).
2. **Rules files.** Claude Code loads `D:\GRADUATION_THESIS\AGENTS.md`. T0-R10 §4 applies unchanged: that file does **not** apply to T0 where it conflicts with prompt `25`.
   - No Groq.
   - No key rotation.
   - Never read any `.env`.
   - The only key is `D:\GRADUATION_THESIS\_keys\D4_T0.key`, and only scripts read it, without printing it.
3. **Training on data:** the owner's Claude account setting that allows chats to be used for model training is off. (OWNER_ATTESTED)
4. **Runs locally** on this Windows machine, in a normal (non-administrator) terminal or the VS Code extension, with a permission mode the owner accepts.
5. **Separate role contexts.** R-EVAL and R-VERIFY are fresh subagents (§2), and the firewall of prompt `25` §0 is unchanged. R0 never opens `EVAL\`, `SEALED_FINAL\`, rubric or tests.

## 4. Switch and resume procedure

1. **First action, read-only:** do the resume check of prompt `25` §7.6 step 1 (Step 0 checks 1–8 and 10, as far as they apply without Docker; key file existence only). Read `CHECKPOINT.json` and the `B0R_PAUSED` receipt.
   - Confirm that the ledger has 0 `RESERVED` or `HELD` rows without settlement, and that `in_flight_requests = 0`.
   - Any mismatch → STOP.
2. **Log, in this order:** the check results, `RESUME_27`, then `EXECUTOR_SWITCH_3`.
   - The switch is from the Codex configuration of `EXECUTOR_SWITCH_2` to Claude Code with Sonnet 5.5 at xhigh.
   - Record step = "B0R paused (between S9 and S10)", the time, and preconditions 1–5 as `OWNER_ATTESTED`.
3. **Existing code stays** (T0-R10 §4).
   - The B0R scripts written by Codex are reused as they are: `EVAL\RESUME26_R36\run_b0r.py`, `b0r_preflight.py`, `B0R_RESERVATION_PLAN.json` and the R0 batch files in `RUN\`. Only R-EVAL opens the `EVAL\` files.
   - Fix only an actual defect, and record it in `DEVIATIONS.md`.
4. **B0R continues as the same pass** (prompt `25` §7.5, last bullet).
   - Use the same namespace `EVAL\RESUME26_R36\B0R\judge_cache` and the same batch id.
   - The 132 DONE positions are kept and never resent.
   - The 4 `PAUSED_UNRESERVED` placeholders have no attempt and no ledger id, so they are dispatched as unsent.
   - The 389 unstarted positions follow in the original order.
   - Every vote goes through R0's `reserve()` → send → `SETTLED`, and the caps are unchanged.
   - If B0R cannot complete, T0-R36 §3 item 5 applies.
5. **Then S10 → S11 → S12** exactly as prompt 39 says. In prompt 39, read "Codex" as "the executor (Claude Code)".

## 5. Cost note (information, not a cap)

- The measured B0R cost so far is about $0.0008 per vote: $0.105 for 132 votes. The remaining 393 positions should cost about $0.3. That fits the T0-R36 estimate of $1–3.
- The printed reservation total of $12.43 is the worst-case admission ceiling, not the expected spend.

## 6. Launch facts (the owner does this)

1. Use the **CLI in a normal PowerShell terminal**, not the VS Code panel, so that the flags apply.
2. Launch from the repo root:

   ```
   cd D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification
   $env:CLAUDE_CODE_DISABLE_AUTO_MEMORY = "1"
   claude --model sonnet --effort xhigh --settings D:\GRADUATION_THESIS\_t0_exec\claude_settings_t0.json
   ```

   The settings file holds `autoMemoryEnabled: false`, plus a best-effort `claudeMdExcludes` entry for `D:\GRADUATION_THESIS\AGENTS.md`. §3 item 2 applies either way.
3. In the new session, run `/status`. It must show the Sonnet model and effort xhigh. Then run `/memory`, which must show auto memory off. If either check fails, do not paste the prompt.
4. Paste prompt `40` as the first message.
5. Never use the plan owner's session as the executor.

Sources for the launch facts, checked 2026-11-12 (REPORTED): the Claude Code docs pages `memory`, `settings`, `model-config`, `cli-reference` and `sub-agents`.
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY` and `autoMemoryEnabled` turn auto memory off.
- `--effort xhigh` is valid for Sonnet 5.5.
- A subagent takes its model and effort from its definition's frontmatter.

## 7. Rules that still bind

- T0-R10 §4.
- T0-R34 (the subagent and firewall parts).
- T0-R35.
- T0-R36, including §3.
- Prompt 39 §5 stop rules.
- The lesson of T0-R36 §2.7: a registered component recorded as NOT_RUN or SKIPPED is a STOP-and-ask event.
