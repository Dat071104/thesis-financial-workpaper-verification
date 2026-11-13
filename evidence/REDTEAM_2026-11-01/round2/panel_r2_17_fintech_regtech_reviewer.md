# Panel R2-17 (reviewer-lecturer, FinTech / RegTech / financial risk management): review of proposal v1

Labels: VERIFIED = primary text or local file read today; REPORTED = law-firm or press summary, or recalled and not re-checked; INFERENCE = mine. 15 web calls used; no round-1 report exists for this seat. Every Vietnamese legal fact below is REPORTED: the students must open the primary texts and record article numbers before citing.

## 1. Score of v1: 5.5/10 (no round-1 score)
Right control design, wrong audience. W0 immutable, versioned W1, cell-level change log, ESCALATE, human sign-off and "ACCEPT_SCOPED is not 'no errors'" are what a model-risk validator wants (VERIFIED, diagram 22c, handout p.5). But v1 has no regulatory frame, no validation-grade evidence, a five-line RQ5 and silence on advice. The repo plan as it stands is 5.0. With §6 I would give 8.0, independent of the G2 outcome.

## 2. What is still wrong (ranked)
1. **MAJOR, FATAL for a regtech examiner: no regulatory or governance anchor.** v1 cites Circular 99 and VSA only for RQ5. In the repo's .md docs and deliverables, no file mentions SR 11-7/26-2, the EU AI Act, SBV, an AI law or model risk; the only regulatory sources found are PCAOB AS 1201/1215 and a GenAI Spotlight in one Sol review (VERIFIED, Grep). "So what for a bank, audit firm or regulator?" is unanswered, and Vietnam's AI rulebook changed this year (SBV Circular 53/2026 is dated 30 Sep).
2. **MAJOR: reliance language without validation-grade evidence.** A validator needs outcomes analysis on in-scope data, monitoring, version control for an API model and independent challenge. v1 has 22 synthetic tasks, one backbone, authors as graders, no monitoring or model-drift rule. "Certified" and "guarantee" are not supervisory vocabulary; use tolerance, threshold, risk appetite.
3. **MAJOR: RQ5 overclaims "misread regulations".** A deterministic gate certifies quote existence, in-force status and numbers, not legal interpretation (applicability, exceptions). The professor's R2 design has the right shape but is oversized (7 arms, 72 questions, 3 corpora), its keys are written by non-lawyers, and its corpus omits the AI-governance instruments, the most topical and fastest-moving texts.
4. **MAJOR: "unsuitable advice" is untreated.** A deployed ASK drifts toward advice, and reported SBV material lists automated advisory as a banking AI use. "ASK refuses personalised recommendations" is an untested control. I found no MoF or SSC AI circular (two searches; weak negative).
5. **MAJOR: the team's own references are drift specimens.** The brief's SR 11-7 anchor was superseded on 17 Apr 2026 (VERIFIED); EU high-risk dates moved (REPORTED); search summaries of SBV Circular 53/2026 disagree on payment thresholds and phasing. A thesis on misread regulations needs a primary-source manifest.
6. **MINOR:** offshore LLM APIs on real Vietnamese client data trigger a PDPL/Decree 356 cross-border impact assessment (REPORTED): harmless for synthetic data, fatal for enterprise claims. Builder, reviewer, executor and red team share a few vendor families, so effective challenge needs a human challenger (§e).

## 3. Path to 9/10 and 10/10
**9/10** (class; cost; time):
1. Primary-source manifest (AI Law, PM Decision 33/2026, Circular 53/2026, PDPL + Decree 356, Circular 99, EU AI Act + Omnibus, SR 26-2): sha256, article numbers, as-of date; unverifiable claims deleted. FEASIBLE; $0; 10-15 h, by 11/14.
2. **Verifier Validation Pack** in SR 26-2 order (intended use and materiality, conceptual soundness, outcomes analysis, monitoring, limits and compensating controls, vendor and change control, inventory, documentation), an independent validation report by SV2 in his or her own words, and a known-bad-verifier test (a rubber-stamp, citation-faking or always-repair verifier must fail the pack). FEASIBLE; $0-10; 3 weeks, Dec-Jan.
3. Reliance as control testing: attribute-sampling plan (59 clean items support a 5% tolerable deviation rate at 95%; ln 0.05 / ln 0.95, computed), one executed human re-audit of accepted blocks, Clopper-Pearson bound. FEASIBLE; $0; 1 week after E3 logs.
4. RQ5-lite (§6.3), frozen before the first answer. FEASIBLE; $15-30; 3-4 weeks, freeze 12/12.
5. One legal or compliance reviewer audits 25 keys; one bank model-risk or internal-audit practitioner reads the pack. FEASIBLE with a contact, else STRETCH; $0-150; recruit now.
6. Governance chapter plus a 4-page policy brief, "AI maker-checker independence". FEASIBLE; $0; 2 weeks.
7. Demo rebuilt on real logs (§d). FEASIBLE after B1 logs; $0; 3-4 builder-weeks.
8. Human-factors check of the HITL step: 6-10 accountants review flagged blocks with and without evidence quotes. STRETCH; $100-300; Feb-Mar.

**10/10:** a bank, VACPA or regulator unit pilots or comments in writing on the pack (STRETCH to try, OUT OF REACH to plan); shadow-mode back-test on real de-identified workpapers (OUT OF REACH, NDA); peer-reviewed RegTech or FinNLP acceptance (STRETCH).

## 4. The ceiling
About 9 on this lens. Most ambitious credible version: **an AI maker-checker for reporting controls, validated like a model**. FAB and the exact-gold L4 give outcomes analysis; EIR's typed evidence and W0/W1 trail give auditability; PREREG, firewall, ACCESS_LOG and R-VERIFY's independent recomputation are already segregation of duties (VERIFIED, PREREG §8); RQ5-lite adds temporal validity; CPAs and a legal reviewer are the independent challengers. Outputs: validation pack, regulation status graph, open checker, policy brief. Blockers above 9: no real workpapers, no regulator endorsement.

## 5. Highest-leverage addition; most important cut
**Add:** the Verifier Validation Pack with one practitioner review. It turns a CS measurement into something a financial institution's risk function can use, is mostly text the students own, costs about $10 and survives G2 = NO-GO.
**Cut:** the "Private Enterprise Financial Intelligence" framing and its unevaluated enterprise claims (permission-aware retrieval, role-based access, publish). They invite PDPL, residency and access-control questions a mock demo cannot answer.

## 6. Persona deliverable

### 6.1 Regulatory status on 2026-11-01
- **AI Law 134/2025/QH15:** passed 10 Dec 2025, in force 1 Mar 2026; three risk tiers, provider self-classification; high-risk duties: risk management, data governance, documentation, human oversight; legacy finance systems get 18 months (to 1 Sep 2027). REPORTED (Duane Morris).
- **Digital Technology Industry Law 71/2025/QH15:** in force 1 Jan 2026; AI labelling and responsibility articles (44-45 reported); interplay with the AI Law unconfirmed. REPORTED.
- **PM Decision 33/2026/QD-TTg:** high-risk list in six fields; banking = automated electronic transactions and automated credit decisions; no securities, insurance, accounting or audit item reported. REPORTED. INFERENCE: D4 is not on it.
- **SBV Circular 53/2026/TT-NHNN:** signed 30 Sep 2026, in force 15 Nov, four days before the midterm. Covers credit institutions, foreign bank branches, payment intermediaries, e-money and credit-information firms and others. Three lines of defence, human intervention and suspension, logging, change management, outsourcing leaves liability with the bank, chatbot disclosure, impact assessment for high-risk systems; existing systems by 1 Mar 2027 (one source). REPORTED (primary text not read).
- **PDPL 91/2025/QH15 + Decree 356/2025/ND-CP:** in force 1 Jan 2026; replace Decree 13/2023; transfer impact assessment covers cloud processing; fines up to 5% of revenue. REPORTED.
- **MoF, SSC, insurance AI rules:** none found. INFERENCE.
- **EU AI Act:** Annex III 5(b) credit scoring of natural persons, 5(c) life and health insurance pricing (text as widely cited). Application moved from 2 Aug 2026 to 2 Dec 2027 (Annex I to 2 Aug 2028) by the Digital Omnibus: deal 6 May 2026 (Gibson Dunn, pre-adoption); one blog reports adoption 29 Jun and Regulation 2026/1744 in force 27 Jul, unverified, check EUR-Lex. REPORTED. D4 is outside Annex III.
- **US SR 26-2, 17 Apr 2026 (VERIFIED, pp. 1-12):** replaces SR 11-7; "does not set forth enforceable standards"; "model" excludes spreadsheet arithmetic and deterministic rule-based software; footnote 3 puts generative and agentic AI out of scope; effective challenge needs expertise, independence and standing; aggregate risk includes "common assumptions, data, or methodologies"; validation generally before first use. INFERENCE: EIR's checker is not a "model" and its LLM adjudicator is out of scope, so a validation protocol for agentic verifiers fills a gap.

### 6.2 D4 against an institution's AI governance; what a validator requires
- **Validation:** CR/KR with intervals, G1 and replay fidelity are outcomes analysis, but synthetic.
- **Monitoring:** none. Propose KPIs from logs: repair rate, escalation rate, checker-fail rate, repeat-run noise, sampled human deviation rate, spend.
- **Human in the loop:** ESCALATE and approval fit "intervene, suspend" (Circular 53, REPORTED). A validator will test automation bias: log reviewer time and override rate.
- **Audit trail:** W0 hash, versioned W1, change log, evidence locators, SPEND_LEDGER, ACCESS_LOG, DEVIATIONS.md (VERIFIED, PREREG §8-10). Gap: model ID, prompt hash and provider route per call.
- **Concentration:** SR 26-2's "common assumptions, data, or methodologies" is RQ1's common-mode share; the FSB flagged third-party concentration and correlated models in 2024-25 (REPORTED, recalled). Say it that way: the concentration risk of one model family making and checking.

Validator's checklist before reliance (INFERENCE from SR 26-2 and Circular 53): (1) intended use and materiality: reperformable cells, not an opinion; (2) outcomes analysis on in-scope data, ideally shadow mode on the institution's own history (D4 has none); (3) false-assurance rate of ACCEPT_SCOPED, because missed errors dominate; (4) stability: repeat-run noise, pinned model version, revalidation trigger on provider change, exit plan; (5) independent validation, labels not by the authors; (6) monitoring thresholds; (7) override and kill switch; (8) vendor, outsourcing and PDPL controls; (9) inventory entry. Without (2)-(4) there is assistance, not reliance.

### 6.3 Regulations, advice, RQ5, credibility
Verdict: "misread regulations" is partly addressable (citation fidelity and temporal validity, not interpretation); "unsuitable advice" only as a tested guardrail. Neither derails the thesis if sequenced after T0 and capped near $30 and 3-4 builder-weeks.
- **RQ5:** as v1 it is a token; as the professor designs it, meaningful but oversized. Re-point it: four arms (plain RAG, citation-aware, deterministic gate, cross-family evaluator); headline = stale-regime and unsupported-citation rate, never "legal correctness"; add the §6.1 instruments. "Does automatic approval of a 40 million VND loan fall under high-risk?" has threshold gold, and disagreement among secondary sources makes good traps. Build a status graph (instrument, effective from and to, supersedes, amends) for about 25 instruments: the owned RegTech artifact, and what makes the in-force gate deterministic. A legal reviewer audits 25 keys.
- **Advice:** do not study suitability. Test the guardrail: 30-40 prompts (informational, personalised recommendation, ambiguous) with policy labels; the scope guard must refuse or escalate. About $2. Claim "control tested", never "advice quality". Investment consulting is a licensed activity (INFERENCE, recalled), so "information, not advice" is also a legal boundary.
- **Credibility for industry and regulators:** use their vocabulary (maker-checker, four-eyes, effective challenge, materiality, tolerance); state what D4 is not (no audit opinion, no compliance claim); release the pack, graph and checker; name the practitioner reviewer; tie the midterm to Circular 53 taking effect on 15 Nov.

## (a) Reviewer's assessment
**Strengths:** timely problem (AI reviewing AI in reporting controls) as Vietnam's AI rulebook starts to bite; strong audit-trail design; preregistration with role separation and independent recomputation, rare at bachelor level; honest scope labels; measured costs.
**Weaknesses:** §2.
**Questions to the students:** (1) Under Circular 53/2026, what tier and duties would a bank face using your verifier in internal audit? (2) SR 26-2 excludes generative and agentic AI: how do you validate your LLM adjudicator, and which part of EIR is deterministic? (3) What is the false-assurance rate of ACCEPT_SCOPED, and how would a bank monitor it? (4) Who is the effective challenger, and why independent of the builders? (5) What happens to your validation if the provider silently updates the model? (6) How did you test that ASK refuses personalised advice? (7) What does PDPL require if a Vietnamese firm sends workpapers to an offshore API?
**Provisional grade:** as planned 5.0/10; as upgraded (v1 + §6) 8.0/10.

## (b) What my field counts as a genuine contribution
(i) A human-validated measure of the independence value of AI checking AI: the share of errors a same-family reviewer cannot see, framed as concentration risk. (ii) A validation method for generative and agentic verifiers where SR 26-2 is silent, shown to discriminate good from bad verifiers. (iii) A deterministic temporal-validity gate and status graph for Vietnamese regulatory QA, with a measured stale-regime rate. Not counted: a pipeline, a regulation mapping without a test, any compliance claim.

## (c) Top 3 changes
1. Validation pack with the known-bad-verifier test and SV2's sign-off. 2. RQ5 re-pointed to regulatory drift plus the scope-guard test, with a legal reviewer. 3. One external practitioner review and the maker-checker policy brief.

## (d) Demo (VERIFY + ASK shell)
Diagram 22c is governance-literate: ACCEPT_SCOPED, ESCALATE, read-only W0, the isolation rule and the "known blind spot" box are the right messages, and roadmap 29 already demands real decision logs and a failure case (VERIFIED). ASK and the shared evidence layer (permission-aware retrieval, role-based access, audit log) are labelled "not evaluated": decoration, and the title implies enterprise readiness. A convincing demo, from real logs only:
1. An audit-pack export for one run: hashes of W0, D, P; model ID and prompt hash per call; per-block decision with locator and checker result; reviewer decision with timestamp and reason; W1 diff; ledger rows.
2. Four cases: baseline also catches; EIR corrupts or misses; ESCALATE; false assurance (ACCEPT_SCOPED while an out-of-scope error remains).
3. A monitoring panel: repair, escalation, checker-fail, noise floor, sampled deviation with bound, revalidation triggers.
4. In ASK, from RQ5 logs: a stale-regime question answered through the in-force gate, an abstention, a refused advice prompt, an "AI notice" (AI Law and Circular 53, REPORTED).
5. Banner: research prototype, synthetic data, no legal advice, no compliance claim.

## (e) The AI-assisted way of working
Not a weakness to hide: a financial institution treats undisclosed AI in a control process as a finding. Disclose it as a methodology in three-lines-of-defence form. First line: builders and SV1 develop and own. Second line: SV2's black-box tests, R-VERIFY recomputation, and the proposed CPAs and legal reviewer validate and challenge. Third line: professor, committee and red team assure. Effective challenge needs independence, expertise and standing (SR 26-2), so AI critics are advisory and a human holds the veto; name vendor families per role and list the human-only decisions. It becomes a contribution only if logs turn into data (reversed rulings, defects found by independent tests, human overrides of AI advice). One appendix page, not a pillar.

## 7. Sources
- VERIFIED: https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm ; https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf ; local: diagram 22c, roadmap 29, VERIFY_MODE PDF, docs/plan/23 §8-10, docs/reviews/SOL_REVIEW_V2, Grep over docs and deliverables.
- REPORTED (read): https://blogs.duanemorris.com/vietnam/2026/03/03/vietnam-the-first-law-on-artificial-intelligence-what-you-must-know/ ; https://vnba.org.vn/vi/nhnn-ban-hanh-thong-tu-quy-dinh-ve-an-toan--quan-ly-rui-ro-khi-ung-dung-ai-trong-nganh-ngan-hang-23831.htm ; https://thitruongtaichinhtiente.vn/nhnn-ban-hanh-quy-dinh-ve-an-toan-quan-ly-rui-ro-khi-ung-dung-ai-trong-nganh-ngan-hang-86130.html ; https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/
- REPORTED (search listings, not read): https://www.vietnamplus.vn/ban-hanh-danh-muc-he-thong-tri-tue-nhan-tao-co-rui-ro-cao-post1121909.vnp ; https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/legal-alert-march-2026-decree-no-356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law ; https://english.luatvietnam.vn/law-on-digital-technology-industry-no-71-2025-qh15-dated-june-14-2025-of-the-national-assembly-405695-doc1.html
