# Panel R2-01: Committee Chair (CS/AI thesis defence, graduate admissions)

Tags: (V) checked by me on a primary page or local file (untagged T0 and test numbers come from STATE.md, CHECKPOINT.json); (R) secondary or R1-panel claim; (I) my inference.

## 1. Score of v1: 6.5/10
R1: current plan 6.0, best upgraded 7.5. Delta +0.5 against the old plan, -1.0 against my own package. v1 adopts nearly every panel upgrade: about three studies plus a release, two non-coders, six months, on a foundation (T0) that is still moving. Expected 6.5 as written (range 4.5-8.0); 7.2 (6.3-8.0) with the 6d cut line, because completion odds rise and the unsupported headline goes (I).

## 2. What is still wrong (ranked)
1. **FATAL (completion): scope.** v1 stacks T0 (12 steps, 69 agent runs, 230 replays, two human waves), PREREG-L, new baselines, B1, PILOT, FINAL, RQ4 (gold derivation unbuilt, 300 agent runs, 50-cell audit, locale), RQ5, a CPA panel and a preprint: about 250-300 h per student, 10 h/week for 28 weeks with zero slack (I). T0 pace: seven STOP questions in two days, 15 resumes, $1.30 of $33, S5 at 0/69 at the 11/01 01:26 checkpoint.
2. **FATAL until evidenced: authorship.** The files a committee opens (rulings T0-R1..R18; v1 "Author: Claude") show AI deciding; roadmap 29 §1 has the owner "relay files between AI sessions" (V). P5 lists intentions; nothing is dated. Circular 49/2026/TT-BGDĐT (issued 2026-06-30, in force 2026-08-15; V) lists, per press, having others do assigned work and incomplete AI disclosure "when required" as violations; the learner stays responsible for all content (R). Faculty rule unknown.
3. **MAJOR, FATAL at the final: claims ahead of evidence.** The title ("how evidence independence decides") and target sentence ("guarantee validated at scale") promise what RQ2 (secondary, paired MDE80 about 0.24; VP-CONTROL's FinQA check did not replicate) and RQ4 (unbuilt; certification at alpha 0.05 needs 45 repaired blocks, 0 harms) cannot deliver (R, panel 08). A chair reads the title as the claim.
4. **MAJOR: the midterm still assumes T0 done.** P(human-validated G2 by 11/16) about 40% (R, panel 08). Report #1 was planned for D+6, about 11/04 (V roadmap 31; date I). Professor's Q2 (novelty) and Q5 (INCONCLUSIVE acceptable?) unanswered in ruling 22, 10/19 (V).
5. **MAJOR: machinery beyond defensibility.** IPW, tipping point, Rogan-Gladen, Learn-then-Test, CAPA, the Var(p)/E[(1-p)^2] bound. What a student cannot explain in three sentences stays out of the main text.
6. **MAJOR: parity.** SV2 owns tests, demo, grading, no research question; committees mark each student.
7. **MAJOR:** n = 22 tasks from 3 binders, likeliest E4 label INCONCLUSIVE, yet the closed post-INCONCLUSIVE menu and PREREG-L are unwritten, due about 11/14 inside the T0 crunch; grader independence is "recruit a panel", entering only through v2-C.
8. **MINOR:** L5 survives in P2/P3/§5; the paper is scheduled for May, the defence month; "two model families" conflates multi-vendor published reviewers with the RQ2 swap; RQ5 has no owner.

## 3. Path to 9/10 and 10/10
9 = each student survives cross-examination, every claim in the title has a registered study, the grader has an external check, one artifact is rerunnable. 10 = 9 plus peer-reviewed acceptance or practitioner uptake.

| # | Condition | Class | Cost / time |
|---|---|---|---|
| 9a | Claims contract (6c), question-form title, faculty rules (format, language, AI declaration, consent) confirmed, supervisor-acknowledged by 11/14 | FEASIBLE | $0 / 1-2 d |
| 9b | Authorship real: student-drafted prose from now, dated ledger, own script rerun live, hand derivations, two closed-laptop mock defences | FEASIBLE | $0 / 30-40 h each |
| 9c | T0 closed under frozen rules, no rescue spend; C2 and C3 tables with cluster CIs and plain both-miss share | FEASIBLE (about 40% by 11/16; near-certain by the final) | at most $33 / Nov-Dec |
| 9d | At least 2 accountants label 30-40 blind items; kappa against students | FEASIBLE with one contact, else STRETCH | $0-150 / recruit Nov, label Dec-Jan |
| 9e | Third person reruns one headline number from the released repo; advisor letter with specifics | FEASIBLE | $0 / 1 d plus weekly log |
| 9f | Second leg if G2 is not GO: FAB-Gen-Verify-mini, kill date 1/31 | STRETCH | $10-30; 4-6 builder-weeks (I) |
| 10a | Workshop or Findings acceptance, students (co-)first | OUT OF REACH to plan; STRETCH to try | none |
| 10b | E4 POSITIVE with adequate power, replicated on a second set | OUT OF REACH (P(G2 GO) 25-35%, R) | n/a |
| 10c | Practitioner pilot: 6-10 auditors review EIR-flagged blocks with and without evidence quotes | STRETCH (needs B1 logs) | $100-300 / Feb-Mar (I) |
| 10d | Second model family reproduces the fix/break pattern on DEV+PILOT | STRETCH (needs G2 not NO-GO) | $15-30 / Jan (R, v1) |

## 4. The ceiling
Higher than v1, but the extra is validation, not breadth. Most ambitious credible version (I), reusing the T0 prereg and firewall, the MIT generator's hidden world, the deterministic checker, two graders and local accountants: an Evaluations-and-Datasets-style study of FAB measurement for 11 reviewers with the grader checked against CPAs, plus a generated exact-gold environment whose reviewer ranking agrees with FAB's, plus practitioner pilot 10c on the partner's demo, which makes the demo a measured result and gives SV2 an owned study. Master's-sized. Bachelor's ceiling about 8.5-9; the 10 depends on outside acceptance.

## 5. Highest-leverage addition; most important cut
- **Addition:** the claims-first contract (6c plus cut line 6d), drafted by the students by 11/10 and acknowledged in writing by the supervisor by 11/14, with "T0 finished" defined and INCONCLUSIVE accepted. It fixes title, midterm risk and scope at once, gives each claim a student who must defend it, and is itself the first dated authorship evidence.
- **Cut:** RQ4 as a committed deliverable, with its dependents (RQ2 mechanism claim, RQ3 "guarantee at scale", locale). Panels 02, 05 and 07 rate it highest; I disagree: an announced, unfinished claim costs more than an absent one.

## 6. Persona deliverables

### 6a. Midterm outline (about 20 min; format unknown, ask)
A = T0 complete with human labels; B = machine-only; C = protocol only. Tier fixed 11/14 from what exists; only slides 4 and 7-9 change.

| # | Message | Evidence (tier swaps) |
|---|---|---|
| 1 | Review can fix and break; FAB reports only net gains | FAB gap (V, ruling 22); one broken cell |
| 2 | Fit to topic #4 | Technique-to-component table; regulations and advice declared out of scope; RQ5 planned |
| 3 | Problem and closest priors | Max CR s.t. KR<=eps; Reitich, Tanveer, AuditFlow, VP-CONTROL: what is reused |
| 4 | C1-C5, owner, status | Status column changes by tier |
| 5 | Design and integrity | Split 8/15/22, FINAL sealed; PREREG sha f00c12e9..., split sha a0357c8c..., receipt signed 10/28 (V); EIR is a hypothesis |
| 6 | Engineering (SV2) | 140+148 tests, byte-identical reruns, mock demo; what tests do not show |
| 7 | Is the grader trustworthy? | A: G1(a)(b)(c), kappa, CALIB. B: G1(a)(b) from votes, noise floor. C: PRE-1 45/45, 0 invalid votes, $1.30 |
| 8 | What do reviewers fix and break? | A: luna CR/KR plus 10-reviewer replay with coverage. B: judge-only, stamped "non-gate preview". C: estimand, one worked case |
| 9 | Is there headroom (G2)? | A: frozen-rule label with CIs. B: "pending human labels; rule; date". C: rule, power table. Never GO/NO-GO from judge-only |
| 10 | Who did what | Tools named with roles, ledger, each student's owned analysis, hours; both speak |
| 11 | Risks and cut line | Outcome tree, kill dates, spend against cap |
| 12 | Plan and asks | Novelty adequacy, INCONCLUSIVE acceptable, format and AI rule |

Backup: three failure cases, power table, spend ledger. Committee-style dry runs 11/12 and 11/16.

### 6b. Ten hardest questions (each student must answer all; owner answers first)
| # | Question (M midterm, F final) | A strong answer contains | Owner |
|---|---|---|---|
| 1 | What did each of you do; which decisions were yours? (M,F) | Tools named with roles (Circular 49 disclosure); dated ledger rows (OD-T0-4, OD-T0-6, receipt); one real decision against AI advice, one AI error caught; own script rerun live | Both, asked separately |
| 2 | Why trust an LLM grader of the agent's vendor, checked by the authors? (M,F) | Bar 24/30 with CP80% lower bound 0.70 and its weak discrimination (pass 0.35 at true 0.75, R); CALIB 8/10; blind labels; judge-2; CPA kappa; BLOCKED means no EIR claim | SV2 |
| 3 | 22 tasks, 3 binders: what can you conclude? (M,F) | Cluster unit; about 34 errors; power 0.18-0.73 at 15 pp (R); INCONCLUSIVE is not negative; CI-only wording; hand-derived CP bound | SV1 |
| 4 | Reitich, Tanveer, AuditFlow exist: what is new? (F) | Reused-versus-added table; domain, per-criterion accounting FAB did not release, validated grader, preregistration; EIR is a composition under test | SV1 |
| 5 | AI wrote the code: how do you know it is right? (M,F) | Spec-first black-box tests, snapshot hash; limits: mock LLM, planted errors saturate (460/460), replay and judge untested; live checker walkthrough | SV2 |
| 6 | Topic says Agentic-RAG and regulations: where? (M,F) | Mapping; stated exclusions; RQ5 table with CIs over Circular 99 and VSA text | SV2 |
| 7 | No reviewer workbooks exist: why are replayed rates valid? (F) | Estimand wording; fidelity tiers, coverage; anchor on luna's 23 true workbooks (R); bounds; no causal claim | SV1 |
| 8 | G2 NO-GO or null E4: failed thesis? (M,F) | C1-C3 hold in every branch; computable rule the students run; no rescue spend; supervisor's written acceptance | SV1 |
| 9 | T0 slipped: why believe the next five months? (M,F) | Plan-versus-actual; hours budget; cut line with kill dates; minimum thesis C1-C3 plus C5 | SV1 |
| 10 | Synthetic, one benchmark, one vendor: what about real or Vietnamese audit? (F) | Scope sentence; second family or declared limit; CPA agreement; locale only as robustness; what would change your mind | SV2 |

### 6c. Contribution statement I would accept
Scope sentence (opens the section): all claims concern reperformable cells in synthetic FinancialAuditBench binders, run through the official harness, one backbone family unless stated; none concerns real audits.
- **C1 Formulation (SV1).** We adapt Reitich's two-rate accounting (V, arXiv 2604.18245) to criterion-level audit review and pose repair as maximising correction under a corruption budget. We claim the adaptation, not the rates.
- **C2 Measurement (SV1).** For the official FAB review on gpt-6-luna (23 DEV+PILOT tasks) and, replay-conditionally, 10 published reviewers, we report criteria fixed and broken with binder-clustered intervals, coverage, and the share of misses common to preparer and re-doer. The FAB release has no such counts (V).
- **C3 Instrument (SV2).** We report agreement of FAB's LLM grader with calibrated human labels (two students, plus accountants if recruited) on 30 stratified criteria, its repeat-noise floor, and where it errs.
- **C4 Hypothesis test (SV1 design, SV2 system).** We specify EIR and report the preregistered label (POSITIVE, NEGATIVE or INCONCLUSIVE) from testing it against official review and the strongest same-budget rival. No performance claim before the label.
- **C5 Process and artifact (SV2, SV1).** Hash-frozen preregistration, firewall log, signed snapshot receipt, 288 tests, cost ledger, mock-labelled demo, so each number can be re-derived.

Not claimed: any guarantee, a "first blind-spot ceiling", cost savings, real-audit relevance. Title: "Do AI Reviewers Repair or Corrupt Agent-Produced Audit Workpapers? A Preregistered Measurement Study."

### 6d. Scope judgement and cut line
Yes, v1 overloads a two-student bachelor's thesis (I): it is a PhD-chapter programme. Committees reward a finished, defensible 1.5 studies plus a system and punish announced, unfinished claims. C1-C3 also serve the early admission rounds, which close before FINAL exists (R, panel 07). Parity fix: SV2 owns C3 and RQ5.

| Tier | Contents |
|---|---|
| **Thesis (committed)** | T0 (E1, E1b, E2); G1 plus accountants; plain both-miss share (atom bound to appendix); EIR through PILOT, FINAL only if G2 is not NO-GO and the power rule passes, closed outcome menu; RQ5 capped at 30 questions; tests, demo, ledger. FINAL opened once by 2/28; writing freeze 4/15 |
| **Conditional (dated trigger)** | FAB-Gen-Verify-mini (3 templates, 20 seeds, exact gold, 50-cell audit) only if G2 is INCONCLUSIVE or NO-GO, decided 1/15, killed 1/31; one open-weight second family on DEV+PILOT only if G2 is GO and budget allows |
| **Paper / master's** | RQ2 mechanism claim, certified repair at scale, locale factor, real-filing anchor, L5, Croissant release, E&D or ARR submission after the defence |

## 7. Sources
- Circular 49/2026 dates (V): https://congbao.chinhphu.vn/van-ban/thong-tu-so-49-2026-tt-bgddt-470007/66964.htm
- Violation list (R): https://daibieunhandan.vn/6-hanh-vi-vi-pham-khi-dung-ai-trong-hoc-tap-nghien-cuu-khoa-hoc-10422783.html
- Reitich (V): https://arxiv.org/abs/2604.18245
- FAB (R, panel 02): https://arxiv.org/abs/2609.32835; VP-CONTROL: https://arxiv.org/pdf/2609.10969; Tanveer: https://arxiv.org/abs/2609.04270
- Local (V): HANDOFF.md, STATE.md, T0_STATE/CHECKPOINT.json, HEARTBEAT.log, docs/plan/23 and 31, rulings 22 and T0-R18, deliverables/partner/29; R1 panels 01-08.
