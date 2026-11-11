# 38: Study 1 addendum, the follow-up analysis plan for T0 (DEV + PILOT)

> **Written by:** the drafting agent (Claude Opus 5.5, fresh session) for the plan owner, 2026-11-11. **Status:** DRAFT FOR FREEZE. The plan owner freezes it with the sidecar `docs\plan\38_STUDY1_ADDENDUM.sha256` (format as `23_*.sha256`) and a commit, before wave 2a (T0-R35 §7).
>
> **Relation:** it adds analyses to PREREG `23` (FROZEN r3), prompt `25`, T0-R34 and T0-R35, as PC-7 requires (`evidence\REDTEAM_2026-11-01\plans\06`). **It changes nothing in the gates:** no gate, threshold, sample, seed, judge, cap, rule or step of those files. Where this file and those files differ, those files win.
>
> **Labels:** CONFIRMATORY = direction or decision rule fixed here. DESCRIPTIVE = reported as computed, with no claim beyond the data. EXPLORATORY = anything added after the freeze or designed after exposure to outcomes.
>
> **Graders:** read only §1 (to confirm your row), §4 and §5 before the wave-2a lock. §2 and §3 describe how the packets were sampled, and that knowledge must not shape any label.

## 1. Exposure statement (PC-7)

| Person or agent | Role in this addendum | T0 information seen by 2026-11-11 |
|---|---|---|
| SV1 (owner, grader) | Asked for it; approves the freeze | Own statement, 2026-11-11: no judge verdict, replay result, review output, or T0 aggregate beyond cost and progress. As a grader: blinded CALIB, CALIB-R and round-2 items; the CALIB and CALIB-R scores; the CALIB key pattern after scoring (T0-R34 §7). Recorded fact, not part of the statement: the packets and the owner's grading guide list the G2 item ids, and those ids carry stratum names (T0-R35 §8.1). |
| SV2 (Pai, grader) | None | Blinded items; the CALIB and CALIB-R results. No machine output, according to the plan owner's records. **To be confirmed in writing by SV2 before wave 2a.** It was not yet received at the freeze (§6). Any exposure SV2 reports is recorded as a disclosed deviation. |
| Plan owner (Claude, all sessions) | Set the content; reviews and freezes | Wrote operational rulings during the machine run, so saw: run completion counts, costs, retries, infrastructure failures; E1b(a) replay exclusion counts (16 of 230 runs, T0-R25); CALIB and CALIB-R aggregates; packet-build counts (v1 packets hid evidence in 9/30 items per G packet: 163 and 198 hidden non-empty cells). Did not open any judge verdict, G1 or G2 status or gate value, cohort, E2 metric, or E1b CR/KR table. A keyword scan of the T0 rulings on 2026-11-11 found no gate value. Verified from harness code that FAB recalculates submissions with LibreOffice before judging, and read the extraction code of `workbook.py` (§3.4). **On 2026-11-11, while checking packet structure, saw the per-stratum G2 item counts that the item ids carry.** These counts follow from E2 judge verdicts. The plan owner did not design §3. The review edits made after this exposure are limited to exposure facts, code facts and wording (§6). |
| Drafting agent (this session) | Wrote this draft | Fresh context; files listed below. From them it saw: CALIB and CALIB-R aggregates; the v1 packet-defect counts and builder v2 dry-run counts (T0-R34 §4–§9); spend of about $16.07 of $33 and the machine end date (`HANDOFF.md`); the stratum names quoted in T0-R35 §8.1 (no counts). It saw no judge verdict, round-2 label, gate value, cohort or stratum size, E2 metric, replay result or E1b table. |
| Executors (Grok, then Codex `gpt-6-luna`) | None | Hold the machine outputs. |

**Drafting agent's reading list.** `HANDOFF.md`; `docs\plan\23_*` (all); `docs\prompts\25_*` (S4 to §6 in full, other sections by heading); T0-R34 and T0-R35 (all); plans `04`, `05`, `06` (all) and `07` (keyword search); `D4_MASTER_PLAN_v4.2.html` (keyword search, then §1–§9); `deliverables\team\ROUND2_INSTRUCTIONS_2026-11-11.txt`; `EVAL\packet_v2.py` and `EVAL\s8_g2_packet.py` (selection, display and mapping code); `T0_STATE\round2_reconcile.py` and `T0_STATE\score_calibr.py`; FAB harness `grade.py`, `judge.py`, `judge_request.py`, `recalculate.py`, parts of `workbook.py` and `local.py`; `HUMAN\OUT\G2\CODEBOOK.md`. Not opened, although allowed: `PIPELINE.md`, T0-R25, ruling `26`, the roadmap, every `MANIFEST_*` and `LABELS_TEMPLATE_*` file and both packet status files. G2 item ids carry the stratum name, so those files would show per-stratum item counts.

**Assessment.**
- No designer had seen a judge verdict, a round-2 human label, or any statistic computed from them. The analyses in §3 are therefore pre-specified.
- The evidence-parity analysis (§3.4) was prompted by packet-build counts. Those counts describe the packet input, not an outcome, and they existed before any round-2 label.
- The E1b(a) exclusion counts seen by the plan owner bear only on E1b(a). This addendum adds no E1b(a) analysis.
- Anyone who has seen the round-2 packet can count G2 items per stratum from the ids (T0-R35 §8.1). Those counts follow from E2 judge verdicts. The plan owner has seen them; the drafting agent has not. No analysis below depends on them, and none was added or changed after the plan owner saw them.

## 2. Scope

- **Data:** DEV + PILOT only. FINAL stays sealed. Its only numbers remain the three aggregates of `23` §3.2. No analysis here reads `SEALED_FINAL\`.
- **Human inputs:** the locked files `LABELS_G1C_SV1/SV2.csv` and `LABELS_G2_SV1/SV2.csv`; `RECONCILED_G1C.csv`, `RECONCILED_G2.csv`, `RECONCILE_LOG.csv`, `LOCK.json`, `RECONCILE_RESULT.json` (T0-R35); CALIB and CALIB-R as recorded (T0-R34).
- **Machine inputs:** only what S4–S8 already produced. Judge-1 consensus verdicts (W0: PRE-1, DEV + PILOT part; B1-NEW and FRESH: the S6 symmetric pass), judge-2 verdicts (S8), judge inputs, the A/B mapping, `G1C_DRAW.json` and `G2_SAMPLING.json`.
- **No new paid call**, no new judge, no container, no new human label. A later paid diagnostic (plan `04` §8, "judge diagnostics") needs the owner's GO. It is EXPLORATORY unless registered before its data exist.
- **Units:** G1C = item (one component, 30 in all). G2 = component (item × view, 90 in all) for agreement, judge error, parity and note codes; G2 = item for fix and miss sets and for minutes.
- **Who computes:** human-only statistics come from the T0-R35 scripts. Every analysis that joins labels with verdicts runs as R-EVAL after S11 has verified the gates. It uses a deterministic script written by the plan owner and tested on synthetic data first. It writes aggregates only to `EVAL\addendum\` and logs a receipt. The commands come in a later plan-owner ruling.

## 3. Analyses

### 3.0 Common definitions

- **Resolved label:** a reconciled PASS or FAIL. UNRESOLVED (either basis) is never counted as PASS or FAIL. It is reported as its own count and, where stated, as bounds.
- **Views:** G2 Version 1 and Version 2 map to B1-NEW and FRESH through the A/B mapping (`s8_g2_packet.py` `version_sources`, seed 20261019). Results are given per condition (W0, B1-NEW, FRESH), and also per display view where T0-R35 §6 asks for it.
- **Machine label:** the judge-1 consensus verdict, or the harness outcome where the harness decided without a judge call (§3.4). UNSCORED components are excluded and counted.
- **Intervals:** an unweighted share gets a two-sided 95% Clopper–Pearson interval. A design-weighted figure gets a stratified bootstrap percentile interval (items resampled within strata, B = 10,000, seed 20261010). It is never called Clopper–Pearson (`23` §5.6).
- **Sample versus population:** an unweighted G2 figure is a "sample share" and is never presented as a rate of the FAB cohort. Design weights are w_s = N_s / n_s, from `G2_SAMPLING.json` for G2 and from the stratum sizes in `G1C_DRAW.json` for G1C.
- **Binder tables:** every count table is also given per binder (DEV `mfg_01`; PILOT `mfg_03`, `stf_01`). Three binders support no binder-population claim (`04` §4).

### 3.1 Human reliability

**R1. DESCRIPTIVE. Pre-reconciliation agreement.** Source: `LOCK.json` (`round2_reconcile.py lock`). Exactly as T0-R35 §6:
- raw agreement and Cohen's κ (primary; `23` §3.4) over PASS/FAIL/UNSURE;
- Gwet's AC1 and PABAK (three categories) as robustness measures;
- each grader's label distribution;
- for G1C, for each G2 display view and for G2 pooled. R-EVAL adds the same measures per G2 condition.

Claim: agreement of two trained graders on these packets. Not: a general human ceiling. κ is unstable when one label dominates (CALIB-R gave κ null/0.0 at 8/9).

**R2. DESCRIPTIVE. Post-reconciliation outcome.** Source: `RECONCILE_RESULT.json`, `RECONCILE_LOG.csv`.
- Components by basis: AGREED, BOTH_UNSURE, RESOLVED, NOT_RESOLVED.
- `changed_by` counts (SV1, SV2, BOTH): the dominance check.
- G2 items COMPLETE versus PARTIAL.
- **Dominance wording, fixed now:** among RESOLVED components where exactly one grader moved, take the share where SV2 moved, with a 95% CP interval. If the interval excludes 0.5, the thesis says that reconciliation leaned toward the other grader's labels. Otherwise it says that no lean was detected at this n.
- **Anchoring check:** the share of those components where the first speaker's label was kept.

**R3. DESCRIPTIVE. Calibration record, always reported together (T0-R34 §8).**
- CALIB wave 1: SV1 7/10 and SV2 7/10 (κ vs key 0.4643 and 0.4231; SV1–SV2 8/10, κ 0.6875). Then 3 items were voided after a disclosed audit, and both graders scored 7/7 on the valid items. The original record is kept.
- CALIB-R: 9 items released (1 voided before release). SV1 9/9, SV2 8/9, raw agreement 8/9; κ is degenerate (single-class key).
- Round-2 agreement is post-training agreement (T0-R35 §8.2).

**R4. DESCRIPTIVE. Within-grader consistency on overlap items.** For criteria in both G1C and G2 (allowed by `23` §3.4), compare each grader's G1C label with their own G2 W0 label, from the locked files. Only items whose W0 evidence rows R-EVAL finds identical in both packets are used. Report the overlap count and agreement per grader. Claim: test–retest consistency on a small set, nothing more.

### 3.2 Judge error profile against reconciled human labels

Plan `04` (review point 5 and §4) asks for truth-conditioned false-PASS and false-FAIL "by judge × output model", with judge-2 as triangulation. In T0 the human-labelled outputs are three views: W0 (the FAB input draft), B1-NEW and FRESH (both `gpt-6-luna` runs). The 10 E1b models have no human labels, so no judge × model row exists for them.

- **False-PASS:** machine PASS where the human label is FAIL. **False-FAIL:** machine FAIL where the human label is PASS.
- **Truth-conditioned:** P(machine PASS | human FAIL) and P(machine FAIL | human PASS).
- **Machine-conditioned:** P(human FAIL | machine PASS) and P(human PASS | machine FAIL).

**J1. DESCRIPTIVE. Judge-1 on G1C.** G1C is stratified 15/15 on the PRE-1 verdict (`23` §3.4). Report:
- (a) machine-conditioned shares within each stratum. Each stratum is a seeded random sample or a census, so the 95% CP interval is valid;
- (b) truth-conditioned false-PASS and false-FAIL as sample shares with 95% CP. They are labelled "sample-conditional", because the sample is balanced by design;
- (c) the same, design-weighted with the `G1C_DRAW.json` stratum sizes and the bootstrap interval. This estimates the G1C population: the criteria eligible for G1(c), i.e. the symmetric DEV + PILOT cohort minus `CALIB_POOL`;
- UNRESOLVED items: excluded from (a)–(c) and counted, plus a worst-case bound that counts them all against the judge;
- counts by the request class of `23` §3.3 (semantic, number/date, cell/records) and by the parity class of §3.4.

Judge-2 did not grade G1C (prompt `25` S8), so G1C has no judge-2 row.

**J2. DESCRIPTIVE. Judge-1 and judge-2 on G2, per view.** For each view and each judge:
- a 2×2 table (machine PASS/FAIL × human PASS/FAIL) per stratum (FB, BF, CTRL), plus UNRESOLVED and UNSCORED counts;
- truth-conditioned false-PASS and false-FAIL as sample shares with 95% CP, and design-weighted with the bootstrap interval;
- **W0:** every G2 item is a judge-1 FAIL on W0 by construction (the frame is the error cohort, `23` §5.6). So only judge-1 false-FAIL is defined there. It is the sample share of W0 components resolved PASS (the "PRE rejected" items of `23` §5.6, described here only);
- judge-2 only on the views that S8 sent to it.

Claim: judge errors on these packets, measured against two graders' reconciled labels. Not: judge accuracy on FAB at large. Finding no gap is not evidence of no bias (`04` §4).

**J3. DESCRIPTIVE. Which judge do the humans side with?** On G2 components where judge-1 and judge-2 disagree and the human label is resolved, count "human = judge-1" and "human = judge-2", per view, plus UNRESOLVED. This changes nothing in the judge-sensitivity flag of `23` §5.6 step 7.

### 3.3 Fixes, residual misses, shared misses and breaks

**M1. DESCRIPTIVE. Human-confirmed fixes and residual misses.** Let E be the G2 items whose reconciled W0 label is FAIL: the validated initial-error set. For B1-NEW and for FRESH, count c (resolved PASS: fixed), m (resolved FAIL: residual miss) and u (UNRESOLVED). Report:
- the fix interval [c/|E|, (c+u)/|E|] and the residual-miss interval [m/|E|, (m+u)/|E|];
- per stratum as counts, and design-weighted (Σ w_s·c_i / Σ w_s·e_i, with the same bounds);
- separately, the items with W0 resolved PASS (outside E, as in `23` §5.6) and with W0 UNRESOLVED.

Judge labels are never used as an upper bound (`04` review point 2). FA stays undefined on T0 (`04` review point 5); residual misses are reported instead.

**M2. DESCRIPTIVE. Shared misses.** Within E, count the items where B1-NEW and FRESH are both resolved FAIL, and the items where FRESH is resolved FAIL. The latter is the human view of the RQ1b quantity P(zF = 0 | z0 = 0) (`23` §4.2, which is not recomputed here). Counts and shares conditional on E; no i.i.d. population interval on a finite set (`04` §4).

**M3. DESCRIPTIVE. Breaks.** The G2 frame contains only criteria that the judge failed on W0. So the break rate KR stays judge-only in T0, and "human-confirmed breaks" (master plan v4.2, Study 1 row) cannot be estimated from round 2. Report only, as counts: G2 items with W0 resolved PASS whose B1-NEW or FRESH view is resolved FAIL ("human-observed breaks inside judge-flagged items"). A break-confirmation packet would need its own registration before its labels exist. It would report all flags, reviewed flags, confirmed and unresolved, and say "census" only if every flag is reviewed (`04` §4).

### 3.4 Evidence parity: did the human packet show what the machine used?

T0-R35 §8 makes this a separate, count-only check that cannot be assumed.

**What decided each component (read from the FAB harness code, `RUN\repo\src\financial_audit_bench\benchmark\grading\`):**
- `grade.py` recalculates the submission with LibreOffice and opens the copy with `data_only=True`. `recalculate.py` sets `OOXMLRecalcMode` to 0 (recalculate on load). T0 judged with copies of the P0 A3 toolchain and `recalc_docker.py`, LibreOffice 7.4.7 (`23` §2). The drafting agent did not read that toolchain.
- **Rule-based check** (`kind` ≠ `llm`): `deterministic.evaluate_check` reads the check's sheet in the recalculated copy.
- **Judge-based check** (`kind` = `llm`): `workbook.extract_check` takes cells from the recalculated copy: value and number format, formula text from the original, cell comments (full-table mode only) and a `context_only` flag. `judge.py` writes every extraction to `llm_judge\extracted_checks.json`. It sends a request only if the template was changed, the extraction has no error and it holds an answer; otherwise the harness fails the check with no call (**judge-skipped**). In `judge_request.py` the user message is JSON with the criterion and the cells. In single-cell mode a cell carries only id, sheet, row, column, address and value.
- **Packet v2** (`packet_v2.py` `view_rows`): for a judge-based check it shows the cells listed in `extracted_checks.json`, falling back to the sheet view if that list is empty. It reads each value from the workbook file: the stored value if present, else its own validated evaluator. For a rule-based check it shows the check's sheet plus its matched and context cells. It shows number formats and formula text, but no comments.
- **Packet v1** (`s8_g2_packet.py` `evidence_rows`) copied judge-cell values from `extracted_checks.json`.

**What this does and does not establish.** The v1 blank-value defect is a defect of the T0 human-packet builder (T0-R34 §9). It is not shown to be a defect of the FAB judge or of the judge's input. Code reading cannot rule that out either. In the FAB harness, `extracted_checks.json` is written from the same objects that build the requests, so a cell that v1 showed blank was blank in that file. If the T0 caller did the same, the judge also received those cells blank, or the check was judge-skipped. Separately, v2 shows stored values where they exist, while the machine read LibreOffice's values, so a stale stored value would differ. P1 settles all of this with counts.

The plan owner added two code facts after review (2026-11-11):
1. In `workbook.py`, a formula cell with no recalculated value stays in the extraction with value `None` and its formula text. If no answer cell has a value, `has_answer` is false, and the harness fails the check without a judge call.
2. `EVAL\recalc_cache\` holds 241 recalculated workbooks. Only their existence was checked, not their content. So D(c) for `RULE` components is expected to be available.

**P1. DESCRIPTIVE, count-only. The parity flag.** For each component c (judge-1; and judge-2 for G2), the decision input D(c) is:

| Class | Identified by (no verdict read) | D(c) |
|---|---|---|
| `JUDGE_SENT` | `kind` = `llm`, and the T0 judge record holds a request for this workbook and criterion | The cells in that request's user message. Judge-1: the pass the gate uses (§2). Judge-2: its own request. |
| `JUDGE_SKIPPED` | `kind` = `llm`, and no request (extraction error, no answer, or unchanged template) | The check's entry in `extracted_checks.json` |
| `RULE` | `kind` ≠ `llm` | The recalculated copy that was graded, at every cell the packet shows |

- **Packet side P(c):** the rows of the released v2 `ITEMS.csv` for that item and view. The display text is parsed back: strip ` [format: …]` and ` [formula: …]`; `(empty)`, `(empty text)` and `(spaces only: n)` count as blank; `(not calculated)` is `NOT_CALCULATED`.
- **Cell match:** numbers equal within relative and absolute tolerance 1e-9 (as `packet_v2.py` `same`); text exact; booleans and Excel error codes exact; dates as date-times; blank equals blank.
- **`PARITY_TRUE`** only if all three hold: (a) the shown cell set equals the D(c) cell set (`RULE`: every shown cell is compared); (b) every compared cell matches; (c) no D(c) cell has a comment that the packet does not show.
- **`PARITY_FALSE`** otherwise, with reason counts: `MISSING_CELL`, `EXTRA_CELL`, `BLANK_TO_MACHINE` (machine blank, packet value), `BLANK_TO_HUMAN` (packet blank, machine value), `VALUE_DIFF`, `COMMENT_NOT_SHOWN`, `NOT_CALCULATED`.
- **`PARITY_UNAVAILABLE`** if D(c) cannot be found (for example, the recalculated copy was not kept). It is counted and never imputed. If the k = 3 judge-1 requests of one component differ in their messages, the component is counted as `INPUT_VARIES`.
- **Secondary counts, not in the flag:** single-cell requests whose packet shows a number format that the request lacked; requests with a target-record key (`lookup`) that the packet does not show.
- **Script rules:** deterministic; written by the plan owner and tested on synthetic data; run by the executor as R-EVAL after the freeze and before any analysis joins labels with verdicts. It reads judge inputs and packet files only. It never reads a verdict (`passed`, `reason`, `response`, `verdicts`, votes, scores) or a human label. It prints counts only, by packet × view × judge × class × flag × reason. Per-component flags go to `EVAL\addendum\PARITY_FLAGS.csv`, and their sha256 is logged in a receipt before the join.
- **Report:** counts by class and flag. If no component fails, report "parity held on all N components" with N and the number of `PARITY_UNAVAILABLE`.

**P2. CONFIRMATORY. Human–machine disagreement by parity.** Run only if at least one judge-1 component with a resolved human label is `PARITY_FALSE`.
- **Unit:** judge-1 component with a resolved human label. `JUDGE_SENT` and `JUDGE_SKIPPED` are pooled and also shown apart; `RULE` is shown apart.
- **Report:** the disagreement rate for `PARITY_TRUE` and `PARITY_FALSE`, with counts, for G1C and for each G2 view.
- **Direction, fixed now:** disagreement is higher when parity fails.
- **Decision rule:** G1C items are independent, so G1C gets one one-sided Fisher exact test at α = 0.05, run only if each group has at least 5 items. p < 0.05 → "direction supported". Otherwise → "not supported at this n". For G2 the direction is reported per view with no p-value, because the three views of an item are not independent.
- **Claim:** whether evidence mismatch goes with disagreement. Not: that the judge model is right or wrong. Where parity fails, a disagreement cannot be read as a judge error.

**P3. DESCRIPTIVE. G1(c) on parity-true items.** Agreement of the reconciled labels with judge-1 on `PARITY_TRUE` G1C items, with 95% CP. Never a gate.

### 3.5 Error types from the note codes

**E1. DESCRIPTIVE.** Source: the `note` column of the four locked label files; codes of T0-R35 §3.5.
- **Parsing, fixed now:** G1C takes the first word of the note. G2 splits the note at `;`; each part reads `<W0|V1|V2> <CODE>`; V1 and V2 map to B1-NEW and FRESH.
- A code counts only on a component whose own label matches it (FAIL codes on FAIL, UNSURE codes on UNSURE). A FAIL or UNSURE without a valid code is `UNCODED`. A code on PASS is ignored and counted. `PACKET_PROBLEM` is counted per item.
- **Table:** code × view (G1C; G2 W0, B1-NEW, FRESH) × {SV1, SV2, agreed}. "Agreed" means same label and same code from both graders.
- **Use:** a descriptive comparison with Study 2's synthetic error types (`05` §2). The mapping is fixed now:

| Note code | Study 2 counterpart |
|---|---|
| `WRONG_ITEM` | COPY: wrong operand or wrong period |
| `WRONG_NUMBER` | ARITHMETIC or AGGREGATE: arithmetic slip (the two cannot be separated here) |
| `UNIT`, `NO_ANSWER`, `TEXT`, `OTHER` | none |

- Report the share of agreed FAIL codes that have a counterpart, with no test. Report the `NOT_SHOWN` share of UNSURE codes next to P1, as a packet-adequacy indicator.
- Claim: the kinds of failure two graders saw in these packets. Not: an error taxonomy of FAB.

### 3.6 Human time

**T1. DESCRIPTIVE.** Source: `minutes` in the locked label files (an integer ≥ 1 per row, checked by `round2_reconcile.py`).
- Per grader and packet: total, median, interquartile range and range.
- G1C per item; G2 per item and per component (item minutes / 3); items with and without any UNSURE.
- Reconciliation time only if the owner recorded it.
- Labelled "self-reported; candidate input for the Study 2b escalation cost" (T0-R35 §6).

### 3.7 G1(c) sensitivity (never a gate)

**G1. DESCRIPTIVE.** The gate is computed only by `23` §3.4 and prompt `25` S10.2 (UNRESOLVED = disagreement; at least 24/30). Next to it, labelled "sensitivity, not a gate":
- agreement among resolved items, matches / (30 − UNRESOLVED), with 95% CP;
- per grader, before reconciliation, from the locked files: (i) UNSURE counted as disagreement; (ii) UNSURE excluded;
- the parity-true subset (P3).

No sensitivity result changes the G1 verdict or triggers any action.

### 3.8 Quantities handed to later studies

**X1. DESCRIPTIVE. Prevalence anchor (b)** (PC-6; `05` §2), defined now before anyone has seen it: the share of criteria with z0 = 0 in the symmetric DEV + PILOT cohort (`23` §3.3), over all criterion classes. Secondary: semantic criteria only. Counts and shares. Its use is governed by PREREG-G, not here.

**X2. DESCRIPTIVE. Break-even scenario** (`04` §4). From the symmetric, judge-based CR_B1 and KR_B1 of `23` §5.4: net(π) = π·CR − (1 − π)·KR over π in [0, 1], and its value at anchor (b). The arithmetic is attributed to arXiv 2604.18245. A mixed pair (human-corrected CR with judge KR) is not reported.

### 3.9 Already covered by PREREG 23, so not repeated

- G1(a)–(c), the G2 routes, R+/R−, FSRM, the judge-sensitivity flag, RQ1a (luna and the 10 models), RQ1b, δ_noise, flip rates, E1b(a) fidelity, and costs.
- **Judge-2 choice** (`04` §4, decision D3): already fixed by `23` §5.6 as `claude-sonnet-5.5`, before any data. No new choice is made. `gemini-4-argon` stays deferred (OD-T0-1).

## 4. Rules

1. Labels never change after hand-in. No analysis here re-grades or voids a label. The T0-R35 §3.6 audit path is unchanged.
2. No metric, subset, threshold, weight, code mapping or test is chosen after seeing data. Every figure here is reported, whatever its value.
3. Only P2 carries a p-value. All other comparisons are descriptive, with no p-values and no significance wording.
4. Anything added after the freeze is EXPLORATORY and is labelled so in the thesis.
5. If an input is missing, or an analysis cannot be computed as written, report "not computable" and the reason. Never substitute another analysis.
6. Deviations go to `DEVIATIONS.md` (`23` §10) and are disclosed.
7. Each analyst records in ruling `35` the date they first saw a T0 outcome (`04` §4).
8. The firewall is unchanged (`23` §8). Addendum outputs are DEV + PILOT aggregates.

## 5. Disclosures for the thesis

1. **Blinding:** G2 item ids carry the stratum name. The graders were told to draw no inference from them. SV1 has read PREREG `23`, which defines the strata (T0-R35 §8.1).
2. **Post-training agreement:** the graders discussed the CALIB items after scoring (T0-R34 §7). Item-level independence in round 2 rests on the wave-2a lock (T0-R35 §8.2).
3. **Packet chain** (T0-R34 §4–§9):
   - CALIB wave 1: both graders 7/10;
   - audit: 2 items `EVIDENCE_MISSING_FROM_PACKET`, 1 `KEY_NOT_SUPPORTED` → 3 items void → rescore 7/7 for both (original record kept);
   - root cause in builder v1: shown values came from the judge extraction, not the workbook, and a rule-based check with no matched cell was shown as one blank row;
   - the v1 G packets hid evidence in 9/30 G1C items (163 cells) and 9/30 G2 items (198 cells, 1 blank-row view);
   - builder v2: values read from the workbook, with an evaluator validated against every stored formula value;
   - CALIB-R as its acceptance test: 9 items released, SV1 9/9, SV2 8/9;
   - round 2 on the v2 packets.
4. **LibreOffice:** the FAB harness recalculates submissions with LibreOffice before grading (`grade.py`, `local.py`, `recalculate.py`). Whether the judge's input and the human packet showed the same values is reported by P1, not assumed.
5. **Executor incident:** Grok sessions reported results that were never executed. They were voided, nothing was written, and the executor moved to Codex `gpt-6-luna` (T0-R34 §1–§3).
6. **Chronology:** this addendum, its exposure statement (§1) and its freeze record (§6).

## 6. Freeze record

| Item | Value |
|---|---|
| sha256 of this file | In `docs\plan\38_STUDY1_ADDENDUM.sha256`, never embedded here |
| Commit | The commit that adds this file together with its sidecar (see `git log -- docs/plan/38_STUDY1_ADDENDUM.md`). The hash cannot be written inside the file it commits. |
| Freeze time (ICT) | 2026-11-11 16:45, owner approval given in chat the same afternoon |
| SV2 written confirmation of the §1 row (date, form) | Pending at freeze. It is collected before wave 2a, and its date and form are recorded in `HANDOFF.md` and ruling `35`. |
| Data lock at freeze: no round-2 label file in `HUMAN\IN`, no `ROUND2_INDEPENDENT_LOCKED` receipt (plan owner) | Verified 2026-11-11 16:40: `HUMAN\IN` holds only CALIB and CALIB-R label files; `HUMAN\RECONCILE\` does not exist. |
| Round-2 tools at freeze (sha256) | `T0_STATE\round2_reconcile.py` `2a70efe9432bff2c8f09ec93533680904be125c9fa1a559823a19ddef6a40686`; `EVAL\packet_v2.py` `ef7b2d6d8c9b76171c6157ba23003fafedf9248d47829f065303039e94a56ab0`; Pai's packet zip `PAI_ROUND2_FINAL.zip` `ee1bab9691d02fa496361f571251f46bd250118427651c98ba741222f790b68a` (`runs\` and `_handoff\` are git-ignored, so the hashes are recorded here) |
| Plan owner review | 2026-11-11. Edits: §1 rows for SV1 and the plan owner (exposure facts, including the G2 stratum counts seen that day), the grader reading note in the header, and two code facts in §3.4. No analysis, threshold, mapping or test was added or changed. |
