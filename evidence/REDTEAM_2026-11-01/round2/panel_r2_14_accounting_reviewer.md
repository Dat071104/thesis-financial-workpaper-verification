# Panel R2-14: accounting and auditing reviewer (giảng viên phản biện, UEH/NEU level, CPA, ex-Big4)

Labels: VERIFIED = primary text or local file I read; REPORTED = secondary source or search summary; INFERENCE = mine. No round-1 report existed for this persona. 15 web calls used; unconfirmed items are marked.

## 1. Score of v1: 5.5/10 (domain-validity lens; no round-1 score)
v1 adds what an audit lecturer wants (CPA panel, "do no harm", Circular 99 corrected, claims scoped to reperformable cells) but leaves the central construct untouched and never maps it to ISA or VSA. A fix/break rate over rubric criteria is a rubric-conformance rate, not audit quality. With the three changes in (c): 7.5-8.0.

## 2. What is still wrong (ranked)
1. **MAJOR, FATAL if the title, abstract or slides say "audit quality" or "verification of audit workpapers": the construct.** FAB scores about ten binary checks per workpaper, equal weight; strict pass needs all, partial is the share met (VERIFIED, arXiv 2609.32835 HTML). Review moved Claude Opus 5.5 from 28.89% to 62.22% strict but only 87.34% to 94.57% partial (VERIFIED): a few criteria decide a task, and cosmetic and critical ones are pooled. The only severity device, the SERIOUS/MINOR codebook (VERIFIED, plan 01 §7.3), grades corruptions only, never residual misses, ignores magnitude and direction, and is written for non-auditor graders. Every generated binder carries materiality (overall = 1% of revenue, performance = 75% of that, USD; VERIFIED, `planning_inputs.py`); no metric uses it.
2. **MAJOR: the task is not how audit review works.** The FAB review prompt is "Review and correct ... Preserve correct work" (VERIFIED, Fig. 7): the reviewer rewrites cells; no review note, no sign-off. In practice who reviewed, when and to what extent is documented (ISA 230 para 9, VERIFIED text) and findings return as notes. So H1 (EIR vs official review) compares two workflows under a final-state rubric that gives a correct ESCALATE zero credit. EIR (W0 read-only, W1 versioned, human sign-off) is closer to practice than its baseline: say so, and score escalation.
3. **MAJOR: "evidence independence" means something else in audit.** ISA 500 ties reliability to the source (external and independent of the entity beats internal; INFERENCE, not re-read). FAB separates `pbc_package/` (client-prepared) from `direct_to_auditor/` (VERIFIED, README), yet the evidence contract needs only: file in D, quote exists, label/period in context (VERIFIED, plan 01 §2.3). It has no rule for conflicting sources: a client file could "support" a repair against a bank confirmation (INFERENCE). Define the term before it enters a title.
4. **MAJOR: realism is narrower than the language.** Credit: at least one CPA completed or reviewed each workpaper and revised rubrics against model outputs; errors are natural agent errors. Limits: synthetic; USD; "Audit Senior" preparer, "Audit Manager" reviewer, templated risks (code); single-turn; eight staff-level areas (AP, AR, cash, debt, fixed assets, two JE areas, revenue); donor binders unnamed; rubrics "may miss errors or omissions" elsewhere (authors; all VERIFIED). No judgement areas (estimates, going concern, related parties).
5. **MAJOR: graders.** Semantic criteria need audit judgement; G1 agreement is with the authors. The CPA role is tie-breaker only (roadmap 29 §1). It should define significance.
6. **MINOR: standards currency.** VSA in force = Circular 214/2012 set (2009-based). Draft #4 (Sept 2025) of 31 revised VSAs proposes 1 Jan 2027 and keeps VSA 530 under 214/2012 (VERIFIED draft text; enactment unconfirmed). VSQM 1/2: Circular 137/2026/TT-BTC, effective 1 Jan 2029 (REPORTED). The May 2027 thesis postdates the draft: cite by as-of date.
7. **MINOR: no human-reviewer baseline.** Audit-judgement research compared reviewers on seeded errors long ago (INFERENCE; verify before citing). Without two CPAs on the same W0, "AI review" has no professional anchor.

## 3. Path to 9/10 and 10/10 (accounting lens)
| # | Condition | Class | Cost / time |
|---|---|---|---|
| 1 | Construct chapter plus audit endpoints (6.2), tier-S in v2-C, registered before the T0 package opens (~11/14); CPA co-writes the severity codebook | FEASIBLE | $0; 1 week |
| 2 | 3 registered auditors: outcome-blind severity tags on criterion text, adjudication of both-miss items, face-validity rating of 20 generated workpapers, CPA-timed review minutes; κ vs students | FEASIBLE with one contact by 11/10, else STRETCH | $0-150; Dec-Jan |
| 3 | Evidence-reliability tier (direct_to_auditor above PBC; conflict leads to ESCALATE), ablated on DEV/PILOT | FEASIBLE (v2-C, not T0) | $0-10; 1-2 builder-weeks |
| 4 | Accounting co-supervisor reads Ch. 1-2 and the construct chapter | FEASIBLE if asked by 11/10 | $0; 2-3 weeks lead |
| 5 | Two CPAs review the same 6-8 W0 packets (human-reviewer baseline) | STRETCH | $150-300; Jan-Feb |
| 6 | Regime-aware slice: Circular 99 and Decree 254 rules, 12-20 CPA-written items | FEASIBLE small; STRETCH with rendered VN documents | $10-30; 2-4 weeks |
| 7 | Monetary gold on L4 from each planning memo's PM: materiality-weighted endpoints at scale | STRETCH | $30-80; 6-8 builder-weeks |
| 8 | Reviewer pilot: 30 senior accounting students or 6-10 CPAs review with and without EIR flags; automation-bias probe (wrong repair, valid-looking quote) | STRETCH | $0-150; Feb-Mar |

9/10 = rows 1-4, small row 6, and the audit-object demo in (d) (FEASIBLE, $0, 1 week SV2). 10/10 adds an audit-firm trial on de-identified real files (OUT OF REACH), accounting-journal acceptance or VACPA uptake (OUT OF REACH to plan, STRETCH to try), one headline number rerun by a third party (STRETCH).

## 4. The ceiling
Higher than v1 by validation, not breadth: an assurance case for an AI reviewer. Severity- and materiality-weighted endpoints mapped to ISA 530/450/220/230, graded by registered auditors, with a human-CPA baseline and a Vietnamese regime-aware slice, on FAB (real agent errors) plus the hidden-world environment (monetary gold). That is the evidence ISQM 1 expects a firm to hold before relying on a technological resource. Ceiling 8.5/10 from this lens; 9+ needs real workpapers.

## 5. Highest-leverage addition and most important cut
**Add:** audit-native endpoints plus a CPA-written severity codebook, registered tier-S before ~11/14 (rows 1-2). It repairs construct validity, gives CPAs work that uses their expertise, and is the claim an accounting faculty can co-sign.
**Cut:** the phrases "audit quality" and "verifies audit workpapers", and any statement about Vietnamese practice. Write "rubric conformance of reperformable staff-level workpaper cells (synthetic, English, USD)". Nothing else costs as much credibility per word.

## 6. Persona deliverable: accounting lens
### 6.1 ISA / VSA alignment
| ISA (current) | VSA counterpart and status | Use in D4 |
|---|---|---|
| ISA 230: para 8 experienced-auditor test; para 9 identify preparer and reviewer, date, extent; paras 14-16 no deletion, post-assembly changes need reason, when, by whom (VERIFIED, 2009 text; later conforming amendments unchecked) | VSA 230 "Tài liệu, hồ sơ kiểm toán": in force under Circular 214/2012; in draft-31 (VERIFIED) | W0 read-only plus change log = para 16 analogue; ACCEPT_SCOPED = "extent of review" |
| ISA 500: relevance, reliability, inconsistent sources (INFERENCE). IAASB ED-500 dates from Oct 2022; no 2026 draft found (REPORTED) | VSA 500 "Bằng chứng kiểm toán": same status | VALUE ≈ inspection, COMPUTED ≈ recalculation, TEXT weakest; add reliability tier |
| ISA 530: incorrect acceptance hurts effectiveness, incorrect rejection efficiency; non-sampling risk (REPORTED, ISA (Ireland) 530) | VSA 530: stays under Circular 214/2012 even in draft-31 (VERIFIED) | FA (errors left in ACCEPT_SCOPED files) = effectiveness: make it co-primary; KR, escalations = efficiency; common-mode = non-sampling risk; CP bounds = attribute sampling (0 deviations in 59 items bounds 5% at 95%, computed) |
| ISA 220 (Revised), ISQM 1/2: effective 15 Dec 2022; partner stays responsible (REPORTED) | VSA 220 "Quản lý chất lượng cuộc kiểm toán BCTC" in draft-31; VSQM 1/2 from 2029, VSQC 1 until then (REPORTED) | AI reviewer = technological resource a firm must justify; CR/KR/FA are tool-validation evidence only if severity-weighted |
| ISA 320/450: materiality, clearly trivial | VSA 320, 450 in draft-31 (VERIFIED) | triage and weights |

### 6.2 What an auditor would measure instead of, or beside, CR/KR
Verdict: fix/break is a legitimate tool-reliability construct and the wrong audit-quality construct.
1. **Mapping.** CR = error yield of review. KR = review-introduced error (rework if caught, misstatement if posted). ESCALATE = review point to be cleared. FA = incorrect acceptance, the risk regulators care about. Common-mode = non-sampling risk.
2. **Endpoints (tier S; CR/KR stay the registered primary).**
   - Residual and introduced misstatement in units of performance materiality, gross and net, by direction (overstated assets or income is the dangerous side).
   - False-assurance rate: true errors in blocks marked ACCEPT or ACCEPT_SCOPED.
   - Escalation yield: precision, plus detection that counts escalated true errors.
   - Severity by CPAs, outcome-blind, on criterion text (FINAL only inside the evaluator role): S1 can change a balance above PM or a conclusion; S2 above clearly trivial or fails the ISA 230 para 8 test; S3 housekeeping.
   - Review-note validity and CPA-timed minutes per escalation (student self-timing is not credible).
   - Triage: report differences below a registered clearly-trivial share of PM separately (CPAs set it).
3. On FAB amounts are mostly unavailable, so S1-S3 carries the weight; on L4 the hidden world gives exact amounts and the planning memo gives PM.

### 6.3 What the accounting faculty would co-sign or co-author
- **Co-sign:** a scoped title ("AI review of agent-prepared staff-level workpapers: rubric conformance, severity and false assurance"); the construct chapter if they write it; the CPA codebook and face-validity table; the ISA 230-style demo block.
- **Co-author:** validation evidence for an AI reviewer under ISQM 1 (outlets such as JETA, IJAIS, Managerial Auditing Journal: INFERENCE, unchecked) and a teaching case (6 workpapers with natural errors and keys, from the MIT generator).
- **Would not sign:** any step from reperformable cells to "audit quality", "reduces audit risk", auditor reliance or Vietnamese practice.

### 6.4 A Vietnamese angle that is real
- **The panel is the asset.** Recruit 3 from the public register of practising auditors (Circular 05/2025 amends its rules: REPORTED); credential = registration plus 3+ years of fieldwork. Roles: row 2. Synthetic data, so no confidentiality issue.
- **FY2026 is a three-regime year.** Circular 99/2025 from 1 Jan 2026 (VERIFIED by R2-03). Decree 254/2026 and Circular 91/2026 on e-invoices from 1 Jul 2026, replacing Decree 123/2020 as amended and Circular 32/2025 (REPORTED, EY Vietnam alert, full text read). Draft VSA 1 Jan 2027; VSQM 1 Jan 2029. A mid-year invoice-regime change hits every FY2026 audit. Add an in-force-on-transaction-date check to the evidence contract; test it on 12-20 CPA-written items (R2-03's RQ5 Part B, shortened).
- **E-invoices as evidence.** Tax-authority-coded e-invoices are external and structured (format details unverified). A three-way test (GL, e-invoice list, VAT return) is deterministic, Vietnam-specific and audit-relevant; the hidden world can render all three. A robustness slice after L4's gold audit, not a new benchmark.
- **Real-error realism.** Ask the Ministry of Finance or VACPA for summaries of common deficiencies from audit-file quality inspections (framework: Circular 157/2014, REPORTED; no public taxonomy found). If they exist, compare AI error types with human ones.
- **Not real:** translating FAB to VAS. Procedures are ISA-universal; VAS changes treatment and document formats in a few areas (fixed-asset depreciation, receivable provisions, FX, VAT), so localise only those (INFERENCE).

## (a) Formal reviewer's assessment
**Strengths.** (1) Right control logic: W0 immutable, versioned W1, human approval, "ACCEPT_SCOPED is not no-errors", "EIR is not an audit opinion" (VERIFIED, 22c and VERIFY handout). (2) Natural agent errors. (3) Preregistration, firewall and negative-result discipline are rare in student work. (4) Deterministic checks resemble inspection and recalculation.
**Weaknesses.** Items 1-5 above, plus 25-35 labelling hours per student (roadmap 29 §5) by non-auditors.
**Questions to the students** (answer in audit terms):
1. A reviewer wrongly edits an immaterial formula and misses a 20% overstatement of receivables. Which is worse, and where is that in CR/KR? What is performance materiality in your binders?
2. Your gate accepts a client-file quote that contradicts a bank confirmation. What should the source hierarchy do?
3. Which sampling risk is your FA, and why does it matter more than KR?
4. Show the ISA 230 sign-off for an EIR-reviewed file.
5. Which VSA edition applies on the thesis date, and which on 1 Jan 2027?

**Provisional grade (local scale; 6 = pass, 8 = good).** As planned 6.0/10 (claims must be re-scoped). As upgraded 8.0/10.

## (b) What my field would count as a genuine contribution
(1) An audit-native evaluation instrument for AI reviewers: ISA-mapped, severity- and materiality-weighted, CPA-validated (content validity, κ); none known to me (INFERENCE; accounting databases not searched). (2) Measured rates of review-introduced misstatement and false assurance for AI reviewers of AI-prepared files. (3) A split of residual risk into what cheap 100% reperformance removes and the common-mode part that remains (non-sampling risk). (4) The effect of evidence tiering on harmful repairs. A higher rubric score is not a contribution.

## (c) Top three changes
1. Re-found the endpoints on audit constructs (6.2) with a CPA-written codebook, registered before ~11/14.
2. Put three registered auditors in roles that use their judgement, plus a two-CPA reviewer baseline on a subset.
3. Add the evidence-reliability tier, conflict leads to ESCALATE, and as-of-date regime checks, each with an ablation.

## (d) Demo (VERIFY + ASK)
Right logic, wrong artifacts. Diagram 22c and the VERIFY handout show maker-checker, read-only W0 and human sign-off, which most AI-audit demos lack, but a flow diagram is not what an auditor opens. Convincing = every screen is a real log row, in audit objects:
- workpaper view with source references and the reliability tier of each cited document;
- review-note sheet (note, locator, severity S1-S3, proposed action, cleared-by), exportable;
- ISA 230-style block: prepared by (agent, model, version, date), reviewed by (EIR, extent = compared scope), approved by (named human, date);
- four real cases: baseline also catches; EIR fails (common-mode miss); ESCALATE with reason code; a wrong repair with a plausible quote;
- KR and false assurance beside CR; CPA-timed minutes per escalation;
- no invented amounts (the handout's AR example is labelled invented); VND with dot separators if rendered locally.

ASK: keep "not audit evidence" (entity information is not evidence until its reliability is established; INFERENCE) and show source tier and as-of period. A three-CPA walkthrough with a short structured rating turns the demo into a result.

## (e) The AI-assisted way of working
Disclose it with its controls; never hide it; call it a contribution only if measured. In my terms it is a control environment: maker-checker, version control, segregation of duties (builder, tester, grader), freeze, access log. The weak point is authorisation: the plan-owner AI drafts plans, issues rulings and prepared the "signed" receipt (R2-12, VERIFIED there), so approvals look relayed, not human-evidenced, and a committee will read override risk. Show a one-page control matrix (activity, AI role, human control, evidence), student-written memos for gate rulings, AI-free grading with attestation, and apply the ISA 230 test to your own repository: could an experienced researcher with no connection to the project see what was done, by whom, when and why? A preregistered human-AI workflow can be a methods appendix or workshop note if instrumented (overrides, errors caught, hours); it cannot replace results.

## 7. Sources
- FAB (VERIFIED): https://arxiv.org/abs/2609.32835 ; https://arxiv.org/html/2609.32835 ; local FAB repo README, docs/benchmark-tasks.md, `planning_inputs.py`; repo plan 01 (§2.3, §7.3), 23, 31, partner 29, 22c PNG, VERIFY handout.
- ISA 230, 2009 text hosted by UEL (VERIFIED): https://ktkt.uel.edu.vn/Resources/Docs/SubDomain/ktkt/VanBan/ISA/ISA%20230.pdf
- ISA 530 (REPORTED): https://iaasa.ie/wp-content/uploads/2022/11/ISA-530_Oct_2022.pdf ; https://www.frc.org.uk/docs/1322/html
- ISA 220 (Revised)/ISQM 1 and ED-500 (REPORTED): https://www.iasplus.com/en-ca/meeting-notes/international-assurance-and-auditing-standards-board/2020/iaasb-meeting-highlights-september-2020/quality-management-at-the-engagement-level-iaasb ; https://iaasb.org/publications/proposed-international-standard-auditing-500-revised-audit-evidence-and-proposed-conforming-and
- Draft of 31 VSAs, 4th draft (VERIFIED text): https://cdn.thuvienphapluat.vn/uploads/Hoidapphapluat/2025/TTTT/250928/du-thao-Thong-tu-31-chuan-muc-kiem-toan.pdf
- VSQM 1/2 (REPORTED): https://thoibaotaichinhvietnam.vn/bo-tai-chinh-ban-hanh-2-chuan-muc-kiem-toan-viet-nam-ve-quan-ly-chat-luong-204472.html
- Circular 157/2014 (REPORTED): https://caselaw.vn/van-ban-phap-luat/264459-thong-tu-157-2014-tt-btc-quy-dinh-ve-kiem-soat-chat-luong-dich-vu-kiem-toan-do-bo-truong-bo-tai-chinh-ban-hanh
- Decree 254/2026 (REPORTED): https://www.ey.com/content/dam/ey-unified-site/ey-com/vi-vn/technical/tax/documents/ey-vn-decree-254-on-electronic-invoices-and-electronic-documents.pdf
- Circular 99/2025 (VERIFIED by R2-03): https://static3.luatvietnam.vn/uploaded/others/2025/10/30/tt99_3010133637.pdf
