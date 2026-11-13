# PROMPT 39: Codex executor, T0 resume 26: S9 (wave 2) → S10 → S11 → S12

> **Written by:** Claude (plan owner), 2026-11-12. **Executor:** Codex, the same executor configuration as since `EXECUTOR_SWITCH_2` (T0-R34 §3), for every role. Subagents use the same configuration. **Paid calls expected: none.** **Docker: not needed.**
>
> **Naming:** "the executor" or "Codex" always means the coding agent that runs this prompt. Model names in this prompt (for example the B1-NEW backbone or the judges) always refer to the API models of the experiment, never to the executor.
>
> **Governing files, read from disk:**
> - `docs\prompts\25_PROMPT_LUNA_T0.md` (sha256 must equal `PROMPT25_SHA` in `RECEIPTS.csv`; mismatch → STOP);
> - PREREG `docs\plan\23_PREREG_V2_T0_2026-10-19.md` (sha256 in its `.sha256` sidecar);
> - `docs\rulings\T0_R34_GROK_UNEXECUTED_REPORTS_AND_CALIB_SCORING_2026-11-10.md`;
> - `docs\rulings\T0_R35_ROUND2_PROTOCOL_AND_RECONCILIATION_2026-11-11.md`.
>
> This prompt changes nothing in those files. Where this prompt seems to differ from them, they win, and you STOP and report.

`OUTPUT DIR` = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29`

## 0. Resume 26 (prompt 25 §7.6)

1. Re-anchor (prompt 25 §7.7). Redo the Step 0 checks 1–8 and 10:
   - hashes;
   - API key file **existence only**: never open, print or log a key value;
   - split;
   - images, as far as they apply without Docker;
   - firewall capability.

   Docker being down is not a mismatch for this resume, because S9–S12 need no container. Any other mismatch → STOP.
2. Log `RESUME_26` in `RECEIPTS.csv` and `SESSION_RECEIPTS.json`. No new executor switch.
3. Spawn R-EVAL and R-VERIFY as **fresh** subagents, with the same executor configuration. The §0 firewall of prompt 25 is unchanged.
4. Never redraw, refreeze or rebuild any sample, packet, key or schedule (prompt 25 §7.6 item 5).

## 1. S9, wave 2 (R-EVAL)

Round 2 was handed in under T0-R35 in two waves. Both receipts exist: `ROUND2_INDEPENDENT_LOCKED` (2026-11-12 10:46) and `ROUND2_RECONCILED` (11:26). `HUMAN\IN\LABELS_READY.flag` is raised.

1. **Integrity.** The sha256 values must equal those recorded in `HUMAN\RECONCILE\LOCK.json` and `HUMAN\RECONCILE\RECONCILE_RESULT.json`, for these files:
   - `HUMAN\IN\LABELS_G1C_SV1.csv`, `LABELS_G1C_SV2.csv`, `LABELS_G2_SV1.csv`, `LABELS_G2_SV2.csv`;
   - `HUMAN\IN\RECONCILED_G1C.csv`, `RECONCILED_G2.csv`.

   Any mismatch → STOP.
2. **Schema and coverage** (prompt 25 S9; T0-R35 §5):
   - **Independent files:** the template header and rows of `HUMAN\OUT\<packet>\LABELS_TEMPLATE_<grader>.csv`; labels PASS/FAIL/UNSURE.
   - **`RECONCILED_G1C.csv`:** columns `item_id,final_label,basis`.
   - **`RECONCILED_G2.csv`:** columns `item_id,pre_final,v1_final,v2_final,pre_basis,v1_basis,v2_basis`.
   - **Final values:** PASS/FAIL/UNRESOLVED.
   - **Basis values:** AGREED/BOTH_UNSURE/RESOLVED/NOT_RESOLVED.
   - **Item sets** must equal `MANIFEST_G1C.csv` and `MANIFEST_G2.csv`.

   Any failure → STOP. Do not request a resubmission yourself.
3. Rename the flag to `LABELS_READY.flag.consumed_<UTC stamp>`. Set S9 = done in `CHECKPOINT.json`. Log a receipt `ROUND2_S9_CHECKED`.
4. **Never edit, re-derive or overwrite** any file in `HUMAN\IN\` or `HUMAN\RECONCILE\`.

## 1b. Unit B0R: late B0-REJUDGE (T0-R36 §3; owner GO 2026-11-12; paid)

This is the only paid work in this prompt. It overrides the "paid calls expected: none" header for this unit only.

1. Run B0-REJUDGE exactly as registered and as T0-R36 §3 says: 23 DEV + PILOT W0, k = 3, independent namespace, same judge and rules, every vote through `reserve()`, caps unchanged.
2. Print the reservation total before the first send.
3. If it cannot complete (cap, Docker needed for a recalculation, provider stop rules), stop `B0R`, settle what was sent, and record `NOT_RUN` or `PARTIAL`. Continue with S10.

## 2. S10, gates and RQ1 tables (R-EVAL; prompt 25 S10; PREREG `23` §3.4, §5.4–§5.7)

1. **Calibration is already decided. Record it; do not rescore.**
   - CALIB wave 1 is as T0-R34 §4 and §6 record it: 7/10 each, 3 items voided after a disclosed audit, rescored to 7/7 each, pass (`HUMAN\OUT\CALIB_RESULT.json`, `CALIB_RESULT_R34S6.json`).
   - CALIB-R was confirmatory and non-blocking (T0-R34 §8): SV1 9/9, SV2 8/9 (`HUMAN\OUT\CALIBR_RESULT.json`).
   - Report both together.
   - **Cohen's κ for round 2:** take it from `LOCK.json`, which holds the pre-reconciliation agreement of the locked independent files, and report it as is. κ is not a gate.
2. **G1(c).** Use only `RECONCILED_G1C.csv` `final_label` against the judge-1 consensus, per PREREG `23` §3.4: ≥ 24/30 matches, with a one-sided 80% Clopper–Pearson lower bound ≥ 0.70. UNRESOLVED counts as disagreement (there are none). Compute G1 = (a) ∧ (b) ∧ (c), with the PRE1-R rule as registered.
3. **G2.** Use only `RECONCILED_G2.csv` (`pre_final` → z0; `v1_final` and `v2_final` → zR or zF through the frozen A/B mapping of S8). Apply PREREG `23` §5.6–§5.7 exactly:
   - census versus sample route, from the locked strata sizes;
   - "PRE rejected" items leave the denominator;
   - item states COMPLETE/PARTIAL/MISSING. All 30 are COMPLETE, so R+ = R− = the observed data. Still compute and report the full gate under the §5.6 procedure;
   - the per-task estimator with fixed weights;
   - CI per §5.5;
   - FSRM only from COMPLETE items, ≥ 5 on ≥ 3 tasks;
   - the separate G_R rule;
   - the judge-sensitivity flag;
   - evaluator reliability (§5.7 (4)).

   There is no discretion. Outcome per route: GO / INCONCLUSIVE / NO-GO / BLOCKED.
4. **RQ1a and RQ1b tables** as prompt 25 S10.4–S10.5.
5. Write gate outputs only to `EVAL\` and `HUMAN\OUT\` as prompt 25 says. Aggregates only for anything printed in chat.

## 3. S11, verification (R-VERIFY; prompt 25 S11)

As written, except as amended by T0-R36: B0-REJUDGE is verified like any other item if unit `B0R` completed. Otherwise mark it `NOT_RUN` or `PARTIAL (T0-R36)`; that is not a DISCREPANCY. Free `/api/v1/generation` metadata lookups are allowed; if they are unavailable, record `UNVERIFIED (network)`. Recompute from `VERIFY_IN\` and the human CSVs: `RECONCILED_*` for the gates, `LABELS_*` only for κ. **Write the recompute files before opening R-EVAL's gate numbers.** Every gate gets VERIFIED or DISCREPANCY. Cost reconciliation, forbidden-access scan and hashes are as in prompt 25 S11.

## 4. S12, report and package (R0; prompt 25 S12)

As written: `T0_STATE\T0_REPORT.md`, `ISSUES`, the package, `make_manifest.py`, `T0_DONE` in `CHECKPOINT.json`. In addition:

- **Human time (T0-R35 §10, amendment 1, which replaces the §6 minutes bullet).** Do not report the `minutes` column anywhere. The GRADER timer counted only visible-tab time (`DEVIATIONS.md`, 2026-11-12 10:56). Report the self-reported totals from that line (SV1 about 4 h, SV2 about 5 h for G1C + G2), labelled as self-reported.
- **Round-2 protocol facts for the report** (from `LOCK.json` and `RECONCILE_RESULT.json`): pre-reconciliation agreement; 6 disagreements, all resolved; `changed_by` SV1 4 and SV2 2; 0 UNRESOLVED. The plan owner typed the six reconciled labels into the worksheets as dictated by the owner, with SV2's agreement confirmed by the owner. Record this in the report.
- **Do not run any Study 1 addendum analysis** (`docs\plan\38_*`). The plan owner gives that command separately, after T0_DONE, starting with the parity check P1.

**Final chat reply (≤ 200 words), as prompt 25 S12:** zip path + sha256; G1 verdict (with the (a), (b), (c) parts); G2 per route; B1-NEW (backbone API model) CR/KR; the 10-model CR/KR range (or "per-model tables only"); B0-REJUDGE status and its cost; total spend (about $16.07 plus `B0R`); blockers. Then **STOP**.

## 5. Stop rules

STOP and report, writing nothing further, on any of these:
- any hash mismatch;
- a schema failure;
- a need for any paid call, container or Docker outside unit `B0R` (inside `B0R`, follow §1b item 3 instead of stopping);
- any instruction here that seems to conflict with PREREG `23`, prompt 25, T0-R34 or T0-R35;
- any attempt by a subagent to read a key, a `_key` folder or `SEALED_FINAL\` contents in an LLM context.
