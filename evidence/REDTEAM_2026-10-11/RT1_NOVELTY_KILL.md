# RT1: novelty and framing red-team for D4 / EIR

**Date:** 2026-10-11

**Scope:** novelty and framing only.

**Targets:**
- `13_BAO_CAO_TONG_HOP_THAY_2026-10-11.html`, §2.3 and §4;
- `01_PLAN_LOI_D4.md`, §1, §2 and §5;
- `02_REGISTRY_LOI_D4.md`, §1.2–§1.3.

I read PREP-1 `LIT/` and PREP-1b `LIT_ADD/` first so that this report does not repeat them.

**Method:**
- About 50 web searches and 45 page fetches on 2026-10-11.
- The sibling verifier RT3 has already checked the collisions the report lists: FAB, HCOMP'26, FinED-Bench, AUDITFLOW, FinVerBench, Correction & Corruption, Anchoring Bias, CoVe, SelfCheckGPT, RARR, CRITIC, Self-Refine, Tyen et al., SheetCopilot, SpreadsheetBench and FinAuditing. I return to them only where I add a new implication.
- I opened no FAB data, `tests/`, rubric or credentials, and spent nothing.

**Labels:**
- **VERIFIED:** I opened the primary page or PDF; the quote comes from it.
- **SECONDARY:** I saw only a search snippet, a mirror or an aggregator.
- **UNVERIFIED:** not checked.

Three sources were blocked (HTTP 403): PCAOB, CVF and medRxiv.

---

## 1. Verdict

1. **No paper kills the topic outright.** I found no work with the full chain: agent-made workpaper → blind reconstruction → cell-block diff → evidence-gated adjudication → selective repair → correction/corruption accounting.
2. **As a method, EIR is "glue".** Every link in the chain already exists, and so does the overall shape: independent re-production → diff → adjudicate against the source → escalate the rest. That shape is double data entry, N-version programming, and certain-fix plus guided repair from data cleaning. An LLM version was published in 2024.
3. **Report §2.3 overstates three of its four gaps.**
   - Gap B is false as worded: SpreadsheetBench 2, VeriFin and "Automating Financial Statement Audits" all repair artifacts.
   - Gap C applies a known anchoring effect to a new domain.
   - Gap A is a re-analysis of public FAB data, which the FAB team can publish first.
4. **Novelty score:**
   - 3/10 now;
   - 5/10 if EIR wins H2 against the current B2-LV, which can see W0;
   - about 6.5/10 with the two changes in §6 plus a win.
5. **Cheapest rescue:**
   - make common-mode error between the preparer and the re-performer a headline result, for about $0–8;
   - recast H2 as a falsifiable "do-no-harm review layer" claim, tested against the two competitors the literature says could match EIR.

---

## 2. Collision ledger

None of the works below is FATAL to the topic. Rows 7–9 are FATAL to one specific claim: report §4's statement that the contribution is the protocol itself ("giao thức sửa artifact").

| # | Work | Venue/year | URL | Label | Occupies | Threat | Implication |
|---|---|---|---|---|---|---|---|
| 1 | FinancialAuditBench (Huang … Hockenmaier) | arXiv 2609.32835, Sep 2026 | https://arxiv.org/abs/2609.32835 | VERIFIED (RT3+me) §6.5: "some individual workpapers received lower scores after review and correction"; "…while preserving correct work" | Review-and-correct on the same object, with a preservation instruction | MAJOR (known) | Gap A is one table away for the authors. The data are public (RT3). |
| 2 | FAB launch post (Modus Labs/LSVP) | blog, Oct 2026 | https://lsvp.com/stories/introducing-financial-audit-bench/ | VERIFIED: "senior auditors spot-check key details … rather than re-performing audit procedures. We mirror this process in FAB"; agents "trusted the wrong evidence" | FAB design follows spot-check practice. Evidence-selection failures are documented. | MINOR | Frame the thesis as spot-check vs re-perform. Evidence-selection errors will likely be common-mode for FRESH. |
| 3 | From Answers to Audit Opinions (J. Li) | ACM HCOMP 2026 | https://www.sigweb.org/toc/hcomp26.html | VERIFIED (RT3, abstract only): "spreadsheet-style analyses … expert adjudication, blind re-audit" | Certification of agent financial artifacts, including blind re-audit | MAJOR (known) | Keep the line "certify ≠ transform". "Blind re-audit" overlaps with reperformance used as a check. |
| 4 | SpreadsheetBench 2 | arXiv 2606.29955, 2026 | https://arxiv.org/html/2606.29955 | VERIFIED: debugging is "scored 1 if every cell … matches the golden file (covering both target and non-target cells)" | Repair of pre-filled workbooks, with collateral damage penalised | MAJOR | Makes Gap B false. It was in PREP-1 but is missing from report §4. |
| 5 | Automating Financial Statement Audits with LLMs (Wang et al.) | arXiv 2506.17282, 2025 | https://arxiv.org/abs/2506.17282 | VERIFIED: LLMs "struggle to … make necessary financial statement revisions" | Detection, standards citation and revision of financial tables | MAJOR | Finance repair already exists. It was in PREP-1 but is missing from §4. |
| 6 | VeriFin (Hall, Shome, Eiers) | arXiv 2608.10213, Aug 2026 | https://arxiv.org/abs/2608.10213 | VERIFIED: unsat cores "enabling targeted repair"; it "rejects between 37 and 73 correct claims" | Evidence-grounded verification plus targeted repair, with false-reject accounting | MAJOR | Kills "finance work only detects or verifies". |
| 7 | Double data entry with adjudication (Garza et al., meta-analysis) | Research Square 2023 (PMC10775420) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10775420/ | VERIFIED: "2 people … independently enter data … with a third, independent adjudicator to review and resolve any discrepancies"; error 0.14% vs single entry 0.29% | The exact protocol shape of EIR | MAJOR (kills the claim) | Credit this lineage; never claim the protocol. |
| 8 | Collaborative LLMs for living-systematic-review extraction | medRxiv 2024 (10.1101/2024.09.20.24314108) | https://www.medrxiv.org/content/10.1101/2024.09.20.24314108.full.pdf | SECONDARY: GPT-4-turbo and Claude-3-Opus extract independently; concordant answers 87% (accuracy 0.94); discordant ones cross-critiqued (51% resolved) | An LLM version of double entry | MAJOR | EIR's delta: an *existing* artifact, a workbook, and a deterministic gate. |
| 9 | Knight & Leveson 1986; Ron, Baudry, Monperrus, "N-Version Programming with Coding Agents" | IEEE TSE 1986; arXiv 2606.20158, Jun 2026 | https://arxiv.org/abs/2606.20158 | K&L SECONDARY; Ron VERIFIED: "substantial common-mode failure, along the findings of Knight-Leveson"; triples cut failures 387.44→130.99 | Independent versions plus voting; coincident failures among agents | MAJOR | Common-mode errors cap FRESH. Add NV-2of3 (RT1-06) and Change 1. |
| 10 | Correlated Errors in LLMs (Kim et al.); Great Models Think Alike (Goel et al.) | ICML 2025 | https://proceedings.mlr.press/v267/kim25e.html ; https://proceedings.mlr.press/v267/goel25b.html | SECONDARY: models "agree 60% of the time when both models err"; their errors grow more similar with capability | Correlated LLM errors | MAJOR | FRESH from the same backbone is not independent. Measure it. |
| 11 | Grading the Graders (Yin) | arXiv 2608.19009, 2026 | https://arxiv.org/abs/2608.19009 | Abstract VERIFIED; quote SECONDARY (alphaXiv full text): "An answer produced by another LLM is external but not independent … L0 masked as L2" | Critique of LLM-checks-LLM designs | MAJOR (framing) | Put EIR's independence in the VALUE/COMPUTED gate, not in FRESH. |
| 12 | HoloClean (Rekatsinas et al.) | PVLDB 10(11), 2017 | https://cs.uwaterloo.ca/~ilyas/papers/RekatsinasHoloClean.pdf | VERIFIED: precision = "fraction of correct repairs … over the total number of repairs performed"; recall = "correct repairs over the total number of errors" | Cell repair recall (= CR) and repair precision | MAJOR (metric) | Cite it, and report repair precision too. |
| 13 | Towards Certain Fixes with Editing Rules and Master Data (Fan et al.) | PVLDB 3(1–2), 2010 | https://homepages.inf.ed.ac.uk/wenfei/papers/VLDB10-certain.pdf | VERIFIED: repairing "may introduce new errors"; seeks fixes "guaranteed correct" using master ("reference") data | Repair only when reference data warrants it | MAJOR | The STRONG gate is a certain-fix policy. Cite it. |
| 14 | Guided Data Repair (Yakout et al.) | PVLDB 4(5), 2011 | https://arxiv.org/abs/1103.3103 | VERIFIED: "incorporates user feedback in the cleaning process … while minimizing user involvement" | Escalating uncertain repairs to people | MINOR | ESCALATE and the workload metric have precedent. |
| 15 | LLM data cleaning: LasRepair; TableEG; AI Committee | arXiv 2606.17582; 2507.10934; 2512.21481 | https://arxiv.org/abs/2606.17582 | VERIFIED (abstracts) | LLM detect-and-repair of tables, with uncertainty handling | MINOR | Database reviewers will expect this row. |
| 16 | Negative flip rate: Xie et al.; Yan et al. | ACL 2021; CVPR 2021 | https://aclanthology.org/2021.acl-long.515/ | Xie VERIFIED (pp. 6589–6602); the NFR definition and Yan SECONDARY | KR ≡ NFR ("old right, new wrong") | MAJOR (metric) | Cite it; frame the claim as "regression-free review". |
| 17 | Huang et al., LLMs Cannot Self-Correct Reasoning Yet | ICLR 2024 | https://arxiv.org/html/2310.01798v2 | VERIFIED Fig. 1: "Correct ⇒ Incorrect: A correct answer is changed to an incorrect one" | Transition accounting of a revision step | MAJOR (Gap A) | Gap A applies a known analysis to a new artifact. |
| 18 | Detection Without Correction (Nilayam et al.) | arXiv 2605.27559, 2026 | https://arxiv.org/abs/2605.27559 | VERIFIED: "conditional miscorrection rate is consistently dominant (53-94% across cohorts)" | Splitting detection from correction | MINOR | The F0–F6 funnel is not new as a concept. |
| 19 | Smith et al., "Is the Cure Worse Than the Disease?" | ESEC/FSE 2015 | https://web.cs.umass.edu/publication/docs/2015/UM-CS-2015-007.pdf | SECONDARY: "as likely to break tests as to fix them" | Regressions caused by repair; held-out evaluation | MINOR | Analogy: the rubric plays the role of held-out tests. |
| 20 | Olausson et al., "Is Self-Repair a Silver Bullet?"; Verma, "Try Again, Don't Look Back" | ICLR 2024; arXiv 2607.26117, 2026 | https://arxiv.org/abs/2306.09896 ; https://arxiv.org/abs/2607.26117 | VERIFIED: gains "often modest … sometimes not present at all"; "Blind resampling is the strongest condition below 7B"; near-identical retries "33-68%" when the prior attempt is shown vs "2-14%" blind | Repair vs blind resampling at matched budget; anchoring | MAJOR (Gap C) | RQ3/X1 is already known outside finance. |
| 21 | Zhou, "More Convincing, Not More Correct" | arXiv 2607.05904, 2026 | https://arxiv.org/abs/2607.05904 | VERIFIED: "committing first drops the false-positive rate from 0.719 to 0.012, blind solving lifts discrimination to 0.96" | Commit-first and blind-solve verification | MAJOR | Implies the B2-LV-BLIND competitor (RT1-05). |
| 22 | Anchoring Bias in LLM-as-a-Judge (Kapetanovic et al.) | CIKM 2026 | https://arxiv.org/abs/2608.25869 | VERIFIED (RT3+me): anchors "block 48% of error corrections and flip 10.18% of correct judgments" | Exposure to prior output blocks fixes | MAJOR (known) | Use for motivation only. |
| 23 | DELEGATE-52 (Laban, Schnabel, Neville) | arXiv 2604.15597, 2026 | https://arxiv.org/abs/2604.15597 | VERIFIED: frontier models "corrupt an average of 25% of document content by the end of long workflows" | Silent corruption by LLM editors | MAJOR (motivation) | Cite it in §1.2; add an edit-footprint metric. |
| 24 | When Models Edit Too Much (Zhu, Lim, Kan); edit-level voting for GEC (Goto et al.); minimal-edit GEC (Karpo & Chernodub) | arXiv 2609.04061; 2605.13624; 2609.10810 | https://arxiv.org/abs/2609.04061 ; https://arxiv.org/abs/2605.13624 | VERIFIED: "edit fidelity as a distinct axis of code-repair quality"; voting over edits mitigates over-correction; LLMs "systematically overcorrect" | Fixing without over-editing; preservation instructions; voting at the edit level | MAJOR | Add B-AGREE2. FAB's "preserve correct work" is a preservation-instruction baseline. |
| 25 | Overcorrection in LLM code review (Jin & Chen) | arXiv 2603.00539, 2026 | https://arxiv.org/abs/2603.00539 | VERIFIED: LLMs "frequently misclassify correct code implementation as non-compliant" | Reviewers breaking correct work | MINOR | It was in PREP-1 but dropped from the report. Restore it. |
| 26 | Authorship obfuscation (Mahbub & Feng); "LLMs are not Fair Evaluators" (Wang et al.) | arXiv 2512.05379 (AAAI'26: SECONDARY); ACL 2024 | https://arxiv.org/abs/2512.05379 | VERIFIED: with fuller neutralisation, "self-preference recovers"; Wang et al. SECONDARY | Blind A/B judging is standard but leaky; order swapping | MINOR | Adopt swap-and-agree (RT1-09). |
| 27 | Spreadsheet QA: ExceLint, AmCheck, Co-audit/ColDeco, Excel formula repair benchmark, Leni loops | OOPSLA'18; ICSE'14; 2023; arXiv 2508.11715; 2607.17044 | https://arxiv.org/abs/2607.17044 | Leni VERIFIED: "verification loops (execute, observe, compare, correct)"; the rest SECONDARY | Spreadsheet error detection and repair; humans auditing AI-made sheets | MINOR | Add one row. The Δ-alignment is engineering, not a contribution. |
| 28 | Finch/FinWorkBench; MBABench; Herculean | Findings ACL'26; arXiv 2605.22664; 2605.14355 | https://arxiv.org/abs/2512.13168 | VERIFIED abstracts (Herculean: agents "struggle substantially on … Auditing") | Finance spreadsheet agents and audit workflows | MINOR | Context only. |

**Not found:**
- A FAB follow-up. FAB is 15 days old.
- Any measurement of common-mode errors between agents on financial artifacts.
- Any "spot-check vs reperformance" study of AI review.
- Any precedent for a reperformance layer applied *after* an LLM review to undo that review's damage, which is what M_R does. M_R is the least-occupied component, which agrees with PREP-1b C6.

Do not cite arXiv 2608.05353; it was withdrawn because of a code error.

---

## 3. Findings

**[RT1-01] | MAJOR | Report §2.3 Gap B; §4; 1-minute summary item 4.**
- **Issue.** Gap B says "no work transforms a workpaper under preservation constraints" and that finance work only detects or verifies. Both statements are false.
- **Evidence.**
  - Rows 4, 5, 6 and 25.
  - PREP-1 `collision_table.csv` lists SpreadsheetBench 2, 2506.17282, 2603.00539, the MT-Bench reference-guided judge and self-preference (2404.13076). None of them appears in report §4.
- **Fix.**
  - Fold Gap B into Gap A, as a single narrow claim: no criterion-level account exists of what review fixes versus breaks on agent-made, multi-document audit workpapers, and no review modes have been compared there.
  - Restore the dropped rows.
  - Add four entries to the "Những câu KHÔNG được nói" table:
    - "sửa an toàn là bài toán mới";
    - "tái dựng độc lập rồi đối chiếu là giao thức mới";
    - "che bản gốc giúp verifier";
    - "chưa ai sửa artifact tài chính/bảng tính có ràng buộc bảo toàn".
- **If ignored.** One question about SpreadsheetBench 2 or VeriFin discredits the whole gap table.

**[RT1-02] | MAJOR | Report §4 "Định vị"; plan §1.4.**
- **Issue.** The report makes the protocol the contribution. That protocol is decades old and already has an LLM version.
- **Evidence.** Rows 7–9, 13 and 14.
- **Fix.** Name the lineages: double data entry, N-version programming, and certain fixes plus guided repair. Claim only two things:
  - an empirical answer to a review-mode question;
  - the workbook instantiation: template-key alignment, the typed VALUE/COMPUTED/TEXT gate, and M_R.
- **If ignored.** K2.

**[RT1-03] | MAJOR | Gap A; RQ1; plan §5.**
- **Issue.** Fix/regression accounting is an established method. Gap A is an analysis gap on a public benchmark, and RQ1 on luna alone is its narrowest version.
- **Evidence.** Rows 1, 12 and 16–18. RT3 confirmed the FAB data and rubrics are public (MIT).
- **Fix.**
  - Cite NFR and repair precision/recall.
  - First, run the cross-model CR/KR re-analysis on FAB's published review runs. This assumes the release's grader reports carry per-criterion verdicts: the plan lists "grader report", but I did not open it, so this is UNVERIFIED. The re-analysis costs about $0, covers more models, and gets ahead of a scoop.
  - Present it as a measurement contribution, not as a gap.
- **If ignored.** K1.

**[RT1-04] | MAJOR | Gap C; RQ3; X1.**
- **Issue.** The effect of exposure to the original is already causally established with budget-matched designs. "Not yet tested in finance" is the weakest form of gap.
- **Evidence.** Rows 20–22; CoVe factored vs joint (RT3).
- **Fix.** Demote Gap C to motivation. Then either measure exposure inside the core design (RT1-05) or drop RQ3.
- **If ignored.** The examiner says "known effect, new domain".

**[RT1-05] | MAJOR | Registry §1.2–§1.3 (B2-LV); H2.**
- **Issue.** The H2 contrast is confounded:
  - B2-LV's check unit "gồm giá trị W0" (registry line 34), so B2-LV *sees* W0, and it works locally;
  - EIR works blind and on the whole workbook, and it repairs by A/B choice rather than by proposing a new value.

  If EIR wins, rows 20–22 predict that reviewers will credit blindness, a known effect, rather than reconstruction.
- **Fix.** Add **B2-LV-BLIND**:
  - the same units, triage, gate and budget as B2-LV;
  - the check session gets location and row context *without* W0's value and re-derives the value from D;
  - a deterministic comparison with W0 follows.

  {B2-LV, B2-LV-BLIND, M, MERGE-AGENT} then form an exposure × scope grid. Pay for it by parking B5, the weakest competitor in the literature.
- **If ignored.** K5.

**[RT1-06] | MAJOR | Plan §3 baselines.**
- **Issue.** The over-correction literature's cheapest remedies are missing: edit-level voting (row 24) and N-version 2-of-3 voting (row 9).
- **Fix.** Add two baselines. On FINAL both can be built offline from runs already planned (R = 2 for B1-NEW and for M*):
  - **B-AGREE2:** apply only the cell edits that both B1-NEW replicates make identically.
  - **NV-2of3:** repair a W0 cell only where two FRESH runs agree with each other against W0.

  On PILOT, add one B1 run and one FRESH run per task: about $1 in agent cost, plus judging.
- **If ignored.** "This is self-consistency for workbooks."

**[RT1-07] | MAJOR | Plan §2.1–§2.2 premise ("independent"); report §1.2; F0.**
- **Issue.** A FRESH run on the same backbone is not an independent anchor.
- **Evidence.**
  - Rows 9–11.
  - FAB's own example is likely common-mode: agents tested receivables against the client's cash-receipts report instead of the bank statement (row 2). A similar model rebuilding from D may make the same evidence choice.
- **Fix.** State that EIR's independence lives in the deterministic gate against D. FRESH is only a source of *diversity*. Promote F0/FFP to a headline result (Change 1).
- **If ignored.** K3, and "independent" becomes a misnomer.

**[RT1-08] | MAJOR | Report §1.2; §5.3 metrics.**
- **Issue.** KR covers only about 12 rubric criteria per task (533/45, INFERENCE), and those criteria only spot-check key details (row 2). Corruption outside the rubric is invisible to KR, yet that silent corruption is exactly what rows 23–24 measure.
- **Evidence.** FinVerBench false positives on clean statements (RT3 VERIFIED the paper; the "95–100% in 9 of 14 runs" figure is SECONDARY).
- **Fix.** Add an **evidence-unjustified edit footprint** at $0: count the cells W1 changes outside verified blocks, and separately outside rubric coverage, by deterministic diff. Cite rows 23–24.
- **If ignored.** "Safe repair" stays coarsely measured, and EIR's minimal-edit advantage goes unclaimed.

**[RT1-09] | MINOR | Plan §2.3.**
- **Issue.** A/B order is randomised only once per block. Standard practice is to judge both orders, and authorship blinding is known to leak (row 26).
- **Fix.** Swap-and-agree: REPAIR only if the adjudicator's choice is the same in both orders.
- **If ignored.** Questions at the defence; BLIND-CHECK may come out above 50%.

**[RT1-10] | MINOR | Report §1.2 (PCAOB).**
- **Issue.** In AS 1105, reperformance means re-running procedures that *company personnel* performed. This is SECONDARY: the PCAOB site returned 403, and PREP-1 marked it V. Reviewing staff workpapers counts as supervision, and in practice that means spot-checking, which is what FAB mirrors.
- **Fix.** Say "reperformance-style review (inspired by AS 1105)". Turn the mismatch into the research question.
- **If ignored.** An auditor examiner nitpicks the analogy.

**[RT1-11] | MINOR | Report §4.**
- **Issue.** There is no data-cleaning or spreadsheet-QA row.
- **Fix.**
  - Add rows 12–15 and 27.
  - Add one paragraph mapping the metrics:
    - CR = repair recall;
    - KR = NFR, which approximates loss of locality in model editing (Yao et al., EMNLP 2023; SECONDARY).
- **If ignored.** K6.

**[RT1-12] | MINOR | Report §8.**
- **Issue.** The planned negative result ("…không đủ để thắng kiểm chứng cục bộ") inherits the RT1-05 confound.
- **Fix.** Report negative results separately for each cell of the exposure × scope grid.

---

## 4. Kill scenarios

| ID | How the topic dies | P (subjective) | Early warning |
|---|---|---|---|
| K1 | Gap A/RQ1 is scooped by FAB/Modus or any reader of the public runs. Modus has a product incentive and a live leaderboard. | ≈ 25% before the defence | FAB v2; a "regression" column on the leaderboard; posts about Modus's review agent |
| K2 | The committee gives a "glue" verdict ("CoVe + RARR + judge", or "double entry / N-version"). | ≈ 50% now; ≈ 15% after RT1-01/02 and Change 2 | The professor asks "beyond combining known methods, what is new?" |
| K3 | Common-mode collapse: FRESH repeats W0's errors, H_CR and G_R are both below 0.10, EIR stops at G2, and the thesis falls back on RQ1. | ≈ 35–45% | Change-1 estimate of P(other run wrong \| W0 wrong) ≥ 0.6; FRESH matches W0 on most FAIL criteria in DEV |
| K4 | A direct collision appears: regenerate-and-reconcile verification for agent spreadsheets or financial artifacts. | ≈ 20% within 6 months | arXiv alert: spreadsheet ∧ (regenerate ∨ reconcile ∨ N-version ∨ independent) ∧ agent; HCOMP author page |
| K5 | An H2 win is credited to blindness or ensembling because B2-LV-BLIND, B-AGREE2 and NV-2of3 are absent. | ≈ 35% conditional on a win | MERGE-AGENT or FRESH within a few pp of M on PILOT |
| K6 | A DB or SE examiner says: "This is data repair or program-repair regression with LLMs, and you don't cite it." | ≈ 20% | Questions about HoloClean, NFR or overfitting |

---

## 5. Novelty score

**Now: 3/10.**
- FAB owns the setting.
- The protocol is double entry plus an LLM adjudicator.
- Every component and metric is already taken.
- Gap B is false and Gap C is a domain transfer.
- There are no results yet.

That is acceptable for an undergraduate thesis only if it is framed as a careful empirical study.

**If EIR wins H2 on FINAL against the current B2-LV: 5/10.**
- A pre-registered, budget-matched positive result on agent workpapers is workshop-publishable (FinNLP, ICAIF-style).
- But the exposure confound lets reviewers credit known anti-anchoring effects.
- The evidence base is narrow: one backbone, 22 tasks, synthetic binders and about 34 FINAL errors.

**With the two changes in §6:**
- ≈ 6.5/10 if EIR also beats B2-LV-BLIND and B-AGREE2/NV-2of3;
- ≈ 4.5/10 if H2 is negative, because the common-mode result stands either way.

---

## 6. Top-2 changes

### Change 1: Make common-mode error the scientific object ("Knight–Leveson for audit agents")

**Question.** When two agents independently prepare the same workpaper, how often do they fail the *same* criterion compared with independence? And how much does that cap any verifier that reconstructs and compares?

**Measures.**
- The coincident-failure ratio P(B fails k | A fails k) / P(B fails k), per criterion type, for three kinds of pair:
  - same model with two seeds;
  - same model family;
  - different families.
- The plan's FFP and F0–F6 funnel written as a chain of measured factors:

  CR_M ≲ FFP = P(FRESH right | W0 wrong), and CR_M ≈ FFP · P(adjudicator picks FRESH | discrepancy) · P(gate passes | right).

  E2 then tests a prediction instead of only acting as a gate.

**Data sources.**
- (a) About $0: FAB's published completion runs, if per-criterion verdicts are in the release (UNVERIFIED by me). The plan cites 2,640 trajectories from 11 models, with eight runs per procedure (SECONDARY).
- (b) The planned E2 FRESH runs. W0 comes from a random main-experiment model (RT3), so FRESH vs W0 is mostly a cross-model pair.
- (c) One extra FRESH seed on DEV+PILOT: about $1 for agents plus $3–7 for the judge (INFERENCE).

**Why it is novel.** Correlated-error studies exist for QA, code and oversight (rows 9–10). I found none for agent-made financial artifacts, and none that links coincidence to a verifier's correction ceiling. The result holds whether H2 wins or loses.

**Constraint.** This analysis is evaluator-side only and must never be used to tune M.

### Change 2: Recast H2 as a falsifiable "do-no-harm review layer" claim

**Claim.** An evidence-gated reperformance layer keeps an LLM reviewer's fixes and vetoes its regressions. Against B1, it gives lower KR/NFR at no lower CR. It also beats both edit-agreement ensembling and blind local re-derivation at equal cost.

**Carrier: M_R.** It is the least-occupied component, and it targets FAB's documented failure: workpapers that get worse after review.

**Design changes.**
- Add B2-LV-BLIND, B-AGREE2 and NV-2of3.
- Park B5.
- Add the edit-footprint metric.

**Cost.** Roughly unchanged:
- B-AGREE2 and NV-2of3 are built offline on FINAL;
- about 30 cheap runs are added on PILOT;
- B2-LV-BLIND replaces B5.

**Why it helps.** A win can no longer be reduced to blindness (rows 20–22) or to self-consistency (row 24). A loss is still informative for each cell of the grid.

**Governance.** Only framing and baselines change; gates and thresholds stay as they are. Any change to the PREREG needs the owner's decision.

---

## 7. Rewritten 30-second gap statement (83 words)

> FinancialAuditBench shows that LLM reviewers raise average scores of agent-made audit workpapers yet sometimes lower individual ones. Fix-versus-regression accounting (data repair, program repair, self-correction), evidence-grounded revision and blind re-derivation are all established. We have not found a controlled test, for agent-made multi-document workpapers at equal cost, of which review mode better trades criteria fixed against criteria broken—checking the AI's work while seeing it, or re-performing it blind from source evidence—nor of how far errors shared by preparer and re-performer cap either.
