# Panel R2-12: research-integrity and AI-use policy officer

Labels: **V** verified (primary page, local file or git checked), **R** reported (secondary), **I** inference.

## 1. Score of v1 §1 P5 (authorship and integrity package): 4.5/10
No round-1 score (new member). Right instinct, wrong centre of gravity. P5 prepares the students to survive questioning (ledger, drills, an owned script); it does not make the record true and compliant. Four defects: the legal basis is unverified and mis-described; the evidence it relies on is not human-origin (§2); P5.6 relabels AI work as human work; there is no disclosure map, no supervisor approval and no AI-free rule for grading. Credit: the repo is candid in places (PIPELINE §1 lists the AI roles; roadmap 31 says "the core code was written by an AI"; reports 13 and 19 told the professor AI was used) [V]. Fixable to 8/10 by about 11/13 for $0.

## 2. What is still wrong (ranked)
**FATAL**
1. **P5.6 contradicts the repo [V].** PIPELINE §1: Claude "writes plans, PREREGs… rules on gates"; all 28 ruling files are authored by Claude (19 of them in 10/29 to 11/01); Sol built all method code; Luna/Grok execute. "Problem formulation, design, specification, preregistration, interpretation" are not human roles today. Putting that in a thesis or CV is misrepresentation (act 6, §6.1).
2. **The ledger's evidence is not human-origin [V].** (a) Receipt "SIGNED 10/28" was prepared by Claude; the signature cells read "consent relayed… recorded by Claude"; Pai left no confirmation in the repo (last fetch 10/28 19:39; "a reply" leaves no artefact). (b) 40 of 54 commits carry a Claude trailer, but the 7 Sol-builder commits (all of `src/d4`) and Pai's 4 carry none; all sit under student identities. (c) Pai's reports say "terminal output supplied by Pai", so they look AI-drafted (I), yet the receipt says "the code and fixtures I wrote". (d) Explicit owner-decision records appear in 2 of 28 rulings.

**MAJOR**
3. **Disclosure drift [V].** Report 13 said "plan written by AI: Claude writes, Sol reviews, Luna executes". Red-team RT5-01 called that FATAL ("Delete it… one neutral line in an appendix"). Report 19 now says AI "supports drafting, simulation coding, source checking" and design decisions "are the team's responsibility"; brief 09 and plan 21 state no AI roles; which version the professor read is unknown (I). He wrote "let's implement it" (10/19) and may assume the students code. A neutral line that understates is the worst fact pattern in an inquiry (act 5).
4. **Grading has no AI-free rule [V].** Runbook 34 and PREREG §6.2 say "alone, blind", but nothing forbids pasting an item into a chatbot; the CALIB key is "AI-built". One AI-assisted label voids G1/G2 validity and is data misreporting (act 3).
5. **No decision tiers.** 19 rulings in four days include readings of frozen or firewall rules (R2, R9, R13, R17) with no human decision memo; students cannot meaningfully review at that pace (I).
6. **No disclosure map or venue compliance;** no duty to verify AI-written citations (hallucinated references are now a rejection risk, R).
7. **Drills test memory, not authorship;** no student-authored text, no writing logs.

**MINOR** 8. LICENSE "Copyright (c) 2026 Dat071104" on AI-generated code. 9. V4 expert panel lacks consent, data-protection and ethics-exemption notes. 10. Two git identities for one person.

## 3. Path to 9/10 and 10/10
| # | Condition | Class | Cost / time |
|---|---|---|---|
| | **To 9/10** | | |
| 1 | File the school's AI/thesis rule, faculty template and Circular article numbers; get the supervisor's (and faculty's, if required) written reply to a roles agreement | FEASIBLE | $0; 3 days + reply |
| 2 | Tier-1 decisions: student memo in own words, signed commit, then AI ruling; ratify R2/R9/R13/R17 and gate rulings, dated honestly | FEASIBLE | $0; 2 h/week |
| 3 | Ledger v2 (produced / decided / verified; AIAS level; human-origin evidence), weekly | FEASIBLE | $0; 3 h + 1 h/week |
| 4 | Repair records: new receipt naming AI help, Pai's own signed confirmation, `AI_PROVENANCE.md`, trailers on every AI commit, one identity each | FEASIBLE | $0; 3 h |
| 5 | AI-free grading protocol, per-batch attestation, supervised 10-item re-label | FEASIBLE | $0; 3 h + 1 h each |
| 6 | Student-authored core text with version history; each citation opened by hand; Vietnamese-first drafts, AI only translates and proofreads | FEASIBLE | $0; 40–60 h each |
| 7 | Owned analysis (v1), two closed-laptop drills, recorded 30-minute authenticity viva per student by a lecturer | FEASIBLE | $0; about 25 h each |
| | **To 10/10** | | |
| 8 | OSF-embargoed preregistration plus email to the professor | FEASIBLE | $0; 2 h |
| 9 | Public provenance bundle (prompts, rulings, session exports, hash chain) with the paper | FEASIBLE | $0; 1 week |
| 10 | Third-party trace audit of 10 random ledger rows | STRETCH | $0–50; 1 week |
| 11 | Adversarial check finds no declared-versus-actual gap | STRETCH | 2 days |
| 12 | Written faculty or integrity-office endorsement of the AI-use model | OUT OF REACH (school-dependent) | n/a |

## 4. The ceiling
From my lens the ceiling is evidence quality, not topic. Most ambitious credible version: thesis = measurement spine (RQ1 grader validity, fix/break of 11 reviewers) + owned auto-graded environment (RQ4) + a governance chapter treating the AI-orchestration protocol as a method: hash-frozen preregistration, role-separated sessions, firewall access log, spend ledger, and the STOP/ruling log as data on where human oversight bites. Humans demonstrably own grading, adjudication, Tier-1 decisions and interpretation. Integrity ceiling 9/10; 10/10 needs institutional endorsement.

## 5. Highest-leverage addition and most important cut
**Add:** a one-page AI-Use and Roles Agreement, emailed by the students to the supervisor (and faculty office) this week: what AI does (plan drafts, all code, execution), what humans do (Tier-1 decisions, grading, interpretation, core text); ask for written approval and the school's rule. $0, one day; it turns undisclosed delegation of "assigned work" into approved practice.
**Cut:** P5.6 and any softened wording to the professor; replace with a factual allocation table.

## 6. Persona deliverable
### 6.1 Circular 49/2026/TT-BGDĐT (v1 cites a newspaper)
- **Identity (R, not primary-verified):** corroborated by five Vietnamese outlets and pages. MOET; issued 30/06/2026; effective 15/08/2026 (v1's date is right). Title: *Quy định về ứng dụng công nghệ trong giáo dục đại học, giáo dục nghề nghiệp*, a technology regulation with AI and integrity provisions, not an "AI circular". thuvienphapluat.vn returned HTTP 403; no chinhphu.vn or moet.gov.vn page surfaced in three searches; **article numbers not obtained** (students: open thuvienphapluat document 715216 and record them).
- **Content (state media quoting it):** AI is a support tool and does not replace the lecturer's role; learners stay responsible for honesty, accuracy, content and results. Violation acts: (1) using technology/AI to cheat; (2) copying, plagiarism, unauthorised use of materials or data; (3) falsifying or distorting data, results or learning information; (4) "nhờ người khác thực hiện hoặc thực hiện thay" learning, assessment or research tasks; (5) not disclosing, or incompletely disclosing, technology/AI use "khi có yêu cầu"; (6) other integrity breaches. Schools must issue integrity rules and an AI code of conduct. No sanction levels and no thesis-specific article in any source.
- **Reading (I):** no blanket duty to declare AI in every thesis; the duty is triggered when the school, supervisor or committee asks, so the school's rule is the operative text. Disclose fully anyway: a defence question triggers act 5. Act 4 does not define "người khác"; a strict committee may include AI.

### 6.2 University and venue rules
- **UEH (V that its page states this; full text internal):** Decision 4002/QĐ-ĐHKT-NCPTGKTC, 18/12/2025: assistive AI (language check, translation) versus generative AI; generative use must declare tool, purpose and scope; user fully responsible; AI does not replace the author's thinking; similarity ≥20% flags a violation.
- **Not found:** VNU-HCM, VNU-HN, HUST, HCMUT, UIT (search budget). 2024 press (R): most schools had no AI rule; Công Thương bans AI in theses; Việt-Đức bars replacing one's own work and requires citing AI-sourced content; ĐH Quốc tế (VNU-HCM) mentions AI in its thesis rule since 2023. Pattern (I): assistive/generative split, declaration, full responsibility, no substitution of own work. Ask the faculty office for the current text.
- **ARR (V):** checklist E1 asks "Did you use AI assistants… in your research, coding, or writing?"; "yes" needs a section or elaboration; use must meet ACL authorship criteria; systematic non-answers are desk-rejected.
- **NeurIPS 2026 (R, E&D guidelines snippet):** document "important, original, or non-standard" LLM/agent use in methodology; verify citations; LLMs cannot be authors. Position-paper track used AI-text detection (178 desk rejects, R); 100 hallucinated citations in 51 accepted 2025 papers (R).
- **arXiv (V, 2023 post):** report significant generative-AI use; no AI authors; authors "take full responsibility… irrespective of how the contents were generated". Later rules not rechecked.

### 6.3 Workflow: "AI proposes, humans decide and sign; AI builds, humans specify and test; AI executes, humans gate"
- **Tier 1 (human-owned):** research question and claims; gate, threshold, exclusion and stopping rules; any reading of frozen text; firewall-incident severity; what is reported; conclusions. Flow: AI gives options, student writes a memo (≤100 words, own words, reason, what would change it), signed commit, AI ruling cites the memo hash.
- **Tier 2 (AI-decided, logged):** paths, retries, tooling; weekly human digest.
- **Tier 3 (human-only acts):** all grading and reconciliation, reference verification, severity interpretation, Discussion and Limitations, emails to supervisor and experts, signatures.
- **Evidence:** ledger v2; archive of every AI session that produced a thesis artefact (including the owner's chat with the plan owner, the only place the human voice appears); `Co-Authored-By` trailers; grading attestation (times, "alone, no AI", signature) with per-item timestamps; Docs/Overleaf history. A receipt counts as signed only with the signatory's own signed commit, email or wet-ink scan; otherwise label it "UNSIGNED NOTE".

| Where | Disclose |
|---|---|
| Thesis | Qualified *Lời cam đoan* ("own work; AI assistance declared in Appendix A"; check faculty template, I); §6.4 declaration; ledger and session index; tools and versions in acknowledgements; Methods separate AI as research object (backbone, judge) from AI as tool |
| Paper | ARR E1 "Yes" plus section; NeurIPS methods paragraph; arXiv statement; CRediT-style contributions; no AI author |
| Repo, dataset | README, `AI_PROVENANCE.md`, RAI/Croissant provenance; licence "the authors; portions AI-generated" (I) |
| CV, SOP, letters | "Specified and independently tested an AI-generated pipeline; graded N items blind (κ=…)"; never "built/implemented/our method" until true; ask referees to describe roles including AI |

### 6.4 AI-use declaration (≤200 words; delete any bracketed claim the ledger cannot support)
> **AI-use declaration.** Substantial AI assistance was used and is disclosed in full. AI systems (Anthropic Claude, OpenAI GPT-family models via Codex, xAI Grok; versions in Appendix A) were used to: (1) draft plans, the preregistration text, prompts and protocol rulings; (2) write and test the software pipeline; (3) execute the preregistered runs under written, hash-frozen instructions; (4) assist literature search, translation and language editing.
> We, the authors, formulated the research question and claims; [decided every gate, threshold and exclusion rule from options the AI proposed, recording each decision in our own words in the contribution ledger (Appendix A)]; [labelled all human-graded items alone and without AI tools]; interpreted the results; [opened and checked every cited source]; and wrote [Chapters 1, 5, 7 and the Discussion] ourselves, using AI only for translation and proofreading.
> All code is AI-generated. We specified, ran and independently tested it and can reproduce every reported number.
> AI systems are not authors. We take full responsibility for the content, accuracy and integrity of this work. Prompts, AI outputs and decision records are archived at [repository, commit hash].
> SV1 [signature, date]  SV2 [signature, date]

### 6.5 Does the current workflow breach the rules, and what to fix before the midterm?
Not per se: I found no rule banning AI-led work, and act 5 bites only "when required" (R). But the record would not survive a request. Breaches or near-breaches if examined now: misattribution in git and the Pai receipt; "signed" receipts not signed by the signatories; understated disclosure to the supervisor; unprotected human labels. Act 4 is the open risk. Fixes:
- **11/03:** roles-agreement email (§5); request school rule and template; record Circular article numbers.
- **11/05:** the same email corrects the record (restore explicit AI roles).
- **11/06:** new receipt naming AI help; Pai's own signed confirmation; meanwhile relabel "UNSIGNED NOTE"; `AI_PROVENANCE.md`; trailers going forward, `git notes` for old commits (no history rewrite).
- **Before any CALIB packet (about 11/08):** AI-free protocol and attestation form (no PREREG 23 change, I).
- **11/10:** ledger v2 filled for 28 rulings and 54 commits; ratification memos.
- **11/12–11/16:** first closed-laptop drill; midterm slide "Roles, AI use, ledger"; declaration in the report.

## 7. Sources
V: local `PIPELINE.md`, `HANDOFF.md`, `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md`, `docs/rulings/*`, `docs/plan/23` §6.2, `evidence/REDTEAM_2026-10-11/RT5_COMMITTEE_10OF10.md`, `deliverables/advisor/13_*` and `19_*`, `deliverables/team/34_*`, `git log` trailers, `origin/test/Pai_baseline` reviews.
V web: https://aclrollingreview.org/responsibleNLPresearch/ ; https://blog.arxiv.org/2023/01/31/arxiv-announces-new-policy-on-chatgpt-and-similar-tools/ ; UEH https://ueh.edu.vn/college/sems/vi/quy-dinh-ve-kiem-soat-dao-van-va-su-dung-ai-trong-cac-san-pham-hoc-thuat-chu-dong-nang-cao-chat-luong-dao-tao-nghien-cuu-va-uy-tin-hoc-thuat-ueh-75608
R: https://daibieunhandan.vn/6-hanh-vi-vi-pham-khi-dung-ai-trong-hoc-tap-nghien-cuu-khoa-hoc-10422783.html ; https://giaoduc.net.vn/co-so-giao-duc-phai-ban-hanh-quy-tac-ung-xu-ve-su-dung-ai-trong-dao-tao-nckh-post261103.gd ; https://khoaduoc.pnt.edu.vn/vi/van-ban-phap-quy/thong-tu-so-49-2026-tt-bgddt-quy-dinh-ve-ung-dung-cong-nghe-trong-giao-duc-dai-hoc-giao-duc-nghe-nghiep ; https://baolaocai.vn/tu-158-nguoi-hoc-phai-tuan-thu-quy-dinh-moi-ve-su-dung-ai-trong-giao-duc-post906163.html ; https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Circular-49-2026-TT-BGDDT-application-of-technology-in-higher-education-and-vocational-education-715216.aspx (403 to fetch) ; https://thanhnien.vn/sinh-vien-su-dung-cong-cu-ai-ung-xu-cua-cac-truong-185240714201605375.htm ; https://neurips.cc/Conferences/2026/EvaluationsDatasetsReviewerGuidelines ; https://gptzero.me/news/neurips/ ; https://2023.aclweb.org/blog/ACL-2023-policy/
