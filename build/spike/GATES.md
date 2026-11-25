# Review gates R1–R4 (P-GEN-1 run 2)

To request a gate, append a block: date, gate, requester, commit hash, evidence paths. Claude replies here within 24 h with `GATE Rn PASSED` or `GATE Rn NOT PASSED` and the reasons. No step behind a gate starts before `PASSED`. See `DECISIONS_IN_FORCE.md` §7.

| Gate | Before | Status |
|---|---|---|
| R1 | Part D freeze + held-out run 2 | PASSED, 25 Nov (script `00c3825`, rehearsal byte-identical) |
| R2 | Paid pilot | PASSED, 25 Nov (Q5 `96490ae`). Paid calls still need Dat's GO line and `--paid-go` |
| R3 | Release of the C2 packet | PASSED, 24 Nov (zip `d00255f2…`) |
| R4 | Close of Step 3 | open |

## R2 request — Pai's Q3 and Q4 work

- Date: 17 Nov 2026
- Gate: R2 (Pai's part; paid pilot)
- Requester: Pai
- Commit hash: `231a4f2717ce28bc09ca8a5fff76ece2e7d6b3e7` (Q4; Q3 is parent commit `11f1b0e`)
- Evidence paths:
  - `build/spike/ENV_PAI_SETUP_2026-11-17.json` (Q3 solver parity: hash diff empty, summary `MATCH`)
  - `build/spike/trial/TRIAL_MANIFEST.json` and `build/spike/trial/TRIAL_MANIFEST_A1_FALLBACK.json` (Q3 selection and A1 fallback)
  - `src/d4s2/part_e_trial.py` and `tests/spike/test_part_e.py` (Q3 selection and payload check)
  - `src/d4s2/part_e_runner.py` and `src/d4s2/part_e_scorer.py` (Q4 runner and scorer)
  - `build/spike/trial/SCORING_RULES.md`, `build/spike/trial/PREPARER_PROMPT.md`, and `build/spike/trial/TRIAL_CONFIG.template.json` (Q4 rules and safe template)
  - `tests/spike/test_part_e_q4.py` and `build/spike/trial/Q4_MOCK_TEST_LOG.txt` (14 passing offline tests, UTF-8 log)
- Dat's Q5 config, capacity, and `PILOT_ESTIMATE.md` remain pending for the full R2 review. No paid call is authorized by this request; wait for `GATE R2 PASSED` and Dat's written GO.

## R1 request — Pai's Q1 DEV assay and lock

- Date: 22 Nov 2026
- Gate: R1 (Part D freeze and held-out run 2)
- Requester: Pai, prepared by AI session B
- Commit hash: `19e148111371214a34b6769e1177319a84e8eca6` (Pai's Q1 DEV submission; base checkout `3d08688cbbcc81090f3f34b886f1fc60ee86bcb7`).
- Lock SHA-256: `eb4fd482b03e00a4ce25126644e0bbf1f7211c256e19307be8c307660a2f2b7b`.
- Evidence paths:
  - `build/spike/PART_D_LOCK.md` and `build/spike/CASE_BUILDER_PROVENANCE.md`
  - `src/d4s2/case_builder_r2.py`, `src/d4s2/case_dev_inputs_r2.py`, `src/d4s2/case_score_r2.py`, `src/d4s2/case_dev_r2.py` and `tests/spike/test_case_builder_r2.py`
  - `build/spike/part_d_dev_r2/DEV_REPORT.md`, `checker_table.csv`, `checker_table_by_family.csv`, `pack_funnel.csv` and `counterexamples.csv` in the same folder
  - `build/spike/part_d_dev_r2/verification.txt`, `dev_case_receipts.csv` and `MANIFEST.sha256` in the same folder
  - `build/spike/handwritten_cases/README.md`
- Review the 3,707 DEV cases, the 40 observed counterexamples, session-B input disclosure and the locked seed range of 7,100,230–7,100,259. The case and decision shards are retained locally under `_handoff/part_d_dev_r2/` and can be reproduced from the registered DEV inputs.
- R1 is pending. Freeze and held-out work await Claude's written pass.

## Dat's reply, 22 Nov 2026 (R1 request of 22 Nov; R2 Pai's-part request of 17 Nov)

Reviewed at `e97f192` from a clean snapshot; no file of Pai's was changed. Checked on Dat's machine at $0:
- `python -m d4s2.case_dev_r2` reproduces all six report files and all 39 case and decision shard hashes in `dev_case_receipts.csv`, byte for byte.
- The Q3 selection, recomputed read-only, matches `TRIAL_MANIFEST.json`: the audit-source hash, the 100 items, every pack hash and `public_packs_sha256`. The packs fall into 5 strata × 20, and no payload contains a gold or role key.
- These files are byte-identical to their references:
  - `TRIAL_MANIFEST_A1_FALLBACK.json` matches the tag's blob;
  - the frozen v1.5/v2 files and the solver match the tag;
  - `src/d4` matches `199f7e6`.
- The file hashes in `PART_D_LOCK.md` are the committed (LF) bytes, and they verify.
- Offline tests: 61 passed (case builder, v2.1, Q4, solver, scorer). The 8 tests that need local `spike_out/` or `private/` were not run here; see R2-3 for why.

### GATE R1 NOT PASSED

The DEV work is sound and reproducible. The problem is the step after the pass: the held-out run-2 code does not exist yet. Under the current lock it would be written after R1 and then run once without review, which is root cause 3 of run 1. Fix the items below, then re-request R1 with a new commit hash.

**R1-1 · BLOCKER · Held-out script and DEV rehearsal.**

Write and commit the held-out run-2 script before re-requesting R1, for example `src/d4s2/case_heldout_r2.py`.
- Session B or a fresh session writes it. That session must not open checker source, and the script calls the checkers only through `case_score_r2.score_cases`.
- The functions it needs already exist:
  - `gen_keep.run_synthetic_binder_keep`;
  - `packs.BinderContext` and `packs.build_one`;
  - `pack_checks.verify_pack`;
  - `selection.select(..., scoped=True/False)`;
  - `case_builder_r2.audited_cases`.

The script must do the following:
- a. **Seeds.** Accept only seeds 7,100,230–7,100,259. Refuse 7,100,200–229 and 7,100,260–299 in the code itself; the guard alone allows all of 200–299.
- b. **Generation log.** Append one line per generation attempt (industry, seed, success or failure, reason or receipt) and flush it before the next attempt, so a crash still leaves a record.
- c. **Packs.** Build packs for both selections, keep gold in memory only, and classify each pack with `audited_cases`.
  - One pack never aborts the run. A builder exception or a masking violation becomes a funnel row (`BUILDER_EXCLUDED` or `MASKING_EXCLUDED`, with the reason).
  - Pre-register this rule in the lock.
- d. **Guards.**
  - Write binders and outputs outside `spike_out/dev/` (run 1 wrote held-out binders into the DEV folder).
  - Refuse to start if the output folder already exists.
  - Refuse to start unless `CHECKER_FREEZE_R2.json` exists with every listed hash matching, and `GATES.md` has a line beginning with the R1 pass words.
- e. **Tables.** Build the run-2 tables with the same functions as DEV (`case_dev_r2._group_report` and the rest).
- f. **Rehearsal.** Provide a `--rehearsal-dev` mode that runs the same pipeline on the 20 registered DEV binders: no generation, packs rebuilt from the binders, gold taken from the pack builder in memory.
  - **Acceptance:** the rehearsal must produce `pack_funnel.csv`, `checker_table.csv` and `checker_table_by_family.csv` byte-identical to the committed ones, and the same 3,707 case IDs with identical case and decision records (order-insensitive).
  - Commit the rehearsal receipt: counts and hashes only.

**R1-2 · MAJOR · `sibling_account` is not independent evidence.**
- The decoy uses `header_fields` plus `account_label`. That is the extension session A's `CHECKER_V21_Q2_REPORT.md` defines ("the explicit extension for a future case builder"). Session B read that report and traced which keys the checkers read.
- FAB packs display no account label.
- It is also the only decoy that separates v2.1 from v2. It accounts for all of v1.5's and v2's VALUE false accepts (107/642) and all of v2's 117 COMPUTED false accepts.
- In the lock:
  - keep the decoy, but call it an interface-conformance check;
  - leave it out of every aggregate or headline row, and show the aggregate with and without it.
- State the coupling in `CASE_BUILDER_PROVENANCE.md` ("code-blind, behaviour-informed"). No new session is needed.

**R1-3 · MAJOR · One rule for capability limits.**

Three checkers each have a case type they cannot handle by design:
- v2.1 sends every `total` task to the formula check, so it rejects all isolated-operand VALUE claims under ARITHMETIC. That is 48/48, the whole v2.1 false-reject count.
- v2 rejects all 48 ARITHMETIC formulas.
- v1.5 has no COMPUTED support.

The lock labels only v1.5 as "not supported". Pre-register one rule for all three:
- v1.5 × COMPUTED, v2 × ARITHMETIC × COMPUTED and v2.1 × VALUE × ARITHMETIC are shown as "not supported" in headline rows;
- the raw decisions stay in the family table.

"Ten counterexamples per checker" then becomes "up to ten; write 'none observed' if a checker has no error".

**R1-4 · MAJOR · The primary table is the per-case-type matrix.**
- Every DEV cell is 0% or 100%. The checkers are deterministic rules, so an aggregate rate ("v1 accepts 50% of false claims") only reflects the mix of decoy types the builder chose.
- Make checker × case type the primary result, and label aggregate rates as mix-dependent.
- State what each decoy tests. `wrong_account` and `wrong_period` change the claim, not the evidence, so they test whether the claim agrees with the task, not citation binding. All four checkers reject them 100%.

**R1-5 · MINOR · Seed order.**

"Strictly increasing seeds without reuse" and "advance one seed for that industry" can be read two ways. Write the order as one counter:
1. Start at 7,100,230.
2. Generate manufacturing until 5 succeed.
3. Staffing starts at the next unused seed.
4. Every attempt uses up its seed.
5. Stop if the counter passes 7,100,259.

This is how run 1 used 7,100,200–211.

**R1-6 · MINOR · Freeze bytes.**
- `CHECKER_FREEZE_R2.json` hashes the committed (LF) bytes, as the lock already does. Say so in the file.
- In the freeze commit, add `checker_v21.py`, `case_builder_r2.py`, `case_score_r2.py`, `case_dev_inputs_r2.py` and the held-out script to `.gitattributes` with `-text`. Session A found 38 of 39 `src/d4` files with CRLF on Pai's disk.

**R1-7 · MINOR · AI trailer.** Pai's 7 commits have no `Co-Authored-By` line, although AI helped (the files declare it). No rewrite (B1); add the trailer from now on.

**Accepted as is:**
- the DEV assay and its numbers;
- the lock structure, case types and cell counts;
- the D-36 handling;
- the handwritten-case slot;
- the session-B provenance record, with the R1-2 addition.

### R2, Pai's part (Q3 and Q4): accepted with 3 required fixes; gate R2 stays open

Gate R2 also needs Dat's Q5: the config, `PILOT_ESTIMATE.md` and capacity. The runner unlocks paid mode when a line begins with the R2 pass words, so this reply deliberately contains no such line.

**Q3 is accepted** (reproduced, see above).

**Q4: these parts are correct:**
- the ledger order: reserve and fsync before the call, write the result right after it;
- the cumulative cap;
- resume;
- never repeating an uncertain call;
- `null` or missing content scored as INVALID;
- the five outcomes and `SCORING_RULES.md`.

**R2-1 · MAJOR · The 2-call smoke test is not possible.**
- The runner has no call limit.
- A tiny cap followed by a new run would leave the smoke pairs blocked forever: a new run skips every pair that has a live reservation from another run (`part_e_runner.py` L261–266).
- Add `--max-new-calls N`. It stops after N new reservations in the same run (same output folder, run id and config). The smoke calls are then the first 2 calls of the pilot, and a plain resume continues it.
- Test: N = 2, then resume. Expect 200 results and no pair called twice.

**R2-2 · MAJOR · Non-retryable HTTP errors use up the pilot.**
- Today every HTTP error is retried once, immediately, and then recorded as an INVALID result.
- A wrong model id or an unfunded key (400/401/402/403/404) would mark all 200 pairs as done and INVALID, at $0. The cross-run skip would then stop any new run from calling them.
- Fix:
  - on 400/401/402/403/404, stop the run at once;
  - record the `http_error` with a truncated response body, and write no result;
  - treat a pair whose attempts all ended this way as not called, also for the cross-run skip;
  - retry only 408, 429 and 5xx, after a fixed wait (for example 20 s).
- Add tests for both paths.

**R2-3 · MAJOR · Tests write to the pilot's ledger.**
- `test_part_e.py::test_fake_run_makes_no_live_call_and_scores_all_items` and `::test_live_reservation_cap_stops_before_transport` call `run(ROOT, ...)` without `ledger_path`. They therefore use `spike_out/part_e/ledger.jsonl`, the ledger the paid pilot reads.
- Every suite run adds 400 fake events to it, and W6 runs the suite on the pilot machine.
- If the cap logic ever regressed, the live-mode test would leave a live reservation in that ledger and silently block that pilot pair.
- Fix: pass a `tmp_path` ledger in every test, and make the runner refuse fake mode on the default ledger.

**For Dat's Q5 (not Pai's work):**
- In the smoke test, confirm that `usage.completion_tokens` ≤ `max_output_tokens` for both providers. The request sends `max_completion_tokens`; check that OpenRouter applies it.
- Keep reasoning off for both models, or raise the ceiling: reasoning tokens count as output.
- If either smoke response is INVALID (for example, wrapped in a Markdown fence), stop and report before any further call.

## R3 request, 2026-11-22

Build commit: `ba34a3c` (`Build C2 audit packet`). Please review the C2 packet before it is sent to Pai. The zip is local at `_handoff/C2_PACKET_2026-11-22.zip`; it has not been sent.

Evidence:
- `build/spike/C2_PLAN.md`
- `build/spike/WORLD_MANIFEST_C2.csv`
- `build/spike/GENERATION_LOG.csv`
- `build/spike/C2_DRAW.json`
- `build/spike/C2_KEY.sha256`
- `build/spike/C2_PACKET.sha256`
- `_handoff/C2_PACKET_2026-11-22.zip`
- `build/spike/c2_packet/ITEMS.html`
- `build/spike/c2_packet/GRADER.html`
- `build/spike/c2_packet/CODEBOOK.md`
- `build/spike/c2_packet/LABELS_C2_TEMPLATE.csv`
- `build/spike/c2_packet/INSTRUCTIONS.md`
- `build/spike/c2_packet/MANIFEST.sha256`
- `src/d4s2/c2_audit.py`
- `tests/spike/test_c2_packet.py`
- `tests/spike/test_rebuild_no_old_audit.py`
- `build/spike/PYTEST_C2_PACKET.txt`
- `build/spike/PYTEST_SPIKE_SAFE.txt`
- `build/spike/PYTEST_AUDIT_UNIT.txt`
- `build/spike/DEVIATIONS.md` (D-38 records the suite limitation)

## Dat's reply to the R3 request, 22 Nov 2026

Reviewed at `2bff56a` (3 local commits after `544f22d`, not yet pushed). The review used counts and hashes only. Nobody opened item contents of the key.

**Checked and correct:**
- **Order:** `C2_PLAN.md` (17 Nov) and `C2_BUILD_PROMPT.md` (`544f22d`) were committed before the first C2 seed.
- **Seeds:** 7,100,040–7,100,049 for both industries; 20 attempted, 20 succeeded, 0 failed, so no replacement or top-up was needed. All attempts are logged (pool `C2`). Binders are in `spike_out/c2/`; none are in `spike_out/dev/`.
- **Draw:** 5 strata × 30 = 150 items, 8 records each, from 46/45/52/60/60 eligible items. The item order is unrelated to the stratum: the mean item number per stratum is between 71 and 80.
- **Leaks:**
  - no packet file contains a pack id, a C2 seed, a family name, a tag, a run id or the words gold, solver, stratum, distractor or role;
  - no gold value appears in any task text (0 of 150);
  - `ITEMS.html` matches the renderer output (`test_real_packet_has_no_hidden_key_data`).
- **Key:** `private/c2/C2_KEY.csv` is ignored by git, and its sha256 matches `C2_KEY.sha256`. The zip's sha256 matches `C2_PACKET.sha256`, and the zip holds the 5 packet files only.
- **Tools:**
  - the template header is `item,status,answer,records_used,note`, with no `minutes` column;
  - the lock, reconcile and score commands are tested on synthetic data only;
  - no existing source file was changed, and `human_audit.py` is unchanged.
- **Tests, re-run here:** `test_c2_packet.py` 8 passed, `test_gen_keep.py` 7 passed, `test_rebuild_no_old_audit.py` 2 passed. The `gen_keep` result that D-38 left unverified is now verified. D-38 is accepted as PARTIAL; the full suite runs at W6.

### Gate R3 not passed yet: 2 fixes, then 2 records

**R3-1 · MAJOR · The hand-in order breaks blinding.**
- `INSTRUCTIONS.md` step 8 tells both labelers to send their file to Dat. But Dat is the other labeler. If Pai's file arrives before Dat has finished, Dat could see Pai's answers.
- Fix:
  1. Add a `hand-in` step to `c2_audit`, for example `python -m d4s2.c2_audit handin --labeler SV1 <file>`. It checks the schema and records the sha256, size and time in a hand-in receipt without printing any row. It refuses a second hand-in for the same labeler.
  2. `lock` refuses to run unless SV1 was handed in before SV2.
  3. Rewrite step 8:
     - Dat hands in SV1 first and tells Pai the receipt hash;
     - only then does Pai send `LABELS_C2_SV2.csv`;
     - Dat hands it in and runs the lock without opening it.
  4. Add a test, then rebuild the zip and update `C2_PACKET.sha256`. `ITEMS.html` must not change.

**R3-2 · MINOR · `C2_BUILD_REPORT.md` names the executor's model.** Replace the "Author" line with "Codex". Project rule: the executor is called only Codex.

**R3-3 · Recorded as `C2_PLAN.md` amendment A-1 (decided by Dat).**
- The test "no packet file contains a gold value string" cannot hold. For COPY, the answer is a displayed figure by design, and other figures in the records can equal a gold value by chance.
- The replacement check is accepted:
  - the packet equals the renderer output from the frozen packs;
  - no key metadata appears in it;
  - no gold value appears in any task text.

**R3-4 · Recorded as `C2_PLAN.md` amendment A-2 and erratum E-3 (decided by Dat).**
- The tag follows the family exactly:
  - S2 and S5 (AGGREGATE) are all `PRIMARY`;
  - S1, S3 and S4 (COPY, ARITHMETIC) are all `CR06_ONLY`.
- Why this happens:
  - for AGGREGATE, CR-06 scope is decided per register, so an in-scope register gives the same cells under both selections;
  - for COPY, the original selection's first six cells fall outside the fiscal-year scope.
- Consequences:
  - the PRIMARY/CR06_ONLY split adds nothing beyond the family split;
  - under the A1 fallback, C2 would have no human evidence for original-rule COPY cells. E-3 makes CR-06 final and retires A1, so no stratum is added.
- Code change: `C2_REPORT.md` labels the PRIMARY/CR06_ONLY table "same as the family split (A-2)".
- Record both before labeling starts.

After R3-1, R3-2 and the report label are committed, re-request R3 with the new commit hash and zip hash. Send nothing to Pai before the pass.
## R3 request, 2026-11-22

Build commit: `e690109` (R3-1 hand-in order, R3-2 author line, and A-2 score label).
Zip SHA-256: `d00255f2cdd86e9c7c9ad93d720e4ea2d56ebb1cc14a933e68e6759da23bdda4`. The zip remains local and has not been sent.
Please review the C2 packet follow-up before it is sent to Pai.

Evidence:
- `src/d4s2/c2_audit.py`
- `tests/spike/test_c2_packet.py`
- `build/spike/c2_packet/INSTRUCTIONS.md`
- `build/spike/c2_packet/MANIFEST.sha256`
- `build/spike/C2_PACKET.sha256`
- `_handoff/C2_PACKET_2026-11-22.zip`
- `build/spike/C2_BUILD_REPORT.md`
- `build/spike/PYTEST_C2_R3.txt`

## Dat's reply to the R3 re-request, 24 Nov 2026

Checked at `b7c367c` on 24 Nov, again with counts and hashes only (no item content and no key row opened):
- **R3-1 done.**
  - `handin` validates the file, writes a receipt with no rows (sha256, size, UTC time), and refuses a second hand-in.
  - SV2 is refused until SV1 has handed in, and must be later in time.
  - `lock` refuses without both receipts, refuses if SV1 is not earlier, and refuses if a file no longer matches its receipt.
  - A rejected file prints a generic error only: no item number and no value, so a bad SV2 file cannot show Pai's labels to Dat.
  - `INSTRUCTIONS.md` step 8 states the order.
- **R3-2 done:** the Author line reads "Codex".
- **A-2 done:** the report labels the PRIMARY/CR06_ONLY table "same as the family split (A-2)".
- **Packet:**
  - `ITEMS.html` is unchanged (`ac22543f…`);
  - the zip (`d00255f2…`) matches `C2_PACKET.sha256`;
  - its 5 files match `MANIFEST.sha256`, and so do the 5 files in `build/spike/c2_packet/`;
  - since `ba34a3c`, only `INSTRUCTIONS.md` and `MANIFEST.sha256` changed in the packet;
  - the key still matches `C2_KEY.sha256` (`628d415c…`), and nothing under `private/` is tracked.
- **Tests:** `test_c2_packet.py` 11 passed and `test_rebuild_no_old_audit.py` 2 passed (re-run here, 24 Nov).
- No change to `C2_PLAN.md`, `DECISIONS_IN_FORCE.md`, `ITEMS.html` or Pai's files.

GATE R3 PASSED, 24 Nov 2026. The packet `_handoff/C2_PACKET_2026-11-22.zip` (sha256 `d00255f2cdd86e9c7c9ad93d720e4ea2d56ebb1cc14a933e68e6759da23bdda4`) may be sent to Pai.

**Hand-in procedure (binding):**
1. Each labeler works alone from `ITEMS.html`:
   - no AI;
   - nobody opens `private/`;
   - no discussion of items before the lock.
2. **SV1 first, with a public timestamp.**
   - Dat runs `handin --labeler SV1`.
   - Dat appends one line to this file: `C2 SV1 hand-in: label sha256 <…>, receipt sha256 <…>, <UTC time>`. The line contains hashes only, never labels.
   - Dat commits and pushes that line, and Pai sees it on this branch.
3. Only after that commit is on GitHub does Pai send `LABELS_C2_SV2.csv` to Dat.
4. Dat runs `handin --labeler SV2` and then `lock` without opening Pai's file. The lock receipt goes to Claude for checking (`C2_PLAN.md` §7.4). Claude checks that the SV1 label sha256 in the lock receipt equals the one in the public line from step 2.
5. The sealed key is opened only by `score`, after the reconciled file exists.

## Dat's reply to Pai's R2 fixes and R1 lock revision, 24 Nov 2026

Reviewed at `5b8d7b4` (`2cb2efd` fix R2, `5b8d7b4` small changes for R1) from a clean snapshot; no file of Pai's was changed. Merged with the local R3 commits in `dfbde09` (merge, not rebase, so the hashes cited above stay valid).

### R2, Pai's part: ACCEPTED. Gate R2 stays open for Dat's Q5

- **R2-1 done.**
  - `--max-new-calls N` caps the run's total reservations, retries included.
  - Repeating the flag on resume adds nothing.
  - Resuming without the flag continues the same run id.
  - Tested: N = 2, then resume gives 200 unique pairs and 200 reservations.
- **R2-2 done.**
  - Any HTTP status other than 408, 429 and 5xx stops the run at once. The ledger keeps the status and a 512-character body with the key redacted, and no result is written.
  - A pair whose every attempt was rejected this way does not block a corrected new run.
  - 408, 429 and 5xx get one retry after 20 s.
  - Tested for 400–404, 409, 408, 429, 503 and the mixed case.
- **R2-3 done.**
  - Fake mode refuses the pilot ledger, whether it is the default or passed explicitly.
  - Every test passes a temporary ledger.
- **Checked here at $0:**
  - Built the 100 trial packs inside the snapshot. The rebuilt `TRIAL_MANIFEST.json` is byte-identical to the committed one (`5424b0ea…`), and the public packs hash `3178e6d3…` matches it.
  - `test_part_e.py` + `test_part_e_q4.py`: 27 passed. That includes the 200-call fake run plus scorer, which Pai could not run.
  - After the whole suite, no file exists at `spike_out/part_e/ledger.jsonl`, which confirms R2-3.
  - The 1 failure is the old run-1 capacity test, which needs the run-1 primary audit file. That test is Dat's Q5 capacity revision.
  - Ruff is clean, and 35 tests pass on the merged tree.

**For Dat's Q5 and the pilot (no code change for Pai):**
- **Q5-a.** If a non-retryable error stops the pilot after the smoke test (for example 402 when the key's limit is reached, or 403 moderation), that run cannot be resumed. A new run would continue, but the responses would then sit in two run folders, and the scorer reads one. Stop and report before starting a second run; the rule for combining them is written before scoring.
- **Q5-b.** A pair whose two attempts both get 408/429/5xx is recorded INVALID and stays in the denominator. `PILOT_RESULT.md` reports "INVALID after HTTP retries" separately from INVALID content; the ledger tells them apart.
- **Q5-c.** A pair with a retryable error followed by a non-retryable one stays blocked in later runs. This is conservative and tested. If it happens, disclose the missing pair.

### R1 lock revision: R1-2 to R1-6 accepted; R1-1 and R1-7 still open; GATE R1 NOT PASSED

- **R1-2 done.**
  - `CASE_BUILDER_PROVENANCE.md` states "code-blind, behaviour-informed".
  - `sibling_account` is an interface-conformance check, kept out of the primary matrix and every headline aggregate, with a diagnostic aggregate shown with and without it.
- **R1-3 done.** One "not supported" rule covers the three checker × case-type pairs; "up to ten" and "none observed".
- **R1-4 done.** The matrix is the primary result, aggregates are labeled mix-dependent, and every case type is explained, including `wrong_account`/`wrong_period`.
- **R1-5 done.** One shared seed counter.
- **R1-6 done in the lock text.** It applies in the freeze commit: committed LF bytes, and `-text` for the five files.
- **R1-1 specified, not built.** The lock now pre-registers items a–f, including `BUILDER_EXCLUDED`/`MASKING_EXCLUDED`, but the held-out script and its DEV rehearsal do not exist yet. Pai confirmed this and that no held-out seed has been run.
  - Checked here: no committed log or data file contains a seed from 7,100,230–259.
  - All 8 file hashes listed in the lock verify against the committed bytes.
  - No DEV code, data or table changed.
- **One addition to R1-1, which follows from the revised rules.** The headline tables (not-supported cells, `sibling_account` left out, the with/without aggregate) need new presentation code.
  - `--rehearsal-dev` must also write those headline tables from DEV, and their hashes go into the rehearsal receipt. That way the code is reviewed on DEV numbers before it runs once on held-out data.
  - The byte-identical check still applies to the three existing tables.
- **R1-7 not yet followed.** Neither `2cb2efd` nor `5b8d7b4` has a `Co-Authored-By` line. No rewrite (B1). If AI helped with these two commits, say so in one line (for example in `Q4_R2_FIX_REPORT.md`) and add the trailer from the next commit on.
- **Re-request R1** with the script commit, the rehearsal receipt and the new lock SHA-256. The lock is now `33a189f1…`, no longer `eb4fd482…`; recompute it if the lock changes again.

## R1 request and reply, 25 Nov 2026

- Request: Dat (Pai handed the rest of Q1 to Dat on 24 Nov; the team now splits work freely, labelling excepted). Script commit `00c3825`; rehearsal receipt `build/spike/PART_D_R2_REHEARSAL_RECEIPT.json`; lock SHA-256 `33a189f15e0ab1f691f196662d71f59fb2b7b2a0e78eaa03c10899e9f048915f` (unchanged).
- **R1-1 done.** `src/d4s2/case_heldout_r2.py` covers a–f: seeds 7,100,230–259 only (tested against 200, 211, 229, 260, 299), one shared counter, fsynced per-attempt log, outputs in `spike_out/heldout_r2/` and `build/spike/part_d_heldout_r2/`, refusal on any existing output or retained world, gate-line and freeze checks, `BUILDER_EXCLUDED`/`MASKING_EXCLUDED` rows, the DEV table functions, and the new headline tables (not-supported cells, `sibling_account` left out, with/without aggregate, mix-dependence note).
- **Rehearsal** on the 20 DEV binders, rebuilt from the binders with gold in memory: `pack_funnel.csv`, `checker_table.csv` and `checker_table_by_family.csv` byte-identical; 3,707 case IDs; all 39 case and decision shard receipts identical to `dev_case_receipts.csv` (so records match in order as well); 477/477 registered payload hashes rebuilt. New test file `tests/spike/test_case_heldout_r2.py` passes. The 5 failing spike tests are pre-existing (missing local `spike_out/part_e/` and run-1 log; the old CR-07 count test) and belong to Q11/W6.
- **R1-7 closed by team decision of 25 Nov:** AI use is allowed by the supervisor and declared in the files; no further trailer bookkeeping is required.

GATE R1 PASSED, 25 Nov 2026 (Dat's review).

## R2 request and reply, 25 Nov 2026 (Dat's Q5)

- Request: Dat. Commit `96490ae`. Evidence: `build/spike/trial/TRIAL_CONFIG.json`, `build/spike/PILOT_ESTIMATE.md`/`.json`, `build/spike/CAPACITY_CR06.md`/`.json`, `build/spike/PYTEST_Q5.txt`, fake run `spike_out/part_e/fake_q5/RUN_SUMMARY.json` (local), prompt `build/spike/trial/Q5_PILOT_PROMPT.md`.
- **Config.** Two families (`deepseek/deepseek-v4.1-flash-1017` on `deepseek`, `z-ai/glm-5.3-flash` on `z-ai`), first-party order, `allow_fallbacks: false`, identical reasoning `{"enabled": false}`, temperature 0 by the runner. Prices read 25 Nov from OpenRouter's public endpoints API, unchanged from 16 Nov: $0.30/$1.20 and $0.15/$0.50 per million tokens. `_config(live=True)` accepts it (checked with a dummy key, no network). Spend cap $3.00 under the key's $5 hard limit.
- **Fake run.** 200/200 slots completed with a separate ledger, 0 pending, $0 reserved.
- **Estimate.** Prompt mean 7,557 bytes (p95 9,068, max 9,175). Expected $0.17 with 20% margin; the runner's worst-case reservation is $0.48, which fits the cap. This is 2.1% of the $8 budget. Rerun gives identical output.
- **Capacity (CR-06 primary, original as sensitivity).** Uncapped and first-six views on the 20 DEV binders. The capped view reproduces the committed DEV funnel (CR-06: 15.2 and 12 usable cells per binder). TEST needs about 31 and 33 generation attempts per industry for 30 binders with at least 6 cells. Under the first-six rule, TRAIN needs about 68 and 91 attempts per industry for 1,000 cells each. Note: `case_builder_r2.cases_from_match` raises on some uncapped SOLVED_MATCH packs outside the first-six selection. Capacity therefore uses the solver and `audit.classify` directly. This does not affect run 2, where every selected pack built its cases.
- **Tests.** Spike suite 180 passed, 0 failed. `test_part_e.py` needed only the local public packs. The CR-07 count test expected 27/54 before the C2 build appended 20 C2 seeds, and now expects 37/74. The run-1 capacity test is retired and replaced by a check that the capped CR-06 yield equals the DEV funnel.

GATE R2 PASSED, 25 Nov 2026. Paid calls still require Dat's written GO line below and `--paid-go`; the smoke test and pilot run in Dat's shell with Dat's key, by Dat or an executor following `trial/Q5_PILOT_RUN_PROMPT.md`.

Dat's GO for the Q5 pilot, 25 Nov 2026: run `build/spike/trial/TRIAL_CONFIG.json` (runner cap $3.00; expected $0.17, worst case $0.48) with a dedicated OpenRouter key limited to $5, following `build/spike/trial/Q5_PILOT_RUN_PROMPT.md`. Written by Claude on Dat's instruction.

## R2 amendment, 25 Nov 2026 (Q5 config change before any pilot result)

- **Change.**
  - Preparer B `z-ai/glm-5.3-flash` is replaced by `mistralai/ministral-8b-2512` (provider `mistral`, $0.165/$0.165).
  - Preparer A keeps its model but is pinned to `together` instead of `deepseek`, with `max_price` $0.30/$1.20.
  - Live calls go through the Cloud Shell proxy, and the out-dir is `spike_out/part_e/pilot_q5b`.
  - Reasons: `DEVIATIONS.md` D-41. Final config SHA-256 `45ec766e…`.
- **Checks.**
  - `_config(live=False)` and `_config(live=True)` accept the new config (dummy key, no network).
  - Fake run: 200/200 with a separate ledger (`spike_out/part_e/fake_q5c/`, local), 0 pending, $0.
  - Estimate rerun: $0.1625 expected with 20 % margin, $0.4817 worst case; fits the $3.00 cap.
  - Tests: `test_part_e.py` and `test_part_e_q4.py`, 28 passed.
  - Model check through the proxy, outside the ledger: both preparers passed with 0 reasoning tokens. Together billed at $0.30/$1.20 ($0.0000057); Mistral cost $0.0000018.
- **Unchanged.** `PREPARER_PROMPT.md`, the runner, the scorer, the public packs, the capacity numbers and preparer A's model.

R2 amendment accepted, 25 Nov 2026 (Claude's review, Dat's decision).

Dat's GO for the Q5 pilot (amended), 25 Nov 2026: run `build/spike/trial/TRIAL_CONFIG.json` SHA-256 `45ec766e…` (runner cap $3.00; expected $0.16, worst case $0.48) with the dedicated OpenRouter key limited to $5, through the Cloud Shell proxy, in out-dir `spike_out/part_e/pilot_q5b`, following `build/spike/trial/Q5_PILOT_RUN_PROMPT.md`. This replaces the GO line above. Written by Claude on Dat's instruction.
