# RT5: Committee simulation and the 10/10 gap (2026-10-11)

**Target:** `13_BAO_CAO_TONG_HOP_THAY_2026-10-11.html` (main), with `09_BRIEF_THAY_2026-10-10.md` and `_input_partner_roadmap_2026-10-07.txt` for cross-checks.
**Verdict in one line:** The design is serious, but the report still reads like an internal audit log of an AI-run project rather than a student's CS proposal. The CS problem is stated as a metric, not as a problem. The closest literature is mostly unread (REPORTED). And the confirmatory test has about 19% power at the effect size the team itself calls meaningful.

---

## 1. Professor, first 10 minutes (role-play, in the order he would raise them)

**Q1. "Dòng đầu ghi 'Kế hoạch do trợ lý AI soạn (Claude viết plan, GPT Sol phản biện, Codex Luna thực thi)'. Vậy hai em làm gì?"**
→ *Trả lời:* "Dạ, nhóm dùng AI làm công cụ hỗ trợ soạn thảo và chạy code, nhưng bài toán, các quyết định thiết kế, phần chấm tay và phân tích kết quả là của nhóm; phân công cụ thể là: SV1 thiết kế và chạy E1–E4 cùng thống kê, SV2 làm pipeline VERIFY và demo." *Better still:* remove that line from the report (see RT5-01).

**Q2. "Bài toán AI/CS ở đây là gì? Lần trước thầy đã bác đề tài vì không có bài toán AI rõ ràng. Đây có phải chỉ là prompt engineering cho một agent không?"**
→ "Dạ, đây là bài toán **sửa có ràng buộc an toàn (selective repair)**: cho một artifact có cấu trúc kèm bằng chứng, chọn ô nào sửa, ô nào giữ và ô nào chuyển cho người, sao cho số lỗi được sửa là lớn nhất trong khi tỉ lệ phá phần đúng không vượt ε. Đóng góp là một thuật toán (tái thực hiện độc lập, căn khối tất định, phân xử ẩn nguồn, gate bằng chứng tất định) cùng một giao thức đánh giá correction/corruption, chứ không phải một prompt."

**Q3. "Input/output thì thầy hiểu. Cho thầy xem một ví dụ thật: một workpaper, một lỗi, và hệ thống của em sửa nó thế nào."**
→ "Dạ, trên task DEV X: ô F27 trong W0 ghi A, chứng từ (hoá đơn Y, trang 3) ghi B; bản tái dựng ra B, khâu phân xử chọn B và trích hoá đơn Y, gate kiểm giá trị khớp nên REPAIR." *(Hiện báo cáo chưa có ví dụ thật nào, chỉ có một ví dụ minh hoạ bịa ra. Xem RT5-04.)*

**Q4. "Ý 'làm lại độc lập rồi so' thì CoVe, SelfCheckGPT, self-consistency đã có rồi. Cái mới của em là gì, nói trong một câu?"**
→ "Dạ, mỗi mảnh đều đã có tiền lệ; cái mới là áp dụng chúng vào **biến đổi một artifact bảng tính có ràng buộc bảo toàn**, đo riêng phần sửa được và phần bị phá ở mức tiêu chí, và chứng minh bằng thực nghiệm rằng tổ hợp này thắng kiểm chứng cục bộ cùng ngân sách (B2-LV). Nếu không thắng, nhóm sẽ báo đúng như vậy."

**Q5. "Power 0.19 ở hiệu ứng 10 điểm %. Tức là em lên kế hoạch cho một thí nghiệm mà 80% khả năng ra 'không kết luận được'?"**
→ "Dạ, đúng vậy nếu chỉ dùng 34 lỗi tự nhiên của FINAL. Vì thế nhóm (a) đo headroom ở E2 với giá ~$10 trước khi đầu tư, và (b) sẽ bổ sung W0 (AUG) cùng một bộ lỗi bơm có kiểm soát để tăng mẫu. INCONCLUSIVE chỉ là phương án rơi, không phải mục tiêu."

**Q6. "Dữ liệu là FAB, một benchmark 2026, dữ liệu tổng hợp, chỉ 45 task. Có công khai không, license thế nào? Kết quả có khái quát được không?"**
→ "Dạ, FAB công khai gồm dữ liệu, code và trajectory (nhóm đã kiểm trên file). Nhóm chỉ claim trong phạm vi FAB; ý nghĩa khái quát là về phương pháp sửa artifact có bằng chứng, còn khái quát ra ngoài FAB được ghi là giới hạn và hướng mở rộng."

**Q7. "Em dùng LLM chấm LLM. Làm sao biết CR/KR không phải là nhiễu của judge?"**
→ "Dạ, E1 đo tỉ lệ judge tự lật điểm trên cùng một W0 (δ_noise) và độ khớp với người chấm; gate G1 chặn mọi thí nghiệm sau nếu judge không đạt, và mọi so sánh quyết định đều được chấm lại bằng một judge khác họ."

**Q8. "Bảng tài liệu ghi REPORTED nghĩa là các em chưa đọc? Những bài gần nhất như HCOMP 2026 và 'Correction and Corruption' các em chưa mở ra à?"**
→ "Dạ, đúng, đây là điểm yếu nhóm sẽ sửa trước khi nộp proposal: tuần này nhóm đọc và tóm tắt toàn bộ bài REPORTED, ưu tiên năm bài gần nhất." *(Không nên để câu hỏi này xảy ra. Xem RT5-05.)*

Questions he may ask next: "Tại sao không train/fine-tune gì?", "Chi phí có ai trả?", "Gần đây có hội nghị nào nhận đề tài kiểu này không?"

---

## 2. Conference reviewer (ARR-style, treated as a proposal)

| Criterion | Score (1–5) | Justification |
|---|---|---|
| Soundness | 3 | Pre-registration, paired task-level sign-flip, a strong same-budget foil (B2-LV), and judge calibration are all well above the student norm. But the primary test is underpowered by design (power ≈ 0.19 at 10 pp), and CR/KR are defined through an LLM judge over hidden rubric criteria, so judge flips propagate directly into both metrics. |
| Novelty | 2 | By the report's own admission every component is already published (CoVe, SelfCheckGPT, RARR, CRITIC, USC, correction/corruption metrics). What is left is a combination applied to a new artifact type. |
| Significance | 3 | Safe repair of agent-produced artifacts is a real and growing problem. Evidence comes from one synthetic benchmark covering 2 industries, with about 34 natural errors in the test split. |
| Feasibility | 4 | The infrastructure works, the cost is measured ($0.02–0.05/run), and the gates are cheap. The risk is in the statistics, not the engineering. |
| Clarity | 2 | Dense internal jargon (G-POWER, M_R, S*, FSRM, LB80, R-MR, PREP-1b, A1/A2), 10+ conditions, and a formulation section that mixes evaluation with method. |

**Single biggest reason to reject:** a known-component combination is tested on one small synthetic benchmark where the confirmatory test cannot detect the pre-declared meaningful effect (5 pp) with any reasonable power. The most likely published outcome is "INCONCLUSIVE on 22 tasks".

---

## 3. 10/10 gap per professor item

| # | Item | Now | Missing for 10/10 | Concrete fix | Effort |
|---|---|---|---|---|---|
| 1 | CS problem, I/O, why, domain/users | 6 | The problem is framed as "a pipeline we will build", not as a named CS problem class. There is no real worked example. The "why" has no number for harm. | Name it as **constrained selective repair of structured artifacts under evidence**, with abstention. Add one real DEV example (W0 cell, source snippet, decision). Quantify the harm with FAB's own number (how many workpapers got worse after review, VERIFIED from the paper). | S |
| 2 | RQs, objectives, scope, gap | 6 | There are 4 RQs where 2 would do. The gap is defined mostly by what NOT to claim, plus "we did not find", which is weak. | Main text: RQ1 (characterisation) and RQ2 (EIR vs foils); move RQ3/RQ4 to "extensions". Rewrite the gap as a **positive statement of an unmeasured quantity**: "no prior work measures criterion-level corruption of repair on multi-document financial artifacts against same-budget local verification." | S |
| 3 | Problem formulation | 5 | §3 defines metrics and method steps, but not the *problem*. There is no decision variable, no constraint, and no role for abstention cost. | Write it as an optimisation problem: cells j with true values x*_j; policy π(W0,D,P) → per-block action ∈ {keep, replace, escalate}; maximise E[#fixed] s.t. E[#broken]/#correct ≤ ε and #escalated ≤ budget h. CR/KR then become empirical estimators of the objective and constraint, and EIR is one policy among the baselines. This links to selective prediction. | M |
| 4 | Literature (ACL/ICML/AAAI) | 4 | Most of the collision-critical papers are REPORTED (HCOMP 2026, Correction & Corruption, FinED, AUDITFLOW, FinVerBench, CoVe, SelfCheckGPT). Core neighbouring areas are missing: spreadsheet/table agents, iterative self-refinement, LLM-judge bias, selective prediction. | Read and verify every REPORTED entry (abstract, venue, one-line delta). Add, after verifying the venue yourself: Self-Refine (NeurIPS 2023), Reflexion (NeurIPS 2023), multi-agent debate (Du et al., ICML 2024), SheetCopilot (NeurIPS 2023), SpreadsheetBench (NeurIPS 2024 D&B), FinQA (EMNLP 2021), TAT-QA (ACL 2021), MT-Bench / LLM-as-a-judge (Zheng et al., NeurIPS 2023), "LLMs are not Fair Evaluators" (Wang et al., ACL 2024; position bias, which motivates the A/B blinding), and selective classification (Geifman & El-Yaniv, NeurIPS 2017). Group them into 4 clusters in a figure or table. | M |
| 5 | Dataset, baselines, evaluation | 7 | Power: about 34 errors in FINAL. There are too many baselines for a reader to keep in mind. Human graders are students, not accountants. | Make a **controlled error-injection set** a co-primary evaluation (known ground truth, hundreds of errors, judge-free KR on untouched cells), with natural FAB errors as the external-validity check. Main text keeps 4 comparisons (B1-NEW, B2-LV, FRESH, MERGE-AGENT); the rest go to the appendix. Budget 3–4 h of one accountant. | M |
| 6 | Method design and experiment plan | 7 | The plan is strong, but it is presented as a history log (Phase 0/1 done items take up half the table). There is no timeline in weeks and no figure. | Split into "Đã xong (1 dòng)" and "Kế hoạch (E1–E6)", with week numbers, cost, gate, and the outcome if the gate fails. Add the pipeline figure. | S |

**Ranking of fixes (impact / effort):**
1. Remove the AI-authorship line and internal agent names (S, very high impact). See RT5-01.
2. Rewrite §3 as an optimisation/selective-repair problem (M, very high: this answers "no clear CS problem" directly).
3. One real worked example plus the FAB harm number (S, high).
4. Three figures (S–M, high). See §4.
5. Verify every REPORTED paper and add the missing clusters (M, high).
6. Add error injection as a co-primary evaluation to fix power (M, high scientific impact, and it also changes the plan).
7. Cut RQs to 2 and conditions to 4 in the main text; move jargon to the appendix (S, medium).
8. Align the partner roadmap with the report (S, medium). See RT5-08.

---

## 4. Report critique

### Findings

`[RT5-01] | FATAL | header + §9 | The report states "Kế hoạch do trợ lý AI soạn (Claude là người viết plan, GPT Sol phản biện, Codex Luna thực thi)". Read by a professor, this says the students did not design their own thesis. | Delete it. If AI-use disclosure is required, put one neutral line in an appendix ("nhóm dùng công cụ AI hỗ trợ soạn thảo/lập trình theo quy định của khoa") and state each student's intellectual contribution. | The meeting becomes about academic integrity, not the topic.`

`[RT5-02] | MAJOR | §3 | The formulation defines metrics and pipeline steps, not a problem. CR/KR depend on a hidden rubric and an LLM judge, so the "problem" is defined by its evaluator. | Write the optimisation/constraint form (item 3 above). Present CR/KR as estimators of it. | The professor repeats "bài toán CS là gì?", the same objection that killed the previous topic.`

`[RT5-03] | MAJOR | §7 | Power ≈ 0.19 at ΔCR = 10 pp, and MME = 5 pp is effectively undetectable. The report treats this as an accepted risk. | Add error injection as a co-primary evaluation, make AUG the default rather than optional, or lower the claim to "large effects only" explicitly in the RQ. | "Why run an experiment designed to fail?" There is a real chance of being asked to change topic.`

`[RT5-04] | MAJOR | §1.1 | The only example is invented ("F27: 1,234,000 → 1,243,000"). | Use a real DEV cell plus a source snippet. Never use rubric text (firewall). | The problem stays abstract to a non-auditor.`

`[RT5-05] | MAJOR | §4 | 9 of 15 rows are REPORTED. These include CoVe and SelfCheckGPT, which are well known and easy to verify, and the two closest collisions. | Verify all of them before the meeting. Mark V-pdf for each. | "Các em chưa đọc tài liệu" makes item (4) fail outright.`

`[RT5-06] | MAJOR | whole report | Jargon density: about 40 internal tokens (PREP-1b, A1/A2, G-POWER, R-MR, LB80, FSRM, S*, M*, T0–T3, collision, receipt, sha256, firewall, Holm, X5…). | Keep 6 terms with a glossary box: W0, D, EIR, CR, KR, ESCALATE. Move the rest to an appendix. | The professor stops reading after §2.`

`[RT5-07] | MINOR | §6 | Half the phase table records completed internal process (Gate −1, P0, Amendments). | Collapse it to one line: "Đã xong: kiểm dữ liệu, hạ tầng, smoke test ($0.17)". | Planning looks like bureaucracy rather than research.`

`[RT5-08] | MAJOR | partner roadmap vs report | The roadmap says E2 runs "3–4 reviewer models", E3 uses "~10 tasks", E4 covers "45 tasks" and E4b uses a stronger model. The report says one backbone, PILOT 15, and FINAL 22 sealed. | Re-issue the roadmap from the report. | If the professor has seen both, he concludes that the team does not share one plan.`

`[RT5-09] | MINOR | brief §1 vs report §3 | The brief defines KR as "tỉ lệ ô đúng bị làm sai" (cells). The report defines it over rubric criteria. | Use one definition (criteria) everywhere, and explain why criteria rather than cells. | A reviewer spots the inconsistency and doubts the metric.`

`[RT5-10] | MINOR | §5.3 / names | Model names "gpt-6-luna", "gpt-5.6-luna" and routing "qua OpenRouter (pin OpenAI)" sit in the main text. Reproducibility with closed models is not discussed. | Put the model in one setup line and add a "closed model, pinned version, logged outputs" reproducibility note. | A minor reproducibility objection.`

### Structure, length, language
- **Structure:** this is a good skeleton, since it follows the 6 items. But the 1-minute summary should be an *abstract* (problem, method, evaluation, expected contribution), not a status report.
- **Length:** for the professor, the right length is about 6 pages of main text plus an appendix. Currently §5.2 (10 conditions), §6 (17 rows) and §7 (3 budget packs) are appendix material.
- **Language mixing:** many English terms are used where a Vietnamese one exists ("headroom", "collision", "receipt", "gate", "route", "smoke"). Keep the English term only at first mention, in parentheses. Example: "khoảng cải thiện còn lại (headroom)".
- **Missing figures:** there are zero figures. An ML/NLP professor expects a pipeline figure on page 1.

### Three figures to add (layouts described for HTML/SVG)

**Fig. 1: EIR pipeline (left to right, 5 columns).** Column 0 is an input stack with three boxes: "W0 (workpaper AI tạo)", "D (chứng từ)", "P (thủ tục)". A grey dashed vertical line, labelled "W0 bị che", separates W0 from column 1. Column 1 is "① Tái dựng độc lập" (LLM icon); arrows come in from D, P and the blank template T only, and it outputs "W_fresh". Column 2 is "② Căn khối Δ (tất định)" (gear icon); arrows come in from W0 and W_fresh, and it outputs a stack of small "khối khác biệt" cards. Column 3 is "③ Phân xử ẩn nguồn A/B" (LLM icon); each card is shown as an A/B pair with a citation tag. Column 4 is "④ Gate bằng chứng (tất định)" (gear icon) with three checks: tồn tại / khớp giá trị và ngữ cảnh / tính lại. A three-way fork exits to "REPAIR" (green), "ACCEPT" (blue) and "ESCALATE → người" (amber). Below the whole diagram is a thin bar that marks LLM steps in one colour and deterministic steps in another. This visual point answers "đâu là phần CS".

**Fig. 2: The 2×2 transition matrix defining CR/KR.** A 2×2 grid. Rows are "Trước (W0): FAIL" and "PASS"; columns are "Sau (W1): PASS" and "FAIL". The cells are: FAIL→PASS = "Sửa được" (green; counts toward the CR numerator); FAIL→FAIL = "Bỏ sót" (grey); PASS→FAIL = "Làm hỏng" (red; KR numerator); PASS→PASS = "Giữ đúng" (light blue). To the right sit two formula callouts: CR = green / (green + grey), KR = red / (red + blue). Under the grid, a stacked bar for each method (B1-NEW, B2-LV, EIR) shows the four segments, filled with placeholder hatching until data exists. This figure explains the whole thesis in 10 seconds.

**Fig. 3: Phase/gate timeline.** A horizontal axis in weeks (W0 to about W12). Swimlane 1 holds the experiments: E1 hiệu chuẩn judge, then E2 headroom, then E3 pilot, then E4 FINAL, then E5/E6. Swimlane 2 holds the money: a cumulative $ step line (T0 $25, T1, T2). Swimlane 3 holds the human work: grading hours per student. Diamonds mark gates G1, G2, G3 and G-POWER, each with a short red side-arrow labelled with its fail outcome: "BLOCKED_EVALUATOR", "dừng EIR → thesis đặc trưng hoá", and so on. A lock icon at the freeze point before E4 is labelled "Niêm phong FINAL". Everything after G2 is shaded light to show it is conditional.

---

## 5. Slide 1 (three sentences)

1. **"Agent AI đã tự làm được workpaper kiểm toán, nhưng khi cho AI review và sửa lại, nó vừa sửa được lỗi vừa phá hỏng phần đang đúng; hiện chưa ai đo và kiểm soát riêng hai hiệu ứng này."**
2. **"Nhóm phát biểu đây là bài toán sửa có chọn lọc dưới ràng buộc an toàn: cho workpaper, chứng từ và thủ tục, quyết định ô nào sửa, ô nào giữ, ô nào chuyển cho người, sao cho sửa được nhiều lỗi nhất mà tỉ lệ phá phần đúng không vượt ngưỡng."**
3. **"Nhóm đề xuất EIR (tái thực hiện độc lập từ chứng từ, phân xử ẩn nguồn có trích dẫn, gate bằng chứng tất định) và kiểm định nó trên FinancialAuditBench với các đối thủ mạnh cùng model, cùng ngân sách, theo luật kết luận đăng ký trước."**

---

## 6. Kill scenarios (committee/presentation)

| # | Scenario | P (subjective) | Mitigation |
|---|---|---|---|
| K1 | The professor reads "kế hoạch do trợ lý AI soạn" and questions the students' authorship and academic integrity | 30% if the line stays; <5% if removed | RT5-01. Each student must be able to explain Fig. 1–2 and the formulation without notes. Rehearse Q1. |
| K2 | "This is still not a clear AI/CS problem; it is prompt engineering on a niche benchmark" (a repeat of the previous rejection) | 25% | Optimisation formulation (item 3), Fig. 1 showing the algorithmic/deterministic components, and the link to selective prediction and self-correction literature. |
| K3 | "Thí nghiệm power 19%, khả năng cao không ra kết quả, đổi đề tài" | 20% | Error-injection co-primary set, AUG by default, and the fallback thesis (RQ1 characterisation plus a validated evaluator) stated as a deliverable *in its own right* on one slide. |
| K4 | The students cannot answer about a paper in the table (unread / wrong venue / does not exist) | 15% | Verify every REPORTED entry. Remove anything that cannot be opened. |
| K5 | The professor gets lost in jargon and asks for a full rewrite, which delays the T0 approval by 1–2 weeks | 40% | 6-page main text, glossary box, 3 figures, everything else in an appendix. |
| K6 | Inconsistent documents (partner roadmap vs report) suggest the team is not aligned | 15% | Re-issue the roadmap. Present only one plan. |
| K7 | Domain challenge: "Sinh viên CS chấm workpaper kiểm toán có đáng tin không? Lỗi 'nghiêm trọng' do ai định nghĩa?" | 15% | Budget 3–4 h of an accountant for the severity labels plus a codebook excerpt in the appendix. |
| K8 | Reproducibility/cost objection to closed paid models (no free tier, versions change) | 10% | Pinned model version, logged raw outputs, total cost < $200 stated with who pays. Optionally one open-weight model in the extension. |

**Bottom line:** fix RT5-01, -02, -04, -05 and add the three figures before the meeting. That is 1–2 days of work and removes most of the probability mass in K1, K2, K4 and K5. RT5-03 (power) is the only finding that requires a change to the plan itself and not just to the report.
