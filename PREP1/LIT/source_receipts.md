Generated: 2026-10-07T19:24:33Z
Author: D4 PREP-1 T1 literature auditor (gpt-6-luna, effort max)
Files produced:
- PREP1/LIT/collision_table.csv sha256=5ABDBDC1FE4EAA2D14074FAEC51DEC1F3212B15EE1632A80BB3E5208B4121828
- PREP1/LIT/queries.csv sha256=A83C9C2229326DD587F08779DC150165ECBB409F42E7F3A9FCA07318E80029AA
- PREP1/LIT/COLLISION.md sha256=see MANIFEST.sha256 (self-hash omitted)
- PREP1/LIT/source_receipts.md sha256=see MANIFEST.sha256 (self-hash omitted)

# Compact primary-source receipts

No long verbatim passages are reproduced below. Locators let the root reopen the primary text and confirm each paraphrase. V means read in primary HTML/text; V-pdf means read in the primary PDF. Search-result snippets are not used as evidence for the table where primary text was opened.

## R1 — FinancialAuditBench (top same-object collision)

- Primary: [arXiv HTML, v1](https://arxiv.org/html/2609.32835), version dated 2026-09-26. [V]
- Locators: §3 “Terminology,” “Task format,” and “Evaluation” (workpaper/template definition and task setup); §6.5 “Review Tasks”; Appendix A.1; Appendix D.2.
- Verified: A workpaper is a spreadsheet using a predefined template; each task provides supporting documents and one workpaper template. The benchmark has 45 completion tasks and 45 corresponding review tasks. In review, every reviewing model receives the same starting workpaper and supporting files; instructions ask it to correct possible errors while preserving correct work. Review scores are compared before and after, with some workpapers losing score. [V]
- Relevance: Direct evidence against broad novelty for completing/reviewing multi-document audit workpapers from templates. The inspected task/evaluation sections do not describe discrepancy blocks, forced A/B evidence adjudication, provenance blinding, or a paired cell-level correction/corruption table. Those unobserved features are not treated as proof of absence. [V] / [NOT VERIFIED]

## R2 — Automating Financial Statement Audits with Large Language Models

- Primary: [OpenReview-hosted PDF](https://openreview.net/notes/edits/attachment?id=cdY206R6uG&name=pdf), 14 pages. Date and venue were not visible in the retrieved metadata. [V-pdf] / [NOT VERIFIED]
- Locators: p. 1, Figure 1 and five-stage framework; pp. 2–3, benchmark inputs, error construction, and evaluation metrics.
- Verified: The agent compares financial statement tables with synthetic historical transaction data and accounting standards; the stages include overall judgment, entry/error identification, explanation, standards citation, and revision. The benchmark includes correct, single-error, and multi-error tables. Revision is compared with a reference using BLEU; citation retrieval and error identification are separately scored. [V-pdf]
- Relevance: Domain baseline for financial discrepancy detection, standards citation, and table revision; it does not establish the target independent-rederivation or provenance-blinded adjudication mechanism.

## R3 — AUDITFLOW

- Primary: [arXiv HTML](https://arxiv.org/html/2606.03031), arXiv:2606.03031. [V]
- Locators: §§3.3–3.4, typed tools and three-agent protocol; §5, evaluation; Appendix F.3, inter-agent disagreement.
- Verified: The system uses a US-GAAP taxonomy graph and filing evidence graph, deterministic tool checks, two junior auditors with distinct inspection views, and a senior auditor who may provide feedback. It records disagreement/conflict and evaluates the final audit artifact plus extraction, calculation, structure, and tool-use behavior. [V]
- Relevance: Financial audit evidence/tool adjudication and disagreement are established method components; the target workbook/block-repair artifact is not the paper’s task.

## R4 — Chain-of-Verification (CoVe)

- Primary: [arXiv HTML](https://arxiv.org/html/2309.11495), arXiv:2309.11495v2. [V]
- Locators: §3.3, “Factored”; §3.4; §4, tasks and results.
- Verified: In the factored variant, separate verification questions are answered in separate prompts that omit the original response; the final response incorporates the checks. The paper evaluates factual lists, closed-book QA, and biography generation. [V]
- Relevance: Independent re-derivation with the candidate answer hidden is not a new general verification principle. CoVe uses the model as verifier and does not perform source-grounded spreadsheet audit.

## R5 — MT-Bench reference-guided judging

- Primary: [arXiv HTML](https://arxiv.org/html/2306.05685), arXiv:2306.05685. [V]
- Locators: §3.4, reference-guided judge; §4 position-bias analysis.
- Verified: The judge first answers independently, then uses its answer as a reference while grading candidate outputs. The paper also tests order swaps and reports position sensitivity in judge choices. [V]
- Relevance: A staged independent answer-before-judgment design is precedent for separating adjudication from candidate content; it does not provide the target evidence tools or per-block forced A/B repair.

## R6 — LLM Evaluators Recognize and Favor Their Own Generations

- Primary: [arXiv HTML](https://arxiv.org/html/2404.13076), arXiv:2404.13076. [V]
- Locators: §§1–2, definitions and results on self-recognition/self-preference; §2.4, pairwise and individual settings.
- Verified: The study measures whether evaluators recognize and favor their own generated summaries, including comparisons against other model and human summaries. [V]
- Relevance: Supports the risk motivating provenance blinding. It also leaves open whether hiding explicit labels is sufficient when output style may reveal its source. [V]

## R7 — Anchoring Bias in LLM-as-a-Judge Systems

- Primary: [arXiv HTML](https://arxiv.org/html/2608.25869), arXiv:2608.25869. [V]
- Locators: §3, conditions; §4, results; §6, mitigations.
- Verified: The paper studies rubric judgments when prior scores and revision metadata appear as context and reports score shifts across eight evaluators on fixed texts. It finds that the tested chain-of-thought and warning prompts do not remove the measured effect in the studied setup. [V]
- Relevance: Supports hiding prior scores/revision metadata during fresh adjudication; it does not directly test workbook cell values or audit repair.

## R8 — Correction and Corruption

- Primary: [arXiv HTML](https://arxiv.org/html/2604.18245), arXiv:2604.18245. [V]
- Locators: §2, paired outcomes and correction/corruption rates; §3, prediction; §5, code-task corruption analysis.
- Verified: The paper defines separate rates for initially incorrect cases made correct and initially correct cases made incorrect, and relates both to net accuracy. It evaluates paired outcomes across mathematical tasks, GSM8K, and code tasks. [V]
- Relevance: Provides the generic paired correction/corruption metric decomposition; it does not share the target audit-workpaper mechanism and is best treated as an evaluation baseline.

## R9 — Systematic Overcorrection in Code Review

- Primary: [arXiv HTML](https://arxiv.org/html/2603.00539), arXiv:2603.00539. [V]
- Locators: §3.2, paired correct/buggy code construction; §4, false-negative/false-positive analysis; fix-guided verification filter sections.
- Verified: The benchmark pairs canonical correct implementations with buggy implementations under the same requirement and separately measures rejecting correct code and accepting buggy code. A filter uses tests on original and revised code to evaluate proposed fixes. [V]
- Relevance: The fix-guided filter validates original and revised code against benchmark and spec-constrained tests before treating a proposed fix as supported; this is a concrete deterministic edit-gating analogue, but code-specific and not audit evidence citation.

## R10 — FinED-Bench

- Primary: [arXiv HTML](https://arxiv.org/html/2608.12342), arXiv:2608.12342. [V]
- Locators: abstract and §1; §2.1 financial benchmark context.
- Verified: FinED-Bench focuses on error detection in long financial documents, with general-knowledge, financial-domain, and financial-reasoning error categories across financial document scenes. The reported task is error detection and F1 scoring. [V]
- Relevance: Precedent for financial-document review; the artifact and reported task differ from template-based spreadsheet workpaper repair.

## R11 — FinVerBench

- Primary: [arXiv HTML](https://arxiv.org/html/2605.29586), arXiv:2605.29586v1, dated 2026-05-28. [V]
- Locators: abstract; §3 benchmark design; §5 diagnostic results.
- Verified: The benchmark tests numerical consistency in SEC financial statements, using clean and error-injected examples and a four-category error taxonomy. The paper analyzes observability, false positives, recall, and rounding/rendering effects. [V]
- Relevance: Precedent for financial verification and clean/corrupted diagnostic comparisons, without a multi-document workpaper correction pipeline.

## R12 — GAUGE

- Primary: [arXiv HTML](https://arxiv.org/html/2607.24889), arXiv:2607.24889v2, dated 2026-09-26. [V]
- Locators: abstract and §§2.1–2.2; §3 scoring design.
- Verified: GAUGE evaluates agents building financial workbooks and memos using deterministic checks, numerical rules, rubrics, and observed professional ranges from analyst workbooks; it includes human participants and examines disagreement among professional references. [V]
- Relevance: Supports plural-reference and practice-calibrated evaluation for financial workbooks, but its object is valuation-model construction, not audit workpaper review.

## R13 — SpreadsheetBench 2

- Primary: [arXiv HTML](https://arxiv.org/html/2606.29955), arXiv:2606.29955. [V]
- Locators: §2.1 task categories; §3 evaluation protocol; Appendix B.4 debugging task types.
- Verified: The benchmark covers generation (including financial modeling and templates), debugging, and visualization in complex multi-sheet business spreadsheets; evaluation includes cell-level and task-level outcomes. [V]
- Relevance: Baseline for spreadsheet editing/debugging and template completion, without the financial-audit evidence adjudication proposed here.

## R14 — PCAOB AS 1105

- Primary: [PCAOB official standard](https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105). [V]
- Locators: AS 1105.19 and .20.
- Verified: Paragraph .19 defines recalculation as checking mathematical accuracy. Paragraph .20 defines reperformance as independent execution of a procedure or control originally performed by company personnel. [V]
- Relevance: These audit procedures are established concepts and support the recalculation/reperformance baseline; the standard does not specify the proposed agent workflow.

## R15 — JSON Whisperer

- Primary: [ACL Anthology PDF](https://aclanthology.org/2025.emnlp-industry.88.pdf), EMNLP 2025 Industry Track. [V-pdf]
- Locators: §§3.1–3.2, patch method and stable-key representation; §4, evaluation setup; §5, comparison with full regeneration.
- Verified: The method applies RFC 6902 patches to JSON instead of regenerating the whole object and compares patch quality/efficiency with full regeneration. Evaluation uses patch structure, semantic quality, and patch-application success. [V-pdf]
- Relevance: Provides a local patch versus full-regeneration comparison baseline for structured editing; it does not establish evidence adjudication or preservation gating.

## Method-classification check (one verification retry)

- The root reviewer required SAME-METHOD to mean a shared mechanism, not only a shared metric or generic artifact editing. [V]
- Following that check, Automating Financial Statement Audits, Correction and Corruption, and JSON Whisperer were reclassified from SAME-METHOD to BASELINE-SOURCE. Their sources provide related financial correction, metric, or edit-format baselines but do not establish the target method's core mechanism. [V]
- Code-review overcorrection remains SAME-METHOD because its fix-guided filter applies executable tests to original and revised implementations before accepting a proposed repair; this is a concrete deterministic edit-gating analogue, though it does not use financial audit evidence or citation checks. [V]
- FinancialAuditBench remains SAME-OBJECT. Root's independent reopen confirmed the paper's overlap with template-based financial audit workpaper completion/review; it does not satisfy the specified all-step KILL conjunction. [V]

## Search and retrieval accounting

- 36 actual search queries were run on 2026-10-07: 32 domain-targeted queries across arXiv, ACL Anthology, OpenReview, and Semantic Scholar, plus four general web queries. [V]
- Search query strings, target filters, dates, useful-hit counts, and per-query fetch field are recorded in queries.csv. Because four queries were submitted per batch and the search tool did not attribute every returned card back to its individual query, useful-hit counts are manual, returned-card counts and are marked approximate; they are not full corpus counts. [V]
- Page retrievals: 35 open calls. Find ran 40 text searches on pages already opened and is not counted as a new page retrieval. No find call targeted an unopened page. [V]
- Candidate search and retrieval do not establish absence of other work. The strongest narrow-novelty statement remains NOT VERIFIED outside this search scope. [NOT VERIFIED]

