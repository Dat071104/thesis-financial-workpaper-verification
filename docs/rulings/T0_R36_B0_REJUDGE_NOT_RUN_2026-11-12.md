# T0-R36: B0-REJUDGE was never run; S10–S12 proceed without it (2026-11-12)

> **Written by:** Claude (plan owner), 2026-11-12. **Trigger:** Codex stopped resume 26 at S11, after S9 had passed and been committed. S11 lists "CR/KR of B1-NEW, FRESH and B0-REJUDGE" (prompt 25 S11.1), and no B0-REJUDGE records exist. **Applies to:** T0 resume 26 and later. It changes no gate, threshold, sample, seed, judge or cap.

## 1. Facts

- **What it is.** B0-REJUDGE is registered in PREREG `23` §2 (table), §5.3 and §5.4, and in prompt 25 S4.5. It is a third judge pass over the 23 DEV + PILOT W0 drafts: k = 3 fixed votes, with a cache namespace independent of PRE. Its CR/KR is the **noise floor**, "reported next to" CR_B1 and KR_B1 (§5.4; A3-01; Sol review: "report B0 next to CR/KR").
- **It was not run.** Codex recorded it on 2026-11-05 10:25, in the S6 metrics decision (`T0_STATE\DECISIONS.jsonl`, item `S6-METRICS`): "B0-REJUDGE is NOT_RUN".
  - No STOP was raised and no question was filed.
  - The plan owner did not catch it at the time.
  - The plan owner checked this today by searching names and event fields only. No outcome value was opened.
- **No gate uses it.**
  - G1 (a), (b) and (c) use PRE-1, PRE-2 and the reconciled G1C labels (§3.4).
  - G2 uses the error cohort, FRESH, B1-NEW, judge-2 and the reconciled G2 labels (§5.6–§5.7).
  - FSRM and the sign-flip and bootstrap intervals (§5.5) do not use B0-REJUDGE. The δ in §5.5 is the test value of the CI inversion, not a noise estimate.
  - B0-REJUDGE is descriptive context for RQ1a only.

## 2. Ruling

1. **S10–S12 proceed** on the authorized artifacts. G1, G2, FSRM, the RQ1a and RQ1b tables and every other S10 output are computed as registered.
2. **B0-REJUDGE is NOT_RUN.**
   - Every table or field that would hold B0-REJUDGE CR/KR shows `NOT_RUN (T0-R36)`.
   - S11 marks that recompute item `NOT_RUN (T0-R36)`. It is neither VERIFIED nor DISCREPANCY.
   - No other pass (PRE-1, PRE-2, PRE1-R, FRESH-s2) is relabelled as B0-REJUDGE.
3. **No substitute is introduced.**
   - δ_noise (§3.3, already registered and computed) is reported where §3.3 already places it, with its registered meaning: a measurement error only, never a margin.
   - It is not placed in the B0-REJUDGE column and not called a noise floor.
4. **Deviation.** Codex writes one `MAJOR` line to `T0_STATE\DEVIATIONS.md`: "registered descriptive component B0-REJUDGE not run; recorded NOT_RUN at S6 (2026-11-05); no gate affected; T0-R36."
   - The thesis discloses it. RQ1a CR/KR are presented without the registered noise floor.
   - The text warns that part of any KR may be judge noise on unchanged drafts. δ_noise is the only registered noise measure available.
5. **Optional late run, which is not part of resume 26.**
   - B0-REJUDGE may be run later as a separate step, and only with the owner's explicit GO for the paid judge calls.
   - It uses exactly the registered settings: 23 W0, k = 3, independent namespace, same judge and prompt.
   - It is reported as "run late, after the T0 gates". It can never change G1 or G2.
   - The plan owner writes that command separately, with a cost reservation.
6. **Cost reconciliation (S11.3).** Lookups of `/api/v1/generation` are free metadata reads, not paid calls, and are allowed. If the network or the endpoint is unavailable, S11 records the cost item as `UNVERIFIED (network)` and continues.
7. **Lesson, binding from now on.** A registered component recorded as NOT_RUN, SKIPPED or similar is a **STOP-and-ask** event for the executor. It is never a silent note.

## 3. Amendment 1 (2026-11-12): owner GO, B0-REJUDGE runs late inside resume 26, before S10

The owner gave explicit GO in chat on 2026-11-12 for the paid judge calls of B0-REJUDGE. This replaces §2 items 1, 2 and 5 as follows.

1. **Order.** Within resume 26, run B0-REJUDGE (unit `B0R`) after S9 (done) and before S10.
2. **Settings, exactly as registered.** PREREG `23` §2 and §5.3; prompt 25 S4.5:
   - the 23 DEV + PILOT W0 drafts;
   - every request, with k = 3 fixed independent POST votes;
   - the same judge, judge prompt and vote and retry rules as PRE and E2;
   - a cache namespace independent of PRE.

   No FINAL task. No other change.
3. **Money.** Every vote goes through R0's `reserve()` → send → `SETTLED`, with reconciliation by `generation_id` (prompt 25 §6, `23` §7.1).
   - The E1 cap, the soft caps and the HARD cap of $33.00 are unchanged.
   - Before the first send, Codex prints the reservation total for `B0R`. The plan owner's estimate is about $1–3.
   - If a cap would be crossed, Codex does not send and goes to item 5.
4. **Recalculation.** W0 workbooks are expected to hit `EVAL\recalc_cache\`. If any W0 needs a new LibreOffice recalculation and Docker is unavailable, go to item 5. Never substitute an unrecalculated workbook.
5. **If B0R cannot complete** (cap, Docker, persistent provider errors under the existing retry and stop rules):
   - stop `B0R` cleanly;
   - settle what was sent;
   - keep B0-REJUDGE as `NOT_RUN (T0-R36)`, or `PARTIAL` with counts;
   - **continue with S10–S12.**

   `B0R` never blocks the gates.
6. **Reporting.**
   - B0-REJUDGE CR/KR go next to CR_B1 and KR_B1 as registered, labelled "**run late**": after S6, after the round-2 labels, and before S10.
   - S11 verifies them like any other item.
   - The §2.4 deviation line becomes: "registered descriptive component B0-REJUDGE not run at S4/S6 (recorded NOT_RUN 2026-11-05); run late in resume 26 before S10 with owner GO; no gate affected; T0-R36."
7. Items 3, 6 and 7 of §2 stand.
