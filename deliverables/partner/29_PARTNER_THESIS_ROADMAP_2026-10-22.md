# D4 Thesis Roadmap for the Partner: phases, sub-phases, checklists

**Date:** 2026-10-22 | **For:** the partner (SV2) | **From:** Claude (plan owner), via the owner (SV1)
**Read with:** `22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md` (the engineering spec and the firewall rules, §3) and `22c_*` (architecture diagram).
**Status of the plan:** the T0 experiment plan (`docs/plan/23_…`) has been reviewed twice by Sol and was **frozen on 2026-10-22**. Thresholds, seeds and splits no longer change.

> **Update 2026-10-23 (r2).** The builder finished Phase B0 (`READY_FOR_API`, branch `build/sol-dev`, commit `199f7e6`; accepted in ruling `docs/rulings/30_…`). Your P2 work is now **verification of a finished build**, not of work in progress: §4 P2 below is updated. The short current-status roadmap is `docs/plan/31_ROADMAP_2026-10-23.md`. **Your first task is the snapshot receipt (P2.5)**: no grading packet, not even CALIB, can reach you without it.
>
> **Access (r2.1, 2026-10-23).** Repository: `https://github.com/Dat071104/thesis-financial-workpaper-verification` (private; the owner sends you a collaborator invite). Method code is on branch `build/sol-dev` at commit `199f7e6` (current, pushed, unmerged on purpose); plans and rulings are on `main`. A short PDF handbook for you is `deliverables/partner/32_PARTNER_HANDBOOK_PAI_EN_2026-10-23.pdf`. Current status in three layers: engineering core **done** (mock) → independent verification **pending** (your P2) → paid scientific evaluation **next** (T0). See `31` §2–§3b.

---

## 0. One page summary

- **The thesis question.** When an AI agent produces an audit workpaper (an Excel file) with errors, can a *verification layer* fix more errors than it breaks, better than a normal AI review, and at a similar cost?
- **Our method: EIR** (Evidence-First Independent Reperformance).
  - It redoes the workpaper from the source documents.
  - It compares the two versions cell by cell and groups the differences into blocks.
  - An LLM decides each block blind (it does not know which version is the original). It must cite the source documents.
  - Code checks every citation. Only strongly supported changes are applied; everything else is kept and flagged.
  - There are two arms: **M** (EIR on the original workpaper W0) and **M_R** (EIR on the already-reviewed workpaper).
- **The work runs in gates.** At each gate we may stop, and stopping still gives a valid thesis (§6).
  - **G1:** is the grader reliable?
  - **G2:** is there room for improvement?
  - **G3:** does EIR win on the pilot set?
  - **E4:** the confirmation test on sealed tasks.
- **Role change on 10/22.** The core code is now built by an AI builder (GPT Sol, prompt `28`). **Your role is the independent checker, the demo builder and the second human grader.** This is better for the thesis: an independent person tests the code and does the grading, and you never touch method parameters, which keeps the firewall clean.

---

## 1. Who does what

| Who | Role | Never does |
|---|---|---|
| **Owner (SV1)** | Decisions, money and keys, grader #1, relays files between AI sessions, thesis writing lead | Writes method prompts or parameters after reading grading criteria |
| **You (SV2)** | Independent tests, milestone reviews, demo shell, grader #2, thesis chapters on system and demo | Opens rubrics, tests, verdicts, PILOT or FINAL; changes method parameters after the snapshot |
| **Claude** | Plan owner and advisor: writes plans and prompts, rules on reviews and gates, writes the reports to the professor | Runs experiments |
| **Sol (reviewer sessions)** | One-round reviews of plans before every freeze | Builds anything |
| **Sol (builder session)** | Builds Track B code on DEV (prompt `28`) | Reviews its own build; sees any grading data |
| **Luna** | Executes the measured experiments (T0, E3, E4) with receipts | Changes the plan |
| **Professor** | Approves the direction; receives Report #1 and Report #2 | n/a |
| **Accountant/economist friends** (optional) | A third opinion on unresolved grading items only, after passing calibration | Anything else |

---

## 2. Rules that apply to every phase

1. **Firewall.** See `22d` §3. Short version: DEV only, no rubric, tests, verdicts or scores, no PILOT or FINAL, no keys. If you see something by accident, tell the owner. We log it and continue.
2. **Snapshot before grading.** Before you get any grading packet, the method code and parameters are frozen and hashed. After that you may fix bugs and build the demo, but not change how the method decides.
3. **Graders work blind and alone first.** Label independently, then reconcile with the owner. If you cannot agree, the item is `UNRESOLVED`; never force agreement.
4. **No silent guesses.** Every unclear point goes into a written list.
5. **English** for every file that goes into the thesis.

---

## 3. Phase map

API amounts after P5 are estimates and are re-estimated from real DEV costs. Dates are **targets** relative to **D = the day the owner adds API credit**. Before D, only $0 work happens.

| Phase | Name | API $ | Main actor | Your part | Ends with | Target |
|---|---|---|---|---|---|---|
| P1 | Plan + freeze T0 | 0 | Claude, Sol | n/a | `23` frozen | **done 10/22** |
| **P2** | **Build B0: no-API core** | 0 | Sol builder | **tests, review, demo, snapshot receipt** | `READY_FOR_API` (**done 10/22**) + your receipt | **now → before CALIB** |
| P3 | T0: grader check, replay, headroom | ≤ 33 | Luna | **grading (CALIB, G1C, G2)** | Report #1 | D → D+6 |
| P4 | G2 decision | 0 | Claude | read the ruling | GO / NO-GO / … | D+6 |
| P5 | Build B1: LLM parts on DEV | ≤ 20 | Sol builder | **audits (alignment, gate precision)** | `V2C_INPUT_PACKAGE` | D+6 → D+13 |
| P6 | PREREG v2-C | 0 | Claude, Sol | review the demo claims | v2-C frozen | D+13 → D+16 |
| P7 | E3 pilot (PILOT) + G3 | est. 30–50 | Luna | **grading (G3 items)** | Report #2, M*, S* | D+16 → D+22 |
| P8 | G-POWER, augmentation decision | 0–85 | Claude, owner | n/a | AUG-ON/OFF | D+23 |
| P9 | E4 confirmation (FINAL) | est. 40–70 | Luna | **grading (E4 items)** | H1/H2 labels | D+24 → D+32 |
| P10 | Demo, experts, writing | 0 | everyone | **demo + chapters** | thesis draft | in parallel → D+40 |

---

## 4. Phases in detail

### P2: Build B0, no API (builder done 10/22; your part now)

**What happened:** the Sol builder built `22d` Stages 1–7 plus the arms (M, M_R), the baselines (B2-LV, B2-LV-BLIND, MERGE-AGENT, B5, B4E, B3), the offline ablations and the statistics scripts, all with a fake (mock) LLM. Its report: `build/READY_FOR_API.md` on branch `build/sol-dev` (140 tests pass, 8 DEV tasks, identical re-runs, $0).

**Sub-phases and your checklist:**

*P2.1 Setup*
- [ ] Clone the repo and check out `build/sol-dev`; read `README.md`, `22d` (all), plan `01` §2 (ask the owner to translate any Vietnamese part you need), and on the build branch `build/RUNBOOK_B0.md` and `build/READY_FOR_API.md`.
- [ ] Install Python 3.11+, `pytest` and LibreOffice 7.4.7 (the builder's exact versions are in `build/TOOLING_PROVENANCE.json`); run the builder's suite once and confirm 140 pass.
- [ ] Create your branch `test/sv2` **from `build/sol-dev`**. Your files live in `tests/independent/` and `src/d4/demo/`.
- [ ] To call the code, read only its public surface: function signatures and docstrings, the CLI (`python -m d4.cli.suite --help`), `build/ANALYSIS_SCHEMA.md`, `build/RUNBOOK_B0.md`. Write each test from the `22d` spec **before** you look at how a function is implemented.

*P2.2 Independent tests (black-box, written before you read the builder's code)*
- [ ] **Stage 1 (read D):** a fixture PDF and a fixture xlsx with known text. Check that lookups return the right file, page/sheet and cell/line. Add at least 30 normalisation cases (`5%`, `(1,234)`, dates, spaces, "in thousands" only with a header).
- [ ] **Stage 2 (compare and blocks):** hand-made workbook pairs for duplicate keys, an added row, a missing row, a formula link, percent vs decimal, brackets, scale in the header, same value with a different formula (→ LATENT, not a difference), and unstable order (→ ALIGN_AMBIGUOUS). Also check determinism: two runs give identical output.
- [ ] **Stage 3 (evidence checker):** at least 10 good and 10 bad citations each for VALUE, COMPUTED and TEXT. A quote not in the file is always rejected. A correct derived sum passes COMPUTED. A forbidden operation in the expression is rejected.
- [ ] **Stage 4 (patch + decisions):** one test per row of the block rule and the workbook rule. A patch that creates `#REF!` is rolled back. The original W0 hash never changes.
- [ ] **Stage 5 (B3 + injector):** planted errors are 100% fixed; a clean workbook is unchanged.
- [ ] **Stage 6 (statistics):** a small example computed by hand matches the script; the same seed gives the same result.
- [ ] **Stage 7 (mock pipeline):** malformed mock answers (bad JSON, missing citation, wrong file, missing `forced_choice`) always end as UNRESOLVED or INFRA, never as a silent change.

*P2.3 Milestone review* (the builder delivered M0–M5 of `22d` §6 as one milestone, so you write **one** review)
- [ ] Run the full test suite, yours and the builder's, and save the output.
- [ ] Tick the `22d` "done when" list for Stages 1–7 and note anything missing.
- [ ] Write `reviews/SV2_REVIEW_B0.md`: passed / failed / unclear, with file paths. Failed tests go to the owner, who relays them to the builder; the builder fixes the code or explains in `build/DEVIATIONS.md` why the test is wrong.

*P2.4 Demo shell* (`22d` "Parallel stage")
- [ ] **ASK** (a question about the source files) and **VERIFY** (run the pipeline), on the mock engine for now.
- [ ] For each block, show the location, before/after values, the decision and the cited source. W0 stays immutable, the repaired file is saved as a new version, and every approval is logged.
- [ ] The demo makes no claim the experiment has not shown.

*P2.5 Snapshot receipt (do this first; it blocks your grading in P3)*
- [x] The builder handed in `READY_FOR_API` and the parameter snapshot `PARAMS_SNAPSHOT_B0` (sha256 `9444703e…a772`).
- [ ] You declare that you wrote no method code, parameters or prompts, and list your own files so far (tests, demo) with sha256; an empty list is fine. The owner files the receipt `docs/receipts/SV2_PREGRADE_SNAPSHOT_<date>.md` using the template in ruling `30` §5, and you both sign it.
- [ ] **From here on you do not edit method code or parameters.** Tests, reviews and the demo continue as normal.

### P3: T0 measurement (after D)

**What happens:** Luna runs the grader calibration (E1), replays 10 published AI reviewers on DEV/PILOT (E1b), and runs normal review vs fresh redo on 23 tasks (E2).

**Your checklist (grading):**
- [ ] **CALIB:** 10 practice items, scored against a key. You need ≥ 8/10. If you fail, you get one retry with 10 new items; failing twice blocks your labels.
- [ ] **G1C:** 30 items. For each criterion, does the official grader's verdict match yours? You label alone, then reconcile with the owner.
- [ ] **G2:** about 40–80 items. Each item shows three versions of one criterion (original / version 1 / version 2, in random order with no names), and you label each version pass or fail. Then reconcile.
- [ ] Return CSVs in the exact schema; a wrong schema costs one resubmission.
- **Time:** about 4 minutes per item, roughly 8–10 hours in total.

### P4: G2 decision (Claude)

| Outcome | Meaning | What happens to Track B |
|---|---|---|
| GO for M and/or M_R | There is real room to improve | P5 for the arm(s) that passed |
| INCONCLUSIVE | Not enough data to decide | Claude rules; usually a narrowed P5 |
| NO-GO | Normal review plus fresh redo shows no room | Track B stops; the code becomes the demo; the thesis is RQ1 + a validated grader (§6) |
| BLOCKED | Grader or infrastructure failed | Fix, then decide again |

### P5: Build B1 on DEV with the API

**What happens:** the builder connects the real model, runs every arm and baseline on the 8 DEV tasks, and tunes at most 3 times per condition, using build-side reasons only.

**Your checklist (audits):**
- [ ] **Alignment audit:** 50 blocks (one person, about 2 minutes each). Are the two versions matched to the right row and cell? Target ≥ 95%.
- [ ] **Evidence-gate precision:** 30 REPAIR blocks, 2 blind graders. Does the cited source really support the change?
- [ ] **Severity codebook:** read it and practise on examples (SERIOUS = affects a reported balance or total, an audit conclusion or exception flag, or deletes correct evidence; otherwise MINOR).
- [ ] Demo: switch the engine from the mock to the real decision logs (read-only).

### P6: PREREG v2-C (Claude writes, a fresh Sol reviews, then freeze)

- [ ] Check that every demo claim matches what v2-C allows. Nothing beyond the measured scope.
- [ ] Send the owner any build issue that v2-C should mention as a limitation.

### P7: E3 pilot on PILOT tasks + G3

**What happens:** all conditions run on 15 PILOT tasks, and each EIR arm is compared with the normal review and the strong baselines.

**Your checklist:**
- [ ] Grade the G3 items: corrections and corruptions confirmed by humans, about 60–120 items, with severity for each corruption.
- [ ] If an arm is GREY, one rerun happens; you may get a second small batch.
- **Outputs:** M* (the winning arm), S* (the strongest rival), and Report #2 to the professor.

### P8: G-POWER (owner + Claude)

- Claude computes whether FINAL has enough statistical power. If not, the owner decides on augmentation before any FINAL result exists. Nothing for you to do.

### P9: E4 confirmation on FINAL (22 sealed tasks)

**What happens:** M*, B1-NEW and S* run twice each; then the confirmatory tests H1 (M* vs normal review) and H2 (M* vs S*).

**Your checklist:**
- [ ] Grade the E4 items: about 120–200 items, including gate precision and severity.
- [ ] Keep strict blindness: you never learn which condition produced an item.
- **Possible labels:** POSITIVE, NEGATIVE-HARM, NEGATIVE-NO-MEANINGFUL-GAIN, INCONCLUSIVE, BLOCKED. All of them are reportable.

### P10: Demo, experts, writing

**Thesis chapters (English):**

| Chapter | Lead | You |
|---|---|---|
| 1 Introduction, problem, research questions | Owner | review |
| 2 Background: AI agents for audit work, verification, FAB | Owner | review |
| 3 Method: EIR (alignment, blocks, blind adjudication, evidence contract, preservation) | Owner | **co-write the system parts** |
| 4 Experimental design: splits, firewall, gates, statistics | Owner (from the prereg files) | review |
| 5 Results: T0 (RQ1), G2, E3, E4 | Owner | tables and figures |
| 6 System and demo | **You** | lead |
| 7 Limitations, threats to validity, future work | Owner | review |

**Your checklist:**
- [ ] The final demo includes one case where a baseline catches the error too, one case where EIR fails, and one ESCALATE case (plan §10).
- [ ] Chapter 6 draft with screenshots of real decision logs only.
- [ ] Expert session (optional, about 3–4 hours): prepare the demo walkthrough.

---

## 5. Human workload (estimate)

| Item | Items | Who |
|---|---|---|
| CALIB | 10 (+10 on retry) | both |
| G1C | 30 | both |
| G2 | ≈ 40–80 | both |
| Alignment audit | 50 | one person |
| Gate precision (DEV) | ≈ 30 | both |
| G3 | ≈ 60–120 | both |
| E4 | ≈ 120–200 | both |
| **Total** | **about 25–35 hours per person** | |

---

## 6. What the thesis looks like in each outcome (all are valid)

| Where we stop | Thesis content |
|---|---|
| G1 BLOCKED | Grader-reliability study of FAB (a measurement contribution) + the system + the demo |
| G2 NO-GO | RQ1: what 10 AI reviewers fix and break (measured with a validated grader); shared-error analysis; the system + the demo as engineering work |
| G3 NO-GO | The above + DEV build + pilot evidence of why EIR does not beat the baselines |
| E4 any label | The full confirmatory study, honestly labelled (INCONCLUSIVE because of low power is not a negative result) |

---

## 7. Master checklist (tick as you go)

- [ ] P2.5 snapshot receipt signed (first; blocks CALIB); no more method edits
- [ ] P2.1 setup done; builder suite passes on my machine
- [ ] P2.2 independent tests for Stages 1–7 written and run
- [ ] P2.3 review of `READY_FOR_API` sent (`SV2_REVIEW_B0.md`)
- [ ] P2.4 demo shell (mock) works
- [ ] P3 CALIB passed; G1C and G2 labels returned and reconciled
- [ ] P5 alignment audit (50) and gate precision (30) done
- [ ] P6 demo claims checked against v2-C
- [ ] P7 G3 labels done
- [ ] P9 E4 labels done
- [ ] P10 demo final; Chapter 6 drafted; other chapters reviewed

**When in doubt:** ask the owner. Do not guess, and do not change any number in the plan: thresholds, seeds and splits are frozen.
