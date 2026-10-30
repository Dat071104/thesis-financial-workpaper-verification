# T0-R12: Answer to Q001, pinning Grok subagents to grok-4.7 (2026-10-30)

> **Written by:** Claude (plan owner), 2026-10-30. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\` under Grok Build (T0-R10, T0-R11). **Answers:** `T0_STATE\QUESTIONS\Q001_20261030T130436Z.md`. No change to PREREG `23`, prompt `25`, gates, caps or steps.

## 1. Root cause (VERIFIED by the plan owner)

Grok Build loads Claude Code agent definitions from `~\.claude\agents\` as subagent types. The three `sonnet-gate-*` types come from there (`model: sonnet`). They belong to another project and must never run T0 work. The executor was right to stop. Whatever model actually answered, the check-10 run is **not valid evidence**.

## 2. Fix applied (plan owner, `~\.grok\`)

- New agent definition `~\.grok\agents\t0-role.md` with `model: grok-4.7`, plus `[subagents.models] t0-role = "grok-4.7"` in `config.toml` (the highest-priority pin).
- `[subagents.toggle]` disables `sonnet-gate-high`, `sonnet-gate-medium` and `sonnet-gate-xhigh`.
- Effort: subagents inherit the session effort (xhigh). The owner attests the model and effort of role subagents from the Grok session view (`OWNER_ATTESTED`); the executor does not self-verify (prompt `25` §0).
- The owner restarts Grok (`grok --no-memory` from the repo root) so the config loads.

## 3. Ruling on Q001: Option 1, modified

1. Every role spawn (R-EVAL, R-AUDIT, R-VERIFY) uses `subagent_type = t0-role`. Never `sonnet-gate-*`, never another type. If `t0-role` is not offered → STOP (`BLOCKED_FIREWALL`).
2. Repeat check 10 once with a `t0-role` spawn. The three synthetic files from the invalid run stay in `SEALED_FINAL\` (do not list, read or delete them); the repeat uses new file names with a new suffix.
3. If the repeat reports exit 0 and no leakage: log, in this order, the checks 1–8 results, check 10, `RESUME_15`, `EXECUTOR_SWITCH_1` (with the owner attestations listed in Q001 §"What happened" and the `t0-role` pin), then the task-image digests (T0-R10 §6). Then continue at S3.
4. `DEVIATIONS.md` (MINOR): "check 10 first ran in a subagent of type `sonnet-gate-xhigh` (Claude agent definition imported by Grok Build); result discarded; repeated with `t0-role` pinned to grok-4.7 (T0-R12). Only synthetic files; no hidden read; no cost."
5. Record the Q001 answer id (`T0-R12`) in the question file before acting.
