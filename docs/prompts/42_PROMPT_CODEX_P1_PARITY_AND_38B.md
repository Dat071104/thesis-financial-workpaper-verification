# PROMPT 42: Codex executor, Study 1 addendum work: P1 evidence parity, then the 38b packet ($0)

> **Written by:** Claude (plan owner), 2026-11-16.
> **Governing ruling:** `docs/rulings/T0_R38_POST_T0_CLOSEOUT_AND_ADDENDUM_RUN_2026-11-16.md`.
> **Sent by:** the owner, who pastes this whole file into a **fresh** Codex session. Codex `config.toml` must still be the hardened T0 version (memories off; MCPs `claude_code_consult` and `antigravity_worker` disabled; T0-R38 §2.7). If memories are on, or either MCP is enabled → reply `BLOCKED_CONFIG` and stop.
> **Cost:** $0. No model API call, no Docker, no container, no network.

`REPO_ROOT` = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`
`RUN_ROOT` = `REPO_ROOT\runs\FAB_D4_T0_2026-10-29`

## 0. Read from disk first (files beat this message)

1. `REPO_ROOT\docs\rulings\T0_R38_POST_T0_CLOSEOUT_AND_ADDENDUM_RUN_2026-11-16.md`, all of it.
2. `REPO_ROOT\docs\plan\38_STUDY1_ADDENDUM.md`, §2, §3.0 and **§3.4** in full. Check its sha256 against `38_STUDY1_ADDENDUM.sha256`.
3. `REPO_ROOT\docs\plan\38b_STUDY1_BREAK_CONFIRMATION.md`, all of it. Check its sha256 against `38b_STUDY1_BREAK_CONFIRMATION.sha256`.
4. Rulings T0-R10 §4, T0-R34 §8–§9, T0-R35, T0-R36 §3 (all in `REPO_ROOT\docs\rulings\`).
5. Code, read only:
   - `RUN_ROOT\EVAL\packet_v2.py`;
   - `RUN_ROOT\EVAL\s8_g2_packet.py`;
   - `RUN_ROOT\T0_STATE\round2_reconcile.py`;
   - `REPO_ROOT\deliverables\team\grading_tool\GRADER.html` and `SUBMIT_LABELS.ps1`.

If either sha256 check fails → reply `BLOCKED_HASH` with the file names and stop.

## 1. Hard rules

1. **`D:\GRADUATION_THESIS\AGENTS.md` does not apply** (T0-R10 §4): no Groq, no key rotation, no `.env`, no key file.
2. **No network, no paid call, no Docker, no LibreOffice run.**
3. **Never read or open:**
   - `SEALED_FINAL\` content;
   - any FINAL item;
   - `HUMAN\OUT\CALIB\_key\` or any other answer key;
   - any human label file, except as Part C allows.
4. **Never edit:**
   - `src\d4\` or `RUN_ROOT\RUN\`;
   - `packet_v2.py`, `s8_g2_packet.py`, `round2_reconcile.py`;
   - any released packet under `HUMAN\OUT\{CALIB,CALIBR,G1C,G2}`;
   - any locked or reconciled label file;
   - `T0_REPORT.md`;
   - any frozen plan.

   New code goes in **new** files only.
5. **Verdict firewall for Part A (P1).** The P1 script may read judge **request** content, `extracted_checks.json`, recalculated workbooks and the released packet `ITEMS.csv` files.
   - It must never read, parse or print verdict fields: `passed`, `reason`, `response`, `verdicts`, votes, scores or judge output text.
   - If a stored record holds a request and a response together, the code accesses the request key only. This is checked at gate `P1-CODE`.
6. **Flag firewall for Part B (38b).** The owner, who runs this session, is grader SV1.
   - In chat, receipts, logs and any file outside `RUN_ROOT\EVAL\addendum\38B\_sealed\`, never show anything that identifies a flag or a control: no item id paired with its role, no task, criterion, binder or condition per role, no per-binder flag counts.
   - Allowed: total flags per condition, total controls per condition, check names with PASS/FAIL, file hashes.
   - Never print `_sealed\` content.
7. **Receipts.** Every step logs a row in `RUN_ROOT\T0_STATE\RECEIPTS.csv` (same columns: `recorded_at,category,item,details,sha256,status`). Every deviation gets a line in `T0_STATE\DEVIATIONS.md`.
8. **Python.**
   - Use the interpreter that built the v2 packets, as recorded in the `G2_V2_RELEASED` receipt or the T0-R34 §9 notes.
   - If none is recorded, use `C:\Python314\python.exe -I` and record its version and openpyxl version.
   - Set `PYTHONUTF8=1`.
9. **STOP rules.** On any ambiguity that touches a firewall, a frozen file or a registered definition, write `RUN_ROOT\T0_STATE\QUESTIONS\Q42_<n>.md` and reply `STOP_QUESTION`. Do not improvise. A registered component recorded as NOT_RUN or SKIPPED is a STOP (T0-R36 §2.7).
10. **Gates.** At each `STOP_FOR_GATE`, end the turn. Continue only when the owner pastes the exact line `<GATE> PASSED` from the plan owner.

## 2. Part A: P1 evidence parity (`38` §3.4, as amended by T0-R38 §3)

**A1. Locate the inputs.** Write the paths only to `EVAL\addendum\P1_INPUT_MAP.json`. List:
- the judge-1 requests of the gate pass (`38` §2);
- the judge-2 requests (S8);
- each workbook's `extracted_checks.json`;
- `EVAL\recalc_cache\`;
- `HUMAN\OUT\G1C\ITEMS.csv` and `HUMAN\OUT\G2\ITEMS.csv` (the released v2 packets);
- the criterion `kind` source.

Describe each record format by its **key names only**.

**A2. Write `RUN_ROOT\EVAL\addendum\p1_parity.py`.** It implements §3.4 exactly:
- **Classes:** `JUDGE_SENT`, `JUDGE_SKIPPED`, `RULE`; D(c) as defined there.
- **Packet side P(c):** parsed back from `ITEMS.csv`:
  - strip ` [format: …]` and ` [formula: …]`;
  - `(empty)`, `(empty text)` and `(spaces only: n)` count as blank;
  - `(not calculated)` is `NOT_CALCULATED`.
- **Cell match:**
  - numbers within relative and absolute tolerance 1e-9, as `packet_v2.same`;
  - text exact;
  - booleans and Excel errors exact;
  - dates as date-times;
  - blank equals blank.
- **Flags:**
  - `PARITY_TRUE` only if three things hold: (a) the shown cell set equals the D(c) cell set; (b) every compared cell matches; (c) no unshown comment.
  - `PARITY_FALSE` otherwise, with reasons `MISSING_CELL`, `EXTRA_CELL`, `BLANK_TO_MACHINE`, `BLANK_TO_HUMAN`, `VALUE_DIFF`, `COMMENT_NOT_SHOWN`, `NOT_CALCULATED`.
  - `PARITY_UNAVAILABLE` if D(c) cannot be found.
  - `INPUT_VARIES` if the k = 3 judge-1 requests of one component differ.
- **Secondary counts:** single-cell requests where the packet shows a number format the request lacked; `lookup` keys that the packet does not show.
- **Units:** G1C = item. G2 = item × view (`38` §2). Judge-1 for all; judge-2 for G2.
- **Output:**
  - `EVAL\addendum\PARITY_FLAGS.csv`, one row per component × judge;
  - count tables by packet × view × judge × class × flag × reason in `EVAL\addendum\P1_COUNTS.json` and `.md`;
  - **stdout prints counts only.**
- **Deterministic:** no randomness; sorted iteration; a `--root` option for a sandbox.

**A3. Synthetic tests:** `EVAL\addendum\test_p1_parity.py`.
- Build a sandbox with fake records covering every class, every flag and every reason, `INPUT_VARIES`, and the secondary counts.
- Include a fake record whose response field holds a sentinel string. The test asserts the sentinel never appears in any output or in stdout.
- All tests pass. Save the log as UTF-8: `EVAL\addendum\P1_SYNTHETIC_TEST.log`.

**A4.** Log receipt `P1_SCRIPT_READY`, with the sha256 of the script, the test file and the log. Then reply:

> `STOP_FOR_GATE P1-CODE`: the paths of the script, the test file, the test log and `P1_INPUT_MAP.json`, plus a short note on how the verdict firewall is enforced in the code.

**A5. After `P1-CODE PASSED`:** run P1 on the real inputs. Then:
- log receipt `P1_PARITY_DONE` with the sha256 of `PARITY_FLAGS.csv` and `P1_COUNTS.json`;
- reply with the count tables only;
- if no component fails, say "parity held on all N components", with N and the `PARITY_UNAVAILABLE` count.

**P2 and P3 are not run in this prompt.** They join labels with verdicts and come in a later ruling.

## 3. Part B: 38b frame and packet (`38b` §2–§4; T0-R38 §4)

Start only after `P1_PARITY_DONE` exists.

**B1. Frame (R-EVAL).** From the stored judge-1 consensus of the symmetric correct cohort (`23` §5.4, k = 3, S6 pass):
- **Flags:** criteria whose consensus is PASS on W0 and FAIL on the post-review draft, for B1-NEW and for FRESH.
- **Controls:**
  - correct-cohort criteria with PASS on both W0 and post, same condition;
  - per condition and per binder, as many controls as there are flags in that binder;
  - seed **20261113**;
  - if a binder has too few eligible controls, fill from the other binders of that condition in seed order, and record the shortfall as a count.
- **Excluded:** FRESH-s2, the gated k = 1 tables, B0-REJUDGE and FINAL.
- **If the flag counts differ from the expected B1-NEW 2 / FRESH 10:** do not stop and do not adjust. Use the census as found and report the totals.
- **Write** `EVAL\addendum\38B\_sealed\FRAME.json`, with task, criterion, condition, binder, role and the source records. Log receipt `38B_FRAME_FIXED` with its sha256 and the totals per condition only.

**B2. Packet builder.** New file `EVAL\packet_38b.py`. It imports display functions from `packet_v2.py`; it does not edit that file.
- **One item per frame row.** The item shows:
  - the task;
  - the criterion text, as in G2;
  - **"Version A"** and **"Version B"**: the W0 draft and the condition's post-review draft, each rendered with the packet-v2 evidence logic (`view_rows`, `show`).
- **Order:**
  - A/B order random per item (seed 20261113), saved in `_sealed\ORDER_KEY.json`;
  - item ids `B38-01…B38-nn`, in a random order (same seed), with no stratum or role in the id.
- **Neutral display.** No shown text, path, file name, sheet title, column, HTML attribute or CSV field may reveal:
  - the condition (B1-NEW, FRESH, review, redo);
  - which version is W0 (W0, original, draft, pre, post);
  - flag or control;
  - any judge output.

  Replace workbook paths with neutral labels.
- **Outputs**, in `EVAL\addendum\38B\STAGING\`:
  - `ITEMS.html`, `ITEMS.csv`;
  - `CODEBOOK.md`: adapted from `HUMAN\OUT\G2\CODEBOOK.md`; label each version PASS, FAIL or UNSURE for this criterion, independently; T0-R35 note codes; no mention of breaks, conditions or the study question;
  - `MANIFEST_B38.csv`;
  - `LABELS_TEMPLATE_SV1.csv` and `LABELS_TEMPLATE_SV2.csv`, with header `item_id,grader_id,vA_label,vB_label,note` and **no `minutes`** (T0-R38 §2.6).
- **Acceptance checks** (print names and PASS/FAIL only):
  - every T0-R34 §9 check that applies;
  - item count equals the frame size;
  - every item has exactly two versions;
  - a forbidden-word scan of the HTML, CSV and codebook for the terms above;
  - no `_sealed` path or value in the staging files;
  - ids carry no stratum;
  - the evaluator matches every stored formula value (as packet v2);
  - both templates parse in GRADER.

**B3. Tools:**
1. `T0_STATE\b38_reconcile.py`: a copy of `round2_reconcile.py`, with:
   - `PACKETS = {"B38": [("vA_label","A","Version A"), ("vB_label","B","Version B")]}`;
   - no minutes checks or totals;
   - the addendum check pointed at the `38b` sidecar;
   - outputs in `HUMAN\RECONCILE_38B\`;
   - receipts `B38_INDEPENDENT_LOCKED` and `B38_RECONCILED`.

   Run its sandbox test (`--root`) on at least 6 synthetic cases: agree, disagree, UNSURE, an UNRESOLVED final, a missing file, a minutes column present. Save the log.
2. `deliverables\team\grading_tool\SUBMIT_LABELS.ps1`:
   - add a round "38b" with packet `B38`;
   - check `minutes` only when the template has that column;
   - B38 never raises the round-2 flag.

   Test it on a sandbox copy.
3. `GRADER.html`: hide the "time on item" display when the template has no `minutes` column. No other change. Test with the B38 template: the export header must equal the template header.

**B4.** Copy the staging files to `HUMAN\OUT\B38\`, without `_sealed`. Build two zips:
- `_handoff\PAI_GRADING\38B\PAI_38B.zip` for SV2: ITEMS.html, CODEBOOK.md, `LABELS_TEMPLATE_SV2.csv`, GRADER.html, `README_FIRST.txt`;
- `_handoff\SV1_38B.zip` for SV1: the same, with the SV1 template.

`README_FIRST.txt` (English, short):
- label alone;
- each version separately;
- no discussion before the lock;
- hand in `LABELS_B38_SV<n>.csv`;
- target date 10 Dec.

Log receipt `38B_PACKET_BUILT` with the sha256 of each file and zip. Then reply:

> `STOP_FOR_GATE 38B-PACKET`: the paths, the acceptance check names and results, the totals per condition, and the zip hashes. Nothing else.

**B5. After `38B-PACKET PASSED`:** log receipt `38B_RELEASED`. The owner sends the zips. Stop.

## 4. Part C: scoring (run only when the owner writes `PART C`, after `B38_RECONCILED` exists)

1. Check the `B38_INDEPENDENT_LOCKED` and `B38_RECONCILED` receipts, and the file hashes.
2. Unseal `ORDER_KEY.json` and `FRAME.json`. Map A/B to W0/post.
3. Compute `38b` §5 per condition:
   - flags reviewed (must equal the number of flags);
   - **confirmed**: reconciled W0 = PASS and post = FAIL;
   - not confirmed;
   - unresolved;
   - the confirmation interval [confirmed / flags, (confirmed + unresolved) / flags];
   - controls: human-observed breaks as counts only;
   - pre-reconciliation raw agreement and Cohen's κ, as reported by the lock.
4. Write `EVAL\addendum\38B\REPORT_38B.md` (counts first; the claim wording exactly as `38b` §5; no significance test) and `RESULT_38B.json`. Log receipt `38B_SCORED`. Reply with the report.

## 5. Part D: R-VERIFY (a **separate, fresh** Codex session; the owner pastes this file and writes `PART D`)

1. **38b** (only if `38B_SCORED` exists): recompute every number in `REPORT_38B.md` independently, from the locked and reconciled files and `_sealed\`, without running `packet_38b.py`'s scoring code. Report `VERIFIED` or `DISCREPANCY` per number.
2. **RQ1a** (T0-R38 §2.1): recompute table 4.3 and the range line of `T0_REPORT.md` offline, from the stored E1b outputs. Report `VERIFIED` or `DISCREPANCY` per cell.
3. Log receipt `R42_VERIFY` and write `EVAL\addendum\R42_VERIFY.md`.

## 6. Part E: small items (any time; the owner writes `PART E`)

1. Set CHECKPOINT S8 to `DONE (T0-R38)`. Log receipt `CHECKPOINT_S8_CLOSED_R38`. Change nothing else.
2. Add the deviation line of T0-R38 §2.4 (terra).
3. T0-R20-UNREADABLE (T0-R38 §2.8), read-only metadata only:
   - for each of the 45 files (23 PRE-1 report workbooks, 22 `SEALED_FINAL` workbooks), collect the `icacls` output, attributes, owner, size and timestamps;
   - write them to `T0_STATE\T0R20_ACL_METADATA.json`;
   - **never open, read or hash the content, and never change an ACL.**

   Report the patterns in counts (for example: N files with no ACE for the current user).

## 7. Final reply of each turn

At most 15 lines:
- the part and step reached;
- the receipts logged;
- the files written (paths);
- the gate requested, if any;
- any deviation or question.

No item-level 38b information, ever.
