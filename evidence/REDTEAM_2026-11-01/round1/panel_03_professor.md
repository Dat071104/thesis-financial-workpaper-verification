# Panel 03 (supervising professor): review of D4 draft v0 and the whole final product (revised after scope update)

## 1. Verdict
The core (EIR, gates G1/G2/G3/E4, correction-rate vs corruption-rate) is a real verification-and-risk-control study and fits four of the six techniques in topic #4. But the product as planned is thin on what I actually wrote in the topic: the Agentic-RAG/ASK part is an unevaluated demo, there is no regulation or advice-suitability component, and the headline evidence rests on 22 sealed tasks of one synthetic benchmark, graded by LLM + the two authors. Fix scope by cutting L5/teacher-student, adding a small regulation-grounded and Vietnamese-data track that is actually measured, and pre-committing to the "measurement" story so a negative G2 still yields a good thesis.

## 2. Technique mapping (topic #4)
| Topic technique | Where in D4 | Status |
|---|---|---|
| Fact-checking against financial sources | EIR independent redo + evidence gate | Strong |
| Numeric consistency checking | Deterministic COMPUTED checker, B3 baseline | Strong |
| Independent evaluator agent | Blind A/B adjudicator on shared-nothing FRESH | Strong, but backbone is a single model family (luna); independence is tested only by L3 |
| Citation-aware generation | Typed citations, quote-must-exist | Good, but only inside workpaper repair |
| Self-verification / critique-and-revise | B2-LV, MERGE-AGENT, official FAB review as baselines | Present as baselines, not labelled as the techniques |
| Expected output (framework reducing false info, misread regulations, unsuitable advice) | CR/KR framework | False numbers: yes. Regulations: absent. Advice: absent (acceptable to drop, but say so). |
| Agentic-RAG | ASK mode in the architecture diagram | Labelled "PRODUCT / DEMO, NOT EVALUATED" (VERIFIED, 22c diagram). This is the biggest alignment gap. |

## 3. Top weaknesses (ranked)
1. **MAJOR: ASK/RAG is decorative.** The diagram itself says ASK "is not evaluated in the thesis". A topic about Agentic-RAG for finance whose RAG half is a demo will draw a committee question.
2. **MAJOR: No regulation/standard grounding.** "Misread regulations" is in the expected output; nothing in D4 touches a regulation text. VAS/Circular 99 is a cheap, checkable fit.
3. **MAJOR: Scope explosion on a fragile base.** T0 took 3 days for S1-S4 PRE-1, with 6 STOP questions and $1.30 spent; S5 (69 agent slots), S6-S9 and both human waves still ahead (VERIFIED, CHECKPOINT.json/HEARTBEAT.log). The upgrade draft adds five levers on top.
4. **MAJOR: Statistical fragility.** n=22 FINAL tasks, R=2 repeats, a noisy LLM judge, and a roadmap that itself admits power may be too low (P8). A positive H1/H2 claim could be INCONCLUSIVE; certified-repair (L2) with such n gives loose bounds, and a cited paper proves certification impossible when base risk greatly exceeds alpha (REPORTED, arXiv 2606.29054).
5. **MAJOR: Human grading is not independent of the authors.** The two graders are the owner (who steers the method) and the partner. The firewall and snapshot receipt help (VERIFIED in roadmap 29/31), but a reviewer will still ask for a third, external grader on a subset. V4 (accounting lecturers) is the cheap fix.
6. **MAJOR: "Nothing is ours" is partly true.** Single API backbone, public benchmark, code written by AI builders. Ownership must come from: the validated grader, the measured miss/corruption funnel, the evidence checker, and a released artifact. Today only the first two are firm.
7. **MAJOR: Generalisation.** FAB is six synthetic engagements (REPORTED, deeplearn listing). All claims are "synthetic audit binders, one backbone, DEV/PILOT/FINAL of one benchmark".
8. **MINOR: Chapter split puts the owner as lead on five of seven chapters (VERIFIED, roadmap §P10)**; partner owns system/demo. Fine, but the owner must write the method and statistics himself, not relay model output.
9. **MINOR: Citation hygiene.** FAB arXiv ID 2609.32835 not confirmed on arxiv.org by my search (only secondary listings, REPORTED). Draft cites Circular 200/2014, which Circular 99/2025/TT-BTC replaced for FY starting 1 Jan 2026 (REPORTED: KPMG, Duane Morris).

## 4. Upgrades from my lens (ranked impact x feasibility)
1. **Pre-commit the thesis story as a measurement study (L1).** E1b replay of 11 reviewers: fix/break rates, common-mode misses, grader-human agreement. Cost ≈ $0 beyond T0. Respects §4: only T0/E4 data. This is the piece I would put my name on.
2. **Add a small measured RAG/citation slice (new, "ASK-eval").** Take 30-50 questions answerable from DEV-type source files and Circular 99/VSA text; measure citation-existence and numeric-faithfulness with the same deterministic checker, plus a self-verification (critique-and-revise) variant vs plain RAG. Cost ≤ $5-10, 1-2 weeks. No FAB rubric/gold: questions are written from visible sources only. Turns the demo into a result and closes the "Agentic-RAG" gap.
3. **V2-lite: real bilingual statements.** 20-30 HOSE/HNX audited statements with Vietnamese and English versions; cross-language and cross-statement numeric consistency via the deterministic checker. The disclosure circular says English must match Vietnamese and Vietnamese prevails on conflict (REPORTED, thuvienphapluat.vn), so discrepancies are real and checkable. $0-5, 2-3 weeks of builder time; public data, no hidden grader text.
4. **L3 reduced (one factor).** One non-luna model on FRESH vs shared evidence, DEV+PILOT only; +$15-25. Directly tests the "independent evaluator" claim; VP-CONTROL's effect did not reproduce on FinQA (VERIFIED, arXiv 2609.10969 abstract/draft), so a replication on real artifacts is publishable either way.
5. **V4: external expert subset.** 2-3 accounting lecturers label 30 G1C/G2 items blind. $0, time-boxed 1 day. Fixes weakness 5.
6. **L4 pilot (20 binders).** Auto-gold numeric cells from the hidden world, after T0 only. Insurance against G2 = NO-GO and n=22.
7. **L2 as DEV/PILOT analysis, honest about loose bounds.**
All additions go into v2-C or a separately pre-registered Study 2; PREREG 23, prompt 25 and FINAL stay untouched.

## 5. What to cut
- **L5 / GRPO / teacher-student:** cut from the thesis; one paragraph of future work. Needs L4, GPU, RL engineering by non-coders, and Anthropic output training is reportedly restricted (REPORTED, secondary sources only; primary terms not read).
- Full L3 2x2, V1 full FAB-VN localisation, V3 Vietnamese student model.
- Any lever not testable before the midterm, or not preregistered before FINAL.

## 6. Answers to draft §5 (my lens)
- **Q1:** The worry is partly right. Unimpressive: "API call on public benchmark", unevaluated demo, 22 tasks. Impressive: a validated grader, a measured error funnel, a pre-registered gate with an honest label, a released checker/data artifact.
- **Q2:** Keep L1, L3-reduced, L4 pilot, V2-lite, V4; add ASK-eval; cut L5. Missing: a regulation-grounded piece, labelled self-verification baseline, an external grader subset.
- **Q3:** T0 by 11/19 only if S5 starts now and human waves are time-boxed. Midterm content: G1 grader-noise/agreement, E1b replay, E2 partial status, architecture, mock-labelled demo, risk register, and the preregistered upgrade plan. Do not promise a G2 ruling date inside the slides (INFERENCE).
- **Q4:** V2-lite = science and a plus for the department; V1 = mostly engineering and a gimmick unless a rubric/gold is solved; V3 premature; V4 = useful validation. My search found no Vietnamese financial-LLM verification benchmark, only a legal one (VLegal-Bench, REPORTED); weak evidence of a gap.
- **Q5:** Not now. Legally uncertain with Claude as teacher, technically dependent on L4, and risks the midterm.

## 7. Overall final product verdict
**One-sentence cover claim:** "When an LLM reviews another LLM's audit workpaper, how often does it miss errors or break correct cells, and can evidence-grounded independent reperformance with deterministic citation checking reduce that corruption at equal cost?"

**Finished thesis under each outcome**
- **G1 BLOCKED (grader unreliable):** a grader-validity study on FAB plus system/demo. Thin; acceptable as a pass, weak as a paper.
- **G2 NO-GO (my expected single-largest risk):** RQ1 (what 11 reviewers fix and break), validated grader, shared-error analysis, system. This is still coherent and honest, and with L1 + ASK-eval + V2-lite it becomes a measurement-and-tooling thesis I would supervise to a workshop paper. Without the upgrades it is a thin 3-chapter result.
- **G2 INCONCLUSIVE/GO, G3 NO-GO:** adds DEV build and pilot evidence of why EIR does not beat rivals; a "negative but rigorous" thesis.
- **E4 POSITIVE:** full confirmatory study; best case, main-conference or domain-journal story, still limited by n=22 and synthetic data.
- **E4 NEGATIVE-HARM / NO-MEANINGFUL-GAIN / INCONCLUSIVE:** reportable, labelled; INCONCLUSIVE from low power must not be spun as negative.

**Strongest claims:** (a) first empirical estimate of reviewer fix/break and common-mode misses on realistic agent workpapers; (b) the pre-registered, firewalled protocol with snapshot hashes; (c) typed evidence checker as a reusable component.
**Weakest claims:** (a) any "EIR beats review" claim from 22 tasks and one backbone; (b) "reduces risk in finance" generally; (c) the demo as a product; (d) anything about regulations or advice today.

**Score from my lens (/10, the supervisor's view on topic fit, rigor and publishability)**
- Current plan: **5.5/10.** Rigorous and honest, but narrow, single-model, one synthetic benchmark, RAG/regulation missing, authors as graders.
- Best upgraded plan (L1 + ASK-eval + V2-lite + L3-reduced + V4, L5 cut): **7.5/10.** Covers the topic's techniques, has a Vietnamese/real-data anchor, and survives a negative G2.

## 8. Next 18 days and 3 months
**18 days:** finish T0 (launch S5 in parallel, time-box graders); verify FAB ID and provider terms; write the midterm as a methodology-and-status report with no invented results; draft the v2-C/Study-2 addendum for ASK-eval and V2-lite, no new code before the T0 package exists.
**3 months:** Month 1: G2 decision, B1/PILOT, V2-lite corpus, ASK-eval, L4 pilot. Month 2: FINAL once (sealed), L3 and L2 on DEV/PILOT, external expert subset. Month 3: write up; I would co-author a paper titled around "measuring blind spots of LLM review in audit with evidence-checked repair". Pre-commit now to the G2-NO-GO storyline.
**Worries:** scope creep before 11/19; non-coding students owning code correctness (keep independent tests and provenance logs); budget creep; the temptation to rescue a negative result.

## 9. Sources
- Circular 99/2025/TT-BTC replaces 200: https://kpmg.com/vn/en/home/insights/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html ; https://blogs.duanemorris.com/vietnam/2025/11/06/vietnam-new-business-accounting-regime-what-you-must-know/ (REPORTED)
- Anthropic distillation terms (secondary): https://variant.fund/articles/license-distill-law-distillation-anthropic/ ; https://www.promptzone.com/saoirse_pritchard/can-you-use-claude-outputs-to-train-ai-kf3 (REPORTED)
- FAB listing: https://deeplearn.org/arxiv/830777/financialauditbench:-benchmark-construction-under-differential-privacy-using-real-world-priors (REPORTED; ID unconfirmed)
- VP-CONTROL: https://arxiv.org/pdf/2609.10969 (VERIFIED abstract)
- VN disclosure rule: https://thuvienphapluat.vn/van-ban/EN/Chung-khoan/Integrated-document-41-VBHN-BTC-2025-Circular-disclosure-of-information-on-securities-market/680782/tieng-anh.aspx (REPORTED)
- VLegal-Bench: https://vietnamnet.vn/en/cmc-openai-unveils-vietnam-s-first-legal-llm-and-benchmark-suite-2476212.html (REPORTED)
- Local VERIFIED: HANDOFF.md, docs/plan/31_ROADMAP, deliverables/partner/29, 22c diagram, T0 CHECKPOINT.json/HEARTBEAT.log
