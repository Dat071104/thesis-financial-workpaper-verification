# Spike P-GEN-1: instructions for Parts D, E, W6 and the human-audit re-draw

**For:** Pai (SV2). **From:** Dat (SV1) and Claude (plan owner).
**Date:** 13 Nov 2026. **Branch:** `spike/p-gen-1`, continue from `42d81ee`.
**Background:** `docs/plan/39_DECISIONS_AND_NEXT_STEPS_2026-11-13.md` on `main`.

## 1. What was decided on 13 Nov

- **A2: CR-06 is the eligibility rule for the next studies.** CR-06 only selects invoices inside the audited fiscal year.
  - The spike report still gives **NARROW (provisional)** as its label, because the label comes from the original rule.
  - The 13 and 21 AMBIGUOUS packs stay unsolved.
  - If the supervisor rejects CR-06, we fall back to the original rule.
- **B1: Git history stays as it is.**
  - Do not rewrite or force-push anything.
  - From now on, commit under your own Git identity.
  - If an AI tool wrote a change, add a `Co-Authored-By` line and say in the message that you reviewed it.
- **C2: the 150-item human audit is re-drawn from fresh seeds** (section 4). The old packet is retired: the solver answers are still readable in the branch history (`c69090e`).
- **Nothing calls a model and nothing costs money** in Parts D, E and W6. The preparer pilot is only prepared (section 3).

## 2. Part D: write the lock file before any held-out seed exists

You can keep working on the DEV suite now. Before you generate or open the held-out range 7,100,200–7,100,299:

1. Freeze checkers v1.5 and v2 (`CHECKER_FREEZE.json`, as in prompt 37 W4).
2. In the same commit, add `build/spike/PART_D_LOCK.md` and put its sha256 into `CHECKER_FREEZE.json`. The lock states:
   - **Primary selection rule for the suites:** CR-06.
     - Tag every case `original` or `cr06`, according to whether the original rule would also select its target.
   - **How a case becomes VALUE or COMPUTED.**
     - AGGREGATE targets (multi-operand sums) are COMPUTED claims.
     - ARITHMETIC targets are COMPUTED claims with mixed operations.
     - COPY targets are VALUE claims.
   - **How decoys of the six kinds are made**, and how many cases go into each cell.
   - **The exact report tables:** checker × suite (DEV, held-out) × decoy kind × VALUE/COMPUTED × rule tag, giving false support and false reject as counts and rates.
   - **v1.5 handles VALUE claims only.**
     - On COMPUTED cases, report v1.5 as "not supported". Do not report it as a score that makes v2 look better.
     - Compare v1, v1.5 and v2 on VALUE, and v1 and v2 on COMPUTED.
3. Then generate the held-out binders. Run all three checkers **once**. Do not edit any checker afterwards.

## 3. Part E: the preparer pilot is prepared, not run

Build everything in prompt 37 W5, without calling any model:
- 100 stratified DEV payloads (CR-06 selection, with the rule tag kept), plus the preparer prompt;
- the runner. Model ids and prices go in a config file that is left blank. The runner enforces a spend cap and reads the key **only** from an environment variable;
- the scorer against the gold store;
- a mock-transport run that proves the whole path works.

Then write **`build/spike/PILOT_ESTIMATE.md`** for Dat to approve:
- **Tokens:** input and output tokens per call, from the real payloads (mean, p95, max) and the preparer prompt.
- **Cost:** for two or three candidate cheap models, using their public OpenRouter prices on the day (record the date). Give the cost of 100 × 2 calls plus a 20% retry allowance.
- **Budget check:** compare the cost with the Study 2 budget:
  - first tranche $8;
  - stop new spending at $32;
  - ceiling $40.
  - The pilot should cost about $1–3.
- **What the pilot will measure:** the natural error rate on eligible cells per family, and the number of wrong-draft targets this projects for 60 test binders (the Study 2 gate needs at least 40).

**No call is made until Dat gives a written GO in chat.**

## 4. Re-draw of the 150-item human audit (C2)

1. **Before generating anything:**
   - Write `build/spike/HUMAN_AUDIT_R2_PLAN.md`.
   - Strata: the five non-degenerate family × industry strata, 30 items each. Within each stratum, give the PRIMARY / CR06_ONLY split.
   - Reserve a new block of **DEV-range** seeds that have never been generated, and log it.
   - Commit the plan.
2. Generate the binders, build the packs and run the frozen solver (`2817d50`). Keep only SOLVED_MATCH cells.
3. **The key and every solver output stay in `private/` only.** Add a test that fails if any file under `build/spike/solver_answers/`, or any key file, is tracked by Git. Run it before every push.
4. Export `ITEMS.html` (task text and pack only) and the sealed key.
5. **Labelling:**
   - Dat and you label independently.
   - Each of you hands in a file. Hash and lock both files before you compare anything (the same two-wave procedure as T0-R35).
   - Then reconcile together.
6. **Report:**
   - Give the PRIMARY and CR06_ONLY groups separately.
   - The claim is: "humans checked whether solver-accepted packs justify the gold". It is not a quality estimate for every pack.

## 5. Records to add (no need to answer again)

- Your Python and package versions: add them as `build/spike/ENV_RECEIPT_PAI.json`.
- Two dated confirmations, kept separate, in `build/spike/AUTHORSHIP_CONFIRMATIONS.md`:
  - (a) you wrote Parts A and B without an AI coding tool;
  - (b) the T0 human labels were made by hand, and the SV2 exposure row is correct.

## 6. Deadline and what to send back

The spike report `build/spike/SPIKE_P_GEN_1_REPORT.md` is due on **22 Nov**. It must lead with the label (NARROW, provisional), and cover:
- the Part D tables;
- Part E (wall time, yield, the pilot package and `PILOT_ESTIMATE.md`);
- W6 (a rebuild run twice with equal hashes);
- the status of the C2 audit.

Push to `spike/p-gen-1` only. Do not touch `main` or `build/sol-dev`.
