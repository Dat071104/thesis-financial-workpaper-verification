# T0-R3: Executor effort and quota discipline (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29, with owner consent. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`.
> **Status:** operational only. The executor is not a measured object; backbone, judges, key, caps, PREREG `23` and prompt `25` are unchanged.
> **Trigger:** S0-S1 at `gpt-6.1-terra` Max used ≈ 14% of the owner's weekly Codex quota in ≈ 2 h (REPORTED by the owner: weekly 81% → 67%, 5-hour window 7% left). At that rate the remaining weekly quota (resets in ≈ 6 days) may not cover S1-S12 (INFERENCE).

## 1. Effort by phase (an extension of prompt `25` §7.6, which already allows a model switch at a resume)

| Phase | Executor effort |
|---|---|
| Rest of S1, S2 (setup, patches, firewall) | `gpt-6.1-terra` **Max** |
| S3-S9 (probes, scripted runs, judging, replays, packet writing, waits) | `gpt-6.1-terra` **High** |
| S10-S11 (gates, G2 estimator, verification) | `gpt-6.1-terra` **Max** |
| S12 (report, packaging) | **High** |

- An effort change happens **only at a resume**, for **every role at once** (R0 and all subagents). The owner sets it in the Codex UI and attests it in the resume message; log `EFFORT_SWITCH_<n>` (step, from, to) in `SESSION_RECEIPTS.json` as `OWNER_ATTESTED`.
- At the end of S2 and at the end of S9, write `PAUSED_SAFE` with the line `NEXT EFFORT: High` (resp. `Max`) and stop, so the owner can switch before resuming.
- The fallback `gpt-6-luna` (effort max, all roles) stays allowed only for S3-S9 and S12, and only if terra quota is exhausted; never for S1, S2, S10 or S11.

## 2. Quota discipline (all roles, all phases)

1. Long work (agent runs, judge passes, replays) runs as **background script processes** that write progress files; check progress at most every **10-15 min**, reading only a short status file, never full logs.
2. Do not re-read long files already read in this session unless a re-anchor (§7.7) requires it; re-anchor reads only §0, §1, §3 and the current step.
3. Keep subagents to those needed by the current step; close finished ones.
4. Chat updates: at most one line per unit batch; no long summaries until S12.
5. If the Codex 5-hour window is close to empty, the owner may PAUSE at any time; prefer pausing at a unit boundary (prompt `25` §7.4).

## 3. Resume

The owner attaches this file and writes `RESUME` with the attestation. Log `T0-R3` in `SESSION_RECEIPTS.json`.
