# Gate R1 and R2 review of 22 Nov, explained

**For:** Pai, and any AI agent Pai asks to do this work.
**Reviewer:** Dat.
**Reviewed commit:** `e97f192` on `spike/p-gen-1-r2`.
**Formal ruling:** `build/spike/GATES.md`, section "Dat's reply, 22 Nov 2026". That section is the checklist. This file explains why each item is there.
**Spec:** `build/spike/DECISIONS_IN_FORCE.md`. An agent must read it in full, verbatim, before starting (§0, rule 1). Erratum E-2 (§9) adds the held-out script to the scope of R1.

**Decision (Dat, 22 Nov):** Pai fixes R1-1 to R1-7 and R2-1 to R2-3, then re-requests gate R1. Nothing changes in the split of work.

---

## 1. Evidence first: what was checked, and what holds

Everything below was re-run on Dat's machine from a clean copy of `e97f192`, at $0. None of Pai's files were changed.

| Check | Result |
|---|---|
| Re-run `python -m d4s2.case_dev_r2` | All 6 report files and all 39 shard hashes in `dev_case_receipts.csv` are byte-identical to the committed ones |
| Recompute the Q3 trial selection (read-only) | Same audit-source hash, same 100 items, same pack hashes, same `public_packs_sha256`; 5 strata × 20; no gold or role key in any payload |
| `TRIAL_MANIFEST_A1_FALLBACK.json` | Byte-identical to the tag's blob |
| Frozen v1.5/v2 checker files and the solver | Byte-identical to the tag |
| `src/d4` | Byte-identical to `199f7e6` |
| Hashes listed in `PART_D_LOCK.md` | Taken over the committed (LF) bytes; they verify |
| Offline tests (case builder, v2.1, Q4, solver, scorer) | 61 passed |

**What this means:** the DEV assay, its numbers and Q3 are correct and reproducible on a second machine. **None of that has to be redone.** The DEV assay does not need to be re-run.

---

## 2. Why some of it still has to be reworked

Run 1 had to be thrown away because of four root causes (`DECISIONS_IN_FORCE.md` §2):
1. The spec was summarized, and requirements were lost.
2. Decisions did not reach the working branch.
3. **A once-only step ran without anyone reviewing it first.**
4. **The same author wrote the checker and the test cases for it.**

The R1 findings are about causes 3 and 4 coming back in a new form. The R2 findings are about runner behaviour that could burn the one paid pilot run. Each fix is cheap now and very expensive after the held-out run or the pilot, because neither can be repeated:
- held-out seeds 7,100,230–259 are used once;
- the pilot has one budget.

---

## 3. Gate R1: not passed. What to fix, and why

### R1-1 · BLOCKER · Write the held-out script now and rehearse it on DEV

**Evidence.**
- No held-out run-2 script exists on the branch.
- `PART_D_LOCK.md` says the held-out execution code is committed *after* R1.

**Why it matters.**
- Under the current lock, the code that runs the once-only step would be written after the review and then run once without being reviewed. That is root cause 3 exactly.
- In run 1, `checker_assay.heldout_cases` aborted on a masking violation, wrote held-out binders into the DEV folder and logged only failures. Nobody could check any of that before the run.

**What to do.**
- Write the script before re-requesting R1. The full list is in `GATES.md`, R1-1 a–f:
  - accept only seeds 230–259;
  - log every generation attempt durably;
  - never abort on one pack;
  - write outputs outside `spike_out/dev/`;
  - refuse to run without the freeze file and the R1 pass;
  - build tables with the same functions as DEV.
- Add a `--rehearsal-dev` mode that runs the same pipeline on the 20 DEV binders.

**How you know it is right.** The rehearsal reproduces the committed `pack_funnel.csv`, `checker_table.csv` and `checker_table_by_family.csv` byte for byte, plus the same 3,707 case IDs and records. If it does, the held-out run is the same pipeline on new seeds, and only that.

**Good news.** Every function the script needs already exists on the branch: `gen_keep.run_synthetic_binder_keep`, `packs.BinderContext`, `packs.build_one`, `pack_checks.verify_pack`, `selection.select` and `case_builder_r2.audited_cases`. The work is to connect them, not to write new logic.

### R1-2 · MAJOR · `sibling_account` is not independent evidence (lock text only)

**Evidence.**
- The decoy adds a `header_fields` "Account" entry plus `account_label`.
- That is exactly the interface that session A's `CHECKER_V21_Q2_REPORT.md` describes as "the explicit extension for a future case builder".
- `CASE_BUILDER_PROVENANCE.md` records that session B read that report and traced which keys the checkers read.
- Real FAB packs display no account label.
- It is the only decoy that separates v2.1 from v2. It produces all of v1.5's and v2's VALUE false accepts (107/642) and all of v2's 117 COMPUTED false accepts.

**Why it matters.** This decoy is where "v2.1 makes no false accepts" comes from. Session B built it to fit the format session A published, so it shows that v2.1 matches its own interface. It is not an independent test (root cause 4 in a softer form).

**What to do.**
- Keep the decoy, but call it an interface-conformance check.
- Leave it out of headline rows, and show the aggregates with and without it.
- Add one line to the provenance file: "code-blind, behaviour-informed".
- No new AI session is needed.

### R1-3 · MAJOR · One "not supported" rule for every checker (lock text only)

**Evidence.**
- v2.1 sends every `total` task to the formula check, so it rejects all 48 isolated-operand VALUE claims under ARITHMETIC. That is the whole v2.1 false-reject count.
- v2 rejects all 48 ARITHMETIC formulas.
- v1.5 has no COMPUTED support at all.
- The lock calls only the v1.5 limit "not supported".

**Why it matters.** The same kind of limit is reported as an error for two checkers and excluded for the third. That makes the comparison unfair, and a reader would take v2.1's 48 design rejections as real errors.

**What to do.**
- Pre-register one rule: v1.5 × COMPUTED, v2 × ARITHMETIC × COMPUTED and v2.1 × VALUE × ARITHMETIC are shown as "not supported" in headline rows, with the raw decisions kept in the family table.
- Change "ten counterexamples" to "up to ten, or 'none observed'".

### R1-4 · MAJOR · The primary table is checker × case type (lock text only)

**Evidence.** Every DEV cell is 0% or 100%, because the checkers are deterministic rules.

**Why it matters.**
- An aggregate rate such as "v1 accepts 50% of false claims" only reflects how many decoys of each type the builder made.
- Change the mix and the rate changes, while the checker stays the same.

**What to do.**
- Make the checker × case-type matrix the primary result, and label the aggregate rates as mix-dependent.
- State what each decoy tests. `wrong_account` and `wrong_period` change the claim, not the evidence, so they test whether the claim agrees with the task, not citation binding.

### R1-5 to R1-7 · MINOR

- **R1-5, seed order.**
  - Problem: the current wording can be read two ways.
  - Fix: write it as one counter that starts at 7,100,230. Generate manufacturing until 5 succeed, then staffing from the next unused seed. Every attempt uses up its seed, and the run stops past 7,100,259. This is how run 1 actually used 200–211.
- **R1-6, freeze bytes.**
  - Problem: Pai's checkout converts files to CRLF (session A found 38 of 39 `src/d4` files in CRLF on disk), so hashes taken from disk will not match on another machine.
  - Fix: hash the committed LF bytes, and add the new frozen files to `.gitattributes` with `-text` in the freeze commit.
- **R1-7, AI trailer.**
  - Problem: the 7 commits have no `Co-Authored-By` line, although the files say AI helped (rule B1).
  - Fix: add the trailer from now on. Do not rewrite history.

**Accepted as is:** the DEV assay and its numbers; the lock structure, case types and cell counts; the D-36 handling; the handwritten-case slot; the session-B provenance record (with the R1-2 line added).

---

## 4. Gate R2, Pai's part: accepted, with 3 runner fixes

Q3 is accepted. These parts of Q4 are correct:
- reserving in the ledger and fsyncing before each call;
- the cumulative cap;
- resume;
- never repeating an uncertain call;
- strict scoring with five outcomes.

The three fixes below protect the single paid pilot.

### R2-1 · There is no safe way to run the 2-call smoke test

**Evidence.**
- The runner has no call limit.
- A new run skips every pair that has a live reservation from another run (`part_e_runner.py` L261–266).

**Why it matters.** A smoke test done with a tiny cap and then a fresh run would leave the smoke pairs blocked forever.

**Fix.**
- Add `--max-new-calls N`, so the smoke calls are simply the first 2 calls of the pilot and a plain resume continues it.
- Test: run with N = 2, then resume. Expect 200 results and no pair called twice.

### R2-2 · One configuration mistake would use up all 200 pairs

**Evidence.** Every HTTP error is retried once, immediately, and then recorded as an INVALID result.

**Why it matters.**
- A wrong model id or an unfunded key (400/401/402/403/404) would mark all 200 pairs as done and INVALID at $0.
- The cross-run skip would then stop any later run from calling them.

**Fix.**
- On 400/401/402/403/404: stop the run, record the error, write no result, and treat the pair as not called.
- Retry only 408, 429 and 5xx, after a fixed wait.
- Add tests for both paths.

### R2-3 · Two tests write into the real pilot ledger

**Evidence.** `test_fake_run_makes_no_live_call_and_scores_all_items` and `test_live_reservation_cap_stops_before_transport` call `run(ROOT, ...)` without `ledger_path`, so they write to `spike_out/part_e/ledger.jsonl`.

**Why it matters.**
- Each suite run adds 400 fake events to the file the paid pilot reads.
- A regression in the cap logic could leave a live reservation there and silently block a pilot pair.

**Fix.** Use a `tmp_path` ledger in every test, and make the runner refuse fake mode on the default ledger.

---

## 5. Order of work and how to re-request

1. Do R2-1 to R2-3 first: they are small, and Dat's pilot is waiting on them.
2. Then R1-1 (script and rehearsal) and R1-2 to R1-7 (lock text, provenance line, `.gitattributes`).
3. Commit with the `Co-Authored-By` trailer, then add the new commit hash and the evidence paths to `GATES.md`, including the rehearsal receipt (counts and hashes only).
4. Tell Dat, who replies within 24 hours.
5. Generate no held-out seed and do not freeze until `GATES.md` records that gate R1 has passed.

**Note for agents:** do not write any line in `GATES.md` that begins with the gate pass words. The runner and the held-out guard treat such a line as permission to run. Only the gate reviewer writes it, and only after a full pass.
