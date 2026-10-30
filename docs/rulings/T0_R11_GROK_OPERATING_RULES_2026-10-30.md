# T0-R11: Operating rules for the Grok Build executor (2026-10-30)

> **Written by:** Claude (plan owner), 2026-10-30. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\` whenever the executor is Grok Build (T0-R10). Tightens prompt `25`; never loosens it. No change to PREREG `23`, backbone, judges, key, caps, gates or steps.
> **Why:** a new executor has none of the run's history. The main risk is that it "makes things work" instead of stopping. Prompt `25` says to stop on doubt; this ruling says exactly when and how.

## 1. Tool configuration (done by the plan owner; `~\.grok\config.toml`, backup `config.toml.pre-T0-20261030`)

| Setting | Value | Why |
|---|---|---|
| `[features] codebase_indexing` | `false` | indexing could read `EVAL\` or `SEALED_FINAL\` into a context that must not see them |
| `[tools] respect_gitignore` | `false` | `runs\` is git-ignored; with `true` the file tools would hide the T0 run directory |
| `[memory] / [memory_v2] enabled` | `false` | plus `grok --no-memory` at every launch (T0-R5 lesson) |
| `[features] telemetry, feedback` | `false` | no trace upload |
| `[session] load_envrc` | `false` | no environment files loaded into shell commands |
| `[skills] ignore` | `~/.claude/skills` | no outside skills |

`respect_gitignore = false` means the file tools **can** see `EVAL\`, `SEALED_FINAL\` and FAB task folders. The access rules in §3 are therefore the firewall; follow them exactly.

## 2. STOP-AND-ASK protocol

**When in doubt, stop and ask. Never guess, never "make it work".**

### 2.1 Mandatory STOP triggers

STOP at once (finish nothing further; no new reservation, no new container) when any of these happens:

1. Prompt `25`, PREREG `23` or a ruling is ambiguous, silent or self-contradictory for the action you are about to take.
2. Two rules seem to conflict, or a rule seems to block progress.
3. The next step would need a change to: the harness, the FAB repo copy (`RUN\repo\`), a Dockerfile or image, a task folder, a seed, a schedule row, a gate, a cap or a prompt.
4. A command fails twice for the same reason, or any test or check fails.
5. An output, count, hash or cost differs from what prompt `25`, the checkpoint or a receipt says it should be.
6. A file or path you need is not where the prompt says.
7. Any HTTP 401/402/403, an unexpected model/provider in a response, or spend that does not match the ledger.
8. Anything that might touch a forbidden path (§3), even indirectly (a search, a glob, a log dump).
9. A command is "blocked by policy" or needs approval you do not have.
10. After a compaction, you cannot re-anchor per prompt `25` §7.7 and T0-R4.
11. You would otherwise rewrite, delete or "clean up" code or files written by the previous executor.

### 2.2 How to stop

1. Bring the current unit to a safe state (no request in flight; containers you started for it removed by their `d4t0=1` label), or, if that is impossible, leave it and say so.
2. Write `T0_STATE\QUESTIONS\Q<nnn>_<UTC timestamp>.md` with exactly these sections:
   - **Status:** `BLOCKED_<REASON>` or `QUESTION`, step, unit, spend so far.
   - **What happened:** facts only, with file paths and line numbers.
   - **Rule(s) involved:** quotes with file and section.
   - **Options:** 2–3 concrete options, each with its effect on firewall, cost and comparability.
   - **Recommendation:** one option and why, or "no recommendation".
   - **Evidence:** paths to logs. Never paste rubric, test, FINAL or key content.
3. Update `CHECKPOINT.json` (`campaign_status`, the open question id) and emit in the chat one short message: status, the question file path, spend. Then **wait**. Do not continue with other steps unless the question file says which independent steps are safe and why.
4. The owner relays the question to the plan owner (Claude). The answer comes back as a ruling file `docs\rulings\T0_R<n>_*.md` or a pasted text. Record the answer id in the question file before acting on it.

### 2.3 Never do

- Never patch third-party packages, the harness or the FAB repo copy to get past an error.
- Never change a seed, a schedule row, a sample, a gate or a cap, and never redraw a sample.
- Never retry a paid call outside the retry rules (`23` §2; T0-R8).
- Never read another session's chat, memory or summary; never self-verify model or settings (prompt `25` §0).
- Never delete files you did not create in this session.
- Never use Groq, key rotation or any `.env`; never print the key.
- Never push to git or touch anything outside `runs\FAB_D4_T0_2026-10-29\` except reading the files prompt `25` lists.

## 3. Access firewall by role

| Role | May read | Must never read |
|---|---|---|
| R0 | prompt `25` inputs, `T0_STATE\`, `RUN\`, `AUDIT\` (own outputs), `HUMAN\OUT\` manifests | rubric/tests of any task, `EVAL\`, `SEALED_FINAL\`, PILOT/FINAL task folders, `.env`, keys |
| R-EVAL | as prompt `25`; `EVAL\` | `SEALED_FINAL\` (scripts only, never the model), FINAL criteria text |
| R-AUDIT, R-VERIFY | as prompt `25` | as prompt `25` |

Searches (`grep`, `find`, glob) must name a directory that the role may read. Never search from the run root, the repo root or a drive root.

## 4. Running unattended

- Work continuously step by step. After each unit: update `CHECKPOINT.json`, then go on.
- Every 2 hours of wall time, or at each step boundary, write one line to `T0_STATE\HEARTBEAT.log` (time, step, unit, spend, open questions).
- Owner `PAUSE.flag` → finish the unit → `PAUSED_SAFE` (prompt `25` §7.4).
- Quota or context limit: prefer to stop at a unit boundary with `PAUSED_SAFE`; a hard stop is reconciled on resume (§7.5).
- Before each paid batch: read the key limit (prompt `25` §3) and log it.

## 5. Report at each PAUSED_SAFE or STOP

Short and fixed: status, step/unit, slots done of 69, spend (ledger S+F+H) and key usage, open questions, deviations added since the last report, next action.
