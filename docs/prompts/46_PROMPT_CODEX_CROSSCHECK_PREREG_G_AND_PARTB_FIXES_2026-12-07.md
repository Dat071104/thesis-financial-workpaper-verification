# Prompt 46: Codex cross-check of PREREG-G (gate R5) and of the 7 Dec Part B fixes

> **For:** Codex, in `D:\GRADUATION_THESIS`.
> **Written by:** Claude (plan owner), 7 Dec 2026.
> **Run only after:** the fresh-session Claude review (prompt 45) is recorded in `d4-spike/build/spike/GATES.md` with "R5 Claude review: READY FOR CODEX". If it is not, stop.
> **Output folder:** `Thesis-financial-workpaper-verification/evidence/CROSSCHECK_PREREG_G_<date>/` (`REPORT.md` plus command logs). Write in English.

## 0. Rules

1. **Never** read or print `.env` files or API keys. Make no model, provider or paid API call. Public web reads are allowed only for the arXiv pages in Part B.
2. **Never open:**
   - `d4-spike/private/`;
   - `_sealed/`, `ORDER_KEY.json`, `FRAME.json`, `PARITY_FLAGS.csv` rows;
   - `d4-spike/build/spike/c2_lock/*.csv`.

   You may hash files.
3. **Never run:**
   - a Study 2 TEST seed (7,230,017–7,230,216);
   - a held-out seed;
   - `--heldout`, `handin`, `lock`, `finalize`;
   - any pilot, preparer or reviewer runner.

   Any local computation runs in a scratch directory outside both worktrees.
4. **Never edit** repository files except your output folder. Do not commit, and do not push.
5. `AGENTS.md` (Groq key rotation) does not apply.
6. Label every finding V (checked), R (recorded, not repeated) or NOT VERIFIED (with the reason). Give each issue a severity: BLOCKER, MAJOR or MINOR.

## Part A: PREREG-G

File: `Thesis-financial-workpaper-verification/docs/plan/40_PREREG_G_STUDY2_2B_2W_DRAFT_2026-12-07.md` (r2 or later), with the "R5 Claude review" block in `GATES.md`.

1. **Sources.** Trace every † parameter to its source:
   - v4.1 §5;
   - the v4.2 delta §1–2;
   - PC-1 to PC-17;
   - E-3/CR-06.

   Flag any parameter with no source, and any that contradicts a source.
2. **Prospectivity.**
   - Confirm from git history (both repositories) that no file under `d4-spike/` or `spike_out/` contains Study 2 TEST seeds or reviewer outputs. Use a filename and seed-number scan of tracked files and of the local ignored outputs; listing names is enough.
   - Give the commit times of PREREG-G drafts r1 and r2 and of the freeze candidate.
3. **Numbers.** Recompute:
   - the call counts at N = 117 (2,280; 936; 468; ≤ 936; 1,080; r2: 40 for DEV calibration and 468 for R+);
   - the cost upper estimate (r2: $25.20 × 1.2 ≈ $30.2; r1 was $23.10 × 1.2 ≈ $27.7);
   - the G-b forecast table (39/78/117, with marginal Wilson sums) from the committed `PILOT_BINDER_FORECAST.txt`.

   Re-run `study2_power_sim.py` in scratch and compare its output with the committed `STUDY2_POWER_SIM.txt` byte for byte. Also re-run `Thesis-financial-workpaper-verification/evidence/POWER_SENSITIVITY_2026-12-07/study2_power_sensitivity.py` and compare it with its `SENSITIVITY_OUTPUT.txt`. If the numpy version differs, values may move by Monte Carlo error; report the versions. Check that every power or MDE statement in PREREG-G is conditional on named assumptions (§8.6).
4. **Rules.** For each item, state whether it is complete, unambiguous and executable:
   - the eligibility rule;
   - the target draws, including the fallback level;
   - the six-prepared-cells rule;
   - the headroom rule and the harder regime;
   - the wording rule;
   - the π\* sign table;
   - the 2b preservation policy and the checker scope;
   - the 2W design;
   - the taxonomy codebook;
   - the timing protocol;
   - the cut order (r2: nine items);
   - r2 additions: the DEV noise calibration (§6.7), the model-change rule (§7.7), the INVALID cause (§4.5), the Study 3 seal (§3.8), the adoption and transition diagnostic with the H decomposition (§8.12), R+ with its preflight limit, compute reporting and claim rule (§9), and the five-line wording rule (§8.5).
5. **[FILL AT FREEZE] and [OPEN].** List every remaining one. For a freeze candidate, the list must be empty, and each filled hash must match its file (hash the prompt templates, config, code and tests).
6. **Consistency.** PREREG-G must agree with plan 08 (revised 7 Dec), `PLAN_ROADMAP_OFFICIAL.md` §2.4 C and `THESIS_ROADMAP_2026-12-05.html`.

## Part B: the 7 Dec fixes to Part B of prompt 43

Inputs:
- your earlier `evidence/CROSSCHECK_STEP3_CLOSE_2026-12-07/REPORT.md`;
- plan 08 §10, which maps each B item to its change.

1. For each of B1–B7, record FIXED, PARTLY FIXED or NOT FIXED, with the evidence. Check plan 08, `PLAN_ROADMAP_OFFICIAL.md`, the HTML and the re-exported PDF (extract the PDF text).
2. **Literature.** Plan 08 §9 now cites the full texts. Verify against the arXiv HTML full texts:
   - 2604.01029, Tables 1–2: the content effects +4.5, −3.0, +1.8, −2.4, −3.1, −7.9 in the primary setting; the CMU affiliation;
   - 2602.04288 §2.1 and §3.1: 10–20% on math for most open-weight reasoning models; explicit labels; the symbolic verifier;
   - 2602.02416 §6.1: "fixes more than it breaks", 10.8% versus 3.9%;
   - (r2) 2612.04452 (Liu et al., 2 Dec 2026), as summarised in PREREG-G §15: the draft is shown in every condition (role wording × replay); the errors are planted; 68 of 72 packets are anchored to SEC XBRL; 2,071 of 2,074 clean values were preserved; 375 of 380 "correct stated amount, wrong released amount" cases kept the draft. State whether the §15 claim survives as worded.

## Output

`REPORT.md` with:
- a verdict for Part A (PASS, PASS WITH ISSUES or FAIL) and a list of the issues that block the freeze;
- a verdict for Part B;
- the evidence tables;
- a firewall statement;
- the command logs with their exit codes and SHA-256.

Then tell Dat in Vietnamese, in five lines or fewer: the verdicts, the blockers, and where the report is.

## Addendum r2 (7 Dec evening)

- The r2 changes and their reasons are in `Thesis-financial-workpaper-verification/evidence/ADVISORY_REVIEW_2026-12-07/DISPOSITION.md`. Differences from plan 08 that the r2 box lists as deliberate are checked against that box, not reported as mismatches.
- Check that the team note `deliverables/team/STUDY2_CHANGES_AND_PREREG_G_GUIDE_2026-12-07.html`/`.pdf`, the 5 Dec roadmap and `PLAN_ROADMAP_OFFICIAL.md` no longer state power as one unconditional number, and that the note's three corrections (power, ceiling, EIR reuse in §6.4) are present.
- **Scope guard.**
  - Do not propose new studies, arms, metrics or design rounds.
  - Report only issues that affect validity, consistency or executability, each with its severity.
  - The design reopens only for an error that directly affects scientific validity.

## Addendum r2.1 (8 Dec): Pack 3

- PREREG-G r2.1 records Dat's choice of Pack 3 (§0) and adds student decisions 9 (preparer C name) and 10 (frontier model), a §13.2 fallback line and the Pack 3 build items in §17.2.
- Check that r2.1 changes no † parameter, cap, stop, tranche or cut order; that the §0 package cost figures (≈ $11, ≈ $13.4, ≈ $30.2) follow from the §14 table; and that preparer C, if named, meets the §13.2 rules and was named before any TEST seed.
- The scope guard above applies.


## Addendum r2.2 (8 Dec): your review of r2.1 and the T3 lock

- PREREG-G r2.2 applies your review of r2.1, after Claude checked each point against the files. Check the r2.2 box item by item and say whether each fix matches what you asked for.
- Recompute the §14 N = 150 sensitivity (about $32.7 without R+ and about $33.4 with R+, which also scales with N) and the §8.5 examples (Clopper–Pearson 97.5% upper limits: 0/117 = 3.1%, 0/40 = 8.8%, 2/117 = 6.0%).
- Check that the T3 lock (§13.2, §14 items 3 and 7) is executable and consistent with note 07 §4–5 and with §3.8.
- The same files now exist as new dated copies: `deliverables/team/STUDY2_CHANGES_AND_PREREG_G_GUIDE_2026-12-08.html`/`.pdf` and `THESIS_ROADMAP_2026-12-08.html`/`.pdf`. Check those, not the 7 Dec and 5 Dec copies.
- The scope guard above applies.
