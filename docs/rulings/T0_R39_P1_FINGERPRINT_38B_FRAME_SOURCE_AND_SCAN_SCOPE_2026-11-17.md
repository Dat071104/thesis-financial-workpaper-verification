# T0-R39: P1 fingerprint parameters, 38b frame source, scan scope (answers Q42_2) (2026-11-17)

> **Written by:** Claude (plan owner), 2026-11-17, on the owner's instruction in chat ("answer and continue").
> **Answers:** `T0_STATE\QUESTIONS\Q42_2.md`. It also corrects two faults the plan owner found in the counts the executor reported for A5 and B1.
> **Governing texts unchanged:** `38`, `38b`, T0-R38 and prompt `42`, except §4 of this ruling, which is a dated amendment to prompt `42` B2 and to the scan wording of T0-R38 §4.4.
> **Plan-owner exposure:** count tables only (`P1_COUNTS.md`, the `38B_FRAME_FIXED` totals) and code. The plan owner opened no `_sealed\` file, no `PARITY_FLAGS.csv` row and no verdict field.

## 1. Facts

- **A5 (run 1).** All 174 `JUDGE_SENT` components are `PARITY_UNAVAILABLE / D_UNVERIFIED`. The 4 `PARITY_TRUE` rows are RULE or judge-skipped components, which need no fingerprint. So P1 run 1 measured nothing about judge-based components.
- **B1 (frame run 1).** B1-NEW has 1 flag and FRESH has 1 flag, against an expected 2 and 10, with **0 controls** in both conditions. The correct cohort has about 234 criteria per condition, so 0 eligible controls is impossible: the frame code is wrong, not the data.
- **B2.** The forbidden-word scan matched words inside evidence cell values (Q42_2). No packet was staged or released.

## 2. P1: fingerprint parameters (cause and fix)

**Cause.**
- `p1_parity.py` rebuilds each message with `model` = `run_summary.judge_model` (`openai/gpt-5.6-luna`).
- T0 computed every `official_fp` with the **builder defaults**: `JUDGE_MODEL = "gpt-5.6-luna"`, `JUDGE_REASONING_EFFORT = "medium"`, `api_base = None`. The evidence is `EVAL\scripts\regrade.py` L453–454 ("canonical (endpoint-independent) fingerprint = exactly the official cache fingerprint (official model id, medium, no api_base)": `build_judge_request(r).fingerprint`) and `EVAL\scripts\batchlib.py` `canon_fp`.
- The provider-prefixed id therefore never matched.

**Fix, authorised now as a narrow change to the gated script:**
1. In `p1_parity.py`, rebuild with the frozen builder's own defaults: call `build_judge_request(request)` with no model, effort or api_base arguments, exactly as `regrade.py` L454 does.
   - Record in `P1_INPUT_MAP.json`: `fingerprint_parameters = builder defaults (regrade.py L453-454)`, with the default values read from `judge_request.py`.
   - `run_summary` stays in the map as provenance only.
2. **No other change to the script.** Classes, matching, flags, reasons, the firewall and the outputs stay byte-for-byte the same in logic.
3. Update the synthetic tests so that the sandbox `official_fp` is built with the builder defaults. Add one test where a provider-prefixed model gives `D_UNVERIFIED`. Re-run all tests and save the log.
4. **Keep run 1.** Move `PARITY_FLAGS.csv`, `P1_COUNTS.json` and `P1_COUNTS.md` to `EVAL\addendum\P1_RUN1_D_UNVERIFIED\`, unchanged. Their hashes are already in receipt `P1_PARITY_DONE`.
5. Run P1 again. Log receipt `P1_PARITY_DONE_R2` with the new hashes. DEVIATIONS line: `MINOR | P1 run 1 used the provider-prefixed judge model id for fingerprint rebuilding; all 174 JUDGE_SENT components were D_UNVERIFIED; fixed per T0-R39 §2 and re-run; run 1 kept in P1_RUN1_D_UNVERIFIED`.
6. **Stop rule.** If more than 10% of `JUDGE_SENT` components are still `D_UNVERIFIED` after the fix → write `Q42_<n>.md` with counts only and reply `STOP_QUESTION`. Do not try other parameter values: trying several values until one matches is not allowed.
7. `packet_38b.py` must check for receipt `P1_PARITY_DONE_R2`, not `P1_PARITY_DONE`.
8. **Review.** The gate reply for `38B-PACKET` includes the unified diff of `p1_parity.py` and `test_p1_parity.py` against the `P1_SCRIPT_READY_R2` versions (code only, no data). If the diff touches anything beyond items 1 and 3, P1 is invalid until the plan owner reviews it again.

**Why a re-run is legitimate.** P1 is count-only and descriptive. No label or verdict has been joined. Run 1 failed at input verification, not at measurement. Both runs are kept and disclosed.

## 3. 38b frame: source and scope (cause and fix)

**Cause.** `packet_38b.py` `build_frame()` departs from `38b` §2 in two ways:
1. It reads `report.json` `passed`, with W0 taken as PRE-1 and PRE-2 both PASS. It does not read the registered records from which T0 computed KR.
2. It **drops every criterion whose kind is not `llm`**. `38b` §2 says "every criterion in the symmetric correct cohort". `38` §3.0 defines the machine label as the judge consensus **or the harness outcome** where the harness decided without a judge. The T0 KR counts include programmatic criteria (`rq1a_rq1b.py` L91–96).

**Fix.**
1. **Source.** Build the frame from the **same records that produced the KR of record** in `T0_REPORT.md` (B1-NEW 2/234, FRESH 10/234). These are the S10 inputs of record (`VERIFY_IN\RESUME27`, or `RESUME26` where RESUME27 reuses it; `rq1a_rq1b.py` L82–90 and the RESUME27 S10 scripts):
   - **cohort:** `cohort_provenance.csv` rows with `symmetric_consensus = true` and `baseline_z0 = 1` (correct on W0);
   - **post state:** `criterion_states.csv` rows with `source_set = E2_POST` and `condition` ∈ {B1-NEW, FRESH}, with post state PASS or FAIL. A missing or unscored post state is excluded and counted.
2. **Flags** = cohort criteria whose post state is FAIL. **Controls** = cohort criteria whose post state is PASS. Both include **all criterion kinds**. FRESH-s2, gated k = 1, B0-REJUDGE and FINAL stay excluded.
3. **Reconciliation check, before writing the frame.** Per condition, the number of cohort criteria with an observed post state must equal the KR denominator of record, and the flag count must equal the KR numerator of record (2 and 10).
   - **If they match:** continue.
   - **If they do not match:** write `Q42_<n>.md` with the four numbers per condition only and reply `STOP_QUESTION`.
   - `38b` §2's "use the census as found" covers a genuine difference in the records. It does not cover a frame built from a different source.
4. **Control draw** as before: per condition and binder, as many controls as flags, seed 20261113, filled from other binders of the same condition in seed order if short, with the shortfall recorded as a count.
5. **Supersede run 1.** Move `_sealed\FRAME.json` to `_sealed\superseded\FRAME_RUN1.json`, unopened and unprinted. Write the new `_sealed\FRAME.json` and log receipt `38B_FRAME_FIXED_R2` with its sha256, the totals per condition and the reconciliation result (MATCH or the STOP). DEVIATIONS line: `MINOR | 38b frame run 1 used report.json and excluded non-llm criteria; rebuilt from the KR records of record per T0-R39 §3; no packet existed and no label exists`.

**Why a rebuild is legitimate.** No packet, no label and no human view exists. The frame identity has been seen by no one. The rebuild applies the registered definition and does not tune it.

## 4. Amendment to prompt `42` B2 and to T0-R38 §4.4: scope of the forbidden-word scan (answers Q42_2)

1. **Evidence is shown verbatim.** These are evidence: workbook cell values, formulas, number formats, sheet titles and column headers as they exist in the workbook, and the criterion text. They are shown exactly as `packet_v2` renders them and are **never rewritten or removed**. Hiding them would change what the graders judge.
2. **The scan applies to builder-generated text only:**
   - item ids, version labels, headings, section titles and instructions in `ITEMS.html`;
   - every HTML attribute, id, class and data field;
   - `ITEMS.csv` column names and every non-evidence field;
   - `CODEBOOK.md`, `README_FIRST.txt`, `MANIFEST_B38.csv`, both templates, and every file and zip name.

   The term list is unchanged. A match there is a FAIL and is fixed in the builder.
3. **Paths and file names never appear.** The builder shows no workbook path or file name; each version is labelled only "Version A" or "Version B". A sheet title is shown only where `packet_v2` already shows it as evidence.
4. **New disclosure count.** Count the items where a listed term appears in the evidence of exactly one of the two versions. Report it in the gate reply as **one total number**, with no ids, terms or roles.
   - It is disclosed in `REPORT_38B.md` as a possible cue.
   - Nothing is rewritten because of it.

## 5. GRADER test (DEVIATIONS line of 17 Nov)

- B3 must run the GRADER test, not only a CSV schema check: load the B38 template, export, and check that the export header equals `item_id,grader_id,vA_label,vB_label,note`. Also check that the time display is hidden.
- Use an offline method already on the machine (for example, Node.js at `C:\Program Files\nodejs\node.exe` with a minimal DOM shim written in the test). No package install and no network.
- If no offline method works: record `NOT_RUN` and say so in the gate reply. The owner then does the manual check (open `GRADER.html`, load the SV1 template, export one row, compare the header) before release. The plan owner adds that check to the release checklist.

## 6. Order of work from here

| Step | What | Receipt |
|---|---|---|
| 1 | §2 fix, tests, run 1 kept, P1 re-run; count tables in reply | `P1_PARITY_DONE_R2` |
| 2 | §3 frame rebuild with reconciliation | `38B_FRAME_FIXED_R2` (or STOP_QUESTION) |
| 3 | B2 with the §4 scan scope; B3 with the §5 GRADER test; B4 | `38B_PACKET_BUILT` |
| 4 | `STOP_FOR_GATE 38B-PACKET` (see below) | — |

**The gate reply** carries everything that prompt `42` B4 lists, plus:
- the P1 R2 count tables;
- the §2 item 8 diff;
- the frame reconciliation numbers per condition (cohort with observed post, flags, expected flags);
- the §4 one-version term count;
- the §5 GRADER test result.

It carries nothing item-level.
