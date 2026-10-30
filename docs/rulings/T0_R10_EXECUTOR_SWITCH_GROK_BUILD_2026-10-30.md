# T0-R10: Executor switch to Grok Build (Grok 4.7) (2026-10-30, r2)

> **Written by:** Claude (plan owner), 2026-10-30. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Extends prompt `25` §7.6 (which lists only `gpt-6.1-terra` and the fallback `gpt-6-luna`). No change to PREREG `23`, backbone, judges, key, caps, gates or steps.
> **Trigger:** the owner has a Grok Premium account with Grok Build (Grok 4.7) and a larger quota than Codex.

## 1. Ruling

The executor is not the measured system. Changing it does not affect the contrast, as long as prompt `25`, the firewall and rulings T0-R1..R10 are followed. The switch is **allowed** under the conditions below.

## 2. Preconditions (the owner checks before the switch; any "no" → do not switch)

1. **Memory off:** Grok Build has no memory, personalization or cross-project context active (lesson of T0-R5). A fresh session/project.
2. **No training on data:** the account setting that lets xAI use conversations or code to improve models is off.
3. **Model pinned:** Grok 4.7 (not "Fast" and not an auto-router), highest stable reasoning setting.
4. **Runs locally on this Windows machine** with shell access to Docker and `D:\GRADUATION_THESIS\...`, and with a command-approval mode the owner is comfortable with.
5. **Separate role contexts:** either Grok Build supports subagents with their own context, or the owner runs R0, R-EVAL, R-AUDIT and R-VERIFY as separate sessions. Firewall roles must never share one context.

### 2.1 Grok Build launch facts (r2, VERIFIED by the plan owner from `~\.grok\README.md`, `config.toml`, `memory-v2\`)

- **Memory is capturing:** a first test session already wrote an observation under `~\.grok\memory-v2\workspaces\system32-...\observations\_inbox\`. Launch every T0 session with **`grok --no-memory`** (the CLI flag beats all other settings) and confirm with `/memory` that it is off.
- **Rules files:** inside a git repo, Grok reads `AGENTS.md`-type files only from the repo root down to the cwd, plus `~\.grok\`. Launch from the repo root `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification` (which has no rules file), so `D:\GRADUATION_THESIS\AGENTS.md` is not loaded. Never launch from `D:\GRADUATION_THESIS` or `C:\Windows\System32`.
- **Training data:** answer the "Help improve Grok" prompt with **Opt out**.
- **Terminal:** a normal (non-administrator) terminal.
- **Model:** `grok-4.7` (not `grok-4.7-build-fast`), at the maximum reasoning effort the model lists. Subagents inherit the parent model unless pinned; spawn every role subagent with the model stated explicitly. Context is 256K (smaller than Codex), so compaction is more frequent; T0-R4 governs summaries.

## 3. Switch procedure

1. Switch only at a `PAUSED_SAFE` point (current unit finished), or at the resume after a hard stop (quota cut mid-unit; reconcile per §7.5 first), for **every role at once** (§7.6). Never mid-unit.
2. Log `EXECUTOR_SWITCH_<n>` in `SESSION_RECEIPTS.json` and `RECEIPTS.csv`: from `gpt-6.1-terra` (Codex) to `grok-4.7` (Grok Build), step, time, preconditions 1–5 as OWNER_ATTESTED.
3. New session: the owner gives the paths of the executor contract, prompt `25` (unchanged; verify `PROMPT25_SHA` per §7.7) and rulings T0-R1..R10, then `RESUME T0 runs\FAB_D4_T0_2026-10-29\`. Where prompt `25` says "Codex", "thread" or the Codex model, read "the executor tool", "session" and Grok 4.7.
4. **First action = a read-only resume check** (§7.6 step 1: hashes, key limit, split, images, firewall capability; read `CHECKPOINT.json`). No paid call, no container, no file change until the check passes and is logged.
5. Effort-by-phase in T0-R3 maps to Grok's highest stable setting for all phases (quota is no longer the constraint).

## 4. Rules that still bind

- **`D:\GRADUATION_THESIS\AGENTS.md` does NOT apply to T0** where it conflicts with prompt `25`: no Groq, no key rotation, never read any `.env`, the only key is the D4 key file named by the owner. Prompt `25` and the rulings take precedence.
- Never print the key. Never open rubric, tests, `EVAL\` (outside the R-EVAL role), `SEALED_FINAL\`, PILOT/FINAL task folders, `.env` files.
- The code and files written by the Codex executor stay; the new executor verifies them against the checkpoint and does not rewrite them without cause.

## 5. Switching back

Allowed at any later `PAUSED_SAFE` point or post-hard-stop resume, in either direction (Grok ↔ Codex terra), with the same logging (`EXECUTOR_SWITCH_<n+1>`). Codex terra keeps the effort of T0-R3 for the step it resumes at.

## 6. S2 limitations carried forward

S2 closed `FIREWALL_OK` with two recorded limitations: the path search did not follow symlinks, and the original review-image digest was not recorded. Both are accepted. On the first resume, the executor records the current digest of every task image it will use, before any agent run.
