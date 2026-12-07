# Plan v4.2, revision of 5 Dec 2026: post-Step 3 clarifications PC-8 to PC-17

> **Author:** Claude (plan owner), 2026-12-05, at Dat's request ("quality first").
>
> **Status:** an AI-prepared proposal on top of master plan v4.2 (PC-1 to PC-7 and the Study 3 design note). The plan version stays **v4.2**, as decided on 10 Nov ("clarifications and addenda, no v4.3", file 06 §5). Everything in v4.2 stands unless changed here. Nothing here changes T0, Study 1, the 38b protocol, the C2 plan, or anything frozen for Part D.
>
> **When it binds:** Dat and Pai accept it in writing (one dated line each), and every number marked *proposal* is written into PREREG-G and frozen **before the data it governs exists**, that is, before any Study 2 TEST seed is generated and before any DEV reviewer call.
>
> **Labels:** V = checked by me in a file on 5 Dec; R = reported in a source I read; I = my judgement.
>
> **Inputs:**
> - Step 3 artifacts on `spike/p-gen-1-r2` @ `d96316b`, plus the pilot result that is not yet committed (`build/spike/trial/PILOT_RESULT.md`, run `845bb1bc…`);
> - v4.1 §5 and §10; the v4.2 delta §2 and §6; PC-5 and PC-6; plan 39 §3;
> - a literature check on 5 Dec (§9).

## 0. Summary

| # | Change | Why | Kind | Extra cost |
|---|---|---|---|---|
| PC-8 | Gate G-b counts **binders**; the pilot forecast is restated | The v4.2 delta counts eligible binders; the pilot formula counted cells | Clarification | $0 |
| PC-9 | Candidate pool of 180 binders (90 per industry); every eligible binder enters TEST; registered MDE and "inconclusive" rule | 60 binders give 80% power only for H ≥ about 8 points; similar 2026 studies report 3–8 points | Amendment, prospective | about $2–4 |
| PC-10 | C2 decides which strata enter Study 2, fixed **before** the C2 lock | Avoids deciding after seeing C2 | Clarification | $0 |
| PC-11 | Family-matched correct-draft target; reporting by preparer and family; natural error taxonomy | The pilot had no COPY errors, so π\* would mix family populations | Amendment, prospective, informed by the pilot | $0 |
| PC-12 | Reviewer candidates chosen for headroom; the harder regime is declared now; a reviewer is never a preparer; optional frontier reference row | A flash model scored 96% on these packs in the pilot | Strengthens PC-5 | $0–3 |
| PC-13 | Prompt parity and a null-draft diagnostic | Separates draft content from review framing (2604.01029) | Diagnostic | about $1 |
| PC-14 | The two prevalence anchors are fixed | PC-6 requires them before TEST | Clarification | $0 |
| PC-15 | **Study 2W:** review of a six-cell mini-workpaper | Narrows the cell-level limit (PC-2) | **Exploratory** | ≤ $8 |
| PC-16 | Preparer C | Natural errors currently come from one 8B model; C also serves as Study 3's unseen preparer | Optional, exploratory | ≤ $3 |
| PC-17 | Positioning and claim contract | Two close 2026 papers are not cited anywhere | Writing | $0 |

What this revision cannot fix is listed in §6.

## 1. What Step 3 established

- **V Part D run 2.** R1 PASSED. 10 held-out binders, 1,780 cases. The per-family headline matrix equals DEV in all 384 cells (`CHECKER_PART_D_REPORT_R2.md`).
- **V Pilot (Q5).** 200/200 calls, $0.0942 ledger spend.
  - Preparer A (`deepseek/deepseek-v4.1-flash-1017` via `together`): 96/100 correct value and citation, 4 wrong value, 0 abstain, 0 invalid.
  - Preparer B (`mistralai/ministral-8b-2512`): 35 correct value and citation, 1 correct value with wrong citation, 17 wrong value, 22 abstain, 25 invalid.
  - **COPY: 0 wrong values in 80 calls across both preparers.** All 21 wrong values are AGGREGATE or ARITHMETIC.
- **V Binder level.** Computed on 5 Dec with the frozen scorer's `classify()`, printing counts only (§8). Binders with at least one wrong value among their piloted cells:
  - manufacturing: **9/10**, all from preparer B; mean 6.0 piloted cells per binder;
  - staffing: **4/10** (3 with an A error, 3 with a B error); mean 4.0 piloted cells per binder.
- **V C2.** Packet released (R3 PASSED on 24 Nov). No hand-in line in `GATES.md` yet. Key sealed.
- **Open:** Q11, the Step 3 report, R4.

## 2. Changes

### PC-8. Gate G-b counts binders, not cells

**Problem.**
- v4.1 §5.1 says: "project how many eligible wrong-draft targets 120 candidate binders would give". The v4.2 delta §2 says: "if fewer than 40 eligible binders…".
- Each binder contributes one wrong-draft target (v4.1 §5.2).
- The pilot forecast (Q5 run prompt, step 3) instead summed the expected wrong cells over every usable cell, times 30 binders per industry. The result, **87.5, is a cell count on 60 binders.**

**Change.**
1. **Eligible TEST binder:** at least one WRONG_VALUE cell and at least one correct-draft cell among its prepared cells, both in strata admitted by PC-10.
2. **G-b forecast** = Σ over industries of (candidate binders × observed binder eligibility rate), with Wilson 95% bounds. From the pilot (V for the rates, I for the projection):

   | Candidates per industry | Point | Low | High |
   |---:|---:|---:|---:|
   | 30 | 39 | 23 | 50 |
   | 60 (v4.1 limit of 120 in total) | 78 | 46 | 100 |
   | 90 (PC-9) | 117 | 69 | 150 |

3. The R4 record shows both numbers: the run-prompt formula as executed (87.5) and the binder count. **G-b is decided on the binder count. The threshold stays 40.**

**Caveats (I).**
- Staffing pilot binders had 4.0 piloted cells each, against 6 prepared cells per TEST binder, so the staffing rate is conservative.
- The projection assumes TEST binders behave like the 20 DEV binders.

**Exposure.** This was written after the pilot. It rescues nothing:
- with v4.1's 120 candidates, both counts pass;
- with 60 candidates, the binder count fails at the point estimate.

That is why PC-9 fixes the pool size before TEST.

### PC-9. Sample size: a larger candidate pool, every eligible binder, a registered MDE

**Problem.**
- V, simulated power for H (§8 states the assumptions). Probability that the 95% interval excludes 0:

  | Binders | H = 0.05 | H = 0.08 | H = 0.10 | H = 0.15 |
  |---:|---:|---:|---:|---:|
  | 40 | 0.33 | 0.60 | 0.75 | 0.94 |
  | 60 | 0.50 | 0.80 | 0.91 | 0.99 |
  | 90 | 0.69 | 0.94 | 0.98 | 1.00 |
  | 117 | 0.82 | 0.98 | 1.00 | 1.00 |

- R, effect sizes in similar work:
  - 2604.01029 reports draft-content effects from −3.0 points (not significant) to −7.9 points;
  - Contextual Drag (2602.04288) reports 10–20% drops for most open-weight models.
- With 60 binders, an H of 5 points is detected half the time.

**Change (proposal).**
1. **Candidate pool:**
   - 90 binders per industry (180 in total), plus the 10 DEV binders of v4.1 §5.2;
   - seeds from the Study 2 TEST range 7,230,017–7,230,216 (PC-4), using the same seed number for both industries, as in C2;
   - a failed generation is logged and replaced by the next seed in order, as in C2_PLAN §3.
2. **TEST set:**
   - every eligible binder enters, capped at 150 by the hash order `sha256("SEED_S2|test|<binder>")`;
   - floor 40 (G-b); expected 117 (range 69–150).
3. Eligibility uses **preparer drafts only.** No reviewer output enters the pool, the draw or any stopping decision.
4. **Weighting:**
   - Primary: the mean over eligible binders (natural weights; manufacturing is about two thirds of the pool).
   - Sensitivity: equal weight per industry.
   - Intervals: bootstrap stratified by industry and clustered by binder, B = 10,000, fixed seed.
5. **MDE and wording:**
   - At the freeze, PREREG-G records the minimum detectable effect at 80% power for the achieved N, using the committed simulation (§8).
   - If the 95% interval for H includes 0 **and** its upper end exceeds the MDE, the result is reported as **"inconclusive", never "no harm".**
   - "No meaningful harm" may be stated only if the whole interval lies within ±5 points. This smallest effect of interest is a proposal.

**Cost.**
- Candidate preparation: (180 + 10) × 6 cells × 2 preparers = 2,280 calls (v4.1 had 1,560). That is about $1.2 at the pilot's cost per call (V: A about $0.0007, B about $0.00035).
- Reviewer calls scale with N (§4).
- Generation takes about 12–37 s per binder (V: D-09), so a few machine hours.
- No human hours.

**Why.** This is the largest gain in what Study 2 can conclude, for a few dollars.

### PC-10. C2 decides which strata enter Study 2 (fixed before the C2 lock)

1. A stratum that passes C2 (≥ 27/30, `C2_PLAN.md` §6) enters the Study 2 pool.
2. A failing stratum is left out of the primary pool. Its binders' cells may appear only in exploratory tables labelled "C2-failed stratum".
3. G-b (PC-8) is recomputed on the admitted strata only. If it falls below 40, Study 2 narrows to the K4-D-only path (v4.1 §5.1).
4. **Why now:**
   - No C2 label is locked yet (V: no hand-in line in `GATES.md` on 5 Dec).
   - The labelers already know the pass rule, so this adds no new incentive (I).

### PC-11. Target draw, reporting by preparer and family, natural error taxonomy

**Problem.**
- V: every wrong draft is AGGREGATE or ARITHMETIC. None is COPY.
- Correct-draft targets would come from all families, COPY included.
- H (measured on wrong-draft targets) and B (on correct-draft targets) would then rest on different family mixes, and π\* = B / (B + H) would combine them (I).

**Change (proposal).**
1. **Definitions:**
   - a wrong-draft target is a WRONG_VALUE cell, whatever its citations;
   - a correct-draft target is a CORRECT_VALUE_AND_CITATION cell only.
2. **Wrong-draft target:** one per binder, drawn by `sha256("SEED_S2|wrong|<binder>|<cell>|<preparer>")` from the eligible wrong cells of both preparers.
3. **Correct-draft target:** drawn from correct cells of the **same family** as the binder's wrong-draft target.
   - Preference order: same preparer, then the other preparer, then any family.
   - The match level is recorded per binder.
   - π\* uses family-matched binders; unmatched binders are shown as a sensitivity row.
4. **Reporting:** every table per reviewer, per preparer and per family, then pooled. The v4.2 delta §2 already requires per reviewer and per preparer; this adds per family.
5. **COPY:**
   - "No natural COPY errors (0/80 in the pilot)" is reported as a finding about natural preparer errors, updated with the TEST candidate-pool counts.
   - H is stated as estimated over the natural error distribution (AGGREGATE and ARITHMETIC).
   - The AGGREGATE-only robustness view of E-3 stays.
6. **Natural error taxonomy** (descriptive, $0, run on the candidate pool before any reviewer call):
   - Each WRONG_VALUE draft is classified by matching its value against the retained world: wrong record (equals another displayed value), wrong period, partial aggregate (a subset sum), arithmetic slip (right operands, wrong result), other.
   - The codebook is frozen in PREREG-G. Feasibility is confirmed in the implementation before the freeze (I).
   - This is the synthetic side of the v4.2 delta §2 representativeness check. The Study 1 side runs only if existing Study 1 labels carry an error type. No new labelling task is created (V: the 38b protocol has no error-type field).

**Exposure.** Informed by the pilot (COPY = 0). No reviewer data exists.

### PC-12. Reviewer candidates chosen for headroom (strengthens PC-5)

**Problem.**
- PC-5 admits a reviewer whose hidden accuracy on 20 DEV targets lies between 50% and 90%, and allows at most three candidates.
- V: the preparer task *is* the hidden condition (evidence and task, no draft).
  - Preparer A scored 96% correct value and citation on the pilot packs, above the band.
  - Preparer B scored 36% correct value, below it.
- A list of three frontier-class reviewers would probably all sit above 90% and use up PC-5 (I).

**Change (proposal).**
1. **Candidate list.** PREREG-G names the ordered list of at most three candidates.
   - They are chosen on public information and the pilot's preparer accuracies only, aiming at the band: expected capability between the two preparers.
   - The list covers at least two vendor families (panel r3-10: a single family is fatal).
2. **No self-review.** No reviewer is the same model as a preparer (A, B or C), because of self-preference (panel r2-13).
3. **Harder regime, declared now.** The one harder regime allowed by PC-5 step 5 is: target cells with three or more operands (AGGREGATE and ARITHMETIC only), drawn by the same rule. It is used once, and only if fewer than two candidates are eligible.
4. **Strength gap.** The reviewer–preparer strength gap is reported as a descriptive moderator: the reviewer's DEV hidden accuracy minus the preparer's pilot accuracy. R: 2604.01029 finds that strong drafts help weaker reviewers.
5. **Optional frontier reference row** (descriptive only):
   - one named frontier model, hidden and visible, on a frozen random 40 of the TEST binders, both targets;
   - never a candidate, never in the primary analysis or the selection;
   - it answers "what about a strong model?" and shows whether such a model is at ceiling;
   - about 160 calls, cap $3.

**Claim consequence.** Study 2 estimates apply to reviewers inside the headroom band on these packs (PC-5 reporting).

### PC-13. Prompt parity and a null-draft diagnostic

**Problem.**
- R: 2604.01029 separates three things: re-solving, the review framing (with a placeholder draft), and the draft's content.
- If the hidden and visible prompts differ by more than the draft, H mixes framing with content (I).

**Change.**
1. **Prompt parity.** The hidden and visible prompts share every token except the proposal block. Both are hashed in PREREG-G, and a test checks the diff.
2. **Diagnostic arm S (null draft):**
   - the visible prompt with the proposal block replaced by a fixed placeholder ("No proposal is available for this cell.");
   - run on both targets, for all TEST binders and both reviewers;
   - framing effect = hidden − S; content effect = S − visible;
   - reported as a diagnostic next to H and B. The primary is unchanged.

**Cost.** About N × 2 targets × 2 reviewers ≈ 470 calls (N = 117), about $0.2–1.4.

### PC-14. The prevalence anchors of PC-6 are fixed

1. **Anchor (a):** the preparers' WRONG_VALUE rate on eligible cells in the TEST candidate pool.
   - Pooled over A and B; each preparer separately as a sensitivity.
   - Computed after candidate preparation and before any reviewer call, then frozen in a receipt.
   - For orientation only, the pilot gave 4% for A and 17% for B (V).
2. **Anchor (b):** the criterion-level FAIL rate of FAB input drafts from T0, 33/267 = 12.4% (V: E_all = 33 and R_all = 234 in `T0_REPORT.md` §4, symmetric cohort, DEV + PILOT). The exact population is confirmed at the freeze.
3. The U(π) and Δ(π) curves are plotted over π from 0 to 0.5. The anchors mark scenarios, not a deployment rule (PC-6).

### PC-15. Study 2W: mini-workpaper review (exploratory)

**Purpose.** Narrow the cell-level limit (PC-2) by asking: do fix and break results on isolated cells still hold when the reviewer sees a whole small workpaper?

**Design (proposal).**
1. **Unit:** one TEST binder's six prepared cells, all drafted by one preparer.
   - The preparer is assigned per binder by `sha256("SEED_2W|<binder>")`, A or B with equal odds.
   - A cell whose draft was ABSTAIN or INVALID is shown blank ("not completed by the preparer").
2. **Input:** the task text for each cell, the union of the six displayed packs (a duplicate record is shown once), and the drafts where present. Cell order is shuffled by a frozen hash.
3. **Arms,** mirroring Study 2b, with the same two reviewers as Study 2:
   - **R-W:** review the workpaper with drafts visible; per cell, ACCEPT, REPAIR (with value and citations) or UNRESOLVED;
   - **F-W:** derive all six cells without drafts;
   - **E-W:** F-W, then compare per cell, blind A/B adjudication in both orders where they differ, checker v2.1, then the preservation policy;
   - **E−c-W:** E-W without the checker;
   - **N:** always ACCEPT, no calls.
4. **Outcomes per workpaper:**
   - fixes out of wrong drafts; breaks out of correct drafts; unresolved;
   - blank cells filled correctly, reported separately;
   - "clean after review" (all six correct) against "clean before";
   - U at the workpaper's own π.
5. **Context effect:** for cells that are also Study 2/2b targets, the per-cell outcome inside the workpaper versus alone, with the same reviewer and the same draft (paired).
6. **Analysis:** descriptive, with binder-cluster bootstrap intervals. **Labelled exploratory:** no claim rule, and never used to choose anything.
7. **Order:** runs only after all Study 2/2b TEST calls are complete, so a budget stop can never cost the primary.
8. **Before any paid call:** prompt, parser and scorer with mock tests, then a review gate in the manner of R2. In the mocks, malformed or partial JSON for one of the six cells makes that cell INVALID and keeps the others.

**Cost.** About N × 2 reviewers × 2 calls (R-W and F-W), at about 15k input tokens each, plus adjudication where F-W ≠ draft. About $1–8 depending on reviewer price (I). Cap $8, with a stop.

**Limits.**
- Still synthetic data.
- Six cells is not an audit file.
- Long-context parsing.
- The full-workbook EIR on FAB FINAL stays Optional and is not planned.

### PC-16. Preparer C (optional, exploratory)

**Problem.** Wrong drafts come from two cheap models, mostly from one of them (V).

**Change.** Run it only if tranche 1 fits its budget and the core is on schedule.
1. **Choice of model:** one more preparer, named in PREREG-G before any TEST seed.
   - From a vendor family other than DeepSeek, Mistral and both reviewers.
   - Non-reasoning, with the first-party provider pinned.
   - Chosen on price and availability only, **never on error behaviour seen on DEV.**
2. It drafts the same six cells per TEST binder (about 1,140 calls).
3. **Uses:**
   - (a) its natural error profile, descriptive: does a third family also make no COPY errors?
   - (b) exploratory H and B on its own wrong and correct targets, with the same reviewers. These never enter the primary pool.
   - (c) reserved as Study 3's T3 "unseen preparer": its drafts never enter Study 3 training. Study 3 needs that preparer named before any binder is generated (PC-3, design note).

**Cost.** Cap $3.

### PC-17. Positioning and claim contract

1. **Related work to add.** The students read these papers and write the section themselves (G-d2):
   - 2604.01029, "Revision or Re-Solving?" (COLM 2026);
   - 2602.04288, "Contextual Drag";
   - 2602.02416, self-correction breaks more correct answers than it fixes.

   2604.18245, 2605.24613 (GuardedRepair) and 2608.25869 are already in the record. V: the first three appear in no file of either repository on 5 Dec.
2. **Claim for Study 2, if it runs:** "to our knowledge, the first symmetric (harm and benefit), exact-gold, causal estimate of draft visibility on evidence-grounded financial cells with natural preparer errors". It holds only under these conditions:
   - reviewers inside the headroom band;
   - the named preparers;
   - natural AGGREGATE and ARITHMETIC errors;
   - CR-06 strata admitted by C2.
3. **Not claimed:**
   - that review can break correct work (already known);
   - that anchoring exists (already known);
   - anything about audit quality (fix/break is not audit quality);
   - anything about full audit files (2W is exploratory and synthetic).

## 3. What does not change

- T0, Study 1, PREREG 23, and the 38b protocol.
- CR-06 is final (E-3). The C2 plan and its pass rule, the frozen Part D files and results, and checker v2.1.
- Preparers A and B, their prompt, the scoring rules (only WRONG_VALUE is usable), and the pilot result.
- PC-1 to PC-7. PC-5 is strengthened by PC-12, not replaced.
- The Study 3 design note (PC-16 only names a T3 preparer) and RQ4-VN.
- Study 2's primary H, the key secondaries B and π\*, and Study 2b's primary pair and claim rule (PC-6).
- The Study 2 + 2b money cap: $40, with new spending stopped at $32.

## 4. Calls, money, cut order

Reviewer prices are unknown until the preflight. The table assumes $0.0005–0.003 per call of about 2.5k tokens, and N = 117 (I).

| Stage | Calls | Expected |
|---|---:|---:|
| Candidate preparation, A and B, (180 + 10) × 6 × 2 | 2,280 | about $1.2 |
| DEV headroom: ≤ 3 candidates × 20 targets, plus one regime retry | ≤ 120 | < $0.5 |
| Study 2 hidden and visible: N × 2 targets × 2 reviewers × 2 states | about 940 | $0.5–3 |
| Null-draft diagnostic (PC-13) | about 470 | $0.2–1.4 |
| Study 2b adjudication, both orders, where FRESH ≠ draft | ≤ 940 | $0.5–3 |
| Frontier reference row (PC-12, optional) | about 160 | ≤ $3 |
| Study 2W (PC-15) | about 470 plus adjudication | $1–8 |
| Preparer C (PC-16, optional) | about 1,140 + 940 | ≤ $3 |
| **Total, including a 20% retry allowance** | | **about $5–25; ceiling $40** |

**Tranches:**
- **T1 ($8):** candidate preparation, DEV headroom, Study 2 hidden and visible. This is what gate G-c checks.
- **T2:** the null-draft diagnostic and Study 2b adjudication.
- **T3:** Study 2W, the frontier reference row and preparer C.
- New spending stops at $32.

**Cut order.** This replaces the list in master v4.2 §9; whatever is listed first is cut first:
1. Study 3 GRPO.
2. The Study 3 VN variant (already set aside).
3. Preparer C.
4. The frontier reference row.
5. Study 2W.
6. Study 3 as a whole.
7. The Study 2 diagnostics, including the null-draft arm.
8. Study 2/2b (K4-D is kept).

Never cut: gold validity, independent keys, honest labels, the students' own writing.

## 5. Exposure statement (as in PC-7)

On 5 Dec 2026:
- **Pilot outcomes:** seen by Dat, by Codex (the executor) and by Claude. Claude computed the binder-level breakdown in §1 on 5 Dec, printing counts only.
- **Part D held-out results and T0 results:** seen by Dat and Claude.
- **C2:** no label is locked; the key is sealed and unopened; Claude has seen no C2 label. Dat is labelling SV1, according to Dat.
- **Study 2:** no TEST seed has been generated, and no DEV or TEST reviewer call has been made. No H, B, U or 2b data exists.
- **Shaped by pilot information:** PC-8, PC-9, PC-11, PC-12 and PC-16. They use preparer behaviour only, so the Study 2 outcomes stay prospective. PC-15 and PC-16 are exploratory by design.

## 6. What this revision cannot fix

- **Synthetic data.** It is bounded (taxonomy, representativeness check, Study 1 as a bridge, the auditor panel if it runs), not removed.
- **Full audit files.** 2W covers six cells and is exploratory. The full-workbook EIR on FAB FINAL stays optional.
- **Ceiling.** If no reviewer has headroom, Study 2 reports a ceiling (PC-5 step 6). PC-12 lowers this risk but cannot remove it.
- **Preparers.** Natural errors come from two (or three) cheap models, and the conclusions are conditional on them.

## 7. Order of work

1. **Close Step 3:** C2 (hand-in → lock → reconcile → score → C2 report), Q11, the Step 3 report, R4. Add these items, found on 5 Dec:
   - a. Commit and push the pilot result, the score files, the checklist and `ACCESS_LOG.csv`.
   - b. Zip the pilot raw data (`spike_out/part_e/pilot_q5b/`, `ledger.jsonl`, `Q5B_*`, `SMOKE_Q5B.*`) into `_handoff/`, commit its SHA-256 and keep a copy off this machine, as for Part D.
   - c. Dat re-reads the key usage (`/api/v1/key`, $0) to close the "NOT VERIFIED" line in `PILOT_RESULT.md`.
   - d. State the generation timing protocol (v4.1 A6, D-09) and measure it during TEST generation.
   - e. Commit the binder-level forecast and the power simulation (§8) as R4 evidence.
2. **Acceptance:** Dat and Pai accept or amend this revision, with one dated line each.
3. **PREREG-G:**
   - It covers Studies 2, 2b and 2W and carries every *proposal* number from this file.
   - Claude reviews it and Codex cross-checks it.
   - It is frozen with a hash (proposed gate **R5**) **before** any Study 2 TEST seed and any DEV reviewer call.
4. **15 Dec gate:**
   - **G-a:** the spike is valid, C2 included.
   - **G-b:** the PC-8 binder count on admitted strata is ≥ 40.
   - **G-c:** the $8 tranche.
   - **G-d1 to G-d3:** hours, 25 pages, RQ4 and Study 1 on schedule.
   - If the defence is in March, the gate date was 1 Dec (v4.2 delta §6), so confirm the defence date with the supervisor first.
5. **If GO:**
   1. Generate the TEST pool.
   2. Candidate preparation (A, B, and C if it runs).
   3. Freeze eligibility, the target draw and anchor (a) in receipts.
   4. DEV headroom check (PC-5, PC-12).
   5. TEST Study 2 (hidden, visible, null-draft).
   6. Study 2b adjudication.
   7. Study 2W.
   8. Optional rows.

   Analysis by 20 Jan.

## 8. Evidence for the numbers

- **Binder-level pilot counts:** `d4-spike/build/spike/trial/pilot_binder_forecast.py`. It uses the frozen `part_e_scorer.classify()` and prints counts only. Output: `PILOT_BINDER_FORECAST.txt`.
- **Power simulation:** `d4-spike/build/spike/trial/study2_power_sim.py`, seed 20261205. Output: `STUDY2_POWER_SIM.txt`.
  - Assumptions:
    - hidden accuracy 0.70;
    - binder difficulty Beta-distributed (mean 0.70, concentration 4), shared by both reviewers;
    - P(visible correct | hidden wrong) = 0.05;
    - two reviewers averaged per binder;
    - two-sided 95% t-interval;
    - 3,000 simulations per cell.
  - These are planning assumptions (I). PREREG-G recomputes the MDE at the achieved N.
- All four files were uncommitted on 5 Dec.

## 9. Literature (checked 5 Dec; a quick search, not a systematic review)

- **Ning, Li and Yu,** "Revision or Re-Solving? Decomposing Second-Pass Gains in Multi-LLM Pipelines", arXiv 2604.01029 (COLM 2026).
  - Data: GPQA Diamond, HLE, LiveCodeBench.
  - Four conditions, including a placeholder draft. Results are not split by draft correctness.
  - Content effect near zero on multiple choice; −7.9 points on code (pair 2); strong drafts help weaker reviewers.
- **Cheng, Zhu, Zhao and Arora,** "Contextual Drag: How Errors in the Context Affect LLM Reasoning", arXiv 2602.04288.
  - Wrong drafts in context cause 10–20% drops for most open-weight models on math.
  - Explicit error labels do not remove the effect.
  - Gold is checked by rule-based symbolic verification.
- **arXiv 2602.02416** (Thought-ICS): self-correction driven by the model's own verification breaks more correct answers than it fixes.
