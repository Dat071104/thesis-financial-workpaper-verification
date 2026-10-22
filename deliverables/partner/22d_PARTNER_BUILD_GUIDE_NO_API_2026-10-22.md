# D4 Build Guide for the Partner: "No-API" Phase

**Date:** 2026-10-22 | **Status:** working guide, will be updated (10/22 after the Sol T0 review: §3 export gate and SV2 snapshot rule, §7 owner decisions) | **Cost of everything in this file: $0 (no API calls)**

> **Role update (2026-10-22, evening).** Stages 1–7 below are now built by an AI builder (GPT Sol, prompt `docs/prompts/28_PROMPT_SOL_BUILD_DEV.md`). **Your role:** write independent black-box tests against this spec, review each milestone with the "done when" lists, build the demo shell, and grade as SV2. Your full roadmap and checklists are in `29_PARTNER_THESIS_ROADMAP_2026-10-22.md`. This file remains the **engineering spec** and the firewall rules (§3). Where this file says "you build", read it as "the builder builds, and you verify". The plan was frozen on 10/22; the dates in §1.2 and §7 are superseded by `29` §3.

---

## 0. In one minute

- We are building a **checker for financial workpapers (Excel files)**. It re-does the work independently, compares the two versions, and decides which differences are real errors.
- Your plan is right: **build the data-processing code first, with no API, and call the API only after the code works.**
- Most of the system is **plain code with no LLM** (read files, compare cells, group differences, check evidence, apply fixes, compute statistics). That is what you build now.
- The LLM parts are small and come later. Today you only build the **slots** where they plug in, and test them with a **fake (mock) LLM**.
- While you build, the owner and a reviewer (Sol) finish the **measurement experiment (T0)**. That one uses the API, and **you do not need to wait for it**.

**Your job in this phase = Stage 1 to Stage 7 below. When all checklists are ticked, the code is "ready for API".**

---

## 1. Overall picture

### 1.1 What the whole project does (simple)

```
 Workpaper W0 (made by an AI agent, may contain errors)
        │
        ├─────────────►  Re-do the work from scratch (FRESH)  ─► W_fresh
        │                                                         │
        ▼                                                         ▼
   ┌──────────────  COMPARE cell by cell (code, no LLM)  ──────────────┐
   │      group the differences into BLOCKS (rows + formula links)     │
   └───────────────────────────────┬───────────────────────────────────┘
                                   ▼
        For each block: an LLM reads the source files (D) and chooses A or B
                                   ▼
        CHECK the evidence it cites (code)  ──► only STRONG evidence is accepted
                                   ▼
        ACCEPT (keep W0)  |  REPAIR (use W_fresh's value)  |  UNRESOLVED (keep W0, flag for a human)
                                   ▼
                    Repaired workbook + a list of decisions
```

Name of the method: **EIR** (Evidence-First Independent Reperformance).
It has two versions: **M** (compares against W0) and **M_R** (compares against the already-reviewed workbook).

### 1.2 Two tracks run at the same time

| | Track A: **T0 (measurement)** | Track B: **Build EIR (you)** |
|---|---|---|
| Goal | Is the grader reliable? What do normal LLM reviews fix and break? Is there room for improvement? | Build the EIR code and baselines |
| Uses API? | Yes (estimate about $14–32, hard cap $33; being re-estimated) | **Not yet.** Later, DEV only, hard cap $20 |
| Who | Luna (AI executor), owner, 2 students for human grading | You (+ Luna later) |
| Needs | Sol's review, owner decisions, money, keys | Nothing. You can start today |
| Output | Report #1 for the professor (target ~Oct 28) | Working code, tested on DEV |

**The two tracks do not wait for each other.** After T0 there is a decision point (called G2): if there is not enough room for improvement, Track B stops and the code becomes a demo. That risk is accepted.

### 1.3 The full roadmap (you are in Phase 2)

| Phase | What | API? | Who |
|---|---|---|---|
| 1 | Plan, professor said GO | - | done |
| **2a** | **Build no-API parts (this guide)** | **No** | **You** |
| **2b** | **Owner decisions + Sol review → freeze the experiment plan** | **No** | **Owner, Sol, Claude** |
| 3 | T0: grader check, replay of 10 published models, headroom test | Yes, ≤ $33 | Luna |
| 4 | Report #1 to professor (~Oct 28) | - | Claude |
| 5 | Add the LLM parts, tune on DEV only (≤ 3 prompt edits per method), audits | Yes, ≤ $20 | Luna + you |
| 6 | Freeze method plan v2-C, Sol review | No | Claude, Sol |
| 7 | Pilot on PILOT tasks (E3) → Report #2 (~Nov 10) | Yes | Luna |
| 8 | Final test on FINAL tasks (E4), experts, demo, writing | Yes | all |

---

## 2. Words you need

| Word | Meaning |
|---|---|
| **FAB** | FinancialAuditBench, the benchmark we use. 45 tasks |
| **Task** | One audit area (e.g. cash, debt, revenue) with its own files |
| **T** | The template workbook the agent must fill |
| **D** | The source documents (PDFs, Excel files). About 1,029 files across the benchmark |
| **P** | The task instructions / procedure |
| **W0** | The workpaper already produced by an agent (the thing we check). It may contain errors |
| **W_fresh** | A second workpaper rebuilt from scratch from D |
| **Block** | A group of cells that differ between two workbooks and are linked (same row, or one cell's formula uses another). Decided as one unit |
| **DEV / PILOT / FINAL** | Task splits: DEV = 8 tasks (`manufacturing_v1_01_*`), PILOT = 15, FINAL = 22. **You only touch DEV** |
| **Rubric / tests** | The hidden answer key of the benchmark. **You must never see it** |
| **CR / KR** | Correction rate / Corruption rate: share of wrong items fixed / share of right items broken |
| **Mock** | A fake LLM that returns canned answers so you can test code without the API |

---

## 3. Rules you must follow (information firewall)

This matters for the thesis. If the builder sees the answer key, the results are not valid.

**You MAY see (DEV only):** T, D, P, W0 of the 8 DEV tasks, and the plan files in `docs/plan/`.

**You MUST NOT open, copy, or ask about:**
- any `tests/` folder or `rubric.json` (they sit inside every task folder under `runs\...\data\fab\tasks\` and `review_tasks\`);
- any judge verdict or score, for any task;
- anything from PILOT or FINAL tasks;
- anything in `runs\FAB_P0_2026-10-06\A2_EVIDENCE\`, `A3_JUDGE\`, `A5_EXTRACTOR_V2\` (these hold results derived from the answer key). If you want to reuse code from there, ask Luna for a cleaned copy;
- `.env` files or API keys;
- the internet while building the method (design rule A3-08).

**Practical way to stay safe:**
1. **Do not browse the task folders yourself.** Ask the owner/Luna to prepare a clean folder `SHARE_TO_BUILD/` containing only T, D, P, W0 of the 8 DEV tasks (no `tests/`).
2. **Until that folder exists, build and test with small hand-made workbooks** (see Stage 2). This is how good unit tests are written anyway.
3. If you ever see something you should not have, **write it down and tell the owner**. Do not hide it. We log it and carry on.

**How data reaches you (export gate):**
- Before each delivery, an audit step scans the DEV files and puts anything suspicious in quarantine. Quarantined files are never delivered.
- Only a list of clean DEV files (the allowlist) is delivered. Each file has a hash and the delivery has an audit receipt. The package contains no scores.
- The package is opened in a fresh builder context. Do not mix it with older copies.

**Pre-grade snapshot (rule for you, SV2):**
- Grading is done by exactly two people: SV1 (the owner) and SV2 (you).
- Before you receive **any** grading packet, even the first practice set, everything you wrote that sets how the method or the baselines behave is frozen and hashed. This means decision rules, the B3 baseline, the fault-injector configuration, and prompts. The frozen copy is called `SV2_PREGRADE_SNAPSHOT`, and the owner logs a receipt.
- After the snapshot you may only change: deterministic infrastructure (reading files, comparing cells, statistics), the demo shell, and bug fixes that change no method parameter.
- Any change to a method or baseline parameter or prompt is written by the Luna builder session from DEV build-side material. You and SV1 only approve it with a pre-written checklist. Never pass PILOT criteria, scores, grading packets or comments to the builder.
- Practical meaning: finish and test your method and baseline code first, then tell the owner when it is ready to be frozen. The first grading packets arrive only after the snapshot receipt exists.

**Also:**
- Do not write prompts or tune parameters after reading criteria. Prompt/parameter changes later are drafted by the Luna builder session, and you only approve them.
- No Groq, no key rotation. The `AGENTS.md` file in `D:\GRADUATION_THESIS` belongs to another project. This project uses OpenRouter only, later, with keys the owner creates.

---

## 4. Setup (Stage 0, about half a day)

**Goal:** a clean place to work, and everyone understands the same thing.

Substeps:
- [ ] 0.1 Read: `README.md`, `HANDOFF.md`, and `docs/plan/01_PLAN_LOI_D4.md` **§2 only** (the EIR algorithm). The rest is not needed yet.
- [ ] 0.2 Read this guide fully, especially §3.
- [ ] 0.3 Clone the repo (private GitHub: `Dat071104/thesis-financial-workpaper-verification`) and create a branch `build/no-api`.
- [ ] 0.4 Create the code folders:

```
src/d4/
  extract/     # Stage 1: read D (PDF, xlsx) into searchable text
  workbook/    # Stage 2a: load workbook, recalc, read values
  align/       # Stage 2b: match sheets/rows, compare cells, build blocks
  evidence/    # Stage 3: evidence checker
  patch/       # Stage 4: apply fixes + decision logic
  baselines/   # Stage 5: B3 + error injector
  analysis/    # Stage 6: statistics
  llm/         # Stage 7: interface + MOCK only
  demo/        # parallel: ASK/VERIFY demo shell
tests/
  fixtures/    # small hand-made workbooks and docs
```

- [ ] 0.5 Set up Python (3.11+), LibreOffice (for recalculation; the benchmark uses 7.4.7, ask Luna for the exact install method on Windows), and `pytest`.
- [ ] 0.6 Agree with the owner on the working rules: one writer per folder, small commits, every function has a test.

**Done when:** folders exist, `pytest` runs (even with 0 tests), and you can open and recalc a sample xlsx with LibreOffice from a script.

**Milestone M0** = Stage 0 done.

---

## 5. The build, stage by stage

Each stage has: **goal → substeps → what you hand in → "done when" checklist.**
Stages 1–6 are independent enough to be split between two people.

### Stage 1: Read the source documents (D)

**Goal:** turn D (PDFs and Excel files) into text that code can search, with an exact address for every piece of text.

Why: later the evidence checker must confirm "this quote really exists in file X, page/sheet Y, cell/line Z".

Substeps:
- [ ] 1.1 For each **xlsx** in D: for every sheet, every cell, store: file, sheet, cell address, value, row header text, column header text, sheet title block (the rows above the header row).
- [ ] 1.2 For each **PDF**: extract text per page. Keep file, page, line.
- [ ] 1.3 Write one searchable index (JSON or SQLite) per task.
- [ ] 1.4 **Normalisation functions** (reused everywhere): numbers (`5%` = `0.05`, `(1,234)` = `-1234`, "1,234.50" strings → number), dates → ISO, text → trim + lowercase + single spaces. Scale words ("in thousands") only if the template header says so.
- [ ] 1.5 Write a coverage report: how many files could not be read (scanned PDFs, password-protected, etc.). **Do not hide failures.**
- [ ] 1.6 Tests: a fixture PDF and a fixture xlsx with known content; check the addresses.

**Hand in:** `src/d4/extract/`, `tests/`, and `reports/extract_coverage_DEV.md`.

**Done when:**
- [ ] a quote can be looked up and returns file + page/sheet + cell/line;
- [ ] normalisation tests pass on at least 30 hand-written cases;
- [ ] the coverage report lists every unreadable file with the reason;
- [ ] an earlier check on 30 PDFs + 10 xlsx found extraction works, so aim for a similar success rate and report it honestly.

### Stage 2: Compare two workbooks and build blocks (the core, no LLM)

**Goal:** given two workbooks (A = W0 and B = W_fresh) with the same template, output a list of **blocks** of differences.

**2a. Load and recalculate**
- [ ] 2.1 Recalculate both workbooks with LibreOffice. **Always compare calculated values, not formulas.**
- [ ] 2.2 Read each cell's value, number format, and formula.

**2b. Match sheets and rows**
- [ ] 2.3 Match sheets by name.
- [ ] 2.4 Row key = (sheet, values of the key columns). Key columns come from the **template's header and label columns** (never from the rubric).
- [ ] 2.5 Fixed template rows: key = (sheet, row number).
- [ ] 2.6 Duplicate keys: add a suffix in order of appearance. If the order is not stable between the two workbooks, mark `ALIGN_AMBIGUOUS`.
- [ ] 2.7 Rows in only one workbook: `ROW_ADDED` / `ROW_MISSING`.

**2c. Compare cells**
- [ ] 2.8 Numbers differ if `|a − b| > 0.5 × 10^(−d)`, where `d` = displayed decimals (default 2).
- [ ] 2.9 Normalise before comparing (Stage 1.4). Dates → ISO. Text → trim/case/spaces.
- [ ] 2.10 Same value but different formula: **not** a difference. Put it in a `LATENT` list (reported, not judged).

**2d. Build blocks**
- [ ] 2.11 Block = connected group of differing cells, linked by (a) same row, or (b) formula dependency (precedent/dependent). Each cell belongs to exactly one block.
- [ ] 2.12 A block containing an `ALIGN_AMBIGUOUS` cell is `UNRESOLVED`, W0 is kept.
- [ ] 2.13 Output per block: location, row context, value A, value B, type of difference.

**2e. Hide the source (for later)**
- [ ] 2.14 A function that randomly labels the two versions "A" and "B" per block, using `seed = hash(task_id, block_id, 20261008)`, and numbers are formatted identically so the format does not give the source away.

**Tests (very important):** hand-made workbook pairs for each case:
duplicate keys; added row; missing row; formula reference; percent vs decimal; number in brackets; scale in header; same value with different formula; unstable order.

**Hand in:** `src/d4/workbook/`, `src/d4/align/`, tests, and `tests/fixtures/pairs/`.

**Done when:**
- [ ] every case above has a passing test;
- [ ] running twice on the same input gives byte-identical output (deterministic);
- [ ] it runs on all 8 DEV tasks without crashing (needs `SHARE_TO_BUILD/`; the workbooks come from the owner/Luna);
- [ ] **alignment audit prepared:** a script that picks 50 random blocks (seed `20261009`) into a sheet for a person to check. Target **≥ 95%** blocks matched correctly. Do not tune after the plan is frozen.

### Stage 3: Evidence checker

**Goal:** given a claim "block X should be value V because of this quote", check the claim with code. **No LLM here, except TEXT (stub).**

Input format (what the LLM will return per block, later):

```json
{
  "forced_choice": "A",
  "verdict": "A_SUPPORTED | B_SUPPORTED | BOTH_UNSUPPORTED | CANNOT_DETERMINE",
  "evidence_level": "STRONG | WEAK | NONE",
  "self_confidence": "HIGH | MEDIUM | LOW",
  "evidence_type": "VALUE | COMPUTED | TEXT",
  "citations": [{"file": "...", "page_or_sheet": "...", "cell_or_line": "...", "quote": "≤ 300 chars"}],
  "operands": [], "expression": ""
}
```

Substeps:
- [ ] 3.1 **Common check:** the file belongs to D, and the (normalised) quote exists in that file/page/sheet's extracted text.
- [ ] 3.2 **VALUE check:** the chosen value appears in the quote after normalisation, **and** the context matches: at least one label of the block (account, customer, vendor) appears within the allowed scope. Scope for xlsx: the quote, the same row, the header cell of the same column, or the sheet title block above the header row. For PDF: the quote or the same page. If the block has a period (year/date), the period must also appear in that scope.
- [ ] 3.3 **COMPUTED check:** every operand must be a valid VALUE citation. The `expression` may only use `+ − × ÷ SUM ROUND ABS` and operand references. Recompute and compare with the chosen value within the tolerance of Stage 2.8.
- [ ] 3.4 **TEXT check:** write only the **interface** (a function that takes the quote and options A/B and returns "A / B / undecided"). The real version calls an LLM later. For now, plug in the mock.
- [ ] 3.5 **Downgrade rule:** if a check fails, `evidence_level` drops one step (STRONG → WEAK → NONE). **Log the level before and after.**
- [ ] 3.6 Record both rates later on DEV: wrongly rejected (good evidence, rejected) and wrongly supported (bad evidence, accepted), per scope type. For now make the code able to report them.

**Hand in:** `src/d4/evidence/`, tests with a fixture D.

**Done when:**
- [ ] hand-made good and bad citations for VALUE, COMPUTED and TEXT behave as expected (at least 10 each);
- [ ] a quote that is not in the file is always rejected;
- [ ] a correct derived value (e.g. sum of two cells) passes COMPUTED even though the number is not written anywhere;
- [ ] an expression using a forbidden operation is rejected.

### Stage 4: Patch applier and decision logic

**Goal:** turn block decisions into a repaired workbook and a final label.

Block rule:

| Condition | Block result | Workbook |
|---|---|---|
| Chose the version ≠ W0, verdict supports it, evidence level = STRONG after checks | **REPAIR** (write the value and formula from W_fresh) | changed |
| Chose W0 | **ACCEPT** | unchanged |
| Anything else | **UNRESOLVED** | unchanged, flagged |

Workbook rule:
- ≥ 1 block UNRESOLVED → **ESCALATE** (other repairs are still kept);
- no UNRESOLVED but ≥ 1 REPAIR → **REPAIR**;
- otherwise → **ACCEPT_SCOPED** (it only means "no unresolved difference in what we compared", **not** "the workbook is correct").

Substeps:
- [ ] 4.1 Write each REPAIR block into a copy of W0.
- [ ] 4.2 Recalculate.
- [ ] 4.3 Validity check: the file opens; no new `#REF!` / `#VALUE!`; sheet and column structure unchanged (except rows of `ROW_ADDED` blocks).
- [ ] 4.4 If the check fails, undo that block and mark it `UNRESOLVED (PATCH_FAIL)`.
- [ ] 4.5 Failure handling (fail-closed): a failed batch retries once, then its blocks become `UNRESOLVED (INFRA)`; if there is no valid workbook, output = W0 with status `INFRA_FAIL`. Limits: at most 10 blocks per batch, 6 batches per task, anything beyond → `UNRESOLVED`.
- [ ] 4.6 Output **F** = list of blocks with location, value before/after, decision, citations.

**Hand in:** `src/d4/patch/`, tests, and one end-to-end example.

**Done when:**
- [ ] each row of both rules above has a test;
- [ ] a deliberately broken patch (creates `#REF!`) is rolled back;
- [ ] the original W0 file is never modified (compare hashes);
- [ ] the decision log can be read by a non-programmer.

### Stage 5: Baseline B3 and the error injector

**Goal:** a simple **non-LLM** baseline that checks only arithmetic (footing, cross-footing, formula consistency), plus a tool to plant known errors so we can test it.

Substeps:
- [ ] 5.1 **Error injector:** takes a W0 copy and plants footing, cross-footing and formula errors. Random seed `20261009`. Keep a log of exactly what was planted.
- [ ] 5.2 **B3:** detects and fixes those arithmetic errors.
- [ ] 5.3 B3 must not touch anything outside its stated scope (numeric consistency only).
- [ ] 5.4 *(optional, only if precision ≥ 0.90 on 30 hand-checked pairs)* tie-out of W0 labels to tables in D.

**Done when:**
- [ ] **B3 fixes 100% of the planted errors.** If not, B3 is a "straw baseline" and the comparison with EIR would be unfair;
- [ ] B3 changes nothing on a workbook with no planted errors.

### Stage 6: Statistics scripts

**Goal:** the code that will compute results is written and tested before any real result exists.

What to compute (per task, then pooled; the unit of analysis is the **task**):
- CR, KR, FFP, H_CR, G_R, FSRM_count, REVERT_RISK, KR_RECOV (definitions in `docs/plan/01` §5 and `23` §5.4);
- one-sided p-value by **sign-flip test** over tasks (all 2^n flips if feasible, else ≥ 100,000 flips, seed `20261010`);
- 95% CI by inverting the test; sensitivity with a task-cluster bootstrap (B = 10,000, percentile);
- power simulation (≥ 2,000 runs, seed `20261013`).

Substeps:
- [ ] 6.1 Write the functions.
- [ ] 6.2 Write a **synthetic data generator** (fake per-criterion results with known true effects). **You will test only on fake data. You never see real verdicts.**
- [ ] 6.3 Coverage test: the nominal 95% CI must cover the true effect **≥ 93%** of the time in simulation.
- [ ] 6.4 Edge cases: task with zero errors, all tasks equal, tiny sample.
- [ ] 6.5 Input/output schema written down (CSV columns), so Luna can feed real data later.

**Done when:**
- [ ] results reproduce exactly with the same seed;
- [ ] coverage ≥ 0.93 at nominal 0.95;
- [ ] hand-computed small example matches the script.

### Stage 7: LLM interface with a mock (the "ready for API" stage)

**Goal:** the whole pipeline runs end-to-end **with a fake LLM**. Then swapping the mock for the real model is a config change.

Substeps:
- [ ] 7.1 Define one interface: `adjudicate(blocks_text, task_context) -> list[BlockDecision]` and `text_support(quote, optionA, optionB) -> A|B|undecided`.
- [ ] 7.2 Write a **mock** that returns canned answers, including bad ones (invalid JSON, missing citation, wrong file, forced_choice missing).
- [ ] 7.3 Write the **schema validator** for the JSON in Stage 3, with `forced_choice` required even when the model abstains.
- [ ] 7.4 Every call must write a log line: id, time, tokens, cost, latency, finish reason. The API client itself is **not written in this phase** (Luna/owner provide it later); only the log format is.
- [ ] 7.5 Run the full chain on the DEV tasks with the mock: W0 + W_fresh → blocks → mock decisions → evidence check → patch → label → decision log.
- [ ] 7.6 Write `READY_FOR_API.md`: what is done, what is not, known issues, and what each remaining LLM piece needs (adjudication prompt, TEXT check, FRESH run, BLIND-CHECK).

**Done when:**
- [ ] the full pipeline runs on all 8 DEV tasks with the mock, no crash;
- [ ] every bad mock answer ends in a safe state (UNRESOLVED or INFRA, never a silent change);
- [ ] a grep over the repo finds **no API key, no `.env` reading, and no network call** in `src/`.

### Parallel stage: Demo shell (optional, do not let it eat the schedule)

- [ ] D.1 A simple UI/CLI with two functions: **ASK** (question about the files) and **VERIFY** (run the pipeline).
- [ ] D.2 Show per block: location, before/after, decision, cited source. Keep the original W0 immutable, write the repaired file as a new version, keep an approval log.
- [ ] D.3 The engine behind VERIFY will be the Track B code. Until then it uses the mock.
- [ ] D.4 **Do not claim** anything in the demo that the experiment has not shown. (No "never damages correct content".)

---

## 6. Milestones and what "done" means

| Milestone | Content | Proof (what you hand in) |
|---|---|---|
| **M0** | Setup done | folders + `pytest` runs |
| **M1** | Stage 1 (read D) | coverage report + tests green |
| **M2** | Stage 2 (compare and blocks) | tests green + deterministic + 50-block audit sheet ready |
| **M3** | Stage 3 + 4 (evidence + patch) | tests green + end-to-end example on fixtures |
| **M4** | Stage 5 + 6 (B3 + statistics) | B3 100% on planted errors; CI coverage ≥ 0.93 |
| **M5** | Stage 7 (mock pipeline) | full run on 8 DEV tasks + `READY_FOR_API.md` |
| **M6** | Review package | see §8, sent to the owner, then to Luna/Sol |

**Suggested order if two people share the work:** one person takes Stages 1, 3, 7; the other takes Stages 2, 4. Stages 5 and 6 can go to whoever finishes first. Dates are not fixed yet; the owner will set them (the professor wants results soon, so speed matters).

---

## 7. What the owner and Sol are doing meanwhile (so you know what is "not yours")

| # | Item | Meaning | Blocks you? |
|---|---|---|---|
| OD-T0-1 | Third judge model (`gemini-4-argon`) | **Decided: not in T0.** Deferred to the next plan (v2-C) as a candidate sensitivity check, because the T0 budget cap is tight | No |
| OD-T0-2 | Add about $60 credit, create 2 limited keys | Money for T0 ($33 cap) and BUILD ($20 cap). Done **last**, after the partner package has been sent | **Not yet (no API)** |
| OD-T0-3 | Send the review prompt to Sol (`24`) | **Done.** Sol reviewed on 10/22 (0 fatal, 10 major, 4 minor); all accepted and being applied | No |
| OD-T0-4 | Who grades what | **Decided: exactly two graders, SV1 (owner) and SV2 (you)**, with the strict pre-grade snapshot rule for you (see §3) | Yes, for timing: freeze your method/baseline code before the first grading packet. Also affects the Stage 2 audit |
| OD-T0-5 | Tell the professor the timeline | Report #1 ~Oct 28 | No |

After Sol's review (done 10/22), the fixes are applied, Sol does a short closure check, and then the plan is **frozen** (hash recorded). Funding comes last, and then Luna can start T0. A builder prompt for Luna will describe how Luna joins Track B.

---

## 8. Final package to hand in (M6 checklist)

Put everything in `deliverables/build_noapi_<date>/` and tick all:

- [ ] Code in `src/d4/`, all tests passing (`pytest` output saved).
- [ ] `READY_FOR_API.md` (done / not done / known issues).
- [ ] `reports/extract_coverage_DEV.md`.
- [ ] Alignment audit sheet (50 blocks, seed 20261009) ready for a human.
- [ ] B3 test log (planted errors vs fixed).
- [ ] Statistics script + simulation log (coverage ≥ 0.93).
- [ ] One end-to-end example (input pair → blocks → decisions → repaired file → decision log).
- [ ] A short list: **every place where the plan was unclear and you made a guess.** Do not guess silently: write it down.
- [ ] Confirmation that you did not open `tests/`, rubric, verdicts, PILOT or FINAL. If you did, say what and when.
- [ ] `sha256` list of all delivered files.

Then: owner → Claude (review) → Sol (optional) → Luna (adds the API client and runs the LLM stages on DEV with the $20 key).

---

## 9. When in doubt

- **Missing information** (where is W0? what is the exact LibreOffice version?): ask the owner. Do not invent. A guess that gets baked into code is hard to remove later.
- **Plan says one thing, you think another:** write it in the "unclear places" list. Do not change thresholds or definitions (MME, NIM, split, gates). They are frozen.
- **Something is slow or breaks on Windows** (Docker is flaky here; LibreOffice paths; long commands): note it, ask for the known patches.

---

## Appendix A: Key numbers (do not change)

| Item | Value |
|---|---|
| DEV tasks | 8 (`manufacturing_v1_01_*`: accounts_payable, accounts_receivable, cash, debt, fixed_assets, je_completeness, je_risk_testing, revenue) |
| PILOT / FINAL | 15 / 22 tasks. Not yours |
| Number tolerance | `0.5 × 10^(−d)`, `d` = displayed decimals, default 2 |
| Max blocks per batch / batches per task | 10 / 6 |
| Seeds | blind labels 20261008; injector + 50-block audit 20261009; sign-flip/bootstrap 20261010; power 20261013 |
| Alignment audit target | ≥ 95% of 50 blocks correct |
| B3 target | 100% of planted errors fixed |
| CI coverage target | ≥ 0.93 at nominal 0.95 |
| Models (later, not now) | agent `gpt-6-luna` (medium effort); judge `gpt-5.6-luna`; second judge `claude-sonnet-5.5` |

## Appendix B: Where to read more

| Need | File |
|---|---|
| Method algorithm | `docs/plan/01_PLAN_LOI_D4.md` §2 |
| Metrics and stats | `docs/plan/01_PLAN_LOI_D4.md` §5, §8; `docs/plan/23_PREREG_V2_T0_2026-10-19.md` §5 |
| Fast-track plan and schedule | `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md` |
| Track B rules and access | `docs/plan/23_PREREG_V2_T0_2026-10-19.md` §6, §8 |
| Architecture diagram | `deliverables/partner/22c_*` |
| Previous partner pack | `deliverables/partner/22b_NextStep_PARTNER_2026-10-19.pdf` |

> Some plan files are written in Vietnamese. If something is unclear, ask the owner to translate that section.
