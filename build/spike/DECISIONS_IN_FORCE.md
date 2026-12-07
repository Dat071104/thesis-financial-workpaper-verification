# Step 3 closeout: tasks, checklists and decisions in force (P-GEN-1 run 2)

**Date:** 16 Nov 2026.
**Author:** Claude (plan owner), based on the 16 Nov review, Codex's cross-check (`_handoff/SPIKE_CROSSCHECK_2026-11-16.zip`, sha256 `12f63ca2…`) and Dat's decisions.
**Authoritative copy:** `build/spike/DECISIONS_IN_FORCE.md` on branch `spike/p-gen-1-r2`. The copy on `main` (`deliverables/team/STEP3_CLOSEOUT_TASKS_2026-11-16.md`) is for reference only.
**Language:** English (translated from the Vietnamese original of 16 Nov at Dat's request on 17 Nov; the content is unchanged). File names, commands and code are as before.
**Supersedes:** the old `handoff_spike/README_PAI.md` and Pai's prompt 37, for all work from Part D onward.

## 0. Mandatory rules (every person and every AI agent must read these)

1. **Read this whole file before doing anything.** For an AI agent: paste the **entire file verbatim** into the first message, never a summary. Run 1 lost key requirements because the spec was summarized (§2).
2. **Every checklist item must be ticked, with a path to its evidence.** Step 3 is not done while any item is unticked. If an item cannot be done, record the reason in `build/spike/DEVIATIONS.md` and mark it `PARTIAL`. Never tick an item just to move on.
3. **This file overrides all older files** (prompt 37, the old README_PAI, the "Owner conditions" section in DEVIATIONS). In particular: **CR-06 is the primary selection** for all work after Part C (§3, A2).
4. `D:\GRADUATION_THESIS\AGENTS.md` (Groq, key rotation) **does not apply** to this project.
5. **Forbidden:**
   - reading, printing or committing `.env` or any key;
   - opening the answer files in `private/` if you will be a labeler;
   - generating seeds outside the ranges in §4;
   - modifying `src/d4/`;
   - calling a paid API without Dat's written GO;
   - force-pushing or deleting commits.
6. **Review gates R1–R4 (§7) are hard stops.** Proceed only after Claude has written "GATE Rn PASSED" in `build/spike/GATES.md`.

## 1. What Step 3 is for, and when it is done

Step 3 answers two questions:
- Can the FAB generator produce tasks with exact answers, where the displayed evidence is enough to derive the answer?
- Does our checker catch wrong citations?

Studies 2, 2b and 3 depend on these answers. The Study 2 gate on 15 Dec needs:
- (a) a valid spike;
- (b) a forecast of ≥ 40 usable targets, from the paid pilot;
- (c) costs within the first $8 budget tranche.

**Step 3 is done when:**
- Parts D and E have been redone on CR-06.
- Held-out run 2 has been run exactly once, after lock and freeze.
- The pilot has been run and scored.
- The C2 audit has been labeled by two people, locked and reconciled.
- The final report has passed gate R4.

## 2. What happened in run 1 (no blame)

Pai submitted Parts D, E and W6 on 14 Nov (branch `spike/p-gen-1` @ `1576a8c`, tag `spike-p-gen-1-run1`). Claude's review and Codex's independent cross-check agree on the findings below. Pai's machine then failed, so local files (not in git) may have been lost.

**Four root causes, traced in git:**
1. *Summarizing the spec dropped requirements.* Prompt 37 (10 Nov) was condensed into README_PAI (`f4dc246`), then condensed again into Pai's own prompt (`d356a21`). Several requirements were lost along the way.
2. *Decisions never reached the working branch.* The 13 Nov decisions lived only on `main`, while the spike branch still said "the original selection is primary". Part E was done **correctly by the branch's rules**.
3. *No review before a step that can only be done once.* Building DEV → freeze → held-out run took about 10 minutes, in a single agent turn.
4. *The same author wrote the checker and the test set for the checker.*

**Run 1 is kept in the history.** The committed numbers are reported as "run 1, superseded" and are never deleted:

| Checker | Accepts false claims | Rejects true claims |
|---|---|---|
| v1 | 376/594 | 0/158 |
| v1.5 | 0/594 | 49/158 |
| v2 | 0/594 | 0/158 |

**Issues to fix:**

| ID | Severity | Issue | Why it matters | Q |
|---|---|---|---|---|
| P1 | BLOCKER | Pilot and forecast use the original selection instead of CR-06; staffing COPY and ARITHMETIC strata missing; no `PILOT_ESTIMATE.md` | The pilot would measure a population Study 2 does not use | Q3, Q5 |
| P2 | BLOCKER | C2 not resampled; W6 still rebuilds the old audit set, whose answers are readable in git history | The labelers' audit is no longer blind | Q6 |
| P3 | BLOCKER | Runner: cannot resume; cap is per run, not cumulative; reserved spend held only in memory; paid calls logged only after they complete; crashes on `content: null` or missing fields | Money could be spent without a record, or paid twice | Q4 |
| P4 | MAJOR | No `PART_D_LOCK.md` before the held-out run | Analysis not fixed in advance | Q1 |
| P5 | MAJOR | `wrong_column` decoy: v1 never receives the requested field, so to v1 the case looks like a correct one (237/237 DEV pairs) | v1's 63% rate is inflated; without this decoy type it is about 55% | Q1 |
| P6 | MAJOR | 13 AMBIGUOUS packs produce 78 DEV cases; held-out packs were not run through the solver | Breaks the "SOLVED_MATCH only" rule | Q1 |
| P7 | MAJOR | v1.5 is scored as failing on COMPUTED although it does not support that type; no VALUE/COMPUTED or original/CR-06 split tables | Overstates v2's advantage | Q1 |
| P8 | MAJOR | v2 lacks ARITHMETIC; no sibling rule; no 10 counterexamples per checker; no slot for 20 handwritten cases | Missing prompt 37 W4 items; Study 2b needs ARITHMETIC under CR-06 | Q2, Q1 |
| P9 | MINOR | `MANIFEST_SPIKE.sha256` hashes CRLF bytes (260/460 fail on an LF machine); pytest logs in UTF-16 | Cannot be re-verified on another machine | Q7 |
| P10 | MINOR | ACCESS_LOG stops at 12 Nov; AI use for E and W6 not declared; no dated record of Pai's confirmations | Provenance and the AI-use appendix | Q7 |
| P11 | PROCESS | The four root causes above | Would recur in Studies 2 and 3 | Q11 |

**What run 1 got right, and what is reused:**
- `src/d4` was not modified.
- No secrets or answers were committed.
- The freeze was committed before the held-out report.
- Paid mode is guarded (`--live --paid-go`, key read only from an environment variable).
- The W6 replay idea (1,185 identical hashes).

Pai's runner, scorer, capacity and W6 rebuild code is **kept as the starting point** (with attribution) and fixed from there.

## 3. Decisions in force

| # | Decision | Decided by | Date |
|---|---|---|---|
| A2 | CR-06 is the cell-selection rule for Studies 2/2b/3 and is **primary** for Parts D and E. The spike's Phase C label stays NARROW. If the advisor rejects CR-06, use A1 (original selection, COPY + AGGREGATE). *(22 Nov, E-3: CR-06 is final; the A1 fallback is retired.)* | Dat | 13 Nov |
| B1 | Keep git history: no rewriting, no force-push. Whoever does the work commits under their own name; add `Co-Authored-By` when AI helped | Dat | 13 Nov |
| C2 | Resample the 150-item audit from fresh DEV seeds | Dat | 13 Nov |
| 38b | Confirm the Study 1 break, option (a). Not part of Step 3 | Dat | 13 Nov |
| Q0 | New branch `spike/p-gen-1-r2` from `42d81ee`. Old branch kept as is, tagged `spike-p-gen-1-run1`. Nothing deleted | Proposed by Claude, chosen by Dat | 16 Nov |
| Q1 | **Held-out run 2:** new lock, new case builder, new seeds 7,100,230–7,100,259, run once. Run 1 kept as superseded (deviation D-36) | Dat | 16 Nov |
| Q2 | **Checker v2.1** with ARITHMETIC and the sibling rule. Tested in run 2 alongside the frozen v1, v1.5 and v2 | Dat | 16 Nov |
| Q3 | Pilot on CR-06, 5 strata × 20 packs. Keep the original-selection manifest as the A1 fallback. Run only one of the two, chosen after the advisor answers on CR-06. *(22 Nov, E-3: the pilot runs the CR-06 manifest.)* | Dat | 16 Nov |
| Q4 | Fix the runner and scorer. The scorer is strict; INVALID and ABSTAIN are counted separately and never count as usable wrong drafts, but they stay in the denominator of calls | Dat; scoring rules by Claude | 16 Nov |
| Q5 | Preparers: `deepseek/deepseek-v4.1-flash-1017` and `z-ai/glm-5.3-flash` on OpenRouter, pinned to the first-party provider. Prices read on 16 Nov: DeepSeek $0.30 in / $1.20 out; Z.ai $0.15 / $0.50 (USD per million tokens). Fixed reasoning setting, identical for both. Dedicated key with a hard $5 limit. **Dat pays with Dat's key; GO only after gate R2** | Dat; provider pinning and reasoning by Claude | 16 Nov |
| Q6 | C2: 150 items (5 family × industry strata, 30 each). A stratum passes if ≥ 27/30 items are confirmed by a human as having a pack sufficient to derive the answer. This rule is fixed before labeling. Dat builds the packet on Dat's machine and sends it to Pai **the same way as T0 (Step 2)** | Proposed by Claude, approach chosen by Dat | 16 Nov |
| Q7 | Records: deviations D-32→D-36; whoever does the work declares their own AI use; record, with dates, the confirmations Pai has already given; do not ask Pai again | Proposed by Claude | 16 Nov |
| Q8 | No merge into `main` (ruling 30 §6.1: not allowed before `V2C_INPUT_PACKAGE`) | Proposed by Claude | 16 Nov |
| Q10 | Codex cross-check: commit only scripts, JSON and the manifest. `inputs/` and `REVIEW_VI.md` stay in the zip | Proposed by Claude | 16 Nov |
| Q11 | This file is the single spec on the working branch. Every once-only step gets a review first. The case builder is written by a different AI session from the one that wrote the checker | Proposed by Claude | 16 Nov |
| **Split of work** | **Pai: Q1–Q4. Dat: Q5–Q11. Q6 labeling shared. Claude: Q0 and the gates** | Dat | 16 Nov |

## 4. Seeds, branch, money

**Seeds:**

| Range | Use |
|---|---|
| DEV 7,100,000–7,100,199 | Use only seeds never generated before. Used seeds are listed in the manifests. Every new seed must be logged |
| C2 audit: 7,100,040–7,100,079 *(added 17 Nov)* | **Reserved for the C2 packet only** ([`C2_PLAN.md`](C2_PLAN.md) §3). No other Step 3 work generates a seed here |
| Held-out run 1: 7,100,200–7,100,211 | **Already used, never reuse** |
| Held-out run 2: 7,100,230–7,100,259 | Use **once**, after gate R1 |
| Study 2 and Study 3 ranges | Do not generate during Step 3 |

**Branch:** both work on `spike/p-gen-1-r2`.
- Pai owns:
  - `src/d4s2/checker_*`, `src/d4s2/case_*`;
  - `src/d4s2/part_e_runner.py`, `src/d4s2/part_e_scorer.py`, `src/d4s2/part_e_trial.py`;
  - the corresponding tests;
  - `build/spike/trial/TRIAL_MANIFEST*.json`, `build/spike/PART_D_*`, `build/spike/CHECKER_*`.
- Dat owns everything else.
- Always `git pull` before starting, make small commits, never force-push.

**Money:** only the pilot costs money, estimated at about $0.15–0.40 for 200 calls (cap in code $3, key limit $5). Dat pays. Everything else is $0.

## 5. Assignments

| Who | Work | Estimate |
|---|---|---|
| **Pai** | P-0 (recovery, environment setup), then **Q3 → Q4 → Q2 → Q1** in exactly this order, plus C2 labeling | about 23–33 hours, plus 3–4 hours of labeling |
| **Dat** | **Q5 → Q11**: model config, cost estimate, capacity, running and scoring the pilot; building the C2 packet and sending it to Pai; records; W6; final report; plus C2 labeling | about 17–23 hours, plus 3–4 hours of labeling |
| **Claude** | Q0 (done: branch created, this file pushed), gates R1–R4, checking the label data after lock (**never labels**) | ≤ 24 hours per gate |

Pai does Q3 and Q4 **first**, because Dat's pilot (Q5) needs both. Q2 must be finished before Q1, because run 2 also tests v2.1.

## 6. Checklists

### Pai

**P-0. Recovery and environment (do now)**
- [x] *(added 17 Nov)* Fresh clone and FAB copy, as in run 1. Evidence: `build/spike/ENV_PAI_SETUP_2026-11-17.json`:
  ```
  git clone --branch spike/p-gen-1-r2 https://github.com/Dat071104/thesis-financial-workpaper-verification.git d4-spike
  cd d4-spike
  git clone https://github.com/modus-audit/financial-audit-bench _upstream/fab
  git -C _upstream/fab checkout fc8a5cc76f71c399a93b91ac7d0290ee188a356c
  ```
- [x] *(added 17 Nov)* Restore the run-1 code as the starting point. This branch was cut from `42d81ee`, so it does not yet contain it. Restore `.gitattributes` **first**, so the frozen checkers keep their bytes. Evidence: commit `bea7bdb`, `build/spike/ENV_PAI_SETUP_2026-11-17.json`:
  ```
  git fetch origin --tags
  git checkout spike-p-gen-1-run1 -- .gitattributes
  git checkout spike-p-gen-1-run1 -- src/d4s2/checker_assay.py src/d4s2/checker_cases.py src/d4s2/checker_part_d.py src/d4s2/part_e_capacity.py src/d4s2/part_e_runner.py src/d4s2/part_e_scorer.py src/d4s2/part_e_trial.py src/d4s2/rebuild_spike.py tests/spike/test_checker_part_d.py tests/spike/test_part_e.py
  ```
  Commit them unchanged, in one commit, with the message "Restore run-1 code from tag spike-p-gen-1-run1 (unchanged)". Only edit them in later commits. Run-1 reports and outputs (`build/spike/CHECKER_*`, `build/spike/trial/`) stay on the tag; read them there (`git show spike-p-gen-1-run1:<path>`) and do not copy them back.
- [x] Report, folder by folder, whether each still exists on the old machine: `spike_out/checker/heldout/`, `private/`, `spike_out/part_e/`, the held-out binders. Answer yes/no only; **do not open** any file in `private/`. Evidence: `build/spike/ENV_PAI_SETUP_2026-11-17.json`.
- [x] *(amended 17 Nov, erratum E-1, §9)* Rebuild the FAB environment (`uv sync --frozen --python 3.12` in `_upstream/fab`). Regenerate the 20 registered DEV binders from `WORLD_MANIFEST_DEV.csv` and check each against that manifest. **Do not run `rebuild_spike replay`** on this branch. Record the exact commands and the results in `build/spike/ENV_PAI_SETUP_<date>.json`. Evidence: `build/spike/ENV_PAI_SETUP_2026-11-17.json`.
- [x] Compare the CR-06 DEV pack hashes with `build/spike/PACKS_DEV_CR06_HASHES.csv`. They must match 100% before Pai's and Dat's machines can share manifests. Evidence: `build/spike/ENV_PAI_SETUP_2026-11-17.json`.

**Q3. CR-06 pilot manifest** (fixes P1) · about 2–3 hours
- [x] *(added 17 Nov, erratum E-1, §9)* **First, solver parity on CR-06 DEV**, cost $0:
  ```
  python -m d4s2.pack_run --selection cr06
  git diff --exit-code build/spike/PACKS_DEV_CR06_HASHES.csv
  python -m d4s2.solver_displayed --packs spike_out/packs/dev_cr06 --out spike_out/answers/dev_cr06.jsonl
  python -c "import json; from pathlib import Path; from d4s2.audit import audit_run, summarise; r = Path('.'); e = json.loads((r / 'build/spike/SOLVABILITY.json').read_text(encoding='utf-8'))['runs']['SECONDARY_CR06']; print('MATCH' if summarise(audit_run(r, 'SECONDARY_CR06')) == e else 'DIFFER')"
  ```
  The `git diff` must be empty and the last line must print `MATCH`. Record both in `ENV_PAI_SETUP_<date>.json`. **Do not run `python -m d4s2.audit`**: it overwrites the committed `SOLVABILITY.json`/`.md`. These commands write gold and solver answers under `private/`; do not open them. Evidence: `build/spike/ENV_PAI_SETUP_2026-11-17.json`.
- [x] `part_e_trial.py` selects 5 strata × 20 from CR-06 DEV, taking only non-degenerate SOLVED_MATCH packs: SX COPY, SX AGGREGATE, SX ARITHMETIC, staffing COPY, staffing AGGREGATE. Fix the selection seed. Evidence: `src/d4s2/part_e_trial.py`, `build/spike/trial/TRIAL_MANIFEST.json`.
- [x] Keep the original-selection manifest as `TRIAL_MANIFEST_A1_FALLBACK.json`. Evidence: `build/spike/trial/TRIAL_MANIFEST_A1_FALLBACK.json` (byte-identical to `spike-p-gen-1-run1:build/spike/trial/TRIAL_MANIFEST.json`).
- [x] The manifest records the sha256 of each pack and contains no answers. A test checks that payloads contain no gold. Evidence: `build/spike/trial/TRIAL_MANIFEST.json`, `tests/spike/test_part_e.py`.

**Q4. Runner and scorer** (fixes P3) · about 5–7 hours
- [x] Durable ledger `ledger.jsonl`: write the reserved spend **before** each call; write the response and usage **immediately after** receiving them. Evidence: `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py`.
- [x] Cumulative cap across runs, read from the ledger. Evidence: `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py`.
- [x] Resumable: skip (trial_id, model) pairs already done; never repeat a call. Evidence: `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py`.
- [x] At most 1 retry per call, counted against the cap. Evidence: `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py`.
- [x] If `content` is `null` or missing, record INVALID and do not crash. Always write `RUN_SUMMARY.json`, even on failure. Evidence: `src/d4s2/part_e_runner.py`, `src/d4s2/part_e_scorer.py`, `tests/spike/test_part_e_q4.py`.
- [x] Support `provider` (order, `allow_fallbacks: false`) and `reasoning` fields in the config. Dat fills in the actual values in Q5. Evidence: `src/d4s2/part_e_runner.py`, `build/spike/trial/TRIAL_CONFIG.template.json`, `tests/spike/test_part_e_q4.py`.
- [x] Write `trial/SCORING_RULES.md` before running. Evidence: `build/spike/trial/SCORING_RULES.md`, `src/d4s2/part_e_scorer.py`:
  - strict scoring against the prompt;
  - 5 outcome types;
  - only "wrong value" counts as a usable wrong draft;
  - ABSTAIN and INVALID stay in the denominator.
- [x] Mock tests for (evidence: `tests/spike/test_part_e_q4.py`, `tests/spike/test_part_e.py`):
  - correct ANSWER, wrong ANSWER, right value but wrong citation;
  - INVALID: `null`, missing field, malformed JSON;
  - HTTP error followed by retry;
  - crash, then resume without repeating a call;
  - hitting the cap.
- [x] All pass. Logs saved as **UTF-8**. Evidence: `build/spike/trial/Q4_MOCK_TEST_LOG.txt` (14 passed).
- [x] Add the **gate R2 (Pai's part)** request to `GATES.md`. Evidence: `build/spike/GATES.md` (request dated 17 Nov, commit `231a4f2`).

**Q2. Checker v2.1** (fixes P8) · about 4–6 hours · **AI session A**
- [x] `src/d4s2/checker_v21.py`: v2, plus ARITHMETIC (bind every operand, recompute the fixed formula), plus the sibling rule (reject if the same row or header carries another account's label). Evidence: `src/d4s2/checker_v21.py`, `build/spike/CHECKER_V21_Q2_REPORT.md`.
- [x] v1, v1.5 and v2 stay byte-identical (`.gitattributes -text`). Evidence: `build/spike/CHECKER_V21_Q2_REPORT.md`, `build/spike/SRC_D4_SHA256.txt`.
- [x] Unit tests for ARITHMETIC and the sibling rule. Evidence: `tests/spike/test_checker_v21.py`, `build/spike/CHECKER_V21_Q2_TEST_LOG.txt`.

**Q1. Held-out run 2** (fixes P4–P7) · about 10–14 hours · **case builder written by AI session B; session B must not see the checker code**
- [ ] **New case builder**:
  - uses only SOLVED_MATCH packs (run the frozen solver on every pack, held-out included);
  - every claim carries the requested field, and **v1 receives that field too**;
  - a genuine `wrong_column` decoy: cites a different column holding the same value;
  - tagged `original`/`cr06` and `VALUE`/`COMPUTED`;
  - includes ARITHMETIC.
  - DEV implementation evidence: `src/d4s2/case_builder_r2.py`, `src/d4s2/case_dev_inputs_r2.py`, `tests/spike/test_case_builder_r2.py`; held-out solver run remains pending R1.
- [x] Record in `build/spike/CASE_BUILDER_PROVENANCE.md` exactly what session B was given. Evidence: `build/spike/CASE_BUILDER_PROVENANCE.md`.
- [x] DEV set: a table of checker × decoy type × VALUE/COMPUTED × tag, with both counts and rates. Evidence: `build/spike/part_d_dev_r2/checker_table.csv`, `build/spike/part_d_dev_r2/checker_table_by_family.csv`, `build/spike/part_d_dev_r2/counterexamples.csv`, `build/spike/part_d_dev_r2/DEV_REPORT.md`, `build/spike/handwritten_cases/README.md`.
  - For v1.5 on COMPUTED, write **"not supported"**.
  - 10 counterexamples per checker.
  - `build/spike/handwritten_cases/README.md`: the slot and format for 20 handwritten cases.
- [x] `PART_D_LOCK.md`: selection, case types, cases per cell, report tables, seed range 7,100,230–259, how run 1 is handled, deviation D-36. Evidence: `build/spike/PART_D_LOCK.md`, `build/spike/GATES.md` (R1 request).
- [ ] *(added 22 Nov, erratum E-2, §9)* Held-out run-2 script committed and rehearsed on the 20 DEV binders before R1 is requested (`GATES.md`, Dat's review of 22 Nov, R1-1).
- [ ] → Request **gate R1** → once PASSED, freeze (commit the code, then `CHECKER_FREEZE_R2.json` containing the file hashes **and** the sha256 of the lock).
- [ ] Held-out run 2: generate 10 binders from seed 7,100,230 upward, run v1, v1.5, v2 and v2.1 **once**. If a seed fails to generate, log it and use the next seed. Change nothing afterward.
- [ ] Zip the held-out cases and results, **commit the zip's sha256 to git** and send the zip to Dat, so a lost machine cannot lose the data again.
- [ ] `CHECKER_PART_D_REPORT_R2.md`: run 2 tables; run 1 marked as superseded; limitations (self-built decoys, not real-world error rates).

**C2 labeling** · about 3–4 hours
- [ ] Receive the zip from Dat, label the 150 items **alone**, submit the CSV. Reconcile with Dat only after locking.

### Dat

**Q5. Pilot** (fixes P1) · about 6–8 hours
- [ ] Fill in the config: 2 models, first-party provider, `allow_fallbacks: false`, fixed reasoning, temperature 0, key read from `PART_E_OPENROUTER_API_KEY`. Re-check prices on the day of the run.
- [ ] `build/spike/PILOT_ESTIMATE.md`:
  - tokens per call (mean, p95, max) from 100 real payloads;
  - cost of 100 × 2 calls plus 20%, with price, date and provider;
  - compared against the $8 / $32 / $40 budgets.
- [ ] CR-06 capacity: SOLVED_MATCH yield with the cap removed (run the solver on every mappable cell); TEST and TRAIN forecasts (CR-06 primary, original selection as sensitivity).
- [ ] → Request **gate R2**. A 2-call smoke test (under $0.01) is covered by the same GO.
- [ ] Dat gives a written GO → run the pilot with the dedicated $5-limit key → score → `trial/PILOT_RESULT.md` with the forecast for gate (b).

**Q6. C2** (fixes P2) · packet build 4–6 hours, labeling 3–4 hours, reconciliation about 1 hour
- [ ] Write `build/spike/C2_PLAN.md` **before** building: 5 strata × 30, PRIMARY/CR06_ONLY tags, the list of fresh DEV seeds, the ≥ 27/30 per-stratum pass rule, procedure as in T0-R35.
- [ ] Build the packet on Dat's machine. The key and solver output stay in `private/` only. Add a test that fails if the key is tracked. Change `rebuild_spike.py` so it no longer builds the old audit set.
- [ ] **The agent session that builds the packet must not show the answers to Dat or Pai.**
- [ ] **Drop the `minutes` column** from the template, GRADER and SUBMIT_LABELS (Dat's decision, 16 Nov). Grading time goes only into the hours log. Re-test the tools before sending.
- [ ] Zip it for Pai **as in T0 Step 2**: ITEMS.html, GRADER, codebook, CSV template, instructions. → Request **gate R3** → send to Pai.
- [ ] Two people label independently → lock → reconcile → report PRIMARY and CR06_ONLY separately. Dat sends Claude the locked label data for checking (Claude does not label).

**Q7. Records** (fixes P9, P10) · about 2 hours
- [ ] DEVIATIONS:
  - D-32: old audit answers exposed in git history;
  - D-33: Part D run 1 had no lock;
  - D-34: Part E moved to CR-06;
  - D-35: case builder bugs in run 1;
  - D-36: held-out run 2 and why.
- [ ] Record, with dates, Pai's earlier confirmations (`CONFIRMATIONS_PAI.md`); AI-use declaration for E/W6 (Pai answers in one line); ACCESS_LOG.
- [ ] `MANIFEST_SPIKE.sha256` hashes LF-normalized bytes; pytest logs in UTF-8.

**Q8 + Q10.** · about 30 minutes
- [ ] No merge into `main`.
- [ ] Commit the Codex cross-check: scripts, JSON and manifest only.

**Q11 + W6 + final report.** · about 4–5 hours
- [ ] Rebuild twice, identical hashes (held-out run 2 is checked by hash, not regenerated).
- [ ] Spike suite and full suite both pass; `src/d4` byte-identical to `199f7e6`.
- [ ] Update `SPIKE_P_GEN_1_REPORT.md`:
  - NARROW label (Phase C, unchanged);
  - Part D run 2;
  - pilot results;
  - C2 results;
  - every checklist item marked PASS/PARTIAL with evidence;
  - run 1 marked as superseded.
- [ ] → Request **gate R4** (Claude reviews, then Codex cross-checks) → push → **Step 3 closed**.

## 7. Review gates

| Gate | Before | Claude checks | Blocks |
|---|---|---|---|
| R1 | Part D freeze, held-out run 2 | DEV set, lock, case-builder independence (sessions A and B), seed range, held-out script and its DEV rehearsal (E-2) | Generating any held-out seed |
| R2 | Paid pilot | Q3, Q4, Q5 config, cost estimate, mock test logs | Every paid call |
| R3 | Sending the C2 packet | Packet has no answers, all strata present, key sealed | Labeling |
| R4 | Closing Step 3 | Every checklist item has evidence | Closing Step 3, starting PREREG-G |

How to request a gate: add the commit hash and the list of evidence paths to `build/spike/GATES.md`, then tell Dat. Claude replies within 24 hours.

## 8. Schedule

| Date | Pai | Dat |
|---|---|---|
| 16–17 Nov | P-0 | C2_PLAN, build the C2 packet |
| 17–19 Nov | Q3, Q4 → gate R2 (Pai's part) | Q5 config, PILOT_ESTIMATE, capacity |
| ~20 Nov | Q2 | Gate R2 → GO → pilot (about $0.15–0.40) |
| 20–22 Nov | Q1 DEV set and lock → gate R1 | Gate R3 → send the C2 packet to Pai; score the pilot |
| 23–24 Nov | Held-out run 2 | Q7, Q10 |
| 24 Nov–6 Dec | C2 labeling | C2 labeling, reconciliation, W6, final report |
| ~6 Dec | — | Gate R4 → **Step 3 closed** → PREREG-G before 10 Dec |

In parallel, outside Step 3:
- weekly hours log (both);
- RQ4-VN answer key (Pai; corpus freeze 30 Nov);
- 38b labels (both, around 10 Dec).

## 9. Errata

Each erratum is dated, says who decided it, and points to the items it changes. The earlier text stays readable in git history.

**E-1 · 17 Nov · P-0 replay (decided by Dat, proposed by Claude).**
- *Problem.* The P-0 line "Run `python -m d4s2.rebuild_spike replay --label pai_restore`" was written in `0387391`, before the branch had `rebuild_spike.py`. The restored run-1 script accepts only `run1` and `run2`. With either label, the replay would also need run-1 files that P-0 keeps on the tag (`GENERATION_LOG_CHECKER_HELDOUT.csv`, `PART_E_CAPACITY.json`), rebuild the void 150-item audit set on a labeler's machine, and recompute Part E on the original selection, against A2. Pai stopped and recorded this (D-37). The fault is in the spec.
- *Decision.*
  1. P-0 parity = the FAB environment, the 20 registered DEV binders matching `WORLD_MANIFEST_DEV.csv`, and 357/357 CR-06 DEV pack hashes matching `PACKS_DEV_CR06_HASHES.csv`. Pai's result of 17 Nov (`ENV_PAI_SETUP_2026-11-17.json`) meets this.
  2. Solver parity on CR-06 DEV is added as the first item of Q3, because Q3 selects SOLVED_MATCH packs.
  3. The run-1 replay is not run on this branch. W6 (Dat) reworks it after Q3/Q4: run-2 labels, inputs only from this branch, no old audit set.
  4. `rebuild_spike.py` stops building the old audit set now (C2_PLAN §8), with a test (`tests/spike/test_rebuild_no_old_audit.py`).
  5. The restore commit `bea7bdb` is accepted: 11/11 files blob-identical to the tag. It also carried D-37 and the ENV file; no history rewrite (B1).
  6. Pai's deviation is renumbered D-28 → D-37 (D-28 to D-31 are run-1 entries on the tag; D-32 to D-36 are reserved for Q7).
- *Known state.* `tests/spike/test_checker_part_d.py` passes on this branch. `tests/spike/test_part_e.py` fails 4 of 6 tests, because they read run-1 outputs that stay on the tag and assert the original selection. Pai rewrites them in Q3/Q4 (Pai owns them). Until then the spike suite is not expected to be green.
- *Changes:* P-0 third item, Q3 first item, `DEVIATIONS.md` D-28 to D-37.

**E-2 · 22 Nov · R1 scope (decided by Dat).**
- *Problem.* `PART_D_LOCK.md` had the held-out execution code written after the R1 pass and run once without review. That repeats root cause 3 of run 1 (§2).
- *Decision.*
  1. Gate R1 also reviews the held-out run-2 script and its rehearsal on the 20 registered DEV binders (`GATES.md`, Dat's review of 22 Nov, item R1-1).
  2. `CHECKER_FREEZE_R2.json` covers that script.
  3. No held-out seed is generated before `GATES.md` contains a line that begins with the R1 pass words.
- *Changes:* §7 row R1; a new Q1 item before "Request gate R1".

**E-3 · 22 Nov · CR-06 is final; the A1 fallback is retired (decided by Dat).**
- *Problem.*
  - A2 and Q3 left CR-06 open until the supervisor answered, and kept A1 (the original selection) as a fallback.
  - On 22 Nov Dat reported the supervisor's answer: the students decide, and the next meeting is after Step 3.
  - The C2 review (gate R3, item R3-4) also showed that CR-06 and the original rule share no COPY cell. Keeping A1 open would therefore need an extra human-audit stratum, and a "tagged original-rule subset" would contain no COPY target.
- *Decision.*
  1. CR-06 is the final cell-selection rule for Parts D and E, C2 and Studies 2, 2b and 3. The A1 fallback is retired.
  2. `TRIAL_MANIFEST_A1_FALLBACK.json` stays committed as a record and is not run. The pilot (Q5) runs `TRIAL_MANIFEST.json`.
  3. Part D keeps both selections, as locked in `PART_D_LOCK.md`. Its original-selection rows are descriptive.
  4. The disclosure in A2 stays:
     - CR-06 was written after the first DEV funnel;
     - it met its pre-declared criterion on 20 untouched CONFIRM seeds;
     - it is described as "the in-period transaction population that a re-performance test of the audited year targets".
  5. PREREG-G (Studies 2 and 2b) replaces the "results on the target subset the original rule would also select" view:
     - under CR-06 that subset contains AGGREGATE targets only, where both rules select the same cells;
     - it is reported as an AGGREGATE-only robustness view, never as a COPY result.
  6. Dat keeps a dated record of the supervisor's answer (the message, or a note of the conversation) with the Step 1 supervisor records.
     - *Record, 7 Dec 2026 (Dat):* the supervisor's answer was given orally. A team member asked the supervisor in person, and the supervisor confirmed that the students decide the cell-selection rule. There is no written message and no screenshot. This note is the record that step 6 allows ("a note of the conversation").
- *Changes:* §3 rows A2 and Q3 (pointer added); `C2_PLAN.md` amendments A-1 and A-2; `DEVIATIONS.md` D-39.
