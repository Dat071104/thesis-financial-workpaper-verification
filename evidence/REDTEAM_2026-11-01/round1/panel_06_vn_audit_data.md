# Panel 06 report: Vietnamese auditor / data scout (2026-11-01)

Labels: VERIFIED = I checked a primary document or local file. REPORTED = secondary source (search-result summaries or firm blogs, not the official text). INFERENCE = my judgment. Caveat: web search here returns summaries, so almost every legal claim below is REPORTED, not VERIFIED.

## 1. Verdict
The Vietnamese angle is a gimmick if it means "translate FAB to VAS and re-run" (V1 as written), "bilingual numeric mismatch" (V2 as written) or "Vietnamese student model" (V3). It becomes real science in two narrow forms: (a) language and number-locale as a controlled factor of the evidence contract, using the generator's hidden world to render parallel EN/VI documents; (b) a small real-world anchor corpus of Vietnamese unaudited-vs-audited statements, which addresses the "everything is synthetic" criticism and where the owner and partner are native readers. The biggest value for the thesis is not Vietnamese data but a qualified auditor in the grading loop (V4).

## 2. Weaknesses of the draft, ranked (my lens)
1. **MAJOR: the human ground truth is two students.** G1 measures "LLM judge vs student", not vs an auditor. An ex-Big4 reviewer will ask who is qualified to say a workpaper criterion is met. No audit-qualified adjudicator appears anywhere in the plan (the optional "accountant friends" only break ties after calibration). This is the weakest point of the whole thesis from an audit lens.
2. **MAJOR: "audit" realism.** FAB tasks are mostly mechanical reperformance (recompute, tick, agree to source). EIR is, in audit terms, ISA 500-style reperformance. A practitioner will say it is a calculator with citations, not verification of judgment (estimates, materiality, going concern). Frame the claim as "reperformable cells only" and say so in the title. INFERENCE.
3. **MAJOR (V2 as written): VN-vs-EN mismatch is a poor error source.** The English version is a signed translation and the Vietnamese text prevails (REPORTED, Baker McKenzie). I expect real numeric mismatches to be rare and mostly typos, so a detection benchmark would end up injecting errors again (INFERENCE). I found no public dataset of translated annual reports with known numeric errors (REPORTED, search).
4. **MINOR: stale legal facts in the draft.** Circular 200/2014 was replaced by Circular 99/2025/TT-BTC from 2026-01-01 (REPORTED, multiple firms). Decision 345's "IFRS compulsory after 2025" has slipped: MoF launched drafting of VFRS, with mandatory application reported for about 2031 and sources disagreeing on the date (REPORTED, Crowe/VNBA). A VAS-localised FAB would target a regime that is already being replaced.
5. **MINOR: V3.** A verifier that reads English FAB artifacts has no need for Vietnamese. I could not verify any 2026 Vietnamese-specific model; my searches returned only 2023-2025 items (VinaLLaMA, VMLU). Do not name one.

## 3. Facts found

**Real Vietnamese disclosure data (VERIFIED by download, 3 files from static2.vietstock.vn, March-April 2026):**
- TV3 audited FS 2025 (EN): 40 pages, 25.8 MB, essentially a scan (about 10k text characters in total).
- VFS audited FS 2025 (EN): 46 pages, 18 MB. It has a text layer (240k chars), but it is clearly OCR'd: "bitlion", "Ciry", "ol", fused words. Numbers need re-verification.
- DRG explanation letter (EN): 2 pages, Word-born, clean text.
- So the format is mixed: scans with OCR noise are the norm for signed statements. OCR quality becomes a confound that must be measured.

**Pre-audit vs audited differences are a documented, mandatory disclosure.** Companies must publish an explanation when profit after tax moves by about 5% or more between unaudited and audited figures, or flips sign, and a separate year-over-year explanation at 10% (REPORTED: VFS filing form, company letters, Lao Dong, Haiquan). Letters name causes (for example the auditor recalculating salary expense, recognising associate profit). The SSC has penalised some companies for such gaps (REPORTED). This is a real, labelled-by-cause source of audit adjustments. Limits: aggregate level, causes in prose, not cell-level, and no ledgers or source evidence behind it.

**Bilingual coverage:** English audited statements exist for many large issuers (examples: SSI, VFS, TV3, DRG, HD6) but are not universal. A 2025-2028 roadmap to mandatory bilingual disclosure is reported; the Vietnamese version prevails (REPORTED, Baker McKenzie; VIR Nov 2024 says gaps remain).

**Vietnamese financial NLP:** ViNumQA (VLSP 2025, about 4,000 triples, a translated FinQA plus new items) and FinStat2SQL (synthetic text-to-SQL for VAS statements) exist (REPORTED). I found no Vietnamese accounting-audit or workpaper benchmark (REPORTED, absence of evidence only). Open VLMs are weak at Vietnamese OCR: VMMU reports Qwen2.5-VL-72B about 10.7% CER, Aya-Vision-8B and Llama-4-Scout above 200%, closed models about 6.6% (REPORTED, arXiv 2508.13680). Diacritics are the main error source.

**Auditing standards:** VSA are drafted from ISA, with VSA 230 among those updated in 2025 (REPORTED, weak sources; I could not confirm what changed). INFERENCE: audit logic (reperformance, documentation, analytical procedures) transfers from FAB to Vietnam; only accounting treatment, tax, payroll and document forms differ. VACPA publishes sample audit files for member firms; whether they are public is unclear (REPORTED, promotional blog). Real Vietnamese workpapers are confidential, so no real-workpaper corpus can exist.

**Legal and ethical:**
- Law 131/2025/QH15 amends IP law from 2026-04-01 with a text-and-data-mining exception for lawfully accessed public data; implementing rules are disputed or absent (REPORTED, conflicting firms). Do not rely on it.
- Personal Data Protection Law 91/2025 is in force from 2026-01-01 (REPORTED). Audited statements and explanation letters contain mainly corporate data, but signatures and names appear.
- Vietstock marks content "© Vietstock" (REPORTED). I could not find its terms of use. Prefer the company or exchange original and do not redistribute PDFs.
- Never publish a statement of the form "company X has errors". Report aggregates and anonymise, because SSC enforcement and defamation risk are real.

**FAB generator localisation (VERIFIED from code):**
- The generator builds a hidden world, then renders documents. Top-level code is small (about 1.3k lines), but `priors/` holds about 23k lines, including 29 document renderers (invoices, bank statements, payroll registers, confirmations, staffing agreements, steel/staffing industry files).
- No US-GAAP or US-tax hard-coding (0 hits for GAAP, 1099, W-2, FICA, EIN). The chart of accounts uses internal ids (GL-CASH-001 and similar) with English names, so a VAS mapping (TK 111, 131...) is a rename layer. Output is xlsx via openpyxl plus PDF/doc renderers.
- The AP and financial priors are differential-privacy releases from real "donor binders" (eps about 3.6; origin not stated, INFERENCE: probably US), so a Vietnamese render would be Vietnamese in language only, not in statistical realism.
- The hard part is not the generator. FAB tasks, workpaper templates and rubrics are hand-written by auditors and are not generated. Localising them (VAS treatment, payroll social-insurance rates, VAT, e-invoices) would need Vietnamese auditors. Estimate: a language-only re-render of 5-8 document types is 2-4 weeks of AI builder time; a faithful VAS FAB is a different benchmark and not feasible in the window.

## 4. Proposals, ranked by scientific value x feasibility

**A. Locale-as-factor evidence-contract test (best).** Render the same hidden world in EN and VI (Vietnamese numerals `1.234.567,89`, dd/mm/yyyy, "đồng", diacritics, optional OCR-style noise) for 5-8 document types. Measure whether Stage 1 normalisation, the quote-exists check and COMPUTED recomputation keep precision and recall, and whether agents extract the same numbers. The world gives exact truth for numeric facts. Source: FAB generator (MIT) plus your own templates. Cost: builder time 2-4 weeks, API about $10-30. Feeds L4 and robustness claims. Risk: it tests extraction, not workpaper repair, so frame it as a robustness study.

**B. Vietnamese real-world anchor corpus (second).** Collect 40-60 company-years where unaudited and audited statements and an explanation letter exist (HNX/HOSE disclosure or company IR; both versions are often attached). Annotate by hand (owner and partner can read Vietnamese; about 20 hours): which lines moved, and the stated cause. Tasks: (i) deterministic internal-consistency checks (footing, notes to face, cash flow to balance sheet) on published audited statements, measuring a real base rate of inconsistencies; (ii) reconcile unaudited to audited figures and classify adjustments. No source evidence exists, so EIR itself cannot run. Say so; this is an external-validity appendix, not the main result. Licence: public disclosure; release IDs, URLs and annotations, not PDFs; check HNX/HOSE terms. Cost: OCR/LLM $20-60, 3-5 weeks part-time. Risk: scans and a yield that may be small.

**C. Qualified auditor panel (V4, highest value per dollar).** Recruit 2-3 Vietnamese CPAs or ex-Big4 contacts or VACPA/ACCA lecturers to adjudicate about 60 disputed G1/G2/G3 items (synthetic data, so no confidentiality problem), after the same CALIB gate. Cost: honorarium or goodwill, 1-2 weeks. This turns "two students" into "students plus calibrated professionals". It does not need Vietnamese data at all, so do it first.

**D. FAB-VN-lite as a master's follow-up.** Five Vietnamese-authored tasks with VAS treatment and a Vietnamese rubric. Not feasible in the window; list as future work.

## 5. What to cut
V3 (Vietnamese student model). V2's EN-vs-VN mismatch detection. V1 as a full VAS benchmark. Any claim that Vietnamese data makes the thesis "ours" by itself. Anything Vietnamese before the 11/19 midterm except a one-slide feasibility note with the three sampled filings.

## 6. Answers to draft §5
- **Q1 (worry):** Partly right. The unimpressive parts are: synthetic-only evidence, one benchmark with n=22 FINAL tasks, one backbone, non-professional graders, and "the method is an API plus a checker". Grader qualification and external validity are the fixable ones.
- **Q4 (Vietnamese angle):** Real only as A, B and C above. Best version for thesis plus paper: C plus A in the main text, B as an external-validity appendix.
- **Q2 (levers):** Keep L1, L2 and L4 with a locale factor. Do not add Vietnamese models.
- **Q3 (midterm):** Do not add Vietnamese work to it.

## 7. Overall final product verdict (my lens)

| Outcome | Finished thesis | Audit-lens strength | Audit-lens weakness |
|---|---|---|---|
| **G2 GO then E4 POSITIVE** | Full EIR study, CR/KR on 22 sealed tasks vs official review and rivals, plus demo | A clean evidence-contract design; W0 immutability and preserve-if-unsure match audit documentation principles (ISA/VSA 230: assembled files are not altered silently; INFERENCE) | Two-student grading; n=22; mechanical cells only |
| **G2 GO then INCONCLUSIVE (low power)** | Same, but labelled inconclusive | Honest reporting | A thin contribution; reviewers will not accept an inconclusive paper; "nothing is ours" worry stays |
| **G2 NO-GO** | RQ1 (what 10 reviewers fix and break), a validated grader, shared-error analysis, system and demo | The fix/break measurement with a graded judge is the strongest standalone claim | Replay fidelity of published trajectories; no method result |
| **G1 BLOCKED** | Grader-reliability study plus system | Measurement paper, a legitimate niche | Weak for admissions; a negative finding on someone else's benchmark |

- **Strongest claims:** (1) the measured fix and break rates of reviewers, which the FAB paper did not report; (2) preservation-first design with a deterministic evidence checker; (3) pre-registered gates with honest negative outcomes.
- **Weakest claims:** generalisation beyond six synthetic binders; any statement of "audit-quality" verification (only reperformable cells); anything graded without a professional.
- **Score (audit lens, out of 10):** current plan 5.0 (4.5 if NO-GO or INCONCLUSIVE, 6.0 if E4 positive). Best upgraded plan (L1+L2+L4 with locale factor, auditor panel C, anchor corpus B) 7.0. The Vietnamese data adds about 0.5 of that, the auditor panel about 1, and L1/L2/L4 the rest.

## 8. Sources
- Baker McKenzie, HOSE cross-border listings (bilingual roadmap, Vietnamese prevails): https://resourcehub.bakermckenzie.com/en/resources/cross-border-listings-guide/asia-pacific/ho-chi-minh-stock-exchange/topics/additional-information (REPORTED)
- VIR on English-language gaps: https://vir.com.vn/apicenter@/print_article&i=118032 (REPORTED)
- Sampled filings (VERIFIED, downloaded): https://static2.vietstock.vn/vietstock/2026/3/17/2_tv3_2026_3_17_c87e12d_en_auditedfinancialstatements_2025_signed.pdf ; https://static2.vietstock.vn/vietstock/2026/3/26/2_vfs_2026_3_26_c14b1ed_en_auditedfinancialstatements_2025_signed.pdf ; https://static2.vietstock.vn/vietstock/2026/4/1/3_drg_2026_4_1_627325a_en_explanationsrelatingtofss_year2025.pdf
- Audit-profit variance coverage: https://news.laodong.vn/kinh-doanh/loat-doanh-nghiep-lai-them-tram-ti-dong-sau-soat-xet-1395532.ldo ; https://english.haiquanonline.com.vn/recurring-evaporation-of-profits-after-audit-14172.html (REPORTED)
- Circular 99/2025: https://kpmg.com/vn/en/home/insights/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html ; https://www.forvismazars.com/vn/en/insights/vietnam-updates/thought-catalysts/circular-99-2025-tt-btc (REPORTED)
- Decision 345 and VFRS roadmap: https://www.crowe.com/vn/news/ministry-of-finance-officially-launches-development-of-42-vfrs ; https://english.luatvietnam.vn/decision-no-345-qd-btc-on-approval-of-the-scheme-on-application-of-financial-reporting-standards-in-v-181513-doc1.html (REPORTED; mandatory date disputed)
- Vietnamese IP law TDM: https://www.rajahtannasia.com/viewpoints/vietnams-intellectual-property-framework-enters-a-new-era-advanced-international-standards-ai-governance-and-specialised-ip-adjudication/ (REPORTED)
- PDPL: https://tilleke.com/insights/vietnams-new-personal-data-protection-law-a-closer-look (REPORTED)
- ViNumQA / VLSP 2025: https://preview.aclanthology.org/anlp-naacl/2025.vlsp-1.25.pdf ; FinStat2SQL: https://www.alphaxiv.org/overview/2506.23273 (REPORTED)
- VMMU OCR: https://arxiv.org/pdf/2508.13680 (REPORTED)
- Multilingual finance: https://arxiv.org/html/2506.14028v1 ; https://arxiv.org/pdf/2602.10886 (REPORTED)
- VACPA samples: https://kiemtoan.man.net.vn/en/ho-so-kiem-toan-mau-vacpa/ (REPORTED, promotional)
- Local code: `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\src\financial_audit_bench\synthetic_binders\` and `...\repo\docs\dp-release\README.md` (VERIFIED). Downloaded samples: `C:\Users\ADMIN\AppData\Local\Temp\claude\d--GRADUATION-THESIS-Thesis-financial-workpaper-verification\1fbbb816-a7bb-437a-a266-5b47d0aebd19\scratchpad\vn_dl\`
