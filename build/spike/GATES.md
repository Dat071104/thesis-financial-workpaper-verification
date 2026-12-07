# Review gates R1–R4 (P-GEN-1 run 2)

To request a gate, append a block: date, gate, requester, commit hash, evidence paths. Claude replies here within 24 h with `GATE Rn PASSED` or `GATE Rn NOT PASSED` and the reasons. No step behind a gate starts before `PASSED`. See `DECISIONS_IN_FORCE.md` §7.

| Gate | Before | Status |
|---|---|---|
| R1 | Part D freeze + held-out run 2 | PASSED, 25 Nov (script `00c3825`, rehearsal byte-identical) |
| R2 | Paid pilot | PASSED, 25 Nov (Q5 `96490ae`). Paid calls still need Dat's GO line and `--paid-go` |
| R3 | Release of the C2 packet | PASSED, 24 Nov (zip `d00255f2…`) |
| R4 | Close of Step 3 | PASSED, 7 Dec (fresh-session review of `12a3429`, after Codex prompt 43). Both repositories pushed 7 Dec (`b325a23`, `0f0ce37`): **Step 3 closed**. Conditions still open are listed in "R4 reply, 7 Dec 2026" |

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

## C2 hand-in and lock, 7 Dec 2026

Run by Claude on Dat's instruction, with `python -m d4s2.c2_audit handin` and `lock`. Hashes only; no label is quoted here.

C2 SV1 hand-in: label sha256 `aaefd34dffc112a362610dab26d0747ed4baf356575505647e35250ad31af831`, receipt sha256 `a82e28c07f798c73aba6c4010ecba7120b680c3d5b0cf22b91ced57336c1adbd`, 2026-12-07T07:29:34Z
C2 SV2 hand-in: label sha256 `77fca9991252f7bc981956aafe1ccd50c170e47e29227bacbe1741f6829baab0`, receipt sha256 `1727768c76de40b359d98fbd729db9df8f838960b1a634fc24f3a8fbf813b030`, 2026-12-07T07:29:37Z

- **The binding order was not followed (D-42).**
  - No SV1 line was pushed before Pai sent her file.
  - Both files reached Dat's machine together, in `Submit/` of the main checkout, before either was handed in. The file times there are 2026-12-06 11:25:10Z (SV1) and 11:25:56Z (SV2), 46 seconds apart. They show when the files were saved into that folder, not when labelling ended.
  - The two hand-ins above are therefore 3 seconds apart and add no evidence of order. Independence rests on the two labelers' written statements (D-42).
- **Lock.** `build/spike/c2_lock/C2_LOCK_RECEIPT.json` sha256 `8015bc901544f36274aad63c41be616c9131d5da6597bf1a93a3a126309f0325`, locked 2026-12-07T07:29:38Z. Worksheet `build/spike/c2_lock/C2_DISAGREEMENTS.csv` sha256 `7f8d6233d1a11aa38bb19e06ab223e34df5cbd150d310fd73d16e70ce02c36eb`; locked projection `cb26c05f…`. The lock receipt's SV1 sha256 equals the SV1 line above.
- **Agreement before reconciliation.**
  - Status: both labelers ANSWERED all 150 items. Status agreement is 150/150; AC1 and PABAK are 1.000. Cohen's κ is undefined, because neither labeler used UNSURE.
  - Answers: identical strings on 116/150 (0.773).
  - Of the 34 differing answers, 30 parse to the same number under the scorer's own normalisation, so they differ in format only (`_normalise_decimal`; computed from the two label columns, no key). Four differ in value: items 92, 102, 111 and 119.
  - Records used: identical sets on 144/150.
- **Checks by Claude.** Before the lock, Claude saw only the header line of the SV1 file and the format-check output. The C2 key was not opened. Copies of both label files are kept, git-ignored, in `_handoff/C2_LABELS_LOCKED/`.
- **Next:** wave b (reconciliation, `C2_PLAN.md` §7.2) of the 34 rows by Dat and Pai together; then `reconcile` → `score` → `C2_REPORT.md`.

## C2 reconciliation and scoring, 7 Dec 2026

Wave b by Dat and Pai together; scripts run by Claude on Dat's instruction. Claude did not decide or edit any row.

- **D-42 statements.** Both are written: Dat in `DEVIATIONS.md` D-42, Pai in `CONFIRMATIONS_PAI.md` (7 Dec 2026).
- **Decisions.** The 34 `needs_discussion = yes` rows were decided in `c2_lock/C2_RECONCILE.html` (a display page that reads `c2_packet/ITEMS.html` and `c2_lock/C2_RECONCILE_34.csv`; no key).
  - All 34 are `ANSWERED`: 30 format-only rows take one written form of the same number; the 4 value rows (items 92, 102, 111, 119) cite the deciding records.
  - Download `c2_lock/C2_RECONCILE_34_FILLED.csv` sha256 `fa9351f113061e319045119f6de7e41acaaa43f304bc98a4274f32ad1108bd1e`.
- **Merge.** `c2_reconcile_helper.py merge` checks that every column except `final_status`, `final_answer` and `reason` equals the locked helper (tested to refuse an edited answer). Output `c2_lock/C2_RECONCILE_INPUT.csv`.
- **Reconcile.** `c2_audit reconcile` accepted the worksheet against the lock projection: 150 items, `c2_lock/C2_RECONCILED.csv` sha256 `f631d52fe0507e7412cbbe39f1deea2e5d6019d35ad9aa0f267bc3f086f33842`.
- **Score.** `c2_audit score` opened the sealed key itself (no person or AI read it). `C2_REPORT.md` sha256 at generation `a592d12d7fbb68909764c9dddb4609b2aff16ffa531fe2766c93fcbeb7e27a8c`; the D-42 note was appended afterwards.
- **Result.** Every stratum S1–S5: **30/30 confirmed, PASS** (exact 95% interval 0.884–1.000), with 0 wrong answers, 0 UNSURE and 0 UNRESOLVED. The pass rule is ≥ 27/30 per stratum.
- **Agreement before reconciliation** (descriptive): status 1.000, AC1 1.000, PABAK 1.000, κ n/a, answers 0.773.

## R4 request, 7 Dec 2026 (close of Step 3)

- Date: 7 Dec 2026
- Gate: R4 (close of Step 3)
- Requester: Dat. Evidence prepared by Claude on Dat's instruction; the C2 and 38b decisions are Dat's and Pai's.
- Commit hash: evidence commit `1e893dd` on `spike/p-gen-1-r2` (local commit on the owner's instruction, 7 Dec; not pushed yet). This line was added by the next commit, which also regenerates `MANIFEST_SPIKE.sha256`. The reviewer runs `python -m d4s2.rebuild_spike manifest-check` on the branch head.
- Reviewer: because this Claude session produced much of the evidence, the R4 review should be done in a fresh Claude session, followed by the Codex cross-check (`DECISIONS_IN_FORCE.md` §6).
- Evidence paths (all under `build/spike/` unless stated):
  - Final report: `SPIKE_P_GEN_1_REPORT.md` (run 2; run 1 superseded, on tag `spike-p-gen-1-run1`).
  - Part D: `CHECKER_PART_D_REPORT_R2.md`, `part_d_heldout_r2/`, `PART_D_LOCK.md`, `CHECKER_FREEZE_R2.json` (R1 passed 25 Nov).
  - Pilot: `trial/PILOT_RESULT.md`, `trial/PILOT_SCORE.json` (R2 passed 25 Nov). Claude's recheck, 7 Dec: rescoring `spike_out/part_e/pilot_q5b/responses.jsonl` gives a byte-identical score JSON; the forecast table (36.00 / 139.05 / mean 87.525) and the ledger spend ($0.09422022, ledger sha256 `66621e53…`) recompute exactly.
  - C2: `C2_REPORT.md`, `c2_lock/` (lock, reconciliation, merge input), the "C2 hand-in and lock" and "C2 reconciliation and scoring" blocks above; D-42 with both statements.
  - W6: `W6_REPRO_COMPARISON.json` (1,183 hashes equal), `W6_REPLAY_LOG_2026-12-07.txt`, `W6_STATIC_VERIFY.json`, `PYTEST_FULL_2026-12-07.txt` (320 passed, 0 skipped), `PYTEST_SPIKE_2026-12-07.txt`, `ENV_W6_FULLSUITE_2026-12-07.txt`, `MANIFEST_SPIKE.sha256`.
  - Records: `DEVIATIONS.md` D-32 to D-42, `CONFIRMATIONS_PAI.md`, `ACCESS_LOG.csv` (to 7 Dec), `STEP3_CHECKLIST.md`.
- Code changed in this round: `src/d4s2/rebuild_spike.py` (run-2 replay, verify and manifest). No file in `CHECKER_FREEZE_R2.json` or `src/d4/` changed (`W6_STATIC_VERIFY.json`).
- Items not closed by this request, listed for the reviewer:
  - commit and push (owner);
  - Dat sends the Part D zip to Pai and keeps an off-machine copy;
  - Dat saves the supervisor's 22 Nov message (E-3 step 6);
  - the Step 3 report prose, written by Dat and Pai.

## Local-only records and zips, 7 Dec 2026

- **C2 answer-bearing tables stay local.** `c2_lock/C2_DISAGREEMENTS.csv`, `C2_RECONCILE_34.csv`, `C2_RECONCILE_34_FILLED.csv`, `C2_RECONCILE_INPUT.csv` and `C2_RECONCILED.csv` hold both labelers' answers and the reconciled answers. All 150 reconciled answers equal the sealed key (30/30 in every stratum), so committing them would publish the key. `C2_PLAN.md` keeps the key out of git, and D-32 shows the cost of answers in history. These files are git-ignored (`build/spike/c2_lock/*.csv`) and left out of `MANIFEST_SPIKE.sha256`. Their sha256 values are in the C2 blocks above.
  - Zip: `_handoff/C2_LOCK_LOCAL_2026-12-07.zip` (5 files) sha256 `d7fc8853bcdd6dfb4c7a772c11dd1ab3d37a43d445b13bb010ff351466235778`.
  - Committed from `c2_lock/`: `C2_LOCK_RECEIPT.json` (hashes and agreement only), `C2_RECONCILE.html` (display page, no data) and `c2_reconcile_helper.py`.
- **Pilot raw data** (`08` plan §7.1b): `_handoff/PILOT_Q5B_RAW_2026-12-07.zip` (21 files: `pilot_q5b/`, `pilot_q5/`, `ledger.jsonl`, `public_packs.jsonl`, `Q5_KEY_BEFORE.json`, `Q5B_*`, `SMOKE_Q5B.*`) sha256 `2317c402a7478e3899405f8c60222abb1bba9f08f273c7b116677e4e00c36183`. A scan found no full-length API key in these files.
- **Owner:** keep a copy of both zips, and of `_handoff/PART_D_HELDOUT_R2_2026-11-25.zip`, off this machine.

## Codex cross-check of the Step 3 close, 7 Dec 2026 (prompt 43)

- Report: main repository `evidence/CROSSCHECK_STEP3_CLOSE_2026-12-07/REPORT.md` (Codex, 7 Dec 16:44 +07, on head `3bb02aa`). **Part A (Step 3 close): PASS WITH ISSUES, no BLOCKER.** Reproduced independently:
  - the manifest (536 files);
  - `verify` (byte-identical receipt);
  - C2 merge, reconcile and score (`f631d52f…`, `a592d12d…`, 30/30 in all five strata), including the locked-column refusal;
  - the pilot rescoring, the forecast and the ledger spend;
  - both local zip hashes.
- **Disposition (Claude, 7 Dec):**
  - **A1 (MAJOR), D-42 order not evidenced:** already recorded; it cannot be repaired after the fact. Both statements are on file, and the result does not depend on agreement (`C2_PLAN.md` §6). No change.
  - **A2a (MINOR), report said "not committed":** fixed.
  - **A2b (MAJOR), report over-claimed that W6 re-verified every run-1 row:** fixed. The report now says which run-1 rows rest on run-1 records only.
  - **A3 (MINOR), one extra LF before the D-42 heading:** the generated bytes and hash match. No change.
  - **A4a–d (MINOR):** fixed. Freeze receipt `9b83d06` vs code `fc6286d`; dry-run evidence in `GATES.md`; estimate $0.1625 and $0.4817; `CONFIRMATIONS_PAI.md` dates.
  - **A5 (MINOR), manifest and verify scope:** stated in the report's W6 manifest row. LF normalisation and the `_handoff/` exclusion are by design (answer-bearing and binary local files). No code change before R4.
  - **A6 (MINOR), key counter vs ledger:** open, Dat's task (`PLAN_ROADMAP_OFFICIAL.md` §2.4 A3).
- Tests were not re-run by Codex: the logged results stand (R).
- **Part B (5 Dec roadmap revision): PASS WITH ISSUES.** It concerns the plan documents in the main repository, not R4 evidence. It is to be fixed before Dat and Pai accept the revision and before PREREG-G.

## R4 reply, 7 Dec 2026

Reviewer: a fresh Claude session (prompt 44) that prepared none of the evidence. Reviewed head: `12a3429` on `spike/p-gen-1-r2` (after `1e893dd` and `3bb02aa`).

During this review:
- no model or API call was made, and no `.env` or key was read;
- nothing in `private/`, `_sealed/` or `c2_lock/*.csv` was opened;
- no held-out run, `handin`, `lock`, `finalize`, `score`, pilot runner or replay was run.

This session made no network, generation or paid call, so it adds no `ACCESS_LOG.csv` row.

### Checks run

1. **Repository state.** The worktree is clean at `12a3429`, three commits ahead of the local tracking ref, not pushed. No spike commit (`9b83d06`, `45c5176`, `1e893dd`, `12a3429`) is in `main` (Q8).
2. **`manifest-check`** on the head: 536 files verified, exit 0.
3. **`verify --repo-root <scratch>`.** The scratch tree outside the worktree held the tracked files and `_handoff/PART_D_HELDOUT_R2_2026-11-25.zip`, copied byte for byte.
   - Result: PASS. It verified 39 `src/d4` files, 37 frozen run-2 files and 12 held-out outputs, and the zip matched.
   - The receipt is byte-identical to the committed `W6_STATIC_VERIFY.json` (sha256 `af48dcb3…`).
   - The worktree was still clean afterwards.
4. **Index and history.**
   - `git ls-files build/spike/c2_lock` lists exactly `C2_LOCK_RECEIPT.json`, `C2_RECONCILE.html` and `c2_reconcile_helper.py`.
   - `git log --all --name-only` gives 927 distinct paths. None is a `c2_lock/*.csv`, `private/` or `.env` path.
   - The only key-named path is `build/spike/C2_KEY.sha256`, which holds one 64-hex digest (the seal).
   - `.gitignore` covers `build/spike/c2_lock/*.csv`, `/private/` and `**/.env*`.
5. **Source and freeze.**
   - `git diff 199f7e6 HEAD -- src/d4` is empty.
   - The commit order on 25 Nov is R1 gate `fc6286d` (10:00:35), then the freeze receipt `9b83d06` (10:00:50), then the held-out run `45c5176` (10:05:50). `9b83d06` is an ancestor of `45c5176`.
6. **Final report audit table.** I checked eleven rows against their linked files myself. Row numbers are lines of `SPIKE_P_GEN_1_REPORT.md`. All match.
   - **24.** `COVERAGE.md` kept cells: COPY 60 + 60 = 120, AGGREGATE 57 + 60 = 117, ARITHMETIC 60 + 60 = 120 (357 in all).
   - **25.** `PACK_FUNNEL_DEV.md` "all" row: 357 kept, 237 built, 120 `BUILDER_UNMAPPED`. CR-06: 357/357 built.
   - **28.** `C2_REPORT.md`: S1–S5 each 30/30 PASS, interval [0.884, 1.000], with 0 wrong, 0 UNSURE and 0 UNRESOLVED.
   - **30.** The LF sha256 of `PART_D_LOCK.md` is `33a189f1…`. It equals `lock_sha256` in `CHECKER_FREEZE_R2.json` and in `part_d_heldout_r2/RUN_RECEIPT.json`.
   - **31.** `PART_D_R2_REHEARSAL_RECEIPT.json`:
     - `passed: true`;
     - 3 tables byte-identical;
     - 3,707 cases and 14,828 decisions;
     - 477/477 payloads.

     `part_d_dev_r2/dev_case_receipts.csv` has 39 rows.
   - **32.** `RUN_RECEIPT.json`: seeds 7,100,230–241 from 12 generation attempts, 10 binders, 1,780 cases, 12 output files, freeze code `fc6286d`.
   - **34.** `CAPACITY_CR06.md` generation success: 41/42 manufacturing, 41/44 staffing.
   - **35.** `CAPACITY_CR06.md`, Study 2 rule:
     - usable per binder 15.2 and 12;
     - TEST attempts 31 and 33;
     - TRAIN attempts 68 and 91.
   - **37.** Pilot:
     - `trial/PILOT_SCORE.json`: mode live; 200 calls planned, completed and in the denominator; 0 pending; 21 usable wrong drafts.
     - `trial/PILOT_RESULT.md`: run `845bb1bc…`; spend $0.09422022.
     - Forecast: preparer A 36.00, preparer B 139.05 (= 59.85 + 43.20 + 36.00), mean 87.525.
   - **38.** `W6_REPRO_COMPARISON.json`: status PASS, 2 runs, 1,183 artifacts. Both run manifests are `6e1e387c…`.
   - **39.** The pytest log tails read 320 passed (675.88 s) and 180 passed (390.07 s), both with exit 0. Both logs are UTF-8.
7. **Original checklist (`DECISIONS_IN_FORCE.md` §6).** Its boxes were not ticked in place after 25 Nov, when `STEP3_CHECKLIST.md` became the single tracker. I mapped each unticked item to its evidence, or to the open list below:
   - **Q1:** `case_builder_r2.py`, R1, the held-out run, the zip hash and `CHECKER_PART_D_REPORT_R2.md`.
   - **Q5:** the config, the estimate, the capacity tables, R2, the GO line and `PILOT_RESULT.md`.
   - **Q6:**
     - `C2_PLAN.md` and the packet;
     - the tests `test_private_files_are_not_tracked` and `test_rebuild_no_old_audit.py`;
     - no `minutes` column in `LABELS_C2_TEMPLATE.csv` or `GRADER.html`;
     - R3, the lock and the reconciliation;
     - the PRIMARY/CR06_ONLY split in `C2_REPORT.md`.
   - **Q7:**
     - D-32 to D-42;
     - `CONFIRMATIONS_PAI.md`, created in `41740d9` on 25 Nov;
     - `ACCESS_LOG.csv` to 7 Dec;
     - the LF manifest;
     - UTF-8 logs.
   - **Q8/Q10:** no spike commit in `main`; the cross-check is committed in `40e2b74`.
   - **Q11:** W6, both suites, `src/d4` and the final report.

   Conditions 1–4 of §1 ("Step 3 is done when") hold. Condition 5 is this review.

### Codex Part A findings: verdicts

- **A1 (MAJOR), D-42: disposition accepted.** A recorded deviation with both dated statements is enough for C2 and for G-a.
  - The pass rule (`C2_PLAN.md` §6, fixed before any label existed) compares the reconciled answers with the sealed key. Agreement is descriptive only. The hand-in order therefore cannot change any stratum's result.
  - Take the worst case, in which one labeler saw the other's file. Then "two independent people" becomes "at least one person". Every confirmed answer was still produced by people working from the released packet, without the key:
    - no key or lock CSV appears in the history (check 4);
    - the key is opened only inside `c2_audit score`.
    So 150/150 stands either way.
  - The data before reconciliation fit independent entry:
    - 34 answer strings differ, 30 in format only and 4 in value;
    - the sets of records used differ on 6/150.
    This is circumstantial support only.
  - "Without AI" was always a statement. The intended order would not have shown it either.
  - **What is lost:** the agreement figures cannot be cited as evidence of two independent labelings. Wherever C2 agreement is cited (PREREG-G, thesis), D-42 must be cited next to it, as `C2_REPORT.md` and the final report already do.
  - All five strata passed, so none needs the admission decision that `C2_PLAN.md` §6 leaves to R4. All five may enter PREREG-G (PC-10).
- **A2a (MINOR): fixed.** Report row 42 now says "committed locally, not pushed". I verified this in the diff `3bb02aa..12a3429`.
- **A2b (MAJOR): fixed.** The audit preface now says which run-1 rows rest on run-1 records only; the preface change is in the diff. Rows 20, 21, 23 and 29 already read "Run 1, unchanged".
- **A3 (MINOR): no change, accepted.** One extra LF sits between the generated bytes and the appended D-42 note. The note states the generation hash, and Codex reproduced it. Editing `C2_REPORT.md` now would only move a reported hash.
- **A4a–d (MINOR): fixed.** I verified each in the diff:
  - report row 31 names both `fc6286d` and `9b83d06`;
  - row 36 cites the R2 blocks of `GATES.md`;
  - the checklist gives $0.1625 and $0.4817;
  - the `CONFIRMATIONS_PAI.md` line gives "created 25 Nov" and its dated entries. The creation date is confirmed by `41740d9`.
- **A5 (MINOR): scope accepted for R4.**
  - *LF normalisation.* Of the 23 non-UTF-8 files in the manifest, none both lacks a NUL byte and contains CRLF. The heuristic therefore cannot alter any binary now listed.
  - *`_handoff/` exclusion.* All three zips have their hashes in git (`PART_D_HELDOUT_R2_ZIP.sha256` and "Local-only records" above). For tracked files, git itself is the primary integrity record.
  - *`verify` without the zip.* The receipt then reads "not on this machine", which is visible, not silent. The committed receipt and today's rerun both read "matched".
  - The scope is now stated in report row 41.
  - Optional later, not needed for R4: a strict flag that makes `verify` fail when the zip is missing.
- **A6 (MINOR): open; does not block R4.** The key counter is below the ledger ($0.0749 vs $0.0942). Using the higher ledger figure for budget is therefore the conservative choice. Both figures are far below the $3.00 cap and the $8 tranche. Dat closes this before R5.
- **Codex Part B** does not change R4. B3b and B7 concern PC-10's effect on a failing stratum, and all five strata passed.

### Order of the reviews

Codex ran first, on `3bb02aa`. The evidence session then applied fixes (`12a3429`), and this review followed. The order does not change this gate's outcome.
- **Both independence properties hold:**
  - this reviewer prepared none of the evidence;
  - Codex reproduced the numbers without any Claude session.
- **Only text changed after Codex's head.** `3bb02aa..12a3429` touches four files: `GATES.md`, the manifest, the report and the checklist. It touches no code, data or receipt. I checked each change (A2a, A2b, A4).
- **What is lost:** Codex has not seen `12a3429` or this review. Because only text changed, a second Codex pass is not needed.
- **Anchoring:** I re-ran the core checks myself (checks 2–6) rather than relying on Codex's logs.
- **For R5 (PREREG-G freeze, a once-only step):** keep the intended order, Claude review first, then Codex.

### Open items: none blocks R4

1. **Push of both repositories: does not block.** `DECISIONS_IN_FORCE.md` §6 puts the push after R4 ("R4 → push → Step 3 closed"). The history is clean (check 4), so the push publishes no answer-bearing path. Step 3 is closed once the push is done.
2. **Off-machine copies of the three `_handoff` zips, and the Part D zip to Pai: do not block.** R4 needs the evidence to exist and be checkable. It exists, and two reviewers checked it. The copies guard against losing a machine, which is what happened in run 1. The C2 lock zip contains answers equal to the sealed key, so it goes to private storage only.
3. **The supervisor's 22 Nov message (E-3 step 6): does not block.** It records the basis of a decision already in force (E-3). It is not Step 3 evidence. It is due before R5, because PREREG-G cites CR-06 as final.
4. **Dat's key-usage re-read (A6): does not block.** The reason is given under A6.
5. **Step 3 report prose by Dat and Pai: does not block.** §6 requires `SPIKE_P_GEN_1_REPORT.md`, which this review covers. The prose is thesis writing (G-d). `PLAN_ROADMAP_OFFICIAL.md` §2.4 A7 places it before R5.
6. **38b Part C: does not block.** It belongs to Study 1, not Step 3 (`DECISIONS_IN_FORCE.md` §3, row 38b). Ruling T0-R40 releases it.

Two notes:
- The standing rule in `STEP3_CHECKLIST.md` §1 (do not touch frozen files; no second `--heldout`) is ongoing. It holds at `12a3429` (check 3).
- The status line of `SPIKE_P_GEN_1_REPORT.md` ("R4 has not passed") and its closing "Open after this report" line are now out of date. This block supersedes them.

GATE R4 PASSED, 7 Dec 2026

Conditions after the pass (owner in brackets):
1. **Push** (Dat). Push `spike/p-gen-1-r2` and `main` with a normal push, never a force-push. Add one line here with the pushed heads. Step 3 is then closed.
2. **Zips** (Dat). Before R5:
   - copy the three `_handoff` zips to private storage off this machine, and re-check their sha256 there;
   - send the Part D zip to Pai;
   - tick `STEP3_CHECKLIST.md` §1 and add one line here.
3. **Supervisor's message** (Dat). Before R5, save the 22 Nov message with the Step 1 supervisor records, then tick §4.
4. **Key usage** (Dat). Before R5 and before the G-c check on 15 Dec, re-read the key usage ($0). Then close or restate the "NOT VERIFIED" line in `trial/PILOT_RESULT.md`, and tick §4.
5. **Report status line** (Dat, or Claude on Dat's instruction). Update the status line and the "Open after" line of `SPIKE_P_GEN_1_REPORT.md`, then regenerate the manifest. Do this in the push commit or the next one.
6. **Step 3 report prose** (Dat and Pai). Write it as `PLAN_ROADMAP_OFFICIAL.md` §2.4 A7 sets out, citing D-42 next to any C2 agreement figure.
7. **PREREG-G draft** (Claude). Carry the D-42 disclosure into the draft, and run R5 in the intended order: Claude review, then the Codex cross-check.

### After R4, 7 Dec 2026

- **Condition 5: done** (Claude, on Dat's instruction). The status line and the "Open after" list of `SPIKE_P_GEN_1_REPORT.md` were updated, and the manifest was regenerated, in the commit "After R4: report status line" that follows `28ba912`. It is a text change only.
- **Push check before pushing** (Claude, read-only). After `git fetch`, both branches are fast-forward: `main` is 5 ahead and 0 behind, and `spike/p-gen-1-r2` is ahead and 0 behind. Of the 83 paths to publish, none is a `.env`, `private/`, `_sealed`, `c2_lock/*.csv` or key path, and none is larger than 5 MB. The C2 logs of the Codex cross-check hold only aggregate figures.
- **Condition 1 (push): done, 7 Dec 2026** (Claude, on Dat's instruction; normal push, fast-forward). Pushed heads: `spike/p-gen-1-r2` at `b325a23`, `main` at `0f0ce37`. **Step 3 is closed.**
- **Condition 2 (zips): copies done; sending to Pai is open** (Claude, on Dat's instruction, 7 Dec).
  - Before upload, the sha256 of each zip in `_handoff/` matched its recorded hash:
    - Part D `fcede254…`;
    - pilot raw `2317c402…`;
    - C2 lock `d7fc8853…`.
  - Destination: one private Google Drive folder of the connected account, `THESIS_STEP3_HANDOFF_BACKUP_2026-12-07`. Its only permission is the owner; it is not shared.
  - The Part D zip is over the 10 MB upload limit, so it was stored as two byte-split parts:
    - `.part0`, 7,000,000 bytes, sha256 `21ecb926…`;
    - `.part1`, 6,145,431 bytes, sha256 `b32c0591…`.

    Their concatenation re-hashed to `fcede254…`. To restore on Windows: `copy /b PART_D_HELDOUT_R2_2026-11-25.zip.part0 + PART_D_HELDOUT_R2_2026-11-25.zip.part1 PART_D_HELDOUT_R2_2026-11-25.zip`, then check the sha256.
  - Drive reports the uploaded sizes equal to the local ones (56,420 and 17,172 bytes, and the two parts). Drive returns no content hash, so the sha256 was not re-read from Drive. Dat re-checks it once after downloading.
  - **Open (Dat):** send Pai the Part D zip.
- **Condition 3 (supervisor's 22 Nov message): open (Dat).** The connected Gmail has no such message between 15 and 30 Nov. It was probably sent through another channel.
- **Condition 3: done, 7 Dec 2026** (Dat). The supervisor answered orally: a team member asked in person, and the supervisor confirmed that the students decide. No written message or screenshot exists. The record is a dated note of the conversation in `DECISIONS_IN_FORCE.md` E-3 step 6, which that step allows. `STEP3_CHECKLIST.md` §4 is ticked.
- **Condition 4 (key usage): done, 7 Dec 2026** (Dat, OpenRouter Activity page, $0). The pilot key `d4 spike` shows $0.094 in total, all on 25 Nov, equal to the ledger spend $0.09422022 at display precision. The "NOT VERIFIED" line in `trial/PILOT_RESULT.md` is restated as counter lag; `STEP3_CHECKLIST.md` §4 is ticked.
- **Condition 2, Part D to Pai (Dat):** Dat uploads the Part D zip to Drive and shares it with Pai. Pai checks the sha256 after download (`PART_D_HELDOUT_R2_ZIP.sha256`).
