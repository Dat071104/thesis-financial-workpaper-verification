# T0-R40: 38b Part C, count-only disclosures and the record of waves a and b (2026-12-07)

> **Written by:** Claude (plan owner), 2026-12-07, on the owner's instruction in chat ("soạn Part C ruling luôn").
> **Releases:** prompt `42` §4 (Part C, scoring). The owner starts it by writing `PART C` in a Codex session that has prompt `42`/`42R` loaded.
> **Governing texts unchanged:** `38b`, T0-R35, T0-R38, T0-R39 and prompt `42`. This ruling adds two disclosures and two records to the Part C output; it changes no frame, label, rule or claim.
> **Plan-owner exposure:** the lock and finalize outputs (agreement counts, the 4 worksheet rows with both graders' labels and reasons), the receipts, and the structure of the released `HUMAN\OUT\B38\ITEMS.html` (read to build the display page in §1.4). The plan owner opened no `_sealed\` file, not `ORDER_KEY.json` or `FRAME.json`, no `PARITY_FLAGS.csv` row and no verdict field. The plan owner does not know which version of any item is W0.

## 1. Facts

1. **Lock (wave a).** Receipt `B38_INDEPENDENT_LOCKED`, 2026-12-07T14:29:39+07:00: agreement 44/48 components, Cohen's κ 0.6308, Gwet's AC1 0.9062, 4 disagreements, 0 both-UNSURE (`HUMAN\RECONCILE_38B\LOCK.json`). Label file hashes: SV1 `aa6304d7…`, SV2 `e2c531c6…`.
2. **Finalize (wave b).** Receipt `B38_RECONCILED`, 2026-12-07T16:00:48+07:00: 24/24 items complete, 44 agreed, 4 resolved (changed by SV1 2, SV2 2), 0 unresolved. `RECONCILED_B38.csv` sha256 `106b210a01bf107b13f3d3526cfbee48edac6ba51c24256288a8795149f2eb09`.
3. **Hand-in path.** T0-R35 §3.7 requires SV1 to download their own file before receiving SV2's. Both 38b label files reached the owner's machine together, in `Submit\` of the main checkout, with the two C2 files. They were not handed in separately through `SUBMIT_LABELS`; Claude copied them to `HUMAN\IN` and ran `lock`. The file times in `Submit\` are SV2 2026-12-06T11:25:53Z and SV1 2026-12-07T04:41:56Z. They record when each file was saved there, not when it was finished. So the order that §3.7 asks for is not evidenced by the files. The lock is valid. Independence rests on the lock and on the graders' statements in §6.
4. **Reconciliation display.** The 4 rows were decided by Dat and Pai together in `HUMAN\RECONCILE_38B\RECONCILE_38B.html`. This page, built by Claude, shows the item's criterion and the disputed version's evidence from the released `ITEMS.html`, together with both locked labels, and records the graders' choices. The page decides nothing. Its download `WORKSHEET_B38_FILLED.csv` was copied into `WORKSHEET_B38.csv` by a script that refuses any change to `row`…`speaks_first`. `finalize` then checked the worksheet against the lock. This replaces T0-R35 §4.3's "edit the CSV in Notepad or VS Code" with an equivalent that cannot touch the locked columns. The graders wrote reasons with full stops instead of commas, because `finalize` removes commas.
5. **Packet facts carried forward.** The `38B_PACKET_BUILT` receipt records `one_version_evidence_term_count = 13`, which the 17 Nov checkpoint marked for disclosure in REPORT_38B. P1 R2 found that its only parity failures were 6 `COMMENT_NOT_SHOWN` components in G2 post-review versions (`P1_COUNTS.md`). Whether the 38b items carry the same gap was not measured before the lock.

## 2. Ruling: Part C runs as prompt `42` §4, with these additions

### 2.1 Disclosure A: one-version evidence terms (copied, not recomputed)

- REPORT_38B states: "The packet build recorded 13 evidence terms that appear in one version only (`one_version_evidence_term_count`, receipt `38B_PACKET_BUILT`). Evidence is shown verbatim (T0-R39 §4), so these terms stay visible to the graders."
- Next to it, give in one sentence the definition of the count, taken from the code that produced it: `EVAL\packet_38b.py` `one_version_evidence_term_count` (L502), with its line numbers. Do not recompute or re-list the terms.

### 2.2 Disclosure B: `COMMENT_NOT_SHOWN` parity on the 38b items (count-only, after the lock)

1. Run this only after step 2 of prompt `42` §4 (unsealing), because it needs the version map.
2. Use the P1 classification functions in `EVAL\addendum\p1_parity.py` **unchanged**. Before use, check that the file's SHA-256 equals `script_sha256` in receipt `P1_R2_TESTS_DONE` (`2c62ecd022816231a5234b5a823a14b40147004d40f719728f9cc103b8c35098`, the reviewed R2 script; it matches the file on 7 Dec). A thin adapter may map 38b items and versions to the P1 component inputs. It must not change any class, threshold, normaliser or matching rule.
3. Report counts only, in a table: condition (B1-NEW, FRESH) × item type (flag, control) × version (W0, post) → components checked, `PARITY_TRUE`, `COMMENT_NOT_SHOWN`, other P1 classes.
4. These counts **change nothing**: no item is excluded, relabelled or rescored, and the confirmation counts and interval of `38b` §5 stand as computed. If a confirmed or not-confirmed flag has a `COMMENT_NOT_SHOWN` version, give the number of such flags per condition. Do not name the items.
5. If the P1 functions cannot take the 38b inputs without a code change, do not change them. Write "Disclosure B not computed: <one-line cause>" in REPORT_38B, write `T0_STATE\QUESTIONS\Q42_<n>.md` with counts only, and finish the rest of Part C.

### 2.3 Record C: hand-in path (from §1.3)

- REPORT_38B states, next to the agreement figures: "Both label files reached the owner together; the order of T0-R35 §3.7 is not evidenced. Independence rests on the lock and on both graders' statements (T0-R40 §6)."
- Add to `T0_STATE\DEVIATIONS.md`: `MINOR | 38b hand-in: both label files reached the owner together in Submit\ and were copied to HUMAN\IN by Claude before the lock; the T0-R35 §3.7 order is not evidenced; independence rests on the lock and the graders' statements (T0-R40 §1.3, §6)`.

### 2.4 Record D: reconciliation display (from §1.4)

- REPORT_38B states in one sentence that the 4 disagreements were decided in a display page that only showed the released packet and both locked labels, with the worksheet checked by `finalize`.
- Add to `T0_STATE\DEVIATIONS.md`: `MINOR | 38b wave b used RECONCILE_38B.html (display only) and a column-checked copy into WORKSHEET_B38.csv instead of editing the CSV by hand; finalize checked the locked columns (T0-R40 §1.4)`.

### 2.5 Unchanged

- The claim wording of `38b` §5, the confirmation interval, controls as counts, and agreement as reported by the lock.
- No significance test. The headline KR numbers stay as judged.
- Receipt `38B_SCORED` as in prompt `42` §4. Its inputs also list `RECONCILED_B38.csv` `106b210a…` and this ruling's file hash.

## 3. Order after Part C

1. **Part C** (this ruling) → `REPORT_38B.md`, `RESULT_38B.json`, receipt `38B_SCORED`. The executor replies with the report. Claude reviews it before anything cites it.
2. **Part D** (a fresh Codex session, R-VERIFY) recomputes the 38b counts and Disclosure B from the receipts and files, as prompt `42` §5 says.
3. **Part E** may run at any time.
4. REPORT_38B is cited (thesis text, PREREG-G, any summary) only after both statements in §6 are written.

## 4. Firewall (unchanged)

Claude does not open `_sealed\`, `ORDER_KEY.json`, `FRAME.json`, `PARITY_FLAGS.csv` rows or verdict fields, before or after Part C. Claude reviews REPORT_38B and the receipts. No AI takes part in any label decision.

## 5. Why this is allowed now

Disclosures A and B are counts that the 17 Nov plan already required, fixed before any order key is opened. They cannot change a label or the claim. Records C and D describe what happened; they do not change a rule after a result is seen. No 38b result exists yet: the order key is still sealed.

## 6. Graders' statements (each written by the grader, dated)

Each grader states that they labelled the 24 items alone and without AI, did not see the other grader's file or discuss any item before the lock (2026-12-07T14:29:39+07:00), and did not change their file after finishing it.

- **Dat (SV1):** _(to be written by Dat)_
- **Pai (SV2):** _(to be written by Pai, or pasted by Dat from Pai's message with its date)_
