# T0-R5: Codex global config fixed; fresh thread; re-verify subagent S1 work (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Operational only; no change to PREREG `23`, prompt `25`, gates, caps or steps.
> **Trigger:** under T0-R4, R-EVAL classified its summary as type B (cross-session content about FinchAudit) and stopped.

## 1. Root cause (VERIFIED by the plan owner on the owner's machine)

- `C:\Users\ADMIN\.codex\config.toml` had `[features] memories = true` and `[memories] use_memories = true, generate_memories = true`. The per-chat UI toggles applied to the root thread only; **subagents inherited the global Codex memory** (`C:\Users\ADMIN\.codex\memories\`), which holds content from other projects.
- The same file set `[agents] default_subagent_model = "gpt-6-luna"`, `default_subagent_reasoning_effort = "max"`. Any subagent spawned **without an explicit model** ran `gpt-6-luna` max, not `gpt-6.1-terra`.

## 2. Fix applied (2026-10-29, backup `config.toml.pre-T0-20261029`)

- `memories = false`, `use_memories = false`, `generate_memories = false`.
- `default_subagent_model = "gpt-6.1-terra"` (effort default stays `max`).
- The owner restarts the Codex app before resuming. The owner may restore the backup after T0.

## 3. Resume in a fresh thread

- The old thread is closed for T0. Resume in a **new thread** per prompt `25` §7.6, with the contract, prompt `25` and rulings T0-R1..R5 attached.
- **Every subagent is spawned with an explicit model and effort** equal to R0's (`gpt-6.1-terra`, effort per T0-R3). Record the spawn parameters of each role in `SESSION_RECEIPTS.json`.
- T0-R4 §2 still applies: any type-B summary → STOP.

## 4. Re-verify subagent S1 work ($0)

The model that ran earlier subagent work in S0-S1 cannot be established. Before S1 is marked done:
1. List every S0-S1 artifact written by a subagent (R-EVAL, R-AUDIT, R-VERIFY): copies, diffs, preflight results, the T0-R1 cache split and the 23/23 filename check, firewall test files.
2. The fresh terra subagents **re-run the deterministic checks** on them: hashes against sources, `py_compile`, the S1 preflight checklist (a)-(h) with the transport mock, the offline tests, the cache split counts (23/22) and the 23/23 filename check. Rebuild any artifact that fails.
3. Log `T0-R5 RE-VERIFY` with the list and results; record the earlier subagent model as `UNKNOWN (possibly gpt-6-luna max)` in `DEVIATIONS.md` (MINOR: no paid call and no measurement was made before this point).
