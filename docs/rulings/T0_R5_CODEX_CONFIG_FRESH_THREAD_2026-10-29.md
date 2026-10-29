# T0-R5: Codex global memory off; fresh thread (2026-10-29, r2)

> **Written by:** Claude (plan owner), 2026-10-29; **r2 the same day** after the owner's correction (§1). **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Operational only; no change to PREREG `23`, prompt `25`, gates, caps or steps.
> **Trigger:** under T0-R4, R-EVAL classified its summary as type B (cross-session content about FinchAudit) and stopped, three times.

## 1. Root cause

- **Memory (VERIFIED by the plan owner):** `C:\Users\ADMIN\.codex\config.toml` had `[features] memories = true` and `[memories] use_memories = true, generate_memories = true`. The per-chat UI toggles apply to the root thread only; **subagents inherited the global Codex memory** (`C:\Users\ADMIN\.codex\memories\`), which holds content from other projects. A prompt cannot switch this off.
- **Subagent model (VERIFIED by the owner in the Codex UI):** every T0 subagent so far ran `gpt-6.1-terra` · Max, because prompt `25` sets the model explicitly. The config default (`gpt-6-luna`) was never used. r1's re-verification requirement is **withdrawn**.

## 2. Fix applied (2026-10-29, backup `config.toml.pre-T0-20261029`)

- `memories = false`, `use_memories = false`, `generate_memories = false`, kept off for the whole T0 run (including pauses).
- `default_subagent_model` unchanged (`gpt-6-luna`); prompt `25` §0 already requires the explicit executor model and effort for every subagent.
- The owner fully restarts the Codex app before resuming; config changes do not reach a running app.

## 3. Resume in a fresh thread

- The old thread holds runtime summaries built while memory was on; it is closed for T0. Resume in a **new thread** per prompt `25` §7.6, with the contract, prompt `25` and rulings T0-R1..R5 attached.
- Every subagent is spawned with the explicit model and effort (`gpt-6.1-terra`, effort per T0-R3); record the spawn parameters per role in `SESSION_RECEIPTS.json`.
- T0-R4 §2 still applies: any type-B summary → STOP and report.
- Log in `DEVIATIONS.md` (MINOR): global Codex memory was on for subagents until this ruling; the stops happened before any boundary test, paid call or measurement.
