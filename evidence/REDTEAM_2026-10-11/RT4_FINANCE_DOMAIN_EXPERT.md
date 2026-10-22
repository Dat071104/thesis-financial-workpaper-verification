# RT4 — Finance / Audit Domain Red Team + Expert Verification Protocol

Date: 2026-10-11. Scope: report `13_BAO_CAO_TONG_HOP_THAY_2026-10-11.html` (§1, §5, §9–§10) and the partner roadmap. No `tests/`, rubric, FAB task data, `.env` or API was touched. No spending.

Evidence labels: **VERIFIED** = primary source opened (URL + quote). **SECONDARY** = news or vendor page opened, or a search snippet from a reputable site; the primary was not opened. **UNVERIFIED** = from memory, to be checked before it goes into the thesis.
Access note: pcaobus.org standard pages returned HTTP 403 and assets.pcaobus.org returned 404 for the standards. Every statement about AS 1105 / 1201 / 1215 text is therefore SECONDARY at best. Only the PCAOB Spotlight PDF was opened.

---

# PART A — Domain red team

## A0. Verdict in six lines
1. The premise is **emerging, not established**. The public record shows AI drafting and AI reviewing in pieces. It shows no end-to-end "AI drafts, AI repairs, human reviews escalations" workflow, and no firm that lets AI rewrite a workpaper unsupervised.
2. The weakest word in the report is "reperformance" (§1.2). In AS 1105 it means something different (A2). The weakest object is "ACCEPT" and "REPAIR" as autonomous decisions (accountability).
3. Unweighted CR/KR with a rubric as ground truth is a legitimate research instrument, but it measures agreement with a rubric author, not audit quality. Only an expert check can move that claim.
4. The report lists no practitioner evidence for "users" (§1.3). Expert input is therefore worth having. Its value is face validity, severity weights and a judge spot-check. It is not "validation of the method".
5. The human grading plan has a firewall problem (RT4-08).
6. No domain-FATAL for the research question. One conditional FATAL for the credibility of the numbers (RT4-01).

## A1. Is the workflow real? (2024–2026 evidence)

| Claim | Evidence | Label |
|---|---|---|
| Large firms use GenAI mostly for admin/research, and see potential in planning and performing audits | PCAOB staff Spotlight, July 2024 (p.4): integration "appears to be focused primarily on administrative and research activities. However, most audit firms interviewed noted the potential for using GenAI in certain aspects of planning and performing the audit." https://pcaobus.org/documents/generative-ai-spotlight.pdf | VERIFIED |
| Firms already name "evaluating the completeness of audit documentation against relevant documentation requirements" as a potential use, i.e. AI reviewing workpapers | same, p.4 | VERIFIED |
| Humans stay accountable; reviewers apply the same diligence to AI-assisted work | same, pp.4–5: "an engagement team member who uses a GenAI-enabled tool is still responsible for the results and documentation of the work"; supervisors "are expected to apply the same level of diligence as when reviewing work where GenAI was not involved"; GenAI "may sometimes generate new content that is false or misleading (so-called 'hallucinations')". Staff views, not a Board rule. | VERIFIED |
| EY embedded a multi-agent framework in EY Canvas (130,000 assurance professionals, 160,000 engagements, announced April 2026; regional releases are dated 7 and 20 April) | https://www.cpapracticeadvisor.com/2026/04/07/ey-rolls-out-agentic-ai-in-assurance-across-its-global-network-of-accounting-firms/181097/ ; EY regional releases (not opened) | SECONDARY |
| EY has two more agents in development; "One will review auditors' work papers and suggest improvements." Note the verb: suggest, not repair. | https://enterprisedna.co/resources/news/ey-agentic-ai-audit-global-enterprise-2026 | SECONDARY (aggregator; EY primary not opened) |
| Deloitte rolled out audit agents; a partner expects the time from documents received to workpapers populated to shrink | Bloomberg Law "Deloitte Adopts Advanced AI to Power Corporate Audits Globally" (search snippet; paywalled) ; Accounting Today 2025-05-28 on Zora/Global Agentic Network | SECONDARY |
| IAASB (Dec 2025) approved non-authoritative AI guidance after roundtables of 240+ stakeholders; stakeholders raised "reviewing work using AI tools" and ISA 220/ISQM 1 | https://www.iaasb.org/publications/technology-quality-management-roundtables-outcomes-and-next-steps (decision and roundtable facts VERIFIED, summary level); ISA 220 and "reviewing work" detail from https://www.accountingtoday.com/news/iaasb-to-pursue-non-authoritative-guidance-for-ai (Feb 2026) | VERIFIED / SECONDARY |
| PCAOB: technology-assisted-analysis amendments to AS 1105 and AS 2301 apply to 2026 audits (auditors evaluate relevance and reliability of information from tool outputs) | Search snippets (Integra newsletter May 2026, CalCPA); no AI-specific PCAOB standard as of a vendor blog (fieldguide.io) | SECONDARY |
| AICPA 2025–2026 guidance on AI in audit | Only snippets that "AICPA is developing guidance"; nothing citable | UNVERIFIED |
| Accountability failure is real in professional services: Deloitte Australia partly refunded a government report with AI-fabricated references | https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund (not an audit workpaper) | SECONDARY |
| Vietnam: Big-4 lead AI investment, "two-speed market"; Asia-Pacific lowest AI adoption in financial reporting (29% vs 39% North America) | Vietnamese journal snippets; https://vneconomy.vn/techconnect/kpmg-chau-a-thai-binh-duong-co-toc-do-ap-dung-ai-trong-kiem-toan-thap-nhat-the-gioi.htm (date unclear) | SECONDARY |

**Reading.** Drafting agents and reviewing agents are real or near-real. The autonomous "repair" step is the unevidenced part; the evidenced pattern is "suggest improvements" to a human. The report should say "emerging" and recast REPAIR as a proposal (RT4-03).

## A2. Mapping to standards

| Standard | What it says | Does EIR match? | Where it does not |
|---|---|---|---|
| AS 1105 (recalculation, reperformance) | Reperformance is "the independent execution of procedures or controls that were originally performed by company personnel" (SECONDARY, search snippet); recalculation checks mathematical accuracy | Recalculation matches the deterministic part of Δ and baseline B3. | EIR re-derives **the auditor's own workpaper**, not a client control. The correct label is "independent re-derivation / second blind preparation", not AS 1105 reperformance. Report §1.2 overclaims. |
| AS 1201 / ISA 220 (supervision, review) | Engagement partner is responsible for supervision; work is performed as directed and "supports the conclusions reached" (SECONDARY snippet of the PCAOB text) | The findings list F looks like review notes, which is a good mapping. | A real reviewer starts from W0 and the audit program, focuses on significant judgments and risk, and writes review points that the preparer clears. A reviewer does not blindly redo the procedure; that is dual preparation, which costs a full second job. EIR's blind step deliberately discards the preparer's rationale; a human reviewer wants it. AI cannot sign off. |
| AS 1215 / ISA 230 (documentation) | Documentation must let "an experienced auditor, having no previous connection with the engagement" understand the work (SECONDARY snippet) | Evidence citations (doc, page, value) resemble cross-references. | W1 replaces the preparer's record. Real documentation needs a change trail: who changed what, when, why, on what evidence. Late changes after completion must be documented (UNVERIFIED from memory). |
| Vietnam: VSA 220 / 230 / 500, VACPA | VSA are adapted from ISA by the Ministry of Finance (SECONDARY). Whether they track ISA 220 (Revised) is UNVERIFIED. | Same logic applies. | Local firms differ in tooling, English use and AI policy. |

Where EIR is strongest in practice: tie-out to source and recomputation (high-volume, low-judgment steps). Where it is weakest: estimates, judgments, evidence outside the binder (inquiry, observation, confirmations), and completeness against the audit program.

## A3. Findings

Format: `[RT4-xx] | severity | target | issue | evidence | fix | consequence if ignored`

- **[RT4-01] | FATAL (conditional) | §5.3 evaluator | All CR/KR numbers rest on a rubric treated as truth and an LLM judge. The only human check is two students, who are not audit practitioners. | Report §5.3, §10 Q6. In real engagements reviewers disagree on judgment calls; a rubric is one author's view. | Gate G1 plus a second judge plus an expert spot-check (Part B) with pre-registered agreement rules. Report CR/KR as "agreement with rubric". | If ignored, a professor or practitioner dismisses every number.**
- **[RT4-02] | MAJOR | §1.2, §3 | "Reperformance" (AS 1105) is misused, as shown in A2. | PCAOB wording, SECONDARY. | Rename EIR's mechanism "independent re-derivation / second blind preparation". Cite AS 1105 only for recalculation. | An auditor reader stops trusting the framing.**
- **[RT4-03] | MAJOR | §3 output a, W1 | "ACCEPT" and "REPAIR" imply the AI decides. The PCAOB Spotlight says responsibility stays with the engagement team and the reviewer applies the same diligence. W1 also lacks a change trail. | VERIFIED Spotlight pp.4–5. | Rename to AI-pre-review labels ("NO EXCEPTIONS FOUND", "PROPOSED REPAIR", "ESCALATE"). W1 is a tracked-changes proposal with a log: cell, before, after, evidence reference. | The "practical value" claim fails the first practitioner question: "who signs this?"**
- **[RT4-04] | MAJOR | §3 metrics | CR/KR are unweighted. One revenue-amount error counts the same as a formatting criterion. Criteria cascade: one root error flips many criteria, so criteria are not independent units. | Report §3 formula; §5.3 "unit = task" helps inference but not weighting. | Add severity tiers (material / significant / clerical) and report weighted CR/KR with weights from experts, frozen before FINAL. Count root causes as well as criteria. | A big CR gain could be all clerical; a small KR could hide one material corruption.**
- **[RT4-05] | MAJOR | §1, §3 objective | "Preserve correct work" is a safety constraint, not the objective of review. Corruption causes harm only if it survives to the signed file. | Reasoning. | Split KR into silent corruption (survives with ACCEPT/REPAIR) and reviewable corruption (flagged or ESCALATEd). Add an "unsupported conclusion remaining" metric. Ask experts what KR is tolerable. | The 2 pp NIM_KR looks arbitrary to practitioners.**
- **[RT4-06] | MAJOR | RQ4, §5.3 | The cost of ESCALATE is unmodelled. Each escalated block costs reviewer time; low-precision escalation produces alert fatigue and gets ignored. Report lists "workload" but no threshold. | §5.3 "workload của người". | Report escalations per workpaper, escalation precision (share truly erroneous), and time-to-clear vs review from scratch. Elicit tolerable values from experts (Part B, B2 block). | A method with high CR and 40 escalations per workpaper is unusable.**
- **[RT4-07] | MAJOR | §5.1 data | FAB binders are synthetic (two industries). Real evidence is messy (scans, emails, late confirmations, management overrides). Judgment areas and non-document evidence are absent. Rubric authorship is unknown to me. | Report §5.1. | State this limit. Ask experts a realism question (Part B). Do not generalize beyond "FAB-like tasks". | Overclaiming practical value.**
- **[RT4-08] | MAJOR | §5.3, §10 Q6 firewall | The two students build the method and also grade humanly. Grading needs the rubric criterion text. If they see PILOT/FINAL criteria before freeze, the "hidden rubric never reaches the method" rule breaks. Separately, showing rubric text to external experts may conflict with FAB's terms (UNVERIFIED). | Report §5.3 and the firewall rule in §1.1. | Students see rubric text only for DEV before freeze; FINAL human labels come after freeze and mainly from external experts. Check FAB's license. | Contamination claim by any reviewer.**
- **[RT4-09] | MAJOR | §5.2 B3 | Audit software already does footing, tie-outs and recalculation. The incremental value of EIR must appear on non-arithmetic criteria. | Report B3 baseline exists. | Pre-register stratified CR by arithmetic vs non-arithmetic criteria. | "AI re-adds the numbers" is the likely headline.**
- **[RT4-10] | MINOR | §1.2 | Motivation cites only AS 1105 and FAB. | A1 shows more. | Add PCAOB Spotlight, EY reviewer agent, IAASB; label the workflow "emerging". | Weak motivation paragraph.**
- **[RT4-11] | MINOR | Vietnam relevance | FAB is English and probably US-GAAP-flavored; Vietnam uses VAS and VSA. Local volunteers may know AI agents little (APAC adoption is low, SECONDARY). | A1. | Judge tasks by evidence and arithmetic. Add an "AI exposure" background item. Do not claim Vietnam market validity. | Experts rate unfamiliar framework details, not the method.**
- **[RT4-12] | MINOR | expert bias | Experts show algorithm aversion toward AI advice in a JAR 2022 auditor experiment (SECONDARY: https://papers.ssrn.com/abstract=4072876), and automation bias is the opposite risk. Volunteers who are friends add social desirability. | A1. | Hide AI/human origin and arm; use neutral wording and reverse-coded items; anonymous forms. | Likert results reflect attitude, not quality.**
- **[RT4-13] | MINOR | §6 | Alignment opportunity: the 2024 PCAOB amendments require auditors to assess relevance and reliability of tool-produced information (SECONDARY). The evidence-gate precision metric is directly "reliability evidence". | A1 table. | Report gate precision as a headline secondary result. | Missed practical hook.**
- **[RT4-14] | MAJOR | §10 Q6 | 3–6 volunteers cannot support generalization or statistical claims about "the profession". | Part B. | Use the panel as a bounded check; report ranges; no population claims. | Overclaim, easy attack.**

## A4. Domain kill scenarios (subjective probabilities, mine)

| # | Scenario | P | Early-warning signal |
|---|---|---|---|
| K1 | Practitioners say blind re-derivation is "doing the job twice" and nobody would pay for it | 30% | Face-validity items A4 and A6 median at most 2.5 in the design panel |
| K2 | Expert labels disagree with the judge on corrections or corruptions | 25% | Judge–expert AC1 below 0.6, or event PPV below 0.8 on the first 12 items |
| K3 | CR gain is concentrated in clerical criteria; severity-weighted gain is near zero | 30% | Weighted vs unweighted CR diverge in PILOT; experts weight arithmetic-type errors low |
| K4 | ESCALATE volume or precision makes the policy unusable | 25% | E3: more than 5 escalations per workpaper or precision below 30% (my guess; replace with the expert-elicited threshold) |
| K5 | Experts reject binder realism | 30% | A3 median at most 2.5 |
| K6 | Experts reject AI auto-repair altogether; only suggestions acceptable | 40% | A7 (prefers suggestions) at least 4 in most experts |
| K7 | Recruitment fails or only 1–2 experts finish | 35% | Fewer than 3 confirmed volunteers by the time T0 is approved |

## A5. Minimal fixes to the report
Rename ACCEPT/REPAIR; replace "reperformance" wording; add severity tiers and the harm split to §3; add the A1 evidence to §1.2; answer §10 Q6 with "yes, a small bounded panel, roles split as in Part B".

---

# PART B — Expert verification protocol (3–6 volunteers, ≤ 2.5–3 h each)

## B1. Goals, ranked, and how many experts
1. Face validity of problem and decisions (questionnaire A).
2. Severity/materiality weights and tolerances (B).
3. Spot-check of judge PASS/FAIL labels on a stratified sample (labeling).
4. Appropriateness of ACCEPT/REPAIR/ESCALATE on sampled cases (C).
5. Usability of the VERIFY demo (D).

Panels (people never switch roles):
- **Panel D (design-side), 1–2 experts.** Before freeze v2-C. Shapes the method, weights, wording, demo. Goals 1, 2, 4, 5 on DEV material only.
- **Panel E (evaluator-side), 3–4 experts.** After freeze and after E4 outputs exist. Goal 3 (main), 4 (FINAL), 1 and 2 as robustness only.
- If only 3 volunteers exist: **1 D + 2 E** is not enough for agreement statistics. Use **0 D + 3 E** and take severity weights from the students' provisional weights, with expert weights used only as sensitivity.
- If only 2 or fewer exist: label the result "expert feedback", not "validation", and skip AC1.

## B2. Firewall: who may see what

| Material | Panel D | Panel E |
|---|---|---|
| Task instruction P and binder excerpts | DEV tasks only | Sampled FINAL items only, after freeze |
| W0 workbooks | DEV only | Only the cropped block in the item card |
| Method outputs / baselines | DEV, named, may discuss | FINAL sampled items, **arm-masked** (Version X / Version Y, random order) |
| Hidden rubric criterion text | **NO** | Only the criterion text for sampled items, after freeze; confidentiality clause |
| Judge labels, scores | **NO** | **NO** until all responses are submitted |
| Method description (EIR) | Yes | One neutral line ("AI tools produced the versions"), full description only after labeling |
| Demo | Yes (DEV cases) | Optional, after labeling |
| Other experts' answers | No | No |
| Feedback into method | Allowed | **Never.** Panel E data go only to the pre-registered analysis script. No method change after seeing E data. |

Rules: severity weights are elicited from generic error-type vignettes (written by students from general audit knowledge, not rubric text). Panel D's weights are frozen in PREREG v2-C. The criterion-to-error-type mapping is done by students before FINAL, without labels. Panel E's weights are a sensitivity analysis only.

## B3. Sampling and statistics

**Unit.** A judged item = (criterion, workbook version pair). Default card format is **paired**: Version X / Version Y in random order, both unlabeled; the expert answers: X satisfies / Y satisfies / both / neither / cannot decide from evidence. This yields both pre and post truth without telling the expert which version came from W0, which removes direction bias. When W1 equals W0 on the criterion's cells, the card shows a single version.

**Stratification (judge-side labels, hidden from experts).**

| Stratum | Share | Why |
|---|---|---|
| S1 judge-claimed corrections (FAIL→PASS) | 30% | Inflates CR if the judge is wrong |
| S2 judge-claimed corruptions (PASS→FAIL) | 25% | Drives KR; take all if rare |
| S3 stable PASS | 18% | False-pass check |
| S4 stable FAIL | 18% | False-fail check |
| S5 judge-unsure (votes 2–1 of k = 3) | 9% | Known noisy region |

Rules: at most 3 items per FINAL task; at least 10 distinct tasks; each of M*, B1-NEW, S* gets at least 20%; the random seed is frozen in the prereg before any label exists; selection is done by a script, not by a student looking at results.

**Allocation per expert (≈ 90 min of labeling, ≈ 4.5 min/item).** 20 label slots: 6 anchor items answered by everyone (calibration and common-rater AC1), 2 attention seeds (obvious synthetic cases built from DEV), 12 items double-covered.
Unique items = 6 + 6·k (k experts, the 2 seeds excluded): k = 3 → 24, k = 4 → 30, k = 5 → 36, k = 6 → 42. Each non-anchor item gets exactly 2 experts. This is a spot-check, not a validation study. Its confidence intervals are wide; say so.

**Measures.**
- Raw agreement and Gwet's AC1 (primary, because prevalence is skewed and kappa deflates under skew; SECONDARY source: Gwet-vs-kappa discussion in https://zeroentropy.dev/concepts/cohens-kappa/). Cohen's κ reported alongside.
- Krippendorff's α (nominal) for expert–expert agreement.
- Event PPV: share of judge-claimed corrections and of judge-claimed corruptions confirmed by the expert majority.
- "Cannot decide" rate, reported separately and excluded from agreement.
- CIs: cluster resampling by FINAL task; with few clusters use a jackknife (SECONDARY: arXiv 2210.13265 reports bootstrap intervals for alpha are too narrow in small samples). Re-weight strata to population proportions for headline estimates.
- Sensitivity: recompute CR/KR using PPV-adjusted labels and report the range.

**What counts as "experts agree with the judge" (pre-register; no tuning).**
- AGREE requires all of: (a) expert–expert AC1 ≥ 0.60, otherwise the result is UNINTERPRETABLE; (b) judge–expert AC1 ≥ 0.60 and within 0.10 of the expert–expert AC1 (judge is as reliable as one expert is to another); (c) event PPV ≥ 0.80 point estimate for both corrections and corruptions; (d) cannot-decide ≤ 20%.
- PARTIAL: some but not all of (b)–(d).
- DISAGREE: judge–expert AC1 < 0.40 or event PPV < 0.60. Consequence: report CR/KR as sensitivity ranges and downgrade the evaluator claim.
The thresholds are conventional choices, not derived values; state this in the thesis.

## B4. Materials and logistics

**Item card (one page, PDF + xlsx excerpt).** Random item ID; task instruction P (one paragraph); 1–3 cropped evidence snippets renamed Doc-1…; the workbook block(s) with formulas visible; the criterion text (Panel E only); the answer options; a confidence field (1–3); a comment field; a timer note. Strip all file metadata (author, tool, timestamps), company names to "Company X", and any "AI-generated" tag.

**Time budgets.**

Panel D (≈ 2 h 30):
- 0:00–0:15 briefing, consent, scenario
- 0:15–0:45 walk through one DEV workpaper in a think-aloud review (goal 1)
- 0:45–1:15 severity vignettes (goal 2)
- 1:15–1:55 appropriateness of 8 DEV decisions (goal 4)
- 1:55–2:20 VERIFY demo (goal 5)
- 2:20–2:30 open questions

Panel E (≈ 2 h 30):
- 0:00–0:20 briefing, consent, 3 calibration cards with feedback on rules (not on judge labels)
- 0:20–1:50 labeling, 20 cards in two 45-minute blocks with a 5-minute break
- 1:50–2:15 appropriateness of 6 FINAL decisions (after all labels; this is the first time they see ESCALATE etc.)
- 2:15–2:30 short questionnaire (A, B robustness)

**Delivery.** Read-only shared folder and a form for Likert items. Labeling in a prepared spreadsheet. No screen recording by default. Ask experts not to paste materials into any AI tool and not to forward them.

**Background recording (coded, not identifying).** Expert ID E01…; years of audit/accounting experience in bands (<3, 3–6, 7–10, >10); role band (staff/senior, manager+, in-house finance, other); firm type (Big-4, mid-tier, local, in-house/other); credentials self-reported (VACPA/CPA, ACCA, CFA, other, none); AI-tool exposure 1–5. The name-to-ID key lives in a separate file kept by one student. Report only aggregates (median and range), because with n ≤ 6 any individual cell can re-identify someone.

**Compensation.** None promised as a condition. Offer a thank-you (small gift or voucher, same for everyone, not tied to answers), a result summary, and an acknowledgment if they agree. Many firms restrict external participation or AI-related research: ask each expert to confirm they take part as an individual and with employer permission if required.

**Consent and confidentiality text (Vietnamese, to put on page 1 of the form).**

> **Thông tin và đồng ý tham gia.** Chúng tôi là nhóm sinh viên đang thực hiện khóa luận về việc dùng AI để kiểm tra và đề xuất sửa giấy tờ làm việc tài chính do AI tạo ra. Bạn được mời đánh giá tài liệu hoàn toàn **mô phỏng (không có dữ liệu khách hàng thật)**, trong khoảng 2,5 giờ. Việc tham gia là **tự nguyện**; bạn có thể dừng hoặc rút lại câu trả lời bất kỳ lúc nào, không cần nêu lý do. Phản hồi của bạn là ý kiến cá nhân, không đại diện cho đơn vị công tác. Chúng tôi **không** thu thập tên, tên công ty hay thông tin định danh trong kết quả; chỉ ghi mã (ví dụ E03) và các nhóm nền tảng (số năm kinh nghiệm theo khoảng, chứng chỉ). Kết quả chỉ được công bố dạng tổng hợp. Xin **không** chia sẻ, sao chép tài liệu được cung cấp (một số tiêu chí đánh giá là bí mật của bộ dữ liệu) và **không** đưa tài liệu vào công cụ AI. Vui lòng **không** đưa vào bất kỳ thông tin của khách hàng hay đơn vị thật. Bạn không nhận thù lao có điều kiện; chúng tôi sẽ gửi bản tóm tắt kết quả nếu bạn muốn. Bằng việc đánh dấu "Tôi đồng ý" bạn xác nhận đã đọc và đồng ý các điều trên. ☐ Tôi đồng ý   ☐ Tôi không đồng ý

Ask the supervisor whether the faculty requires an ethics or research-consent review for human participants (UNVERIFIED requirement).

## B5. Questionnaire (Vietnamese)

### PHIẾU KHẢO SÁT CHUYÊN GIA

Thang đo Likert: 1 = Hoàn toàn không đồng ý · 2 = Không đồng ý · 3 = Trung lập · 4 = Đồng ý · 5 = Hoàn toàn đồng ý · N/A = Không đủ thông tin.
Thuật ngữ: *giấy tờ làm việc* (workpaper); *người soát xét* (reviewer); *chứng từ/bộ hồ sơ chứng từ* (binder); *thực hiện lại độc lập* (independent re-derivation); *chuyển cấp trên/người xem xét* (ESCALATE).

**Phần 0. Thông tin nền (ghi theo mã, không ghi tên)**
- 0.1 Số năm kinh nghiệm kiểm toán/kế toán: ☐ <3  ☐ 3–6  ☐ 7–10  ☐ >10
- 0.2 Vai trò hiện tại: ☐ Trợ lý/Senior  ☐ Quản lý trở lên  ☐ Kế toán/tài chính doanh nghiệp  ☐ Khác
- 0.3 Loại đơn vị: ☐ Big-4  ☐ Công ty kiểm toán vừa  ☐ Công ty kiểm toán trong nước  ☐ Doanh nghiệp  ☐ Khác
- 0.4 Chứng chỉ (chọn tất cả phù hợp): ☐ CPA Việt Nam (VACPA)  ☐ ACCA  ☐ CFA  ☐ Khác  ☐ Chưa có
- 0.5 Mức độ đã dùng công cụ AI trong công việc (1–5): ___

**Phần A. Tính hợp lý của bài toán và quyết định (mục tiêu i)**
- A1. Quy trình "AI soạn giấy tờ làm việc → AI kiểm tra và đề xuất sửa → người soát xét xem các trường hợp được chuyển lên" là hợp lý trong thực tế kiểm toán/kế toán. [1–5]
- A2. Trong 3–5 năm tới, quy trình trên sẽ được dùng thật ở các công ty kiểm toán/doanh nghiệp. [1–5]
- A3. Các lỗi trong ví dụ (sai số tiền, sai kỳ, bỏ sót, kết luận thiếu chứng từ) giống lỗi tôi từng gặp ở giấy tờ làm việc do người chuẩn bị. [1–5]
- A4. Cách "tự tính lại từ chứng từ trước, rồi mới so với bản đã làm" là cách làm có ích cho người soát xét. [1–5]
- A5. Bộ hồ sơ chứng từ mô phỏng đủ thực tế để đánh giá ý tưởng này. [1–5]
- A6. Nếu AI kiểm tra mất thêm thời gian máy tương đương làm lại công việc một lần, chi phí đó vẫn xứng đáng nếu bắt được thêm lỗi. [1–5]
- A7. Tôi chỉ chấp nhận AI **đề xuất** sửa; không chấp nhận AI **tự động** sửa trực tiếp vào giấy tờ làm việc. [1–5]
- A8. Quyết định "không phát hiện vấn đề" của AI không thể thay thế chữ ký soát xét của người. [1–5]
- A9. Người soát xét cần thấy bằng chứng trích dẫn (chứng từ, trang, giá trị) cho từng đề xuất sửa. [1–5]
- A10. (Đảo chiều) Loại công cụ này chỉ tạo thêm việc cho người soát xét mà ít giá trị thực tế. [1–5]
- A-mở 1. Tình huống nào bạn sẽ **không** cho AI chạm vào giấy tờ làm việc?
- A-mở 2. Bước nào trong quy trình hiện tại của bạn sẽ được hỗ trợ nhiều nhất, ít nhất?
- A-mở 3. Điều gì còn thiếu để bài toán này thuyết phục người làm nghề?

**Phần B. Mức độ nghiêm trọng của lỗi (mục tiêu ii)**
Bảng loại lỗi (với mỗi dòng trả lời a, b, c, d):

| Mã | Loại lỗi | a. Hậu quả nếu **không** bị phát hiện (1–5) | b. Hậu quả nếu AI **sửa nhầm** ô đang đúng thành sai (1–5) | c. Thời gian người soát xét cần để phát hiện và sửa | d. Mức |
|---|---|---|---|---|---|
| L1 | Số liệu trên giấy tờ làm việc không khớp chứng từ gốc | | | ☐<5 ☐5–15 ☐15–60 ☐>60 phút | ☐Trọng yếu ☐Đáng kể ☐Hành chính |
| L2 | Ghi nhận nghiệp vụ sai kỳ (cắt kỳ) | | | | |
| L3 | Lỗi cộng dồn/công thức làm sai tổng | | | | |
| L4 | Bỏ sót nghiệp vụ hoặc khoản mục trong tổng thể kiểm tra | | | | |
| L5 | Chọn mẫu/phạm vi kiểm tra không đúng thủ tục | | | | |
| L6 | Kết luận không có chứng từ hỗ trợ | | | | |
| L7 | Dùng sai ngưỡng trọng yếu hoặc ngưỡng sai sót có thể bỏ qua | | | | |
| L8 | Thiếu tham chiếu chứng từ, không truy vết được | | | | |
| L9 | Sai đơn vị, làm tròn hoặc tỷ lệ | | | | |
| L10 | Lỗi trình bày/định dạng, không ảnh hưởng số liệu | | | | |

- B1. Xếp hạng L1–L10 từ nghiêm trọng nhất đến ít nhất: ____________
- B2. Để bù cho **một** lần AI sửa nhầm một số liệu **trọng yếu** (đúng thành sai), AI cần sửa đúng thêm bao nhiêu lỗi **hành chính**? ☐1 ☐2 ☐5 ☐10 ☐20 ☐50 ☐Không thể bù
- B3. Với 100 ô đang đúng, tối đa bao nhiêu ô bị AI sửa sai thì bạn vẫn dùng công cụ? ☐0 ☐1 ☐2 ☐5 ☐10 ☐>10
- B4. Số điểm AI chuyển lên người xem xét **mỗi giấy tờ làm việc** mà bạn chấp nhận: ☐0–2 ☐3–5 ☐6–10 ☐11–20 ☐>20
- B5. Tỷ lệ cảnh báo đúng (cảnh báo thực sự có lỗi) tối thiểu để bạn không bỏ qua cảnh báo: ☐≥80% ☐50–79% ☐25–49% ☐<25%
- B-mở. Có loại lỗi nào bị thiếu trong bảng? Loại nào bạn gộp chung?

**Phần C. Quyết định ACCEPT / REPAIR / ESCALATE trên từng trường hợp (mục tiêu iv)**
Với mỗi trường hợp (8 ca ở Panel D; 6 ca ở Panel E):
- C1. Quyết định của AI trong ca này là phù hợp. [1–5]
- C2. Bằng chứng trích dẫn đủ để tôi ký soát xét/chấp nhận. [1–5]
- C3. Nếu bạn quyết định khác, bạn chọn: ☐Không có vấn đề ☐Đề xuất sửa ☐Chuyển cấp trên ☐Không đủ thông tin
- C4. Mức rủi ro nếu quyết định này sai: ☐Thấp ☐Trung bình ☐Cao
- C5. Thời gian bạn cần để xử lý ca này: ___ phút
- C-mở. Lý do (1–2 câu):

**Phần D. Trải nghiệm bản demo VERIFY (mục tiêu v; chủ yếu Panel D)**
- D1. Tôi hiểu ngay bản demo đang hiển thị gì (trước/sau, bằng chứng, quyết định). [1–5]
- D2. Tôi tìm được bằng chứng cho một đề xuất sửa trong vòng 1 phút. [1–5]
- D3. Nhật ký thay đổi (ô, giá trị trước/sau, chứng từ) đủ để tôi soát xét. [1–5]
- D4. Tôi tin cậy các cảnh báo "chuyển cấp trên" hơn là các đề xuất sửa tự động. [1–5]
- D5. Màn hình hiển thị quá nhiều thông tin gây khó theo dõi. [1–5]
- D6. Tôi sẵn sàng dùng công cụ này nếu công ty cho phép. [1–5]
- D7. Nhiệm vụ thực hành: tìm đề xuất sửa số liệu doanh thu và quyết định chấp nhận hay từ chối: ☐Hoàn thành ☐Hoàn thành khi được gợi ý ☐Không hoàn thành. Thời gian: ___ phút.
- D-mở. Một thay đổi sẽ làm công cụ hữu ích hơn nhiều với bạn?

## B6. Labeling instruction sheet (Vietnamese; goal iii)

**HƯỚNG DẪN CHẤM NHÃN (Panel E)**

*Mục đích.* Chúng tôi cần ý kiến độc lập của bạn về việc phiên bản giấy tờ làm việc có đáp ứng một tiêu chí hay không. Ý kiến của bạn không dùng để thay đổi phương pháp.

*Bạn sẽ thấy gì trong mỗi thẻ.* (1) Yêu cầu của thủ tục. (2) Một vài trích đoạn chứng từ (Doc-1, Doc-2…). (3) Hai phiên bản của một khối ô trong bảng tính: **Phiên bản X** và **Phiên bản Y** (thứ tự ngẫu nhiên). (4) **Tiêu chí** cần kiểm tra. Bạn **không** biết phiên bản nào do ai tạo ra và đừng cố đoán.

*Cách chấm.*
1. Đọc tiêu chí. Chỉ xét **tiêu chí đó**, trên các ô được hiển thị.
2. Dùng **chỉ** chứng từ trong thẻ và phép tính của bạn. Không dùng kiến thức bên ngoài về doanh nghiệp, không tìm thêm tài liệu, không dùng công cụ AI.
3. Với từng phiên bản, quyết định đạt hay không đạt tiêu chí. Chọn một:
   - ☐ **Chỉ X đạt**  ☐ **Chỉ Y đạt**  ☐ **Cả hai đạt**  ☐ **Không bên nào đạt**  ☐ **Không đủ thông tin để quyết định**
4. Đánh giá độ chắc chắn: 1 = không chắc, 2 = khá chắc, 3 = rất chắc.
5. Ghi chú ngắn nếu cần (ví dụ "chứng từ không nêu kỳ").

*Quy ước.*
- Chênh lệch do làm tròn đến đơn vị nhỏ nhất trên chứng từ coi là **đạt**, trừ khi tiêu chí yêu cầu chính xác tuyệt đối.
- Lỗi trình bày, định dạng hoặc ô không liên quan tới tiêu chí: **bỏ qua**.
- Nếu tiêu chí yêu cầu công thức (không nhập cứng), chỉ đạt khi ô thể hiện đúng công thức.
- Nếu tiêu chí phụ thuộc chuẩn mực kế toán cụ thể (ví dụ khác biệt giữa VAS và US GAAP) và thẻ không nêu rõ, chọn **Không đủ thông tin** thay vì tự suy diễn.
- Nếu hai phiên bản giống hệt nhau trong các ô liên quan, thẻ chỉ có một phiên bản; chọn **Đạt** hoặc **Không đạt**.
- Không có đáp án "đúng theo ý đồ". Hãy chấm theo phán đoán chuyên môn của bạn.
- Có 2 thẻ kiểm tra chú ý (ví dụ rất rõ ràng) và 6 thẻ chung cho mọi chuyên gia; xin làm bình thường.

*Ví dụ minh họa (số liệu giả).* Tiêu chí: "Doanh thu tháng 12 phải khớp tổng hóa đơn tháng 12 trong Doc-1." Doc-1 tổng = 1.243.000. Phiên bản X: F27 = 1.234.000. Phiên bản Y: F27 = 1.243.000. Đáp án: **Chỉ Y đạt**, độ chắc chắn 3.

*Bảo mật.* Không chụp màn hình, không chuyển tiếp thẻ; tiêu chí đánh giá là bí mật của bộ dữ liệu. Nếu thấy thông tin có vẻ thật, hãy báo ngay cho nhóm.

*Thời lượng.* Khoảng 4–5 phút/thẻ, tổng 20 thẻ trong 90 phút (nghỉ 5 phút giữa hai đợt).

## B7. Reporting in the thesis

**Table (one).**

| Panel | n experts (background range) | Items (unique / ratings) | Expert–expert AC1 [CI] | Judge–expert AC1 [CI] | Raw agree | PPV corrections / corruptions | Cannot-decide | Likert medians A / C / D | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| D | 2 (e.g. 7–12 y, Big-4/local) | DEV, 8 cases | — | — | — | — | — | A: x, C: x, D: x | face validity |
| E | 4 (e.g. 4–15 y) | 30 / 66 | x [x, x] | x [x, x] | x% | x% / x% | x% | A: x, C: x | AGREE / PARTIAL / DISAGREE / UNINTERPRETABLE |

**Paragraph template.**
"Four finance professionals (median [x] years' experience, range [x–x]; [n] Big-4, [n] local firms, [n] in-house) independently labeled a stratified sample of [N] judge decisions on FINAL outputs, blind to condition and to the judge's label, after the protocol was frozen. Expert–expert agreement was AC1 = [x] (95% CI [x, x]); judge–expert agreement was AC1 = [x] ([x, x]). Of judge-claimed corrections, [x]% (n = [n]) were confirmed by expert majority; of judge-claimed corruptions, [x]%. Under the pre-registered rule this is [AGREE / PARTIAL / DISAGREE / UNINTERPRETABLE]. A design-side panel of [n] experts gave the weights in Table [x]; the median rating that the problem is realistic was [x]/5 and that autonomous repair is acceptable was [x]/5. Because of the small, self-selected panel, we treat these as a bounded check, not as validation."

**Limitations to state.**
- Tiny, self-selected volunteer panel; no generalization to the profession or to the Vietnam market.
- Friendship or social desirability bias; mitigated by anonymity and reverse-coded items.
- Synthetic data in English; framework differences (VAS vs US GAAP).
- Experts are not ground truth; a rubric is one author's view, and real reviewers disagree on judgment calls.
- Item-level AC1 is wide at n = 24–42 and items cluster by task.
- Two-hour exposure; no real engagement stakes or accountability.
- Experts' answers may be anchored by the card format; paired, arm-masked cards reduce but do not remove this.
- Weights from 1–2 people are a parameter to bound, not a result.

## Source list
- VERIFIED: PCAOB Spotlight (July 2024) https://pcaobus.org/documents/generative-ai-spotlight.pdf ; IAASB roundtable page https://www.iaasb.org/publications/technology-quality-management-roundtables-outcomes-and-next-steps
- SECONDARY: Accounting Today IAASB https://www.accountingtoday.com/news/iaasb-to-pursue-non-authoritative-guidance-for-ai ; CPA Practice Advisor EY https://www.cpapracticeadvisor.com/2026/04/07/ey-rolls-out-agentic-ai-in-assurance-across-its-global-network-of-accounting-firms/181097/ ; Enterprise DNA EY https://enterprisedna.co/resources/news/ey-agentic-ai-audit-global-enterprise-2026 ; IT Brief EY https://itbrief.com.au/story/ey-rolls-out-ai-audits-across-global-assurance-business ; Accounting Today Deloitte https://www.accountingtoday.com/news/deloitte-rolls-out-ai-agent-ecosystem ; Fortune Deloitte Australia https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund ; fieldguide https://www.fieldguide.io/resource-articles/pcaob-generative-ai-existing-standards ; SSRN JAR 2022 https://papers.ssrn.com/abstract=4072876 ; arXiv 2210.13265 ; VNEconomy KPMG article.
- UNVERIFIED: exact AS 1105 / 1201 / 1215 wording and paragraph numbers, ISA 220 (Revised)/ISA 230 text, AICPA AI guidance, VSA currency versus ISA, FAB's terms on sharing hidden rubric text, faculty ethics requirements.
