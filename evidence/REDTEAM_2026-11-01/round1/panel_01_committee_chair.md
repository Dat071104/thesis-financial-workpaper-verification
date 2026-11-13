# Panel 01 report: Committee Chair (CS/AI thesis defense, graduate admissions)

Labels: VERIFIED = primary page or local file checked; REPORTED = secondary source; INFERENCE = my estimate.

## 1. Verdict
D4 is a defensible, above-average undergraduate thesis only if it is framed as a preregistered evaluation framework plus measurement study (what AI reviewers fix and break, with a human-validated grader) in which EIR is one tested hypothesis; framed as "EIR beats review" it is a coin-flip on 22 tasks from 3 binders. The most dangerous attack is authorship, not novelty: the repo shows AI sessions planning, ruling, building and executing while the students relay, so the thesis fails at the oral defense unless the students can show and defend their own decisions.

## 2. Weaknesses, ranked
1. **FATAL if unhandled: "what did YOU do?"** VERIFIED locally: Claude = plan owner and writes the rulings (T0-R1..R17); Sol reviews and builds; Luna/Grok execute; roadmap 29 §1 says the owner "relays files between AI sessions". Circular 49/2026/TT-BGDDT (effective 2026-08-15) requires transparent, accountable AI use, disclosure on request, and treats having someone else do assigned work as an integrity breach (REPORTED, newspaper summary, https://baolaocai.vn/tu-158-nguoi-hoc-phai-tuan-thu-quy-dinh-moi-ve-su-dung-ai-trong-giao-duc-post906163.html; your school's own rule not found). A committee will ask each student to justify thresholds, the split and the sign-flip test without AI.
2. **MAJOR: the EIR confirmatory claim is statistically fragile.** FINAL = mfg_02 + stf_02 + stf_03 (VERIFIED, STATE.md): 22 tasks in 3 binders sharing evidence; about 34 failing criteria (brief 09/DIRECTION4_Sum). The task-level sign-flip treats same-binder tasks as exchangeable. The brief 09 power note gives about 0.2 for a 10-point effect, and the brief itself flags that figure as "older, more optimistic" (corrected figure in report 15 §7, not read). The likeliest E4 label is INCONCLUSIVE, and the professor never answered whether that is acceptable (ruling 22 §1, row 5: unanswered; also Q2 novelty unanswered).
3. **MAJOR: method novelty is thin from an ML view.** The advisor handout says EIR's novelty is "a testable, structured selective-repair policy; not novel parts". Closest priors: RARR, CRITIC, N-version/Knight-Leveson, VP-CONTROL (VERIFIED abstract: evidence source 40.9 pts vs model diversity 11.3, https://arxiv.org/pdf/2609.10969). The real novelty is domain composition plus measurement.
4. **MAJOR: measurement validity.** Graders are the authors (exactly two, a-strict); the judge `gpt-5.6-luna` shares a family with backbone `gpt-6-luna`; G1C has 30 items, so agreement CIs are wide (INFERENCE); rubric-only KR misses corruption outside the rubric.
5. **MAJOR: scope fit to topic #4.** The topic names Agentic-RAG, misread regulations and unsuitable advice. D4 verifies numeric workpaper cells; ASK is labelled "demo, not evaluated" (diagram 22c), so it reads as decoration.
6. **MAJOR: schedule.** CHECKPOINT 2026-10-31: S4 in progress (PRE-2 not started), S5-S12 not started, $1.30 of $33 spent, 6 STOP questions in 3 days. Remaining: 69 agent runs, replay of 230 trajectories, two human waves (about 8-10 h each). Fully finished, human-graded T0 by 11/16 is about 35-50% (INFERENCE).
7. **MINOR:** one synthetic benchmark (6 engagements, two industries, 5 weeks old: arXiv 2609.32835, submitted 2026-09-26, VERIFIED) and one backbone; a 33+ file protocol no examiner can digest; draft V1 cites Circular 200/2014, which Circular 99/2025/TT-BTC replaced from 2026-01-01 (REPORTED, e.g. https://kpmg.com/vn/vi/home/phan-tich-chuyen-sau/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html).

**Is the owner's worry valid?** Half. "API model + public benchmark" is normal and will not be penalised. What is penalised: no explicit contribution statement and no visible human intellectual work. What is genuinely yours if executed: (i) CR/KR formulation as selective prediction with a KR constraint; (ii) the first fix/break accounting of 10 published reviewers on FAB (the release has no scores or output workbooks, VERIFIED in ruling 22, so E1b replay creates new data); (iii) human-validated grader agreement (the draft says FAB reports none; REPORTED); (iv) preregistration plus firewall; (v) EIR with its evidence contract. Admissions view: rigour you can explain beats a fine-tuned 7B you cannot debug.

## 3. Upgrades, ranked by impact x feasibility
1. **U1 Contribution ledger, AI-use declaration, defence drills.** Table of artifact -> who decided (human/AI) -> evidence (OD-T0 decisions, signed receipts, grader CSVs). Each student writes in own words the "why" of the 12 key design choices, re-derives CR/KR, the sign-flip test and a power calculation by hand, and does two closed-laptop mock defences. Cost 2-3 days, $0. Touches no frozen file. Highest impact.
2. **U2 Reframe plus one message to the professor.** Title and RQs: "evaluation framework for verification and risk control of agent-produced audit workpapers": RQ1 measurement, RQ2 EIR as a preregistered hypothesis. This matches topic #4's "expected result: an evaluation framework". Ask now, in writing: is RQ1 + validated grader + system acceptable if G2 = NO-GO; which format, language and AI-disclosure rules apply. Cost 1 day, $0.
3. **U3 = L1, descriptive blind-spot analysis** on T0/E4 data: common-mode rate, error-overlap, per-reviewer fix/break. $0. Do not claim the "first empirical blind-spot ceiling" (overclaim; theory needs repeat verdicts).
4. **U4 = L4 auto-gold environment**, as a separate preregistered Study 2: new seeds only, never FINAL binders, claims limited to numeric cells, the human spot-audits 50 generated gold cells, builder and tester are different models/people. It is the only lever that creates an owned, releasable artifact, fixes n, and removes LLM-judge dependence. Writing the spec now is free; building in weeks; $0 API. Do not run it on the T0 machine or Docker while T0 runs. Preregister that EIR may lose, otherwise it looks like shopping for a win.
5. **U5 = V4 external expert** (an auditor or accounting lecturer, 30-40 blind items, 3-4 h) added via v2-C, because PREREG-T0 fixes exactly two graders. It directly answers "graders are the authors".
6. **U6 = L3 2x2** on PILOT only if G2 = GO: $20-50; adds a second model family (answers the one-backbone attack) and ties to VP-CONTROL.
7. **U7 = L2, honestly framed.** Zero violations at alpha = 2%, delta = 0.1 needs n >= ln(0.1)/ln(0.98), about 114 independent units; the independent units here are 22 tasks or 3 binders, so a "certified KR" guarantee is vacuous (arithmetic checked). Report a risk-coverage curve with cluster-bootstrap intervals, labelled exploratory.
8. **U8 = V1-lite**, after U4 works: re-render the same hidden world with Vietnamese number/date formats (dot thousands, comma decimals) and Circular 99 terminology to stress the numeric normaliser. A narrow robustness result, not "FAB-VN".

## 4. What to cut
- **L5 fine-tuning/GRPO.** High variance, you cannot debug it, and the data come from L4 (circular). Legal: Anthropic's help page prohibits using Outputs as training targets for models outside its permitted categories and does not address academic research (VERIFIED, https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model); OpenAI's terms not checked. Keep one future-work paragraph (open-weight teacher).
- **V2 (real HOSE filings), V3.** There is no ground truth for "discrepancy"; VN/EN differences are translation, not audit errors.
- **ASK as an evaluated component.** Keep it a labelled one-page interface.
- **"Top-tier paper" as a design driver.** ICAIF 2026 closed 2026-08-02 (REPORTED); ICML 2027 date is an unofficial projection of 2027-01-22 (REPORTED). Target thesis, arXiv report, then workshop.

## 5. Answers to draft §5
- **Q1:** see the worry paragraph. Committee-visible weaknesses: items 1, 2, 4.
- **Q2:** order U1, U2, U3, U4, U5; cut L5, V2, V3.
- **Q3:** T0 will not reliably finish with human labels by 11/16 (item 6). Do not loosen CALIB (>= 8/10) or the gate rules to hurry; "T0 as of date X under a preregistered stopping rule" scores better than rushed labels. Clarify with the professor what "T0 finished" means.
- **Q4:** full FAB-VN is a gimmick risk; V1-lite plus V4 is real.
- **Q5:** not worth it; legally grey, not ours, off the critical path.

## 6. Midterm outline (about 16 slides)
1. Problem and fit: table mapping the professor's techniques (independent evaluator, numeric consistency, citation-aware, critique-and-revise) to D4 parts; what is not covered (regulations, advice).
2. Formal problem: maximise CR s.t. KR <= eps, escalation <= h, cost <= C.
3. Related work and honest gap.
4. **Contribution map C1-C5 with status** (done / measured / pending).
5. EIR and architecture (22c; ASK marked demo).
6. Protocol integrity: split, firewall, hash-frozen prereg, gates, money-follows-evidence, one receipt.
7. Engineering evidence: 288 tests (140 + 148), byte-identical reruns, mock demo labelled mock.
8-9. T0 results by tier (below); human-grading protocol and CALIB result.
10. **Team roles, AI-use declaration, ledger.**
11. Risks and decision tree; the thesis under each outcome.
12. Plan to defence; questions to the committee.

**Fallback tiers.** A: G1 + RQ1a + G2 decided. B (machine results only): judge repeat-agreement (PRE-1 45/45, k = 3 is already done), re-judge, E2 outputs and costs, replay fidelity; G2 shown as "pending human labels, rule and date". C: instrument validation, cost and protocol only, no EIR claim.

## 7. Overall final product verdict
**Thesis by G2 outcome.**
- **GO:** RQ1 + G1 + EIR vs review on PILOT + FINAL labelled; probably INCONCLUSIVE unless augmented or Study 2 adds power. Strongest form.
- **INCONCLUSIVE:** narrower method chapter; Study 2 helps, but only if preregistered.
- **NO-GO:** RQ1 + validated grader + shared-error analysis + demo. An honest pass; weak on "method". With L1 and L4 it becomes a measurement and environment thesis.
- **BLOCKED (G1):** grader-reliability study; weakest.

**Strongest claims:** descriptive fix/break of 10 reviewers with a validated grader; process integrity (prereg, firewall); human-LLM agreement on FAB.
**Weakest claims:** "EIR beats X" (22 tasks, 3 binders, synthetic, one backbone); "reduces false information in finance" (scope jump from rubric criteria); human-judge independence; blind-spot "ceiling"; any "certified" guarantee.

**Score from my lens (INFERENCE; unknown department scale):**
- **Current plan: 6/10** (range 4.5-7.5: 4.5 if the authorship story fails or G2 = NO-GO with weak analysis; 7.5 if GO with a clean ledger).
- **Best upgraded plan (U1-U5, selected U6-U8, L5 cut): 7.5/10** (range 6.5-8.5). Beyond 8.5 needs real-world data or external validation, which is out of reach.

## 8. Sources
- FAB: https://arxiv.org/abs/2609.32835 (VERIFIED)
- VP-CONTROL: https://arxiv.org/pdf/2609.10969 (VERIFIED abstract)
- Anthropic outputs-training page: https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model (VERIFIED)
- Circular 49/2026: https://baolaocai.vn/tu-158-nguoi-hoc-phai-tuan-thu-quy-dinh-moi-ve-su-dung-ai-trong-giao-duc-post906163.html (REPORTED)
- Circular 99/2025/TT-BTC: https://kpmg.com/vn/vi/home/phan-tich-chuyen-sau/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html (REPORTED)
- ICAIF 2026 date: https://www.getpaperpilot.com/deadlines/icaif-2026.html (REPORTED)
- ICML 2027 projection: https://www.opencurious.com/ai-conference-deadlines/icml-2027 (REPORTED)
- Local: HANDOFF.md, STATE.md, docs/plan/31, docs/rulings/22, T0 CHECKPOINT.json, deliverables/partner/29 and 22c, deliverables/advisor/DIRECTION4_Sum and VERIFY_MODE PDFs.
