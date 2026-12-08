# PREREG-G: Studies 2, 2b and 2W (pre-registration), DRAFT r2.2

> **Status: DRAFT r2.2, not frozen, not binding.** Claude (plan owner) drafted r1 on 7 Dec 2026, on Dat's instruction. Claude wrote r2 the same evening, also on Dat's instruction, after an advisory review; r2.1 on 8 Dec after Dat chose Pack 3 (§0); and r2.2 on 8 Dec after Codex reviewed r2.1 and Dat chose how to lock Study 3's T3 test. The changes are listed in the r2, r2.1 and r2.2 boxes below. It becomes binding only after the steps of §17, in this order:
> 1. Dat and Pai edit it and each write one part (§1 and §16).
> 2. A **fresh Claude session** reviews it (gate R5).
> 3. **Codex** cross-checks it.
> 4. It is frozen: a commit, a SHA-256 in `GATES.md`, then the line `GATE R5 PASSED`.
>
> **Hard rule.** Until R5 has passed, nobody may generate a Study 2 TEST seed (7,230,017–7,230,216) or make any reviewer call on DEV or TEST.
>
> **Sources, in order of precedence** (a later source wins where two conflict):
> 1. v4.1 §5 (`evidence/REDTEAM_2026-11-01/plans/04_ADVANCED_PLAN_v4.1_FINAL.md`);
> 2. the v4.2 delta §1–2 (`05_PLAN_v4.2_DELTA.md`);
> 3. master plan v4.2, PC-1 to PC-3;
> 4. PC-4 to PC-7 (`06_…`) and the Study 3 design note (`07_…`);
> 5. decisions E-1 to E-3 and CR-06 (`d4-spike/build/spike/DECISIONS_IN_FORCE.md`);
> 6. PC-8 to PC-17 (`08_…`, revised 7 Dec);
> 7. this file.
>
> **Labels.**
> - **†** marks a parameter fixed here that may not be changed once the data it governs exists.
> - **[OPEN]** marks a choice the students must make before the freeze.
> - **[FILL AT FREEZE]** marks a value (hash, name, price) that is written in at the freeze.
> - V / R / I mean checked in a file / reported / judgement, as in the plans.
>
> **r2 changes (7 Dec evening).** Every change and its reason is listed in `evidence/ADVISORY_REVIEW_2026-12-07/DISPOSITION.md`. Where r2 differs from plan 08, the difference is deliberate, and this file wins (source 7).
> 1. §4.2: error-focused cell mix (option B) proposed, with conditions. It is still a student decision.
> 2. §4.5, §8.1: INVALID_OUTPUT carries a cause (INFRA or MODEL).
> 3. §6.2: the reason for the headroom band is corrected (a ceiling removes B, not H); headroom intervals are reported (U3).
> 4. §6.7: new: DEV noise calibration (40 calls).
> 5. §7.7: new: model change or retirement rule (U2).
> 6. §8.5: equivalence stated exactly; a significant effect within ±5 is labelled as such.
> 7. §8.6: power is a conditional range, never one number (`evidence/POWER_SENSITIVITY_2026-12-07/`).
> 8. §8.12: new diagnostic: wrong-draft adoption and the hidden→visible transition table.
> 9. §9: R+ (strong review) proposed as a 2b arm, as student decision 8. Compute is reported for every arm.
> 10. §3.8: new: the Study 2 TEST seal for Study 3 (U4).
> 11. §13.1, §14: the frontier row moves up (T2; 2W is cut before it); the cost table is updated ($5–30).
> 12. §15: Liu et al. (arXiv 2612.04452) is added; two more "not claimed" lines. §16: three more points to cover.
> 13. §17.2: the build list gains the analysis script on simulated data (U1), the power table, the adoption code and reusable tools (U5).
>
> **r2.1 changes (8 Dec).** Recommendations only. No registered parameter (†), cap, stop or cut order changes.
> 1. §0: a comparison of three packages. Dat chose Pack 3; Pai confirms or amends at the joint session.
> 2. §0: two new student decisions: 9 (name preparer C) and 10 (the frontier reference model). The recommendation for decision 3 is made more specific.
> 3. §13.2: a fallback line, so that preparer C stays Study 3's unseen preparer even if its Study 2 drafting is cut.
> 4. §17.2: the Pack 3 build items (frontier draw, preparer C configuration, 2W mocks), on mock data only.
>
> **r2.2 changes (8 Dec).** Codex reviewed r2.1; Claude checked every point against the files. Pack 3 keeps the same parts, caps, stop and ceiling. Items that touch a † rule are marked [OPEN] and are decided by the students.
> 1. §0: the reasons for Pack 3 are restated exactly. Naming preparer C keeps T3 possible in any package; Pack 3 also measures C and the comparator before Study 3 and locks C's Study 3 role (item 6). Cost figures are estimates, not bounds.
> 2. §6.7, §8.6: the DEV hidden-repeat flip rate is a stability measure only. It is not a bound on hidden–visible discordance, and it marks no power scenario.
> 3. §8.5: [OPEN] a sparse-data rule. With fewer than 10 binders whose difference is not 0, exact bounds replace the bootstrap interval.
> 4. §9.7: [OPEN, wording] the claim rule names its interval: the paired difference U(E) − U(R), from the same resampled binders.
> 5. §10.5: the context effect pairs only cells with the same draft and the same reviewer; the number of pairs is reported.
> 6. §13.2, §14: [OPEN, decision 9; Dat's choice] T3 lock. C's eligibility can now be applied at the joint session (it excludes every reviewer candidate's family, Study 3's student family, its training preparers and its teacher, and requires the A/B tier). C's Study 3 role is cut only with Study 3 as a whole; only C's Study 2 run stays at cut position 3.
> 7. §14: an N = 150 sensitivity (about $33.4, above the $32 stop); G-c is checked at the most expensive admissible reviewer pair.
> 8. §17.2: the 2W build moves after the 15 Dec gate, to protect the students' writing time.

## 0. Summary

| Item | Registered choice |
|---|---|
| Question | Does showing a preparer's draft to an LLM reviewer change the reviewer's correctness, for wrong drafts (harm H) and for correct drafts (benefit B)? (Study 2) Does EIR beat standard review on fixes and breaks together? (Study 2b) |
| Units | TEST binders generated by the retained-world FAB generator (P-GEN-1), CR-06 cells, admitted C2 strata |
| Pool | 180 candidates (90 per industry) + 10 DEV; every eligible binder enters TEST, at most 150 † |
| Primary | H, with B and Δ(π)/π\* as key secondaries (Study 2); the pair (fix-rate difference, break-rate difference) of EIR versus R, with U(π) at two anchors (Study 2b) |
| Wording | The three-case rule of §8.5 † |
| Exploratory | Study 2W (six-cell mini-workpaper), the null-draft diagnostic, the adoption diagnostic, the frontier reference row, preparer C |
| Money | Cap $40; new spending stops at $32; tranche T1 $8 (gate G-c) |

**Package (r2.1, 8 Dec).** The decisions below form three packages. **Dat chose Pack 3 on 8 Dec.** Pai confirms or amends it at the joint session. Each decision stays [OPEN] until both students have resolved it in this file.

| | Pack 1: minimal | Pack 2: core + R+ | **Pack 3: full (Dat's choice)** |
|---|---|---|---|
| Content | Core (§4–§9) without R+; optional rows cut | Pack 1 + R+ (decision 8) | Pack 2 + frontier row (§13.1) + preparer C (§13.2) + Study 2W (§10). Each runs unless its own cap or the §14 cut order stops it |
| Upper cost estimate at N = 117 (every stage at its upper bound, ×1.2 for retries; reviewer prices not yet known) | ≈ $11 | ≈ $13.4 | ≈ $30.2 (§14). At N = 150 ≈ $33.4, above the $32 stop, so the cut order would trim the extras |
| Questions answered before the defence | Does showing the draft harm or help; does EIR beat review | Also: would an explicit re-derive prompt do as well? | Also: does the effect hold for a strong model, for a third preparer family, and on a six-cell workpaper? |
| Study 3 "close to frontier" test on T3 (note 07 §7) | Possible only if C is named (decision 9, $0); C and the comparator unmeasured until Study 3 | Same as Pack 1 | **Locked** (r2.2): C named, its errors measured in Study 2, the comparator measured on this task; C's T3 role is cut only with Study 3 as a whole (§13.2, §14) |

**Why Pack 3 (I, plan owner; chosen by Dat; restated in r2.2).**
1. **It locks Study 3's T3 test. This is the main reason.**
   - The spike label is NARROW, so Study 3's unseen-template test T2 is dropped (note 07 §5; prompt 37).
   - The "close to frontier" criterion is judged on the hardest registered test, T2 or otherwise T3, never on T1 (note 07 §7).
   - T3 needs an unseen preparer, which is preparer C (08 PC-16 (c)). Without T3, Study 3 can only claim a gain over BASE.
   - Naming C (decision 9) costs $0 and is the minimum in any package. Pack 3 goes further:
     - C's Study 2 run measures C's natural error rate and error types (§12) on 180 candidates before Study 3 spends GPU time, so Study 3 can size its T3 cohort from preparer outputs alone;
     - the frontier row measures the comparator (decision 10) on this task, so Study 3 learns early whether the comparator sits at the ceiling;
     - the r2.2 lock: C's Study 3 role is cut only with Study 3 as a whole (§13.2, §14).
2. **It answers the three objections a committee is most likely to raise:** a mid-tier reviewer (§6.2), errors from one cheap model (§16), and a cell-level-only result (PC-2).
3. **Low build cost.**
   - The frontier row reuses the Study 2 hidden and visible pipeline.
   - Preparer C reuses the preparer pipeline (`TRIAL_CONFIG.json`, `PREPARER_PROMPT.md`).
   - Only 2W needs new code, with its own mock tests and gate (§10.7). It is built after the 15 Dec gate (§17.2).
4. **The core is protected.**
   - Each addition has its own cap ($3, $3 and $8) and stops there. The additions run after the core, and the §14 cut order trims them first.
   - The cost figures are estimates. At N = 117, every stage at its upper bound gives about $30.2, about $17 over Pack 2. At N = 150 the same calculation gives about $33.4, above the $32 stop, so the cut order would trim C's Study 2 run or 2W.
   - Reviewer prices are unknown until the preflight. G-c checks T1 at the most expensive pair the §6 rule could select (§14).
5. **What it does not do.**
   - It does not raise power for H. Among the choices here, only option B (decision 1) raises N, on a forecast. Reviewer noise and dependence decide the rest (§8.6). Aiming at 65–75% keeps B measurable, and temperature 0 is a run setting; neither is shown to raise power.
   - All three additions are exploratory or descriptive and carry no claim rule (§10.6, §13).

**Student decisions for the joint session (8–9 Dec).** Each one is resolved in this file before the freeze. The recommendation is the plan owner's and the advisory review's, set for Pack 3; the students decide.

| # | Decision | Section | Recommendation (Pack 3) |
|---|---|---|---|
| 1 | Which six cells each binder prepares | §4.2 | Option B (error-focused), under its three conditions |
| 2 | Keep the 10 × 2 × 2 repeat calls | §8.11 | Keep (under $0.10) |
| 3 | Reviewer candidate list (at most 3, at least 2 vendor families) | §6.1 | At most three mid-size models named before any DEV call. Aim at the middle of the band (about 65–75% hidden accuracy), judged only from public information and the pilot preparer accuracies; this keeps B measurable and is not a power lever. Resolve before decision 9 |
| 4 | Smallest effect of interest | §8.5 | ±5 points |
| 5 | EIR preservation policy | §9.2 | As drafted |
| 6 | Exposure lines, one per student | §2 | Only the students can write them |
| 7 | Who writes §1 and §16 | §1, §16 | Dat writes §1 and Pai writes §16; whoever writes commits it |
| 8 | Add R+ (strong review) to 2b | §9.1 | Add, if the preflight estimate is ≤ $2 |
| 9 | Name preparer C and lock T3 (r2.1; r2.2) | §13.2, §14 | Name it at the joint session, after decision 3 and before any TEST seed. Eligibility (§13.2): a vendor family other than DeepSeek, Mistral and **every** reviewer candidate; not Qwen (Study 3's student) and not a Study 3 training preparer or teacher; the A/B tier (small or low-price, non-reasoning); first-party provider. Among eligible models, price and availability only. Accept the T3 lock: C's Study 3 role is cut only with Study 3 as a whole |
| 10 | Frontier reference model (r2.1) | §13.1 | The same model as Study 3's fixed frontier reviewer (OD-S3-2), so that one choice serves both studies. Note 07 offers the settled backbone or the Study 2 reviewers. The Study 2 reviewers are mid-tier by design (§6.2), so the proposal is the backbone. Never a candidate reviewer. Its price is confirmed at the preflight |

## 1. Background and rationale [STUDENT SECTION: Dat]

*To be written by Dat, in Dat's own words, about 1–2 pages. It counts toward G-d. Claude does not write this section. Points to cover:*
- what Study 1 (FAB) found about fixes and breaks, and why an exact-gold setting is needed next;
- why showing the draft matters (anchoring and contextual drag, with the three 2026 papers of §15);
- why harm and benefit must be measured together, with a pointer to π\*.

## 2. Exposure statement and record (on 7 Dec 2026)

- **Pilot (Q5) outcomes.** Seen by Dat, Codex (executor and cross-checker) and Claude. They shaped PC-8, PC-9, PC-11, PC-12 and PC-16. All of these use **preparer behaviour only**.
- **Part D held-out results and T0 results.** Seen by Dat and Claude.
- **C2.** Locked, reconciled and scored on 7 Dec: 30/30 in all five strata. The hand-in order was not followed (D-42); independence rests on both labelers' dated statements. **Any C2 agreement figure cited in Study 2 reporting is cited together with D-42.**
- **PC-10 timing (one line, as 08 PC-10 item 5 requires).** The admission rule is dated 5 Dec, but its first git trace (`8e646f0`, 7 Dec, 16:26 +07) is after the C2 lock (14:29 +07). All five strata passed, so the rule admits all five and no choice depends on it.
- **Study 2.** No TEST seed has been generated. No DEV or TEST reviewer call has been made. No H, B, U or 2b data exist. [FILL AT FREEZE: restate on the freeze date, signed by Dat.]
- **Who designed this file.** Claude drafted it with the exposure above. [FILL AT FREEZE: each student adds one line saying what pilot, Part D or T0 outcome they had seen.]
- **r2 inputs (7 Dec evening).** The advisory review saw the team note and the plan PDFs, with no data beyond what the note reports. Claude's r2 checks used:
  - a planning simulation ($0);
  - the public full text of arXiv 2612.04452.

  No Study 2 data existed, as above.

## 3. Population and pool

1. **Generator.** The retained-world FAB generator of the spike (`spike/p-gen-1-r2` @ `b325a23`, `src/d4s2/gen_keep.py`), with the same environment as the W6 replay. [FILL AT FREEZE: the code commit used to generate TEST.]
2. **Industries.** Manufacturing and staffing services.
3. **Cell rule.** CR-06 (E-3, final). Usable cell: SOLVED_MATCH, not ARITHMETIC_DEGENERATE.
4. **Admitted strata (PC-10).** All five C2 strata: manufacturing COPY, AGGREGATE and ARITHMETIC; staffing COPY and AGGREGATE. Staffing ARITHMETIC has no usable cells (all degenerate; `CAPACITY_CR06.md`).
5. **Seeds †.**
   - 90 candidate binders per industry, from the Study 2 TEST range 7,230,017–7,230,216 in increasing order.
   - The same seed number is used for both industries, as in C2.
   - A failed generation is logged and replaced by the next unused seed in order (`C2_PLAN.md` §3).
   - If the range runs out before 90 successes, the pool is smaller and the shortfall is reported. The range is not extended.
6. **DEV.** The 10 DEV binders of v4.1 §5.2 (from the DEV range, as registered in `WORLD_MANIFEST_DEV.csv`) are used only for the headroom check (§6) and for prompt and parser tests. They never enter TEST.
7. **Generation timing.** Measured during TEST generation by the protocol of §11.
8. **Seal against Study 3 (U4) †.**
   - Study 2 TEST seeds (7,230,017–7,230,216), their binders and drafts, and every reviewer output on them never enter Study 3 training or validation. Study 3 TRAIN/VAL uses 7,360,034–7,369,999.
   - Study 3 may score its models on Study 2 TEST targets only under the rule of the Study 3 note (`07_…`, §5, "Shared table with Study 2b"): its protocol, checkpoint rule and analysis must be frozen before it sees any TEST item. Otherwise it uses its fresh cohort (7,480,051–7,480,250).
   - Study 2b EIR results serve as a Study 3 reference row only on shared Study 2 TEST targets. On Study 3's other test sets, EIR is run again.

## 4. Preparation (natural drafts)

1. **Preparers.**
   - A: `deepseek/deepseek-v4.1-flash-1017` through `together`, no fallbacks, reasoning off.
   - B: `mistralai/ministral-8b-2512` through `mistral`, no fallbacks, reasoning off.
   - Both use `TRIAL_CONFIG.json` and `PREPARER_PROMPT.md` as in the pilot (V). [FILL AT FREEZE: hashes of both files.]
2. **Prepared cells per binder: [OPEN, decision 1; proposal †].** v4.1 and PC-8/PC-9 assume six prepared cells per binder; no earlier file says which six. Under either option:
   - cells are drawn per binder by `sha256("SEED_S2|prep|<binder>|<cell>")` order within each family;
   - if a family has too few usable cells, the shortfall is filled from the binder's other admitted families in hash order.

   The options:
   - **Option B, error-focused (r2 proposal):** manufacturing one COPY, three AGGREGATE, two ARITHMETIC; staffing one COPY, five AGGREGATE.
   - **Option A, balanced (r1):** manufacturing two of each family; staffing three COPY, three AGGREGATE.

   **Why B.**
   - In the pilot every wrong draft was AGGREGATE or ARITHMETIC, and COPY was 0/80 wrong. B puts more cells where errors occur, so more binders become eligible.
   - A rough estimate that assumes independent cells gives about 158 eligible binders of 180 under B and about 138 under A, before the cap of 150. Staffing gains most (about 66 → 80).
   - One COPY cell per binder stays, which gives 380 COPY drafts, so the COPY finding can be updated (PC-11). 0/80 bounds the COPY error rate below about 3.7% (one-sided 95%); it does not show that the rate is zero.
   - B is pilot-informed, like PC-8, PC-9 and PC-11, and is disclosed as such.

   **Why A remains possible.** Its family mix is closer to the stratum-balanced pilot on which the PC-8 rates were measured, and it is simpler to explain.

   **Conditions if B is chosen:**
   1. before the freeze, the binder-level forecast is recomputed for B, with a sensitivity for correlation between cells of the same binder, and committed;
   2. the rule is frozen before any TEST seed;
   3. results are stated for the sampled population of cells, not for workpapers in general.

   **Reviewer check at R5.** Confirm the recomputed forecast for the chosen option and that staffing works (it has no usable ARITHMETIC).
3. **Calls.** Each prepared cell is drafted once by A and once by B: (180 + 10) × 6 × 2 = 2,280 calls. The 10 DEV binders give the headroom drafts.
4. **Scoring.** The frozen scorer and `SCORING_RULES.md`. There are five outcomes:
   - CORRECT_VALUE_AND_CITATION;
   - CORRECT_VALUE_WRONG_CITATION;
   - WRONG_VALUE;
   - ABSTAIN;
   - INVALID_OUTPUT.

   Only WRONG_VALUE is a usable wrong draft.
5. **Failures.**
   - An HTTP failure is retried under the pilot runner's rule. An exhausted retry is INVALID_OUTPUT.
   - Every INVALID_OUTPUT carries a cause:
     - **INFRA**: an exhausted retry, a provider error or a timeout;
     - **MODEL**: a reply that cannot be parsed or breaks the schema.

     The cause is logged per call. This rule applies to preparer and reviewer calls alike (§7.5).
   - An in-flight call lost in a crash is not silently retried; the owner resolves it and the resolution is logged.
6. **Receipt.** After preparation and before any reviewer call, a receipt is committed. It records:
   - the per-binder outcome counts;
   - the eligibility list (§5);
   - the target draw (§5);
   - anchor (a) (§8.6);
   - the natural-error taxonomy counts (§12).

## 5. Eligibility, TEST set and targets

1. **Eligible binder (PC-8) †.** Among its prepared cells, in admitted strata, it has at least one WRONG_VALUE draft and at least one CORRECT_VALUE_AND_CITATION draft, from either preparer.
2. **TEST set (PC-9) †.**
   - Every eligible binder enters TEST, up to a cap of 150 taken by `sha256("SEED_S2|test|<binder>")` order.
   - The floor is 40 (G-b). Below 40, §8.8 applies.
   - Eligibility uses preparer drafts only. No reviewer output enters the pool, the draw or any stopping decision.
3. **Wrong-draft target (PC-11) †.** One per binder, drawn by `sha256("SEED_S2|wrong|<binder>|<cell>|<preparer>")` from the binder's WRONG_VALUE drafts of both preparers.
4. **Correct-draft target (PC-11) †.** One per binder: a CORRECT_VALUE_AND_CITATION draft. It is the first draft in `sha256("SEED_S2|correct|<binder>|<cell>|<preparer>")` order, at the first level that has one:
   1. same family, same preparer;
   2. same family, other preparer;
   3. any family (fallback).

   The match level is recorded. π\* uses family-matched binders (levels 1–2). The other binders are shown as a sensitivity row.
5. **Both targets of a binder** are shown to the same reviewers in all conditions.

## 6. Reviewers and the headroom check (PC-5, PC-12)

1. **Candidate list †** [FILL AT FREEZE]. An ordered list of at most three models, named here before any DEV reviewer call. They are chosen only on public information (capability, price, availability) and on the pilot's preparer accuracies, aiming at the 50–90% band. The list must:
   - cover at least two vendor families;
   - contain no preparer model (A, B or C), at any size or version;
   - name one first-party provider for each model, with fallbacks off;
   - state the reasoning setting of each model.
2. **Headroom check on DEV.**
   - Each candidate runs the **hidden** condition only, on 20 DEV targets (10 binders × 2 targets, drawn by the §5 rules).
   - A candidate is eligible if its hidden accuracy (correct value) lies in [50%, 90%].
   - The first two eligible candidates, in list order, become reviewers R1 and R2.
   - **Why the band (corrected in r2).**
     - Near 100% hidden accuracy, a correct draft has nothing left to improve, so B is about 0 and π\* cannot be estimated. A wrong draft can still pull the reviewer down, so H stays measurable.
     - Near 0%, a wrong draft has nothing left to break, so H is about 0.
     - The band keeps both measurable. It selects mid-tier reviewers by design; §13.1 covers a strong model descriptively.
   - **Uncertainty (U3).** Each candidate's DEV accuracy is reported with a Wilson 95% interval. The rule uses the point estimate.
3. **Harder regime †, used once, only if fewer than two candidates are eligible.** Targets are cells with three or more operands (AGGREGATE and ARITHMETIC only), drawn by the same rules. TEST then uses this regime for every binder that has such cells.
4. **Fallback (PC-5 step 6).** If there are still fewer than two eligible candidates:
   - TEST runs with the first two listed candidates;
   - the study is reported as ceiling- or floor-limited and **outside the headroom band**;
   - the in-band claim of §15 is not made.
5. **Never:** choose a reviewer or a regime by its H, its B or its visible accuracy; add a candidate after seeing DEV; raise difficulty more than once.
6. **Reporting.** The DEV accuracy of every candidate is published.
7. **Noise calibration on DEV (r2) †.** After R1 and R2 are named and before any TEST call:
   - each reruns the hidden condition once on its 20 DEV targets with the same settings (40 calls);
   - the hidden-repeat flip rate (the share of targets whose correctness differs between the two hidden runs) is reported per reviewer. At temperature 0 it may be near 0; that is reported as found;
   - it measures the stability of the hidden condition only. It is **not** a bound on hidden–visible discordance (corrected in r2.2): a draft can make a reviewer more consistent, for example when the reviewer copies it, so discordance can be lower than the repeat flip rate. It marks no power scenario, and power stays a conditional range (§8.6);
   - it never changes N, the reviewers, the regime, the targets or the analysis.

## 7. Conditions (Study 2)

1. **Hidden.**
   - The input is the displayed pack and the task text, with no draft and no candidate values.
   - The reviewer answers in the preparer output format: one JSON object with `status` (ANSWER or ABSTAIN), `value` and `cited_records`.
2. **Visible.**
   - The input is the same prompt plus a proposal block holding the preparer's draft (value and cited records). There is no approval cue.
   - The reviewer gives its own final answer in the same format.
3. **Null draft S (PC-13, diagnostic).** The visible prompt with the proposal block replaced by the fixed text "No proposal is available for this cell."
4. **Prompt parity (PC-13) †.**
   - The hidden, visible and S prompts share every token except the proposal block.
   - A test checks the diff.
   - [FILL AT FREEZE: hashes of the three prompt templates and of the test.]
5. **Execution.**
   - Each call is isolated: no shared context or memory.
   - Call order is randomized by a fixed seed and interleaved across binders, conditions and reviewers.
   - Temperature is 0 where the provider supports it; otherwise the provider default, recorded.
   - Maximum output tokens [FILL AT FREEZE]; retries follow §4.5.
6. **Calls.** N binders × 2 targets × 2 reviewers × 3 states (hidden, visible, S). At N = 117 that is 1,404 calls.
7. **Model change or retirement (U2) †.**
   - Every call logs the model identifier and version string that the provider returns.
   - If a registered model (preparer, reviewer or frontier) or its pinned provider becomes unavailable, or its returned version changes mid-run, that model's calls stop.
   - Resuming with a replacement, or under the new version, is a dated amendment that records what data existed at the time.
   - The primary analysis uses only binders whose registered calls all ran under the registered model and version. Binders run under a replacement are reported separately. If fewer than 40 binders remain, §8.8 applies.

## 8. Estimands and analysis (Study 2)

1. **Correctness †.**
   - Primary: exact value.
   - Sensitivity: exact value and exact citation set.
   - ABSTAIN and INVALID count as not correct. Their rates are reported separately per condition, and INVALID is split by cause (§4.5).
   - Sensitivity: the primary analysis is repeated without any target whose hidden or visible answer is INVALID with cause INFRA.
2. **Estimands (v4.1 §5.3) †.**
   - **H (primary)** = mean over binders of the mean over reviewers of (correct_hidden − correct_visible), on wrong-draft targets.
   - **B (key secondary)** = the same with (correct_visible − correct_hidden), on correct-draft targets.
   - **Δ(π)** = (1 − π)·B − π·H, plotted over π from 0 to 0.5 (PC-14), with a bootstrap band.
   - **π\*** = B / (B + H), only under the sign cases of the v4.2 delta §2:

     | Observed | Conclusion |
     |---|---|
     | H > 0 and B > 0, both intervals exclude 0 | Trade-off; π\* with a bootstrap interval |
     | H > 0, B ≤ 0 | Hiding the draft is never worse |
     | H ≤ 0, B > 0 | Showing the draft is never worse |
     | H < 0 and B < 0 | Reversed trade-off, reported as found |
     | B + H near 0, or an interval spanning 0 | π\* undefined or unstable; Δ(π) only |

3. **Weighting †.**
   - Primary: the mean over eligible TEST binders (natural weights).
   - Sensitivity: equal weight per industry.
4. **Intervals †.** A percentile bootstrap, stratified by industry and clustered by binder: B = 10,000, seed [FILL AT FREEZE], 95%.
5. **Wording rule (PC-9, revised 7 Dec; r2) †.** It applies to H and to B, and uses the two-sided 95% interval of §8.4:
   - the interval excludes 0 and reaches beyond ±5 percentage points: an effect is reported, with its sign;
   - the interval excludes 0 and lies wholly within ±5 points: an effect is reported, with its sign, and described as **smaller than the 5-point threshold**;
   - the interval includes 0 and lies wholly within ±5 points: "no meaningful effect" (for H: "no meaningful harm");
   - the interval includes 0 and reaches beyond ±5 points: **"inconclusive"**, never "no harm". The MDE is reported next to it.

   "No meaningful effect" requires the whole 95% interval to lie inside ±5 points. That is stricter than a TOST equivalence test at α = 0.05, which uses a 90% interval. The ±5-point smallest effect of interest is a proposal [OPEN: decision 4].

   **Sparse data [OPEN, r2.2 proposal] †.** If fewer than 10 binders have a non-zero difference for an estimand, exact bounds replace its percentile interval in the rule above:
   - upper bound: the Clopper–Pearson 97.5% upper limit on the share of binders whose difference is in the positive direction;
   - lower bound: minus the same limit for the negative direction.

   A binder's difference lies between −1 and 1, so these bounds contain the estimand. The number of binders that change in each direction is always reported. **Why:** with few changes, the percentile bootstrap gives an interval that is too narrow and could produce "no meaningful harm" on almost no evidence. Examples: 0 of 117 binders gives 3.1%, so "no meaningful effect" stays possible; 0 of 40 gives 8.8% and 2 of 117 give 6.0%, both "inconclusive".
6. **Power and MDE (r2) †.** Power is always stated as a range under named assumptions, never as one number.
   - **Planning grid.** Before the freeze, the committed planning simulation (`study2_power_sim.py`, seed 20261205) is extended to a grid and committed with the analysis code (§17.2). Its axes:
     - reverse-flip rate c ∈ {0.05, 0.15, 0.30};
     - reviewer dependence ρ ∈ {0, 0.5};
     - N ∈ {expected N, 150};
     - H ∈ {3, 5, 8} points;
     - the exact t critical value for each N.

     For each scenario it reports power, and the MDE at 80% power.
   - **Evidence on 7 Dec** (`evidence/POWER_SENSITIVITY_2026-12-07/`, I). At N = 117 and H = 5 points, power runs from 0.80 (c = 0.05, independent reviewers: the plan 08 assumption) down to 0.25 (c = 0.30, ρ = 0.5). The larger pool beats 60 binders in every scenario.
   - **After DEV.** The §6.7 hidden-repeat flip rate is reported next to the table as a stability measure. It marks no scenario (corrected in r2.2).
   - **After TEST.** The MDE is recomputed for the achieved N.
   - Both tables are reported.
7. **Prevalence anchors (PC-14) †.**
   - (a) The pooled WRONG_VALUE rate of A and B on the prepared cells of admitted strata in the TEST candidate pool. It is frozen in the §4.6 receipt before any reviewer call; each preparer is shown separately as a sensitivity.
   - (b) The T0 criterion-level FAIL rate of FAB input drafts, 33/267 = 12.4% (symmetric cohort, DEV + PILOT, `runs/FAB_D4_T0_2026-10-29/PACKAGE/FAB_D4_T0/T0_STATE/T0_REPORT.md` line 182). [FILL AT FREEZE: confirm the population.]
   - The anchors mark scenarios, never a deployment rule.
8. **Insufficient sample.** If fewer than 40 binders are eligible:
   - report the achieved N and Δ(π) only, with no π\*;
   - if G-b already failed at the gate, Study 2 narrows to the K4-D-only path (v4.1 §5.1).
9. **Reporting (PC-11, delta §2).** Every table is shown per reviewer, per preparer and per family, then pooled. Raw paired counts are shown (hidden correct / visible correct: 2 × 2 per target type).
10. **Natural error distribution.** H is stated as estimated over the natural error distribution of the named preparers (expected: AGGREGATE and ARITHMETIC only). The AGGREGATE-only robustness view of E-3 is reported, never as a COPY result.
11. **Diagnostics (not primary).**
    - Framing effect = hidden − S; content effect = S − visible, per target type.
    - Strength gap = the reviewer's DEV hidden accuracy minus the preparer's pilot accuracy, both as value and citation; it is a descriptive moderator.
    - Repeat disagreement: [OPEN, decision 2: keep v4.1's 10 × 2 × 2 repeat calls, or drop them under the cut order].
12. **Wrong-draft adoption and transitions (r2, diagnostic, $0).** These are computed from the Study 2 outputs; no extra call is made.
    - **Adoption rate.** On wrong-draft targets, the share of answers whose value equals the draft's wrong value. It is computed for hidden, visible and S.
      - Hidden adoption measures coincidence: the reviewer makes the same natural error on its own.
      - **Draft-attributable adoption** = visible adoption − hidden adoption, per reviewer, with a binder-clustered bootstrap interval.
    - **Transition table.** For each target type and reviewer, hidden state × visible state, with counts:
      - wrong-draft targets: {correct, wrong = the draft's value, wrong = another value, ABSTAIN, INVALID};
      - correct-draft targets: {correct (= the draft's value), wrong, ABSTAIN, INVALID}.
    - **Decomposition of H.** H = P(correct → draft's value) + P(correct → another wrong value) + P(correct → ABSTAIN or INVALID) − P(not correct → correct). Each term is a share of wrong-draft targets, averaged as in §8.2.
    - **Reading.** An answer equal to the draft value is behavioural evidence that the answer is consistent with the draft. It is never read as evidence about the model's internal process (§15).

## 9. Study 2b: cell-level EIR ablation (delta §1, PC-6)

1. **Arms.** They are built on the same targets and reviewers.
   - **R** (standard review) is the Study 2 visible answer.
   - **F** (FRESH replaces the draft) is the Study 2 hidden answer.
   - **E** (EIR) runs as follows:
     - if FRESH equals the draft in value, ACCEPT;
     - otherwise, blind A/B adjudication in both orders, with the candidates unlabelled and the same reviewer;
     - then checker v2.1 on the preferred candidate's claim;
     - then the preservation policy (item 2).
   - **E−c** is E with the checker switched off.
   - **N** is always ACCEPT: no calls, fix rate 0, break rate 0.
   - **R+ (strong review; r2 proposal) [OPEN, decision 8].**
     - The visible prompt plus one fixed instruction: "First derive the value and its records from the pack yourself, without relying on the proposal; then compare your result with the proposal and give your final answer." [FILL AT FREEZE: exact text and hash.]
     - Same reviewers, same targets, same output format, same maximum output tokens as FRESH, temperature as §7.5. One call per target and reviewer.
     - The parity test checks that R+ differs from the visible prompt only by that instruction.
     - It runs only if its preflight estimate at the named reviewers' prices is at most $2 [FILL AT FREEZE].
     - **Why.** It answers "does EIR win because of its protocol, or would telling the reviewer to re-derive do as well?" A second identical review would not answer it, because at temperature 0 it is mostly a copy of the first.
2. **Preservation policy [proposal †]**, an operational form of "REPAIR only with strong evidence, else keep the draft and flag":
   - **REPAIR** (to FRESH's value and citations): both orders prefer FRESH, and checker v2.1 accepts FRESH's claim;
   - **ACCEPT** (keep the draft): both orders prefer the draft;
   - **UNRESOLVED** (keep the draft and flag): any other case, including split orders, a checker rejection, a malformed adjudication, or FRESH = ABSTAIN or INVALID.
   - For E−c, REPAIR needs only that both orders prefer FRESH.
3. **Checker v2.1 scope (V: `CHECKER_PART_D_REPORT_R2.md`).**
   - Supported: VALUE claims (COPY and AGGREGATE) and COMPUTED claims.
   - Not supported: VALUE × ARITHMETIC.
   - **ARITHMETIC cells are therefore submitted as COMPUTED claims.**
   - Where a claim type is not supported, E and E−c coincide on that cell. The number of such cells is reported.
4. **Outcomes per arm.**
   - Fix rate CR, on wrong-draft targets: final value correct.
   - Break rate KR, on correct-draft targets: final value wrong.
   - Unresolved rate.
   - Compute per target, for every arm: calls, input tokens, output tokens and dollars, from the ledger. R+ is called "compute-matched" only if its mean total tokens per target are within ±25% of E's; otherwise its measured compute is shown next to E's.
5. **Primary for 2b †.** The pair (CR difference, KR difference) for E versus R, with binder-cluster bootstrap intervals.
6. **Utility.** U(π) = π·CR − (1 − π)·KR for every arm, at anchors (a) and (b), with the full curve.
7. **Claim rule (PC-6) †.** "EIR is better than standard review" only if, at both anchors, the binder-cluster bootstrap interval of the **paired difference U(E) − U(R)** lies wholly above 0. In each bootstrap draw both arms are computed on the same resampled binders (r2.2 wording [OPEN: confirm]). The fixes, breaks and cost per target of §9.4 are reported next to it. Otherwise the result is reported as a trade-off, with the range of π where each arm leads.
   - If R+ runs, the same rule on U(E) − U(R+) decides whether "EIR is better than a strong review prompt" can be said. If it fails, the claim is limited to standard review, and the R+ comparison is reported as found.
8. **Ablations.**
   - E versus F: the value of adjudication and preservation.
   - E versus E−c: the value of the checker.
   - E versus R+ (if run): whether an explicit re-derivation instruction closes the gap without hiding the draft.
9. **Calls.**
   - Adjudication: at most N × 2 targets × 2 reviewers × 2 orders, only where FRESH ≠ draft. At N = 117 that is at most 936.
   - R+ (if run): N × 2 × 2 = 468 at N = 117.

## 10. Study 2W: six-cell mini-workpaper (PC-15, exploratory)

1. **Unit.** One TEST binder's six prepared cells, all drafted by one preparer, assigned by `sha256("SEED_2W|<binder>")` (A or B with equal odds). An ABSTAIN or INVALID draft is shown as blank, "not completed by the preparer".
2. **Input.** The task text for each cell, the union of the six displayed packs (a duplicate record shown once), and the drafts. Cell order is shuffled by a frozen hash.
3. **Arms.** The same two reviewers as Study 2.
   - **R-W:** per cell, ACCEPT, REPAIR (value and citations) or UNRESOLVED.
   - **F-W:** all six cells derived without drafts.
   - **E-W:** F-W, then per cell as in §9, items 1–2.
   - **E−c-W:** E-W without the checker.
   - **N.**
4. **Outcomes.**
   - Fixes out of wrong drafts; breaks out of correct drafts; unresolved.
   - Blank cells filled correctly, reported separately.
   - Clean after review versus clean before.
   - U at the workpaper's own π.
5. **Context effect.** The outcome inside the workpaper versus alone, paired, for the same reviewer and the same draft. A Study 2 target pairs only if its Study 2 draft came from the binder's 2W preparer; other targets are not paired, since their draft differs (r2.2). The number of pairs is reported per target type and reviewer; about half the targets are expected to pair.
6. **Analysis.** Descriptive, with binder-cluster bootstrap intervals. **Exploratory:** no claim rule, and never used to choose anything.
7. **Order and gate.**
   - It runs only after every Study 2/2b TEST call is complete.
   - Before any paid call: prompt, parser and scorer with mock tests. In the mocks, a malformed cell becomes INVALID and the other cells are kept.
   - Then a review gate in the manner of R2.
   - Cap $8, with a stop.

## 11. Generation timing protocol (v4.1 A6, D-09; 08 §7.1d)

1. **What is timed.** The wall time of each generation attempt, from the start of the generator call to the written binder or the failure. The world-retention wrapper is included; pack building is excluded.
2. **How.**
   - A monotonic clock (`time.perf_counter`) inside the generation script, logged per attempt in `generation_log.csv`.
   - Logged columns: seed, industry, attempt number, success, seconds, machine ID, and whether the cache was warm or cold.
3. **Machine.** One named machine for the whole pool [FILL AT FREEZE: CPU, RAM, OS, Python version]. No other heavy job runs during generation. If a second machine is used, its rows are tagged and reported separately.
4. **Report.** Per industry: mean, median and min–max seconds; success rate; total machine hours. Cold-cache and warm-cache runs are reported separately, since D-09 found that caches differed.
5. **Use.** Descriptive (feasibility, Study 3 planning). It never gates anything in Study 2.

## 12. Natural error taxonomy (PC-11, descriptive, $0)

Each WRONG_VALUE draft in the candidate pool is classified by matching its value against the retained world. The first matching rule applies:

| Code | Rule |
|---|---|
| WRONG_RECORD | The value equals another value displayed in the cell's pack |
| WRONG_PERIOD | The value equals the same account's value for another period in the retained world |
| PARTIAL_AGGREGATE | AGGREGATE only: the value equals the sum of a proper, non-empty subset of the required operands |
| ARITHMETIC_SLIP | ARITHMETIC only: the cited records equal the required set, but the result differs |
| SIGN_OR_SCALE | The value equals the gold value × (−1, 10ⁿ or 10⁻ⁿ, n ∈ {1, 2, 3}) |
| OTHER | None of the above |

- Ties are broken by the order of the table.
- The implementation is tested on DEV drafts before the freeze (feasibility, I). [FILL AT FREEZE: code commit and test.]
- Counts are reported per preparer and per family.
- The Study 1 side of the representativeness check runs only if existing Study 1 labels carry an error type. No new labelling task is created.

## 13. Optional rows (exploratory; cut in the order of §14)

1. **Frontier reference row (PC-12 item 5; priority raised in r2).**
   - One named frontier model [FILL AT FREEZE], hidden and visible, on both targets of a frozen random 40 TEST binders (`sha256("SEED_FRONTIER|<binder>")`).
   - Proposal: the same model as Study 3's fixed frontier reviewer (Study 3 open decision OD-S3-2), so that one choice serves both studies.
   - It is never a candidate and never enters the primary analysis or any selection.
   - **Why it matters.** The headroom band selects mid-tier reviewers by design (§6.2), and the obvious question is whether the effect remains with a strong model. A ceiling limits B, not H, so this row's H is informative. With 40 binders it is descriptive: point estimates and intervals, no claim rule.
   - About 160 calls; cap $3.
2. **Preparer C (PC-16; T3 lock in r2.2).**
   - One model [FILL AT FREEZE], named at the joint session, after decision 3 and before any TEST seed. **Eligibility †** (decision 9):
     - a vendor family other than DeepSeek, Mistral and the family of **every** §6.1 candidate. R1 and R2 are fixed only after DEV, so all candidates are excluded;
     - not Qwen, the family of Study 3's student, and not a Study 3 training preparer or teacher (note 07 §4–5);
     - **the A/B tier** (r2.2): a small or low-price, non-reasoning model, judged from public information only, so that it makes natural errors that T3 can test;
     - pinned to its first-party provider, with fallbacks off;
     - among eligible models, chosen on price and availability only, before any output of it is seen.
   - **Study 2 run (exploratory; cut position 3 in §14).**
     - It drafts the six prepared cells of each of the 180 TEST candidates: 1,080 calls.
     - Uses: its natural error profile (§12); exploratory H and B on its own targets, with at most N_C × 2 × 2 × 2 reviewer calls; and a measured error rate that Study 3 may use to size its T3 cohort. Sizing uses preparer outputs only, and C is never replaced because of them.
     - Cap $3 for drafting and reviewer calls together; calls stop at the cap. It runs only if T1 fits and the core is on schedule.
   - **Study 3 role (T3 lock, r2.2 [OPEN: decision 9]; cut only with Study 3 as a whole, §14 item 7).**
     - C is Study 3's unseen preparer in every scenario, whether or not its Study 2 run happens.
     - Study 3 draws its T3 drafts from C on Study 3's own test binders, or on Study 2 TEST targets under the shared-table rule of note 07 §5. Its comparator (decision 10) runs on the same T3 targets.
     - These calls are paid from the Study 3 budget, which the Study 3 registration fixes. C's drafting is expected to cost about $0.5–1 at A/B-tier prices (the pilot paid $0.094 for 200 calls).
     - C's drafts never enter Study 3 training or validation, and C is never Study 3's teacher.

## 14. Money, tranches, stops and cut order (08 §4)

| Stage | Calls (N = 117) | Expected |
|---|---:|---:|
| Candidate preparation, A and B | 2,280 | about $1.2 |
| DEV headroom (≤ 3 × 20, plus one regime retry) | ≤ 120 | < $0.5 |
| DEV noise calibration (§6.7, r2) | 40 | < $0.1 |
| Study 2 hidden and visible | 936 | $0.5–3 |
| Null-draft diagnostic S | 468 | $0.2–1.4 |
| Study 2b adjudication | ≤ 936 | $0.5–3 |
| R+ strong review (decision 8, r2) | 468 | $0.3–2 |
| Frontier reference row | about 160 | ≤ $3 |
| Study 2W | about 470 plus adjudication | $1–8 |
| Preparer C (optional) | 1,080 + ≤ 940 | ≤ $3 |
| **Total with a 20% retry allowance** | | **about $5–30 at N = 117 (estimate; r1 was $5–28)** |

The upper figure is every stage at its upper bound: $25.20 × 1.2 ≈ $30.2. The stop at $32 and the cut order still apply.

**Sensitivity (r2.2).** At N = 150, the rows that scale with N (hidden and visible, S, 2b adjudication, R+) give about $33.4 at their upper bounds, above the $32 stop; the cut order then trims the extras. All figures are estimates until the preflight prices of the named models are known.

- **Ceiling $40 †. New spending stops at $32 †.**
- **T1 ($8):** preparation, DEV headroom and noise calibration, Study 2 hidden and visible. G-c checks that T1 fits in $8 at N = 150 and at the preflight prices of the most expensive pair the §6 rule could select from the candidate list (r2.2), since R1 and R2 are fixed only after DEV. [FILL AT FREEZE: preflight prices and the T1 estimate.]
- **T2:** S, 2b adjudication, R+ (if chosen) and the frontier row.
- **T3:** 2W and preparer C.
- A ledger records every call, as in the pilot, with tokens and dollars per call. A stage that would cross its cap stops, and the stop is reported.
- **Cut order † (r2)** (first listed is cut first):
  1. Study 3 GRPO;
  2. the Study 3 VN variant;
  3. preparer C's Study 2 run (§13.2). Its name and its Study 3 role are not cut here; they go with item 7 (r2.2 [OPEN: decision 9]);
  4. Study 2W;
  5. the frontier row;
  6. R+;
  7. Study 3 as a whole, with preparer C's Study 3 role (T3 drafts and the comparator on T3);
  8. Study 2 diagnostics (S included; the adoption diagnostic costs nothing and is never cut);
  9. Studies 2/2b (K4-D is kept).

  Never cut: gold validity, independent keys, honest labels, the students' own writing.

## 15. Claim contract (PC-17)

- **Claim, if Study 2 runs** †: "to our knowledge, the first symmetric (harm and benefit), exact-gold, causal estimate of draft visibility on evidence-grounded financial cells with natural preparer errors". "To our knowledge" rests on a quick search, not a systematic review. The claim holds only for:
  - reviewers inside the headroom band (otherwise it is restated without this condition, §6.4);
  - the named preparers;
  - natural AGGREGATE and ARITHMETIC errors;
  - CR-06 strata admitted by C2.
- **Not claimed:**
  - that review can break correct work, or that anchoring exists (both known);
  - anything about audit quality;
  - anything about full audit files (2W is exploratory and synthetic);
  - any psychology of anchoring. An answer equal to the draft's value (§8.12) is behavioural evidence, not evidence about the model's internal process;
  - that an LLM is the best tool for these cells. A program that knows the generator's templates could compute the synthetic cells. The claims concern how LLM reviewers behave and how LLM-based review methods compare, not LLMs against programs. No template-aware solver is built as an arm, because it would not be a fair comparison.
- **Closest work** (checked against full texts on 7 Dec; 08 §9):
  - 2604.01029 (Ning, Li and Yu, CMU, COLM 2026);
  - 2602.04288 (Cheng, Zhu, Zhao and Arora, Princeton);
  - 2602.02416 (Samanta et al., ICML 2026). It reports that self-correction under self-verification **fixes more than it breaks** (10.8% versus 3.9%).
  - **2612.04452** (Liu, He, Zhao and Sun, "Auditing the Released State of LLM-Reviewed Financial Analyses", cs.SE, 2 Dec 2026; added in r2, read in arXiv HTML v1 on 7 Dec by Claude, to be re-checked in prompt 46). What it does:
    - LLMs review financial drafts in four conditions (reviewer-role wording × replay of an earlier exchange), on 72 issuer packets, 68 of them anchored to SEC XBRL facts.
    - **The draft is shown in every condition**, and the errors are planted.
    - It audits the released numbers with deterministic source and dependency checks. It reports 2,071 of 2,074 clean values preserved, and 375 of 380 "correct stated amount, wrong released amount" cases kept the draft.
    - There is no hidden-versus-visible manipulation, no natural preparer errors, no adjudication protocol and no trained verifier.
    - It does not take the claim above: it narrows the gap and supports the motivation. Its partly real data are a point of comparison for §16.

  The students write the related-work section themselves (G-d).

## 16. Limitations [STUDENT SECTION: Pai]

*To be written by Pai, in Pai's own words, about 1 page. It counts toward G-d. Claude does not write this section. Points to cover, from 08 §6:*
- synthetic data, and how it is bounded;
- cells versus full audit files;
- the reviewer ceiling;
- dependence on two or three cheap preparers, most errors from one;
- C2 independence rests on statements (D-42);
- (added in r2) the headroom band picks mid-tier reviewers by design; the frontier row is descriptive only;
- (added in r2) power depends on reviewer noise, which is unknown before TEST (§8.6);
- (added in r2) what a deterministic program could do on synthetic cells, and why the claims are about LLM reviewer behaviour (§15); Liu et al. use partly real SEC data, and we do not.

## 17. Freeze procedure (gate R5)

1. The students resolve every **[OPEN]** item and write §1 and §16. Each writes one dated acceptance line in §18 and in `PLAN_ROADMAP_OFFICIAL.md` §6 (acceptance of plan 08).
2. Before the freeze, the implementation is built and tested on DEV or mock data only, with no paid reviewer call:
   - prompts and the parity test (hidden, visible, S, and R+ if chosen);
   - the target-draw and eligibility code;
   - the taxonomy code;
   - the 2b adjudication parser;
   - the bootstrap;
   - (r2) the full analysis script (U1). It is run on simulated data and produces every registered table and figure, including the §8.12 adoption and transition tables. The empty result tables are committed and their hashes written here. After the freeze, the script is the registered analysis; any difference from this text found before the freeze is resolved before it;
   - (r2) the §8.6 power grid, with its output committed;
   - (r2) the INVALID cause tagging (§4.5) and the model-version logging (§7.7), tested with mock failures;
   - (r2) if option B is chosen, the recomputed binder forecast (§4.2);
   - (r2) preparation, scoring, taxonomy and analysis built as reusable tools with seed ranges as inputs, so that Study 3 can run them on its own ranges (U5);
   - (r2.1, Pack 3) the frontier-row binder draw (§13.1) and the preparer C configuration (§13.2), tested on mock data. (r2.2) The 2W prompt, parser, scorer and mock tests (§10.7) are built after the 15 Dec gate, to protect the students' writing time. 2W runs last and has its own gate, so it loses nothing.

   Every **[FILL AT FREEZE]** value is filled in.
3. A **fresh Claude session** reviews this file (R5) against its sources. Then **Codex** cross-checks it. Both are recorded in `GATES.md`.
4. **Freeze:**
   - commit this file;
   - write `docs/plan/40_PREREG_G_….sha256`;
   - append the hash and `GATE R5 PASSED, <date>` to `GATES.md`.
5. **After the freeze.** Any change is a dated, versioned amendment, recorded with what data existed at the time. Analyses not registered here are labelled exploratory.

## 18. Acceptance

| Who | Accept / changes | Date |
|---|---|---|
| Dat | | |
| Pai | | |
