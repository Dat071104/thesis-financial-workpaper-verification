# T0-R35: round-2 protocol, two-wave hand-in and reconciliation (2026-11-11)

> **Written by:** Claude (plan owner), 2026-11-11, before any round-2 label exists and before the round-2 packets are sent to SV2. **Applies to:** round 2 of T0 (`G1C`, `G2`) in `runs\FAB_D4_T0_2026-10-29\`. It fills a procedural gap. It changes no gate, threshold, sample, seed, judge or cap of PREREG `23`.

## 1. Gap

PREREG `23` §3.4 and §5.6 and prompt `25` §5 require that the two graders label each item blind and alone, and then **reconcile together** in `RECONCILED_<packet>.csv`. Items they cannot agree on become `UNRESOLVED`.

G1(c) and G2 use the reconciled label. Nothing so far defined:
- the format of that file;
- when reconciliation happens relative to the hand-in;
- how independence is protected.

`SUBMIT_LABELS` and both grading guides had no reconciliation step. The guides even said "no discussion until T0 is finished". Without reconciliation, every SV1/SV2 disagreement would enter the gates as UNRESOLVED. Each one counts against G1(c) and widens the R+/R− range of G2.

## 2. Ruling: two-wave hand-in

| Wave | What | Tool | Receipt |
|---|---|---|---|
| **2a: independent** | Each grader hands in `LABELS_G1C_SV<n>.csv` and `LABELS_G2_SV<n>.csv`. `SUBMIT_LABELS` checks the format and copies the files to `HUMAN\IN`, but only once the Study 1 addendum is frozen (§7). `round2_reconcile.py lock` then checks the schema again and records the sha256, size and modification time of the four files. It computes the pre-reconciliation agreement (§6) and writes the disagreement worksheets. | `SUBMIT_LABELS.bat`, then `T0_STATE\round2_reconcile.py lock` | `ROUND2_INDEPENDENT_LOCKED` |
| **2b: reconciled** | The graders fill the worksheets together (§4). `round2_reconcile.py finalize` then: checks that the locked files are unchanged; checks that only `final`/`reason` were edited; writes `HUMAN\IN\RECONCILED_G1C.csv`, `RECONCILED_G2.csv` and `HUMAN\RECONCILE\RECONCILE_LOG.csv`; and raises `LABELS_READY.flag`. | `round2_reconcile.py finalize` | `ROUND2_RECONCILED` |

Then Claude gives the executor the S9–S12 command.

- **The lock is the independence evidence.** No round-2 item may be discussed between the graders before the lock receipt exists.
- A lock or a finalize is never redone. The script refuses a second run, and it refuses to finalize when a locked file has changed.
- **Who runs it:** the owner, in PowerShell, as in T0-R34 §2 amendment 1. The script is deterministic and prints only aggregates of human labels. The plan owner checks the disk after each run.
- **Script:** `T0_STATE\round2_reconcile.py`. The plan owner tested it in a sandbox with synthetic labels, covering nine cases:
  - addendum not frozen;
  - double lock;
  - a label file tampered with after the lock;
  - an edit to a locked worksheet column;
  - a resolved row with no reason;
  - empty finals;
  - a valid finalize;
  - a double finalize;
  - status.

  Every refusal wrote nothing.

## 3. Grading rules for round 2 (both graders, identical)

1. **Order:** Packet A (`G1C`) first, then Packet B (`G2`) in a **separate sitting**. A sitting lasts at most about 90 minutes, with breaks.
2. **Evidence:** `ITEMS.html` only. Do not open:
   - the workbooks or binders;
   - the FAB repository, paper or rubric (online or offline);
   - any file in `HUMAN\OUT` other than the two packet folders.

   Do not use AI of any kind. Item ids and file paths carry no evidence, so draw no inference from them.
3. **Packet B:** label each view (W0, Version 1, Version 2) on its own against the criterion. Two views that show the same evidence get the same label.
4. **Overlap:** a criterion may appear in both packets (allowed by PREREG `23` §3.4). Grade it again from scratch.
5. **Note codes.** These are set now, before any round-2 label exists, and apply equally to both graders. They give a descriptive error-type table (§6) and an early warning of packet defects.
   - On every **UNSURE**, start the note with one of:
     - `NOT_SHOWN`: the needed evidence is not in the packet;
     - `AMBIGUOUS`: the criterion can be read both ways;
     - `CONFLICT`: the shown evidence contradicts itself;
     - `OTHER`.
   - On every **FAIL**, start the note with one of:
     - `NO_ANSWER`: a required answer is absent;
     - `WRONG_NUMBER`: a value differs beyond any stated tolerance;
     - `WRONG_ITEM`: wrong account, period, record or row;
     - `UNIT`: scale, sign or format;
     - `TEXT`: the wording or conclusion does not meet the criterion;
     - `OTHER`.
   - PASS needs no code.
   - In Packet B, prefix each code with its view, for example `W0 WRONG_NUMBER; V2 NOT_SHOWN`.
   - The codes never change a label, and the scripts do not validate them.
6. **Packet problems:** if a table is broken or unreadable, write `PACKET_PROBLEM` in the note. Tell the owner the item id only, never a label or a reading of the evidence. If `NOT_SHOWN` or `PACKET_PROBLEM` codes cluster on the same items for both graders, the plan owner opens an audit, as in T0-R34 §5. Any void is disclosed and applied to both graders. No one re-grades.
7. **Independence at hand-in:**
   - SV1 downloads their own two files from GRADER before receiving SV2's files.
   - SV1 never opens SV2's CSV; `SUBMIT_LABELS` checks its format without showing it.
   - Labels are final once downloaded and handed in. Only a format error may be fixed, once.

## 4. Reconciliation rules (wave 2b)

1. **Unit:** a label component. G1C has one per item; G2 has three per item: W0, Version 1, Version 2.
2. **Agreed components are locked and are not discussed.**
   - Both PASS or both FAIL → that label (`AGREED`).
   - Both UNSURE → `UNRESOLVED` (`BOTH_UNSURE`). The evidence that both found insufficient does not become sufficient by discussion.
3. **Disagreements are discussed only through the worksheet rows** (`HUMAN\RECONCILE\WORKSHEET_<packet>.csv`), in row order, with the same `ITEMS.html` open.
   - The grader named in `speaks_first` gives their label and the deciding shown evidence before hearing the other. The script alternates the first speaker, starting with SV2. This limits anchoring on the senior grader.
   - The result is `PASS`, `FAIL` or `UNRESOLVED`.
   - A change of label needs a specific shown cell or text and the codebook. Deference without evidence gives `UNRESOLVED`. There is no majority by seniority, no coin flip, and no balancing of labels.
   - `reason` (a few words naming the deciding evidence) is required for every resolved row.
   - No column other than `final` and `reason` may be edited. Edit the CSV in Notepad or VS Code, never in Excel.
4. **No AI, no judge information, no new evidence** (no workbook or binder). The third opinion of PREREG `23` §6.2 is not used in T0.
5. **Recorded per component** in `RECONCILE_LOG.csv`:
   - both independent labels;
   - the final label and its basis (`AGREED`, `BOTH_UNSURE`, `RESOLVED`, `NOT_RESOLVED`);
   - `changed_by`, derived by the script: `SV1`, `SV2`, `BOTH` (both moved to a third label) or `NONE`;
   - the first speaker and the reason.

## 5. Executor input (S9–S12)

- **Gate labels:**
  - G1(c) reads `RECONCILED_G1C.csv` (`final_label`);
  - G2 reads `RECONCILED_G2.csv` (`pre_final`, `v1_final`, `v2_final`).
- **Values** are PASS, FAIL or UNRESOLVED. UNRESOLVED (from either basis) follows PREREG `23`:
  - in G1(c) it counts as disagreement with the judge;
  - in G2 it makes the item PARTIAL, completed by R+ and R−;
  - FSRM counts only COMPLETE items.
- **The independent `LABELS_*` files are used for agreement statistics only.** The executor never re-derives the reconciled labels from them.

## 6. Reporting rules (fixed now)

- **Pre-reconciliation agreement** (from the locked files):
  - computed for G1C, for each G2 view and for G2 pooled;
  - measures: raw agreement and Cohen's κ (primary; PREREG `23` §3.4);
  - Gwet's AC1 and PABAK, as descriptive robustness measures, because κ is unstable when one label dominates (CALIB-R gave κ null/0.0 at 8/9 raw agreement);
  - the label distribution of each grader.
- **Post-reconciliation:**
  - counts of `UNRESOLVED` (by basis);
  - counts of `changed_by` (the reconciliation-dominance check);
  - G2 items that are COMPLETE versus PARTIAL.
- **Minutes per item per grader:** the human time cost. This is a candidate input for the escalation cost in Study 2b, labelled as such.
- **Note codes:** a descriptive error-type table, reported for SV1, SV2 and both graders agreeing. Its analysis plan goes in the Study 1 addendum (§7).
- **Calibration:** CALIB (7/10, then 7/7 on the valid items) and CALIB-R (9/9, 8/9) are always reported together (T0-R34 §8).
- **No agreement statistic is a gate.** None leads to a re-grade.

## 7. Chronology (PC-7)

- The Study 1 addendum is `docs\plan\38_STUDY1_ADDENDUM.md`, frozen with the sidecar `docs\plan\38_STUDY1_ADDENDUM.sha256` (format as `23_*.sha256`) and committed.
- It must be frozen **before wave 2a**.
- Two tools enforce this mechanically:
  - `SUBMIT_LABELS` will not copy a round-2 file into `HUMAN\IN` while the sidecar is missing or does not match;
  - `lock` refuses to run and records the addendum sha256 in its receipt.
- The graders may grade before the freeze. Only the hand-in waits.

## 8. Disclosures for the thesis

1. **G2 item ids carry the sampling stratum name** (`FB`, `CTRL`). The graders were told the ids carry no evidence and not to interpret them. SV1 is the thesis owner and has read PREREG `23`, which defines the strata. This is a blinding limitation.
2. **Graders discussed the CALIB items after scoring** (T0-R34 §7). Their round-2 agreement is therefore post-training agreement, which is normal rater training. Item-level independence is protected by the wave-2a lock.
3. **The v1 packet defect, the CALIB void, builder v2 and CALIB-R** are disclosed as in T0-R34 §9.4.

The FAB grading harness recalculates submissions with LibreOffice before grading (`grade.py`, `local.py`, `recalculate.py`).

**Correction (2026-11-11, same day, after a code review during the addendum draft).** An earlier version of this paragraph said the v1 blank-value defect was "therefore" only a builder defect. That was too strong:
- For judge-based checks, v1 copied values from `extracted_checks.json`, which the harness writes from the same objects that build the judge requests.
- In `workbook.py`, a formula cell with no recalculated value stays in the extraction with value `None` and its formula text. A check whose answer cells are all `None` is failed without a judge call.

So whether the judge saw the values that v2 shows is **open**. It is settled only by the count-only evidence-parity check (P1 of the Study 1 addendum `38`). Neither direction may be claimed before that check.

## 9. Packets for SV2

- Send **`_handoff\PAI_GRADING\ROUND2_SEND_NOW\PAI_ROUND2_FINAL.zip`**. It contains:
  - the released v2 `ITEMS.html`, `LABELS_TEMPLATE_SV2.csv` and `CODEBOOK.md` for both packets;
  - `GRADER.html`;
  - `README_FIRST.txt`, the §3 and §4 rules in plain English, the same text as `deliverables\team\ROUND2_INSTRUCTIONS_2026-11-11.txt`.

  Paths inside the zip use forward slashes.
- The earlier round-2 zips (`PAI_ROUND2_PACKETS_A_B_V2.zip`, `PAI_ROUND2_SIMPLE.zip`) were never sent. They are moved, not deleted, to `_handoff\PAI_GRADING\_SUPERSEDED_V1_DO_NOT_SEND\ROUND2_PRE_R35\`. The simple zip had no codebook and used backslash paths.
- SV1 grades from `HUMAN\OUT\G1C` and `HUMAN\OUT\G2`, under the same rules.

## 10. Amendment 1 (2026-11-12): human time is not taken from the `minutes` column

**Trigger.** Codex stopped resume 26 before writing anything. Prompt 39 §4 forbids reporting `minutes` as grading time, while §6 above required "minutes per item per grader". That stop was correct.

**Finding (plan owner, from the GRADER code).** The GRADER timer runs only while the GRADER tab is visible and on that item. Time spent reading evidence in another tab or window, or with the browser minimised, is not counted. The `minutes` column is therefore a lower bound on on-screen time in the tool, not a measure of grading time. Round-2 totals are logged in `T0_STATE\DEVIATIONS.md` (2026-11-12 10:56).

**Ruling.**
1. The §6 bullet "Minutes per item per grader" is **replaced**:
   - Human time is reported only as each grader's **self-reported total** for G1C + G2: SV1 about 4 h, SV2 about 5 h. It is labelled "self-reported"; the graders take responsibility for the figures.
   - The `minutes` values are kept unchanged in the locked files, because they are hashed and are never edited. They are **not reported** in any table, text or package summary, and are not an input to any later study.
2. Study 1 addendum analysis T1 (`38` §3.6) is "not computable as written" under its rule 5. This is reported as one deviation line, as above.
3. Nothing else in this ruling changes. Every gate, threshold and label is unaffected, because time is not an input to any gate.
4. Prompt 39 §4 is consistent with this amendment. Codex proceeds with resume 26 as written.
5. The GRADER timer is fixed before any later human session (Study 2 auditor sessions included).
