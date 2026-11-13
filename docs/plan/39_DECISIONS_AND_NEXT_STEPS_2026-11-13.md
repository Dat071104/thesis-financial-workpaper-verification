# 39. Decisions after T0 and spike Part C, and the path to the Study 2 gate

> **Written by:** Claude (plan owner), 13 Nov 2026.
> **Readers:** the two students (SV1 Dat, SV2 Pai) and later sessions.
> **Status:** DECIDED by the owner in chat on 13 Nov 2026. The decisions:
>
> - **A2 (§1.1).** CR-06 is the eligibility rule for Studies 2, 2b and 3.
>   - The supervisor is informed afterwards. If the supervisor rejects it, A1 applies automatically.
> - **B1 (§1.3).** History is kept.
>   - Credit wording in the thesis: Parts A and B by Pai; later work by Dat and Pai with AI assistance, disclosed in the AI-use appendix.
> - **C2 (§1.4).** The 150-item human audit is re-drawn.
> - **Addendum 38b, option (a) (§2.2 item 2).**
>   - Census of every judge-flagged break, mixed with blinded controls.
>   - Human confirmation is reported on all judge-flagged cases. KR itself stays judge-based.
> - **Preparer pilot.** Prepared inside spike Part E, with no model call.
>   - Before any call, a cost estimate against the Study 2 budget (v4.1 §5.4: $40 ceiling, first tranche $8) goes to the owner for GO.
> - **Commit and push.** Allowed after a review of history and file list. No PDFs.
> **Inputs:**
> - the T0 hand-off, verified on disk (`HANDOFF.md` §0b);
> - `spike/p-gen-1` @ `42d81ee` (`build/spike/PHASE_C_REPORT.md`);
> - plan v4.1 §5.5 and §10, and v4.2 delta §6;
> - addendum `38`;
> - a GPT cross-review of 13 Nov, relayed by the owner (corrections adopted below, marked GPT).

## 0. Where the thesis stands (claims we can make today)

| Part | Status | What we may say | What we may not say yet |
|---|---|---|---|
| Study 1 / T0 | Done (`T0_DONE` 12 Nov) | On FAB DEV/PILOT, under the registered setup, review (B1-NEW) fixed 12/33 error criteria and broke 2/234 correct ones (judge-based). Redoing from scratch (FRESH) fixed 24/33 and broke 10/234. G1 PASS: the judge agrees with two human graders on 29/30. G2 GO: humans confirm real repair headroom inside the G2 frame. | That the break rate is human-confirmed (addendum `38` M3: the G2 frame contains only W0-failed criteria). That any model ranks above another (2 of 10 qualified; descriptive only). |
| Step 3 spike | Parts A to C done; D, E, W6 due 22 Nov | We can build exact-gold tasks whose displayed evidence suffices, for some cell families. The label is NARROW (provisional) under the original rule. | A final spike label, checker results, preparer error rates, or yield of natural wrong drafts. |
| EIR (`build/sol-dev`) | Built, mock-tested only | The method exists and its plumbing is tested. | That EIR improves anything. 140 mock tests are not evidence. |
| Study 2 / 2b | Gated (15 Dec) | Design and gate. | Results. |
| Study 3 | Future / conditional | Design note `07`. | Anything empirical. |
| RQ4-VN | Planned (corpus freeze 30 Nov) | Design. | Results. |

**Defence answer to "what have you shown?" (GPT; adopted):**

> "On FAB DEV/PILOT with the registered setup, review fixed 12/33 error criteria and broke 2/234 correct ones, judged by an LLM judge validated against two human graders. Redoing from scratch fixed 24/33 and broke 10/234. Humans confirmed that real repair headroom exists in the G2 frame. The break rate is still judge-based. The spike shows we can build tasks with exact answers for selected cells. Studies 2 and 2b test whether seeing the draft, and our EIR method, give a better trade-off."

**Contribution framing.**
- What we claim:
  - the state-transition measurement on FAB: fix and break reported together, with a measured judge-noise floor;
  - the lineage-to-visible-evidence construction of exact-gold tests;
  - the checker assay (K4-D);
  - RQ4-VN;
  - and, only if 2b shows it, the component-level EIR result.
- Fix and break rates as such have precedent (addendum `38` X2 cites arXiv 2604.18245). Do not present the two rates as new.

## 1. Decisions (owner to confirm)

### 1.1 A2: CR-06 for the next studies; the spike label stays NARROW

- **Decision.**
  - Studies 2, 2b and 3 register CR-06 as their eligibility rule in their own pre-registration (PREREG-G), before any of their data exist.
  - The spike keeps NARROW (provisional) as its label. CR-06 does not change it, and the 13 and 21 AMBIGUOUS packs stay unsolved.
- **Rationale wording** (GPT correction): CR-06 selects "the in-period transaction population that a re-performance test of the audited year targets".
  - Do not write "auditors only test in-period transactions". Cut-off procedures deliberately look at transactions on both sides of the period end.
- **Evidence for registering it:**
  - it is value-blind (it reads only the displayed date and period label);
  - it was written after the DEV funnel and then met its pre-declared criterion on 20 untouched CONFIRM seeds: 0 value mismatches, 0 exactness failures and 0 display failures among 16,923 in-scope cells.
  - Disclose that it was written after the first funnel.
- **The supervisor is consulted first** (A3 is a consultation step, not a third design). The question is already in midterm ch8. If the supervisor says no, A1 applies:
  - Studies 2/2b run on COPY + AGGREGATE;
  - the Study 3 held-out-template test is dropped and that is disclosed.
- **Reporting rule for Study 2/2b under A2** (correction: a COPY + AGGREGATE subset of the CR-06 sample does **not** reproduce the original-rule sample, because CR-06 also changes which invoices are chosen and adds staffing COPY):
  - primary results per family × industry, then pooled;
  - one robustness view without ARITHMETIC (its purpose: show ARITHMETIC does not drive the pooled result);
  - every target tagged with whether the original rule would also have selected it, and results reported on that tagged subset.
- **Study 3 under A2:**
  - a held-out ARITHMETIC family exists only in manufacturing, so read it next to the seen families on new manufacturing binders;
  - limit the claim to these synthetic templates, with no transfer claim to real audits.
  - Under A1, an unseen-preparer test may remain if the data allow.

### 1.2 Part D lock before any held-out seed exists (Pai's work; sent in the 13 Nov update)

Correction to my message of 13 Nov: COMPUTED cases are not ARITHMETIC-only. AGGREGATE targets are multi-operand sums, so they produce COMPUTED claims under either rule. ARITHMETIC adds mixed operations (×, −, +) and is the valuable extra.

Before generating or opening the held-out range 7,100,200–7,100,299, commit a short `PART_D_LOCK.md` with its sha256 in `CHECKER_FREEZE.json`. It fixes:
1. which selection rule is primary for the suite (A2: CR-06), and that every case is tagged `original` / `cr06`;
2. how cases are assigned to VALUE / COMPUTED and to decoy kinds;
3. the report tables (per checker × suite × decoy kind × VALUE/COMPUTED × rule tag).

v1.5 does not support COMPUTED claims.
- Report "not supported" for v1.5 on COMPUTED.
- Do not count it as a loss that makes v2 look better.
- Compare v1, v1.5 and v2 on VALUE. On COMPUTED, compare v1 and v2 only.

DEV-suite work can continue now.

### 1.3 B1: keep the Git history, separate identities from now on

- **No rewrite and no force-push.**
  - The submitted midterm and the receipts cite `42d81ee`, `2817d50`, `f4a6b7c` and `00542c1`.
  - A rewrite breaks those links and cannot recall copies that already exist.
- Commits `e083f11` and `3023c53` carry Pai's author name. From `9bf73c2` on, commits carry the owner's Git name with an AI `Co-Authored-By` trailer. This is disclosed in `README_PAI`, `SOLVER_PROVENANCE` and midterm AppD.
- **From now on:**
  - AI-made commits use a distinct author name (for example `AI agent (Claude) for <student>`);
  - each student commits under their own identity;
  - the commit message names the student who reviewed the change.
- **What the committee will ask** is not who typed a commit, but what each student decided, did and checked. Each student keeps one result they can rerun alone and one error they caught and can explain. Plan v4.1 already has a K12 witnessed rerun.

### 1.4 C2: re-draw the 150-item human audit; D: record Pai's facts

- **Why C2.** The three solver-answer files (gold-equivalent for SOLVED_MATCH cells) were added in `c69090e` and deleted in `e8f5f1a`. Both commits are ancestors of the branch head, so anyone with repository access can still read them.
  - The repository is private, and nothing shows that anyone opened them.
  - The old packet is still no longer blind: 90 PRIMARY items and 60 CR06_ONLY items.
- **The re-draw**, from a fresh DEV-range seed batch reserved for this audit:
  1. Write the strata before generating: five non-degenerate family × industry strata, 30 each, with the PRIMARY / CR06_ONLY split stated.
  2. Keep the key and all solver output outside Git (`private/` only). Add a test that fails if any solver-answer file is tracked.
  3. Each grader labels independently. Lock both label sets (hash receipt) before anyone compares or reconciles, as in T0-R35.
  4. Report the PRIMARY and CR06_ONLY groups separately.
  5. Claim: "the human audit checks whether solver-accepted packs justify the gold". It does not estimate the quality of every pack.
  6. Fix the GRADER timer first if GRADER is used. Its `minutes` column did not measure grading time in T0.
- **D, facts already provided** (owner, 13 Nov): Pai's Python and package versions exist; Pai used no AI coding tool for Parts A and B; labelling was manual; SV2 confirmed the exposure row personally.
  - **To do:** attach Pai's environment receipt to `build/spike/`, and record two dated confirmations, kept separate: (a) authorship of the A/B code, (b) the human labels and the exposure row.
  - Do not ask Pai again.

## 2. Changes to the plan

### 2.1 What stays as designed (v4.2)

- Study 1 as run: fix and break together, judge-noise floor, cross-model RQ1a as a descriptive table ("2 of 10 qualified", no ranking).
- Study 2 symmetric (one wrong-draft and one correct-draft target per binder), exact gold, judge-free, the Δ(π) curve with registered sign cases.
- Study 2b EIR arms R / F / E / E−c, with "break rate EIR vs R" as primary.
- K4-D checker assay with v1.5 as the honest baseline.
- RQ4-VN with the metadata confound removed.
- Study 3 kept as a conditional extension unless the supervisor requires it.

### 2.2 What changes

1. **Study 1 wording.**
   - Remove "human-confirmed breaks" from the Study 1 row of the master plan and the thesis. KR is judge-based.
   - Add that B0-REJUDGE (0/234 on unchanged drafts) is a noise floor for unchanged text. It does not rule out the judge reacting differently to edited text.
2. **Optional Study 1 addendum: break confirmation.** Recommended, $0, about 2–3 h per grader. This is the cheapest way to make the main Study 1 contrast (FRESH breaks about 5× more) human-backed.
   - **Design:**
     - all judge-flagged breaks (B1-NEW 2, FRESH 10; a census, so "census" may be said);
     - mixed with an equal number of judge-unflagged correct-cohort controls, so that graders cannot tell flags from controls.
   - Register it as addendum 38b before any label exists. Run it after P1 parity.
   - Report flags, reviewed, confirmed and unresolved (addendum `38` M3 already specifies this form).
3. **Study 2 claim scope.**
   - Targets are shown as lineage-selected evidence packs, because the answer is printed elsewhere in an open binder for most families (shortcut scan).
   - The claim is "review when the evidence is supplied". It is not "finding evidence in a binder", and the thesis says so.
4. **Red-team record.** Add a one-page forecast check to `evidence/REDTEAM_2026-11-01/`:
   - **held:** multi-model replay is too thin for a headline; exact gold needs displayed derivability; EIR needs its own test with strong baselines;
   - **failed:** G2 GO happened, against several panels' expectation; two R3-02 gold examples are unusable as written;
   - **unverified:** point forecasts (grades, pass probability, costs, "close to frontier").
   - The 38 persona reports are a stress test by one model family plus a GPT cross-review. They are not independent human review.
5. **Supervisor records.**
   - The 8 Nov roadmap leaves Step 1 open, while the midterm marks it complete and still asks for minimum-scope confirmation in ch8.
   - The only written GO in the repo is ruling `22` (19 Oct, T0).
   - Collect dated supervisor records for: v4.2 minimum scope, the faculty AI-use rule, the defence date (March or May), CR-06 and Study 3.

## 3. Path to the Study 2 / 2b gate

Gate conditions (plan v4.1 §5.5 and §10; 15 Dec, or 1 Dec if the defence is in March). All must hold:

| # | Condition | Current state | What closes it |
|---|---|---|---|
| G-a | Spike validity | Part C NARROW, D/E/W6 open | Spike report 22 Nov, C2 audit done, A2 ruling |
| G-b | ≥ 40 eligible targets projected | Pack yield 13.6 per DEV binder under CR-06 (12.35 CONFIRM), capped at 6 per family by the selection rule; natural wrong drafts unknown | Preparer pilot (100 DEV payloads × 2 cheap models, $1–3, **owner GO**) gives the natural error rate and anchor (a) |
| G-c | Measured cost fits the first $8 tranche | Unknown | Same pilot plus token estimate |
| G-d1 | ≥ 11 h/week per student, measured 2 Nov–13 Dec | **No hours log found in the repo** (one may exist elsewhere) | Start a weekly log now (D2 record); fill back 2–13 Nov from commits and chat dates, marked as reconstructed |
| G-d2 | ≥ 25 pages of student-written draft (background + methods) in version history | Midterm text is AI-drafted; the students rewrite | Students write in their own voice in a tracked folder, about 1.5–2 h per page; **highest risk** |
| G-d3 | RQ4 frozen; Study 1 on schedule | Study 1 done; RQ4 not started | Corpus freeze 30 Nov, question freeze 12 Dec |

**Calendar (May defence default):**

| When | What | Who |
|---|---|---|
| 13–15 Nov | §1 confirmed (13 Nov). Update sent to Pai: `deliverables/team/PAI_DECISIONS_AND_ROADMAP_UPDATE_2026-11-13.md` (the spike, Parts D, E, W6 and the C2 re-draw, is Pai's work; Pai tells Dat before any merge). Addendum 38b draft is in `docs/plan/38b_STUDY1_BREAK_CONFIRMATION_DRAFT.md`. T0-R38 (T0 items in `HANDOFF.md` §0b) comes next | owner, Claude |
| by ~19 Nov (midterm meeting) | Supervisor questions (§2.2 item 5); professor progress report with the T0 results | owner, Claude drafts |
| now → 13 Dec | Hours log weekly; student-written draft pages | both students |
| by 22 Nov | Spike D, E, W6 report with `PART_D_LOCK.md`; C2 packet built | Pai |
| by 25 Nov | Addendum 38b registered (if chosen); P1 parity run ($0) | Claude, executor |
| ~23–27 Nov | Preparer pilot, after owner GO | executor |
| by 29 Nov | C2 human audit labelled, locked, reconciled | both students |
| 30 Nov | RQ4 corpus freeze | SV2 leads keys |
| by 10 Dec | PREREG-G for Study 2/2b frozen (CR-06, reporting rules, sign cases), before TEST seeds exist | Claude drafts, students approve |
| 12 Dec | RQ4 question freeze | both |
| 15 Dec | GO / STOP Study 2 + 2b | owner, from the gate table |
| by 20 Jan | Study 2 + 2b run and analysis | — |

If the gate fails: the thesis keeps Study 1 (with 38b if run), K4-D, RQ4-VN and the spike as its contributions. Present the narrower scope to the supervisor. The 30 Study 2 hours go to writing.

## 4. Housekeeping

- **Backup risk.**
  - Local `main` (`1f2f16b`) is 45 commits ahead of GitHub `main` (`6ee6b1f`).
  - The rulings T0-R36/R37, prompts 37–41, the red-team folder and the report sources are untracked.
  - Commit and push when the owner says so (no PDFs unless allowed).
- Restore Codex `config.toml` from `config.toml.pre-T0-20261110`.
- Explain T0-R20-UNREADABLE after T0, as planned.
