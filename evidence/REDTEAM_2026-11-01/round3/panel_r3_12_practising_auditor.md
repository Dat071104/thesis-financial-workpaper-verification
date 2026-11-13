# Panel R3-12: practising auditor (Senior Audit Manager, Big Four Vietnam, CPA Vietnam + ACCA)

Labels: VERIFIED = file I read; REPORTED = round-2 panel or source summary, not re-checked (0 web calls); INFERENCE = my practice-based judgement. I am an AI persona; a real CPA must confirm every INFERENCE below.

## 1. Formal assessment (role: manager who reviews junior files and would sit on the 2-CPA panel)

**Strengths.**
- ESCALATE and ACCEPT_SCOPED exist. A junior's worst habit is a clean tick with no open point; agents share it. Scoring a correct escalation is the most auditor-native idea in the project.
- Preserve-W0, versioned W1 and human sign-off match how files are kept (ISA 230 paras 14-16, REPORTED via R2-14).
- Decoys "right number, wrong period/account" are the commonest real junior error. INFERENCE.
- The generator copies real artefacts: bank confirmation form, inventory count observation with listing-to-floor and floor-to-listing tests, planning memo with PM = 75% of 1% revenue (VERIFIED: `confirmation_bank.py`, `inventory_count_observation.py`, `planning_inputs.py`).

**Weaknesses.**
- **MAJOR.** The block task hands over the evidence, skipping the hard part of staff work: item selection, population completeness, finding the right document. It measures agreeing and recalculating, not auditing.
- **MAJOR.** K6 spends scarce CPA time on A/B numeric items students can grade. CPAs are needed for severity, evidence sufficiency, review-note validity and realism.
- **MAJOR.** No severity or materiality in K3/K6. A review that fixes ten labels and misses one overstatement of receivables above PM has failed.
- **MAJOR.** K8 has no review-note sheet or sign-off block; a manager would not open it as a workpaper.
- **MINOR.** Templated binders: identical significant risks, "Known scope limitations: None identified" (VERIFIED, `planning_inputs.py`), USD. Cheap-model cell-fills produce model errors, not junior errors; "natural" is overstated.
- **MINOR.** K5 asks "may FY2026 use account 611?". Practice is opening-balance mapping from Circular 200 to 99.

**Questions I would ask.**
1. Show a block: what did the junior do, what tickmark, which assertion?
2. Which errors would I write a note for, which are housekeeping, and what is PM in that binder?
3. A client-prepared file contradicts the bank confirmation. Which wins in your gate?
4. Where are selection and completeness in a task whose evidence is handed over?
5. What did the two CPAs do: hours, items, blind to what, and what when they disagreed with you?
6. What does ESCALATE cost me in minutes per workpaper at 3% error density?

**Provisional grade, audit lens /10:** (i) lean 7.0; (ii) v2 7.5 (more CPA asks, but 15.5 h of free CPA time is unrealistic and e-invoice/AI-law corpus is decoration); (iii) lean + my fixes 8.0.

## 2. Where lean under-performs (by grade impact)
1. No assertion x procedure map; the claim drifts to "audit". About 0.5.
2. CPAs used on the wrong judgements, and K6 is fragile (one dropout kills it). About 0.5.
3. No severity or materiality. About 0.4.
4. Demo lacks review notes, sign-off and evidence links. About 0.4.
5. No completeness-flavoured block family: only existence/accuracy. About 0.3.
6. K5 tests lookup, not transition work. About 0.3.

## 3. Boosters at <= $20 each
| # | Change | $ | h SV1/SV2/builder | By | Gain |
|---|---|---|---|---|---|
| 1 | Assertion x procedure map + scope table; one CPA reads it for 20 min | 0 | 1/6/0 | 11/14 | +0.4 |
| 2 | CPA native-label sitting (see b); recruit 4 for 2 | 0-40 | 4/10/0 | recruit 11/08; sit 11/28-12/13 | +0.5 |
| 3 | Face-validity pass: 20 generated errors, "seen from a junior? would you note it?", 30 min each | 0 | 1/3/0 | with #2 | +0.3 |
| 4 | Review-note ledger + ISA 230-style block as static export, Vietnamese labels | 0 | 1/3/1 week | 12/10 | +0.4 |
| 5 | One completeness block family from existing subsequent-period documents (VERIFIED file names `subsequent_period_statement.py`, `payroll_subsequent_support.py`) | <=5 | 4/4/1 week | KC1 12/15 | +0.3 |
| 6 | Six RQ4-VN opening-balance mapping items (TT200 to TT99), key checked by a lecturer | 0 | 0/4/0 | 12/12 | +0.3 |
| 7 | Banned-phrase audit of thesis, slides, abstract; CPA reads the claim card | 0 | 2/1/0 | 11/14, 4/15 | +0.3 |

## 4. Must-not-cut
- At least one CPA sitting with severity tags and face validity ($0-40).
- Scope sentence and wording discipline.
- Correct ESCALATE scored.
- Blind protocol with hash-sealed student labels.
- Human BROKEN census.
- Circular 99 stale-regime flip items with machine quote check (<= $10).
- Synthetic banner.

## 5. Persona deliverable

### (a) Realism
**Workpapers (INFERENCE, from VERIFIED artefacts).** They look like staff-level substantive files. Unlike real ones: US-style confirmation form (Vietnamese banks reply in their own letters), no tickmark legend or W/P cross-references, single turn, identical risk memo.

**Agent vs junior errors.**
| Junior | Agent | Match |
|---|---|---|
| Right number, wrong period or account | Same (decoys) | strong |
| Tick without tying | Copies a figure, never recomputes | strong |
| Hard-coded over formula | Off-by-one reference | partial |
| Skips follow-up, writes "to be followed up" | Never leaves an open point | **agents differ: they over-conclude** |
| Wrong population or sample | Not in block task | **missing** |

Most real review notes are housekeeping (INFERENCE), so severity is essential.

**Block task: recognisable? Partly.**
| Block evidence | Procedure | Assertion |
|---|---|---|
| VALUE (number in quote + label/period) | Vouching / agreeing to document (ISA 500, 505) | existence, accuracy, cut-off |
| COMPUTED | Recalculation | accuracy, valuation arithmetic |
| Schedule-to-TB/GL tie | Tracing / reconciliation | accuracy; completeness at lead-schedule level only |
| TEXT | Conclusion / exception flag | judgement; keep out of headline |

**Not represented:** selection, population completeness, evidence sufficiency, inquiry, estimates. Say so.

**CEI cases.** Silent evidence means the right answer is an open point. A manager recognises that. Draft visible vs hidden is real: reviewers anchor on the preparer's conclusion.

### (b) Making 2 CPAs credible
- **Not CPA work:** arithmetic, quote-exists, A/B numeric picks, Vietnamese quote checks. Students and machine do those.
- **CPA work:** severity S1-S3 against PM, on criterion text, outcome-blind; "clear / raise a note / cannot conclude on this evidence" (maps to ACCEPT / REPAIR / ESCALATE); is the evidence sufficient and appropriate; does the criterion test what a reviewer tests; both-miss adjudication; realism of 20 generated errors.
- **Items:** 36 balanced (about 50/50 clear/note), drawn by a pre-declared seed from G1C, the T0 census and 8 hidden-world gold controls (4 repeats). Plus 15 severity tags and 5 unscored practice items to fix the tolerance convention ("clearly trivial").
- **Blind:** no model, arm, judge or student label; hashed IDs; random order; independent work; "cannot determine" allowed; thanks independent of agreement; student labels hash-sealed; a third rater only on disagreement.
- **Free hours:** about 3.2 h each (0.5 orientation, 36 x 4 min, 15 x 1 min), plus 45 min on the demo. Above 4 h I decline. Recruit 4. Window 11/28-12/13; not January-April.
- **Claim:** "agreement with two practising auditors on 36 balanced items (percent, Clopper-Pearson CI)". No kappa threshold at n = 36. Consent, synthetic data only, employer outside-activity rule checked.

### (c) Demo that feels real
- Workpaper page: objective, source, procedure, tickmark legend, conclusion.
- Review-note sheet: ref / note / response / cleared by and date; each ESCALATE is an open point with status.
- Sign-off block: prepared by (agent, model version, date), reviewed by (EIR, extent = compared scope), approved by (named student as human, date).
- Click a cell and the source opens at page or cell, highlighted, with reliability tier (external to auditor above client-prepared).
- Minutes to clear; one miss; one wrong repair with a plausible quote; one "grader was wrong".
- Vietnamese labels ("Ghi chú soát xét", "Người lập / Người soát xét / Người phê duyệt").
- Never a green "PASS" dashboard, a fake firm logo or realistic client names.

### (d) Claim wording
**I accept:** "On reperformable cells of synthetic, staff-level substantive-test workpapers (English, USD), AI reviewers fixed F of N errors, broke B of M correct cells and left K unaddressed. Agreement with two practising auditors on 36 balanced items was x% (CI). The system proposes changes and open points; a human signs off. It tests recalculation and agreement to evidence, not selection, completeness or judgement."

**I stop reading at:**
- "audit quality", "verified/certified/guaranteed", "AI auditor", "replaces the reviewer";
- "expert-validated" without n;
- "ISA/VSA-compliant", "reduces audit risk", "reliance";
- "99% accurate" without denominator;
- "found a material misstatement" (materiality needs context);
- any named firm or "a Big Four manager said" without consent.

### (e) Vietnamese: matters vs decoration
**Matters:**
- Circular 99 from 1/1/2026: opening-balance mapping, removed accounts, and the TT 133 SME option as a still-in-force trap (REPORTED). Stamp every item with its as-of regime.
- Normaliser fix: Vietnamese files mix `1.234,5` and `1,234.5`; "1,5" becoming 15 is a real tool defect (REPORTED via R2-13/15).
- Tet 6/2/2027 and January-April fieldwork.
- Audit confidentiality law: no real workpapers; refuse any "anonymised real file" offer (REPORTED, R2-11).
- VSA still follows the 2009-based Circular 214/2012 set; revision proposed for 1/1/2027 (REPORTED, R2-14).

**Decoration:** Decree 254/2026, AI Law, PDPL and SBV corpus items; VND-rendered invoices and payroll; the scope-guard "advice" test; "permission-aware" UI. The e-invoice / VAT-return / ledger reconciliation is the real Vietnam procedure, but it is future work.

## 6. Sources
- Local VERIFIED (F = REDTEAM_2026-11-01): `F\plans\02_PROPOSAL_v2.md`; `F\round2\panel_r2_14`, `r2_06`, `r2_11`; `F\round1\panel_06`; `F\round3\panel_r3_05`, `r3_06`; repo `docs\plan\01_PLAN_LOI_D4.md` s2.2-2.5.
- FAB repo (read-only): `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\README.md`, `docs\benchmark-tasks.md`, `...\synthetic_binders\priors\graph_construction\projection\planning_inputs.py`, `documents\confirmation_bank.py`, `documents\inventory_count_observation.py`, document module list.
- Legal and standards (REPORTED; URLs in the round-2 reports): Circular 99/2025, Decree 254/2026, VSA draft-31, ISA 230/500/530.
