# Step 3 report (student prose): outline and fact sheet

> **For:** Dat and Pai. **From:** Claude, 7 Dec 2026.
>
> **Why this is only an outline.** The prose must be your own: it counts toward G-d (≥ 25 self-written pages each, with version history). Claude provides the structure, the numbers and the sources only. Do not paste AI text into the report.
>
> **Where to write.** Your own file under version control, for example `deliverables/team/STEP3_REPORT_<name>.md`, or your thesis chapter draft. Commit often, so the version history shows your work.
>
> **Suggested split:** Dat writes §1–3, Pai writes §4–6, and you write §7 together. Change the split if you prefer, but keep it recorded.

## Sections, facts and sources

| § | Section | Key facts to explain in your own words | Source |
|---|---|---|---|
| 1 | Why Step 3 | Study 2 needs exact answers without a judge, so the generator must keep its "world" (P-GEN-1) | `PART_A_RESULT.md`, v4.1 §5.1 |
| 2 | Generator and cells | 20 DEV binders, cross-machine hashes matched. CR-06 cell rule (E-3), and why it replaced the original rule. Primary label **NARROW** (AGGREGATE 117, COPY 60, ARITHMETIC 0 after excluding degenerate packs) | `SPIKE_P_GEN_1_REPORT.md` Outcome; `COVERAGE.md`; `PACK_FUNNEL_DEV.md`; `DECISIONS_IN_FORCE.md` E-3 |
| 3 | Checker test (Part D) | Lock before held-out data (R1). 10 held-out binders, 1,780 cases, 7,120 decisions. The held-out matrix equals DEV cell for cell. v1.5/v2/v2.1 accept no headline decoy in supported cells. Rates describe constructed cases, not human error rates | `CHECKER_PART_D_REPORT_R2.md` §3–4; `PART_D_LOCK.md` |
| 4 | Pilot of draft writers (Part E) | 200/200 calls, $0.0942. A: 96/100 right. B: 35 right with citation, 1 right value with wrong citation, 17 wrong, 22 abstain, 25 invalid. No COPY errors (0/80). Binder level: 9/10 manufacturing and 4/10 staffing binders have a wrong draft. Forecast 87.5 cells, which is 39–117 binders depending on the pool | `trial/PILOT_RESULT.md`, `PILOT_BINDER_FORECAST.txt`, plan 08 PC-8 |
| 5 | Human audit C2 | 150 items, 5 strata × 30, two labelers, reconciled: **30/30 in every stratum** (rule ≥ 27). Hand-in order not followed (**D-42**): explain what happened and why the result still holds (the pass rule uses the sealed key, not agreement) | `C2_PLAN.md` §6, `C2_REPORT.md`, `DEVIATIONS.md` D-42 |
| 6 | Reproducibility | Two isolated replays, 1,183 hashes equal. Tests: 320 + 180 passed. 536-file manifest. `src/d4` unchanged | `W6_REPRO_COMPARISON.json`, `PYTEST_*_2026-12-07.txt`, report rows 38–41 |
| 7 | What it means and what it does not | What Step 3 allows (Study 2 can run on CR-06 with exact gold). Its limits: synthetic data, small pilot, cheap preparers, the C2 statements. Gate R4 passed on 7 Dec after a Codex cross-check and a fresh-session review | Report "Scope and limits"; `GATES.md` "R4 reply" |

All spike paths are under `d4-spike/build/spike/` (branch `spike/p-gen-1-r2`, pushed).

## Checklist before you hand it in

- [ ] Every number matches its source file (check each one yourself).
- [ ] D-42 is cited next to any C2 agreement figure.
- [ ] The text is in your own words, committed in several versions.
- [ ] The hours are logged in `HOURS_LOG.md`.
