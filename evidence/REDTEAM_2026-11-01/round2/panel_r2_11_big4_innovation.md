# Panel R2-11: Big Four audit-innovation / AI-assurance lead (new member)

Labels: V primary page read; R secondary or search summary (PCAOB site refused fetch: PCAOB items are R); I inference. 8 web calls.

## 1. Score of v1: 4.5/10
Right frame (do no harm, escalation, evidence independence), but no named buyer, no human step, no cost model in firm units, no standards map, and a construct (rubric conformance) firms do not buy. Section 3 items 1-2: 6.5-7; items 3-5: 8; items 6-7: 9 (hard). Ceiling 8.5; firm or regulator adoption is out of reach.

## 2. What is still wrong (ranked; fix in brackets)
1. **MAJOR (FATAL if "reliance" or "audit quality" is claimed): results do not transfer to production error density.** FAB W0 fails ~13% of criteria (partial score 87.3%, R2-14, V). Net gain = pi*CR - (1-pi)*KR, so break-even KR* = pi*CR/(1-pi); at CR 0.4: 6.0 pp at pi 13%, 1.2 pp at 3%, 0.4 pp at 1%. The planned NIM_KR (2 pp tolerated KR increase over the comparator; plan 01, v2-C not yet frozen) is offset by a CR gain of 13 pp at pi 13%, but needs 65 pp at pi 3% (about a quarter of workpapers defective; my guess) and is unreachable at 1%. Certifying KR <= 0.5% needs >= 598 zero-harm correct cells; FINAL's ~227 clustered criteria cannot certify below ~1.3%. [Register NIM_KR with a density sensitivity; report CR/KR/FA at pi = 1, 3, 13%.]
2. **MAJOR: wrong cost unit.** v1 prices tokens; firms price senior minutes. Workbook ESCALATE fires on >= 1 UNRESOLVED block (plan 01 s2.5, V), so coverage may be low; workload is 20 author-timed blocks (V). At 90% sensitivity and 5% false flags, queue precision is 73% at pi 13%, 36% at 3%, 15% at 1%. [Coverage and CPA-timed minutes become co-primary.]
3. **MAJOR: no human in the measured loop.** FRC (30 Mar 2026, V) makes human-in-the-loop one of four mitigations and warns of automation bias; "do no harm" here is AI-only. [Item 6 below.]
4. **MAJOR: action space is not audit review.** FAB's reviewer rewrites cells (R2-14, V); practice is notes, clearance, sign-off (ISA 230 para 9, V by R2-14). [Rename REPAIR "proposed change"; score a correct ESCALATE; export a review-note ledger.]
5. **MAJOR: scope versus where audit quality fails.** PCAOB 2025 inspection themes (R): controls testing, revenue, estimates, data used in testing. D4 covers mechanical reperformance and lacks a source-reliability tier (R2-14). [Scope sentence; tier ablation.]
6. **MINOR:** "certified", "guarantee", "framework" are not firm vocabulary. Vietnam's binding standard is VSQC 1 until 2029 (R, R2-14): present ISQM 1 as firm methodology.

## 3. Path to 9/10 and 10/10
1. **Economics annex** (KR*, queue precision, zero-harm n at pi 1/3/13%; tier-S before ~11/14; students derive it by hand). FEASIBLE; $0; 2 days.
2. **Review-note ledger export** (locator, status, reason code, ISA 230 fields), ESCALATE scored, glossary and standards map. FEASIBLE; $0-10; 1 week.
3. **3 registered CPAs:** severity vs performance materiality, both-miss adjudication, ISA 230 self-sufficiency rating of 20 evidence packs, timed minutes. FEASIBLE with one contact; $0-150; Dec-Jan.
4. **L4 certification suite:** versioned, private seeds, recertify on model change; known-bad reviewers (rubber-stamp, always-repair, quote-faker) must fail. FEASIBLE; <$30; 3 builder-weeks.
5. **BYO-data kit:** one command on private workbooks, aggregate-only report. FEASIBLE; $0; 1 builder-week.
6. **Automation-bias pilot:** 12-20 senior accounting students or 6 CPAs, with/without flags, planted wrong flags. STRETCH; $50-150; Feb-Mar.
7. **Comment and response:** one practitioner's written comment; a 2-page response to the IAASB ISA 330/500/520 draft (due 15 Dec). STRETCH; $0; 3 weeks.
8. **10/10:** a firm runs the kit on real files, or IAASB, FRC or VACPA cites the suite. OUT OF REACH.

## 4. The ceiling
An assurance case for an AI first-line reviewer: the evidence a firm's AI governance board needs before pre-review may shorten senior review. It fills a stated gap: FRC calls LLM testing "qualitative in nature" (V); the ACCA piece gives no time-saved or error-rate figures (R). Second use: test evidence for AI-assurance over management's AI-prepared schedules (EY, KPMG, PwC offerings: R). 8.5 here; 9+ needs real workpapers.

## 5. Highest-leverage addition; most important cut
**Add:** measure the human step: CPA-timed minutes per escalation, with vs without evidence pack (inside CPA labelling), plus the automation-bias pilot, all at production density. A firm buys senior minutes saved at bounded residual risk.
**Cut:** reliance and enterprise-product language ("audit quality", "certified", "guarantee", "Private Enterprise Financial Intelligence", ASK as product); keep ASK only as the measured RQ5 citation test.

## 6. Persona deliverable
### P1. Industry pull and standards position (checked 2026-11-01)
| D4 output | Pull /10 | Why |
|---|---|---|
| Auto-graded test environment | 8 | FRC (V): certification = default, edge, diverse, known-issue cases, recertify on material change. EY: capabilities tested, certified, drift-monitored (R). Needs private seeds. |
| Escalation queue | 8 if costed in minutes | ISA 220 (Rev) direction, supervision, review; EY agents raise review notes, a workpaper-review agent is reported (R). |
| Evidence-citing gate | 7 as spec | ISA 500 draft (V): strengthened relevance-and-reliability requirements for information used as evidence; ISA 230 paras 8-9, 14-16. |
| Fix/break (CR/KR/FA) | 7 definitions, 2 FAB numbers | ISQM 1 32(f)/(h): technological resources, vendor ones included, must be appropriate (R). Only density-translated numbers matter. |
| Validated grader | 5 | CPA-labelled agreement is citable; student labels are not. |

Position: IAASB draft ISA 330/500/520, 5 Aug 2026, due 15 Dec (V); IAASB AI guidance non-authoritative, Dec 2025 decision (R); FRC Generative and Agentic AI Guidance, 30 Mar 2026 (V); PCAOB: no AI standard, GenAI Spotlight (Jul 2024), AS 1105/2301 technology-assisted analysis from FY 15 Dec 2025, AI in the 23 Jun 2026 agenda request (R).

### P2. Use case and KPIs
AI pre-review of AI-prepared workpapers before the senior. Start in shadow mode with no cut in human review (FRC discusses limited deployment, V). FRC tolerates higher AI error if total audit risk beats the alternative procedure (V), so a two-CPA human baseline is needed.
KPI start thresholds (mine, I; D4 source in brackets):
- **Reviewer time saved:** >= 25% fewer senior minutes, <= 3 pp detection loss, crossover design [CPA-timed items].
- **Corruption tolerance:** silent edits zero; visible edits >= 95% CPA-accepted; KR <= half KR* (~0.6% at pi 3%) [KR, L4].
- **False assurance:** AI-cleared workpapers with >= 1 material error non-inferior to human-only review [FA, L4].
- **False-escalation tolerance:** <= 3-5 per workpaper, precision >= 50%, coverage >= 50% [workload].
- **Drift:** flip rate within noise floor; rerun suite on any model change [noise floor].
- **Self-sufficiency; automation bias:** median >= 4/5 on the ISA 230 para 8 test; wrong flags accepted <= 10-15% [CPA panel, pilot].

### P3. Quote, panel, pilot; Vietnam
What a real person in this seat would need (this report is not a quote).
- **Quote:** yes, from a one-page note with numbers, limits and three questions (workflow, KPIs, ISA 230 block); attribution "senior practitioner, audit innovation, Big Four, personal capacity"; no endorsement; named quotes need Comms and Risk clearance (I).
- **Panel:** yes, 2-3 CPAs via the professor or VACPA: synthetic items only, <= 3 h, written consent, anonymised, no firm material, modest honorarium; employer outside-activity rules apply (I).
- **Pilot on anonymised real workpapers:** no, and neither would legal: confidentiality is a statutory principle (Law 67/2011/QH12, Art. 43 per secondary summaries; amendment still a draft: R), templates are firm IP, anonymising counterparties is weak, external LLM APIs conflict with client contracts and PDPL 91/2025 (R, via R2-17). Alternative: the BYO-data kit run by someone with access.
- **Realistic for students:** synthetic data, public filings, expert-reviewed synthetic packets, the kit. Human subjects: consent, pseudonymised IDs, timings and choices only, school ethics rule checked; AI-use disclosure per Circular 49/2026 (R2-12). Publish aggregates; never "company X has errors" (panel 06). Local pull: mid-tier firms, VACPA, universities (I).

**P4. What D4 gets wrong about audit practice:** section 2 items 1-5; the cheapest four fixes cost $0 and <= 1 week.

## (d) Demo (VERIFY + ASK)
VERIFY is a credible kernel; ASK and the shared layer are decorative to a firm: chat over engagement files is a commodity (EY agents already answer engagement questions with source references: R), and "permission-aware retrieval, role-based access, publish" invites data-governance questions a mock cannot answer. Diagram 22c (V) already shows read-only W0, versioned W1, human sign-off and "ACCEPT_SCOPED is not no-errors". Convincing = a reviewer console on real logs (roadmap 29 requires them, V):
1. **Queue:** each ESCALATE with reason code, the cited quote in source context beside the W0-to-W1 diff, accept/reject/note, seconds to decision.
2. **Export:** review-note sheet plus ISA 230 block: prepared by (agent, model version, date), reviewed by (EIR version, extent = compared scope), approved by (named human, date); hashes of W0, D, P; model ID and prompt hash per call.
3. **Five real cases, not three:** baseline also catches; EIR misses (common-mode); ESCALATE; wrong repair with a plausible quote (automation-bias bait); false assurance (ACCEPT_SCOPED, error remains).
4. **Operating panel from logs:** coverage, escalations per workpaper, repair precision, FA, flip rate, minutes, at pi 3%.
5. No invented numbers; synthetic banner. A 3-CPA walkthrough with a structured rating turns the demo into data.

## (e) The AI-assisted way of working
Disclose it as methodology; never hide it; it is a contribution only if the logs become data. In a firm this is a tool-development file: ISQM 1 32(f)/(h) require appropriate technological resources, in-house or vendor (R); FRC expects documentation of how a tool was developed, tested and known to work (R); inspectors have criticised incomplete technology-resource registers (R, IAASA). D4 already has the mechanics (hash freezes, firewall log, independent tests). Weak points:
- the plan-owner AI writes rulings and prepared "signed" receipts (R2-12, V);
- STATE.md (V) records 40 AI-reviewer findings across three reviews, all accepted: in audit terms a 100% note-clearance rate suggests capitulation or weak challenge (I);
- planner, reviewer, builder and executor come from few vendors: the project reproduces its own common-mode problem; only human-independent evidence (blind grading, independent tests, CPAs) breaks it;
- AI red-team panels, this one included, are simulated personas: design input, never evidence, never quoted as experts.

Cheap contribution: classify those findings against independent test failures and human decisions (real defect / noise / accepted but later contradicted): a process-level CR/KR with human ground truth. One appendix table, rule written first. I agree with R2-12/14/17: control matrix, student-written Tier-1 memos, AI-free grading attestation.

## 7. Sources
- V: IAASB draft https://www.iaasb.org/publications/proposed-revisions-audit-evidence-risk-response-isa-330-isa-500-isa-520 ; FRC https://www.frc.org.uk/docs/9256/html/ ; local plan 01, STATE.md, roadmap 29, diagram 22c.
- R: https://www.accountingtoday.com/news/iaasb-to-pursue-non-authoritative-guidance-for-ai ; https://www.frc.org.uk/news-and-events/news/2025/06/frc-publishes-landmark-guidance-providing-clarity-to-audit-profession-on-the-uses-of-ai/ ; https://www.journalofaccountancy.com/news/2026/jun/pcaob-seeks-comment-on-standard-setting-and-research.html ; https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-staff-shares-observations-from-outreach-on-use-of-generative-artificial-intelligence-in-audits-and-financial-reporting ; https://dart.deloitte.com/USDART/home/news/all-news/2024/aug/sec-approves-pcaob-standards ; https://www.journalofaccountancy.com/news/2026/oct/pcaobs-latest-data-reveals-cleaner-inspection-findings/ ; https://www.icaew.com/technical/audit-and-assurance/Audit/quality-management-in-audit-firms/ISQM-1-Use-of-resources-obtained-from-service-providers ; https://iaasa.ie/wp-content/uploads/2024/11/IAASAs-Inspection-Insight-Series-5-International-Standard-on-Quality-Management-Ireland-1-ISQM-1.pdf ; https://www.cpapracticeadvisor.com/2026/04/07/ey-rolls-out-agentic-ai-in-assurance-across-its-global-network-of-accounting-firms/181097/ ; https://abmagazine.accaglobal.com/global/articles/2026/aug/practice/audit-s-not-so-secret-agents.html ; https://www.cpapracticeadvisor.com/2025/09/25/kpmg-boosts-ai-trust-services-with-new-ai-assurance-offerings/169708/ ; https://thuvienphapluat.vn/van-ban/ke-toan-kiem-toan/Luat-67-2011-QH12-kiem-toan-doc-lap-122184.aspx ; https://daibieunhandan.vn/siet-dieu-kien-hanh-nghe-tang-trach-nhiem-kiem-toan-doc-lap-10430416.html
- R2-12, R2-14, R2-17, panel 06: other reports, cited not re-checked.
