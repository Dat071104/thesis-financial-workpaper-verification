# D4 Proposal v2: "Fix or Break?"

**Author:** Claude Opus 5.5 (plan owner, synthesis), 2026-11-01.
**Status:** proposal for the students and the supervisor to decide on. It is not a ruling.

**What it does not touch:**
- frozen PREREG `23`;
- prompt `25`;
- the T0 run.

Everything new goes into addenda that are registered before data:
- PREREG-L (T0 analysis addendum);
- v2-C (B1 method freeze);
- PREREG-G (Study 2);
- PREREG-RQ4 (the regulation chapter).

**Inputs:**
- Round 1: 8 panels, `panel_0*.md`.
- Round 2: 17 panels, `panel_r2_*.md`, all Sonnet 5.5 at effort max.
- Two local spot checks.

**Caveat:** all 25 reports come from one model family. Methodologist 08 judges the panel to be worth roughly 1–2 independent reviewers, not 17. External signal must come from:
- the professor;
- CPAs;
- a cross-family review of this document by Sol (GPT) and one open-weight model (§14).

---

## 0. Verdict

v1 was a research programme stacked on a T0 that is still running. v2 picks one shape:

1. **Measurement first.** Ask what AI reviewers actually do to agent-prepared audit work: fix, break, or miss. Use a grader validated against humans and CPAs.
2. **Mechanism.** Ask why. Do this on an owned environment with exact gold, using counterfactual evidence interventions.
3. **Control.** A preservation-first, evidence-gated reviewer (EIR) is tested as a preregistered hypothesis, not sold as the contribution.
4. **Regulation chapter.** A Vietnamese regulatory-drift chapter covers topic #4's "misread regulations".
5. **Disclosure.** An integrity and authorship package makes the AI-assisted way of working disclosed and auditable.

**Where it ends up (panel consensus):**
- As planned (v1): about 6/10. The thesis grade from the five reviewer-lecturers averages 6.2.
- v2, executed: about 8/10, with 8.5–9 reachable.
- Above 9 needs outside signals: CPA validation, a third-party rerun, a practitioner comment, an accepted paper.
- 10 needs real workpapers or adoption, and cannot be planned.

**Top risk:** authorship and disclosure, not the science. Five panels rated it FATAL (01, 04, 07, 12 and, for claims, 14).

---

## 1. Scores

### 1.1 Round 1 (current plan → panel's own best upgrade) and round 2 (proposal v1)

| # | Persona | R1 current | R1 best upgrade | **R2 v1** | Panel's projection with its fixes |
|---|---|---|---|---|---|
| 01 | Committee chair | 6.0 | 7.5 | **6.5** | 7.2 with the cut line |
| 02 | Area chair | 4.0 | 7.0 | **6.0** (risk-adj. 5.0) | 8 (P ≈ 25–30%); 9 (P ≈ 8%) |
| 03 | Supervising professor | 5.5 | 7.5 | **6.5** | 7.5–8 |
| 04 | Tech journalist | 4.0 | 7.0 | **6.0** | 7.5 executed; 9 needs a Big4 or regulator citation |
| 05 | ML engineer | 4.5 | 6.5–7 | **6.0** | 7.5 with the gated training track |
| 06 | Vietnamese auditor / data | 5.0 | 7.0 | **6.0** | 7.5 |
| 07 | Admissions | 5.5 | 7.5 | **6.0** | ceiling 8.5 |
| 08 | Methodologist | 5.0 | 6.5 | **6.5** | 8.0 |
| 09 | Lab PI | — | — | **6.0** | thesis 8–8.5 (P ≈ 90%) |
| 10 | Competing lab | — | — | **5.0** | 8.5–9 ceiling |
| 11 | Big4 audit innovation | — | — | **4.5** | 8 with items 1–5 |
| 12 | Integrity / AI-use (P5 only) | — | — | **4.5** | 8 by about 11/13, $0 |
| 13 | NLP reviewer-lecturer | — | — | **5.5** | — |
| 14 | Accounting reviewer-lecturer | — | — | **5.5** | — |
| 15 | SE / IS reviewer-lecturer | — | — | **6.0** | — |
| 16 | Trustworthy-AI reviewer-lecturer | — | — | **5.5** | — |
| 17 | FinTech / RegTech reviewer-lecturer | — | — | **5.5** | — |

**Means:**
- R1, panels 01–08: 4.9 (current plan) → 7.1 (their own best upgrades).
- R2 v1, all 17: **5.7**.
- R2 v1, panels 01–08 only: 6.2.

v1 landed about 0.9 below the R1 upgrade forecasts, for two reasons:
- it re-inflated scope;
- September–October 2026 papers deflated the novelty of RQ1–RQ3 (02, 10, 13).

### 1.2 Provisional thesis grades from the reviewer-lecturers (Vietnamese 10-point scale)

| Field | As planned | As upgraded (their top-3 changes) |
|---|---|---|
| 13 NLP / LLM | 7.0 | 8.5–9.0 |
| 14 Accounting / auditing | 6.0 | 8.0 |
| 15 Software engineering / IS | 6.0 | 8.0 (8.5 with a third-party rerun) |
| 16 Trustworthy AI | 7.0 | 8.5 |
| 17 FinTech / RegTech | 5.0 | 8.0 |
| **Mean** | **6.2** | **8.25** |

All five grades assume the students survive the authorship questions.

---

## 2. Decisions: what v2 keeps, changes and cuts

| Item in v1 | v2 decision | Panels |
|---|---|---|
| Title "Do No Harm … How Evidence Independence Decides" | **Replace.** "Evidence independence decides" and "certified / guarantee" leave the title and the contribution sentence. | 01 02 03 04 07 08 13 16 17 11 |
| "Evidence independence" as the construct | **Rename** to *conclusion-blind re-derivation* until Study 2's interventions identify an information-channel effect | 13 16 14 |
| "Audit quality", "verifies audit workpapers" | **Cut.** Scope sentence: reperformable cells of synthetic, staff-level workpapers (English, USD). | 14 11 06 |
| RQ1 fix/break | **Keep as the headline,** judge-robust and human-validated; add false assurance (FA) and a shared-miss census | all |
| "11 reviewers" headline | **Modify.** luna B1-NEW (true workbooks) is the primary row. The 10 replayed reviewers are S-tier with fidelity tiers. Cross-model claims move to Study 2. | 08 vs 04 10 (resolved) |
| RQ2 on FAB (MDE80 ≈ 0.24) | **Move** the mechanism test to Study 2 (CEI + grid). FAB keeps a cheap RQ2-lite with second-family FRESH. | 02 08 09 13 16 |
| RQ3 "risk-controlled repair, certified at scale" | **Modify.** On FAB: an empirical risk-coverage curve, no certificate. On Study 2: a finite-sample bound validated by 200 re-splits. EIR is the instrument under test. | 08 13 16 01 |
| RQ4 FAB-Gen-Verify | **Promote** to Study 2, with a 1-week feasibility spike and kill gates 12/15 and 1/20 | 02 05 08 09 10 13 16 (01 dissents; resolved in §3.4) |
| RQ5 ASK-eval (30–50 lookup questions) | **Rebuild** as a regulatory-drift chapter (Circular 200 → 99) with an in-force gate and a scope-guard test | 03 06 13 14 17 |
| "Unsuitable advice" | **Out of scope as a study.** Test only the guardrail (30–40 prompts, about $2). | 03 17 |
| V-anchor (HOSE/HNX filings) | **Cut** | 03 06 |
| V-locale on invoices, payroll, staffing | **Cut.** Keep: a locale-aware normaliser fix, a metamorphic test, and locale-neutral documents as a distribution-shift test in Study 2. | 06 13 15 |
| L5 / GRPO as a committed line | **Cut.** Training becomes an optional Study 3, gated by GT0, not in the recommended budget. | 05 09 10 02 07 |
| P5.6 "human role = formulation, design, preregistration" | **Delete.** It contradicts the repo. Replace with a factual role table plus Tier-1 student decision memos from now on. | 12 07 04 01 |
| Demo shell "Private Enterprise Financial Intelligence" | **Rebuild** as an evidence/replay viewer over real logs. ASK becomes an "explain this finding" panel, or the RQ4 log viewer. | all 17 |
| Machinery: IPW, tipping point, Rogan–Gladen, atom bound | **Appendix only,** except what the students can derive by hand | 01 09 08 |

---

## 3. The thesis in v2

### 3.1 Title and one-sentence claim

**English:** *Fix or Break? Measuring When AI Reviewers Repair or Corrupt Agent-Prepared Audit Workpapers.*

**Vietnamese:** *AI soát xét AI: sửa đúng bao nhiêu, làm hỏng bao nhiêu? Đo lường và kiểm soát rủi ro khi LLM rà soát hồ sơ kiểm toán do AI lập.*

**Tagline:** "Do no harm, measured." It goes in the abstract, not in the title (04).

**Claim template:** "On reperformable cells of synthetic audit workpapers, AI reviewers fixed F of N errors, broke B of M correct cells, and left K errors every reviewer missed. On an exact-gold environment we show [what governs this], and that an evidence-gated, preservation-first reviewer keeps corruption below [x] at [c]% coverage."

### 3.2 Structure

| Part | Content | Owner | Gate-independent? |
|---|---|---|---|
| **Study 1 (FAB)** | T0 (E1, E1b, E2): grader validity (G1 + CPA κ + judge-robust package), fix/break/FA/shared-miss for luna and 10 replayed reviewers; then EIR as a preregistered hypothesis through B1 → PILOT → FINAL if G2 is not NO-GO | SV1 (stats); SV2 (grader validity) | Measurement yes; EIR no |
| **Study 2 (FAB-Gen-Verify)** | Hidden-world environment with exact gold. Layer 1: CEI. Layer 2: a natural-error grid. Certificate validation, construct validity against FAB. | SV1 lead; SV2 gold audit + decoy suite | Yes |
| **Chapter RQ4-VN** | Regulatory-drift QA over Vietnamese accounting and AI-governance texts, plus the scope-guard test | SV2 lead | Yes |
| **System and assurance chapter** | As-built architecture, invariants I1–I5, property, mutation and N-version tests, threat model, real-log cases, Verifier Validation Pack | SV2 | Yes |
| **Process appendix** | AI-use declaration, role and control matrix, decision ledger, process-level CR/KR of AI-review findings | Both | Yes |

### 3.3 Research questions (v1 → v2 mapping)

| v2 | Question | v1 |
|---|---|---|
| **RQ1 Measurement** | When an AI reviewer edits an agent-prepared workpaper, how often does it fix failing criteria, break passing ones, falsely assure, or leave errors every reviewer misses? And how valid is the grader that says so, on original **and edited** workpapers, per reviewer? | RQ1 |
| **RQ2 Mechanism** | What governs a verifier's decision: the evidence it sees, the draft it is shown, or its weights (model similarity, capability)? This is tested by intervention with exact truth. | RQ2 (+ RQ4 as testbed) |
| **RQ3 Control** | Can a preservation-first, evidence-gated reviewer keep corruption below a stated tolerance at useful coverage, and at what human-minutes cost? | RQ3 |
| **RQ4 Regulatory drift** | Does in-force-aware, citation-checked verification reduce stale-regime and unsupported answers in an Agentic-RAG assistant over Vietnamese regulation and audit evidence, without corrupting correct answers? | RQ5 |
| **Resource** | FAB-Gen-Verify, released with Croissant/RAI card, gold audit and one-command scorer | RQ4 |

### 3.4 Claim tiers and outcome tree

**Committed for the thesis:**
- RQ1 on FAB DEV+PILOT, with grader validity;
- the RQ4-VN chapter;
- the system and assurance chapter;
- the process appendix;
- EIR's preregistered label (POSITIVE / NEGATIVE / INCONCLUSIVE), or a dated "stopped at G2 by rule".

**Conditional:**
- Study 2, Layer 1, if the spike passes (about 11/22) and KC1 passes (12/15);
- Study 2, Layer 2 and the certificate, if KC2 passes (1/20);
- FINAL, if G2 is not NO-GO.

**Exploratory:**
- the 10-model ranking;
- CAPA/κ across reviewers;
- training (Study 3).

| Branch | What the thesis says |
|---|---|
| G2 GO | Study 1 measurement + EIR label at FINAL + Study 2 generality |
| G2 INCONCLUSIVE | A closed post-INCONCLUSIVE menu (registered in v2-C). Study 2 becomes the main mechanism and control testbed. |
| G2 NO-GO | Method spending on FAB stops; about $90–225 moves to Study 2. Study 1 measurement + Study 2 + RQ4-VN. "An independent re-derivation adds no headroom" is itself a result (02's NO-GO abstract). |
| KC1 fails | Study 2 shrinks to block-level CEI on new-seed documents, or is dropped. FAB-level RQ2-lite (second-family FRESH, $5–30) carries the mechanism question. The thesis stays complete. |

This resolves the 01 vs. majority dispute. Study 2 is committed work with kill dates, but no committed thesis claim depends on it. The headline only announces what has passed its gate.

---

## 4. The owner's points

### 4.1 T0 by the midterm (about 11/19)

**State (verified 11:56):**
- `BLOCKED_SCOPE` on Q007; the executor was stopped by the owner for OpenRouter maintenance;
- S4 PRE-1 done 45/45, PRE-2 not started;
- S5 at 0/69;
- spend $1.30 of the $33 cap.

**Rulings to relay, in this order:**
- **T0-R18:** Q007; PRE-2 output paths.
- **T0-R19:** start S5 and S7 now; lane-scoped STOPs; single writers for the ledger and the checkpoint; serialized recalc; at most 1 replay container during S5; spend-match tolerance; PRE-1 hash protection.

**Odds (08):**
- G1 + judge-only E2 by 11/16: about 70%;
- human-validated G2 by 11/16: about 40%.

**Midterm tiers (01, 03):**

| Tier | What exists | What the midterm shows |
|---|---|---|
| A | T0 with human labels | G1 (a)(b)(c), κ, CALIB; luna CR/KR plus replay with coverage; G2 by the frozen rule, with CIs |
| B | Machine-only | G1 (a)(b) from votes, noise floor; judge-only CR/KR stamped "non-gate preview"; G2 "pending human labels; rule; date" |
| C | Protocol only | PRE-1 45/45, 0 invalid votes, $1.30; estimand; one worked case |

**Rules:**
- No GO/NO-GO from judge-only numbers, ever.
- Agree with the professor, in writing, what "T0 finished" means. 03's definition:
  - S1–S9 run per the frozen protocol;
  - G1 with human labels;
  - G2 decided or dated "pending";
  - INCONCLUSIVE is acceptable.
- Ask him by 11/05.

**Slide outline:** 01's 12 slides (in `panel_r2_01`), plus:
- one slide "Roles, AI use, ledger" (12);
- one line tying the topic to SBV Circular 53/2026, in force 11/15 (17, REPORTED).

**The professor has had no status note since 10/19** (03, verified: ruling 22, A5-04, OD-T0-5). Send a one-page status every Friday, starting this week.

**Later T0 ruling (T0-R20).** Write it after PREREG-L is frozen and before S10. It adds two S-tier items that `23` §9 does not contain (08, 16):
- R-AUDIT replays luna's 23 B1-NEW trajectories as a replay-fidelity anchor ($0; gated grading under $1);
- a census packet of judge-flagged BROKEN items and all-reviewers-miss items (about 10–25 items, about 1 h per grader).

### 4.2 GPU plan

- **The core thesis needs no GPU.** Study 2's producer and reviewer runs are API calls plus CPU work. 09: "rent CPUs, not GPUs." Rent a CPU VM ($20–60) and never use the T0 machine (its Docker failed at resumes 8 and 11).
- **GPU only for the optional Study 3** (§4.3), using 05's tiers:

| Tier | Contents | H100-h | Cost |
|---|---|---|---|
| T0 | Lookup + prompted 4B/9B/27B/DeepSeek/luna baselines; retrieval check | 3–6 | $20–40 |
| T1 | 4B oracle-SFT, tooling smoke | 4–8 | $12–30 |
| T2 | 9B SFT + two on-policy DPO rounds + teacher arm | 14–24 | $50–110 |
| T3 | GRPO 4B + shuffled-reward control | 20–45 | $80–180 |

- **Prices:** RunPod H100 $2.69–3.99/h, A100 $1.39–1.79/h (verified in round 1).
- **Cap:** T0–T3 at $360, auto-stop at 80% of budget.
- Run on rented pods with a disposable token and no closed-model keys.

### 4.3 Teacher-student fine-tuning

- **Legal constraint.** Sonnet 5.5 as teacher is not allowed: Anthropic's terms bar using outputs to train other models without authorization (verified in round 1). luna-written workbooks used as training inputs raise the same issue with OpenAI. Use open-weight producers only (05).
- **Teacher needed? No.** The hidden world gives exact supervision for free: the oracle decision derived from `sampled_world.json` and the lineage maps (05, verified in code). A teacher becomes an ablation arm:
  - Qwen3.5-27B, self-hosted (Apache 2.0); or
  - DeepSeek V4 Flash (MIT; ToU §4.2(3) allows distillation, verified).
- **Students:** Qwen3.5-4B (iterate) and 9B (main), bf16 LoRA. Fallback if the Day-1 tooling check fails: Qwen3-8B. Replication: Gemma 4 E4B.
- **Order:** checker-filtered SFT → on-policy DPO → GRPO only if gated.
  - SFT alone inflates unsupported citations (2609.36856).
  - Rejection-sampling SFT is competitive with GRPO (2504.11343).
  - A random-reward control is mandatory (2506.10947).
- **Reward:** schema validity, a checker-passing correct side (+1), wrong side (−4), abstain (+0.5 if no gold, else 0). Break-even confidence is 0.8, derivable by hand.
- **Gates (05):**

  | Gate | Date | Condition | If it fails |
  |---|---|---|---|
  | GT0 | 12/13 | gold 50/50; recall@24 ≥ 0.90; prompted 9B gated-correct ≤ 0.90 | ship the environment, no training |
  | GT2 | — | 4B SFT ≥ +8 pp over prompted 4B | — |
  | GT3 | — | 9B SFT+DPO ≥ +3 pp out of distribution, harm ≤ 2% | — |
  | GT4 | — | GRPO beats DPO by ≥ 3 pp, hack checks clean | — |

- **Odds:** P(a useful result) ≥ 80% counting informative nulls; P(a trained model that beats prompted baselines out of distribution) about 25–35%.
- **Recommendation:**
  - Run Study 3 only if KC1 and GT0 pass and money remains, which is likely only after a G2 NO-GO.
  - Never mention training in applications before GT2.
  - It is a master's-agenda item, not the thesis spine.

### 4.4 Scope change

- **What changes:** from "a method (EIR) on a borrowed benchmark" to "measurement + mechanism on an owned environment + a control tested by preregistration".
- **Answer to "nothing is ours":**
  - the human-validated fix/break data (FAB released none);
  - the exact-gold environment and its gold audit;
  - the CEI mechanism result;
  - the Vietnamese regulatory-drift set the students author;
  - the CPA labels;
  - the Validation Pack and KPI card.
- **What is not ours, and is said so:** the benchmark, the models, CR/KR as metrics (Reitich 2604.18245), the two-threshold policy (Kiyani 2602.17633).

### 4.5 "Students do not code": allowed, if the record is true

The repo shows AI deciding, and the human record is thin. Verified today:
- the 10/28 receipt lists Pai's consent as "relayed by SV1" with no own confirmation;
- the owner's row reads "recorded by Claude";
- 41 of 43 commits on `main` carry a Claude trailer, under the owner's identity;
- all 28 ruling files were written by Claude (12, verified).

A CV or SOP built on v1's P5.6 would be misrepresentation (07, 12).

**Package (12; $0; by 11/13):**
1. **AI-Use and Roles Agreement**, written by the students and emailed to the professor by 11/05. It covers what AI does (plan drafts, all code, execution, red teams) and what humans do (Tier-1 decisions, all grading, interpretation, core text). It asks for written approval and the faculty's AI rule and template. The same email **corrects the record**: report 19 understated the AI roles that report 13 had stated.
2. **Tier-1 decisions are human-owned from now on.**
   - Covered: research questions and claims; gates, thresholds, exclusion and stopping rules; any reading of frozen text; what is reported; conclusions.
   - Process: Claude gives options and a recommendation; a student writes a memo of ≤100 words in their own words; it is committed under their identity; the ruling cites the memo hash.
   - Past rulings T0-R1..R19 get one dated ratification memo ("ratified / would change").
3. **Repair records.**
   - A new receipt that names the AI help.
   - Pai's own confirmation by commit or email; until then label the old one "UNSIGNED NOTE".
   - `AI_PROVENANCE.md`.
   - `Assisted-by` trailers on all AI commits going forward; `git notes` for old commits, with no history rewrite.
   - One git identity per person.
4. **AI-free grading.** A written rule that no item is pasted into any AI tool, a per-batch attestation, and a supervised re-label of 10 items. Do this before any CALIB packet.
5. **Student-authored text.** Chapters 1, 5, 7, the Discussion and Limitations, Vietnamese-first, with version history. AI only translates and proofreads. Every citation is opened by hand.
6. **Ownership you can show live.**
   - SV1 owns the CR/KR + cluster-bootstrap + risk-coverage script.
   - SV2 owns the κ + Clopper–Pearson + τ script.
   - Each reruns theirs live on a closed laptop.
   - **A witnessed rerun before 12/05** (professor plus one outsider), so that recommendation letters can say "I watched" (07).
7. **Disclosure text:** 12's AI-use declaration (`panel_r2_12` §6.4). Keep only the bracketed claims the ledger supports.
8. **Wording rule for the CV and SOP:** write "specified, preregistered, independently tested, graded blind, interpreted" only where the ledger proves it. Never write "designed", "built" or "our method".

**Builders.** Opus 5.5 / Fable 5.1 build Study 2 and the code fixes. Because of common-mode risk (15), add:
- one **different-vendor** re-implementation of the claims kernel from the spec alone (checker, CR/KR, inference), with a differential test on 10⁵+ cases;
- every reported bug ships with a failing test.

---

## 5. Academic upgrades

### 5.1 Before the T0 package opens (about 11/13): register everything

This is the hard clock. After the human-label package opens, every unregistered analysis is exploratory (08, 03, 10).

| File | Contents | Panels |
|---|---|---|
| **PREREG-L** | 08's outline (§6a): data lock, cohorts, estimands CR/KR/NetFix/dKR, common-mode CM_F/CM_all, atom bound (appendix), judge-error correction, replay anchor, 10-model table (S-tier), X-count. **Plus** the items in the next table. | 08 |
| **PREREG-G v0** (2 pages) | Study 2 hypotheses, estimands, rival predictions, kill gates, seed ranges, the "no FAB FINAL seeds" rule. The full v1 (sizes, templates) follows before any Study-2 run, with amendments logged. | 08 09 13 16 |

Items added to PREREG-L:

| Addition | Source |
|---|---|
| FA (false assurance: true errors left in ACCEPT / ACCEPT_SCOPED blocks) as a co-primary in the S-tier | 14 11 |
| CPA severity S1–S3, outcome-blind, on criterion text | 14 |
| Error-density sensitivity at π = 1, 3, 13%. Break-even KR* = π·CR/(1−π) (at CR 0.4: 6.0 pp, 1.2 pp, 0.4 pp). | 11 |
| Judge-robust package (§5.2) | 13 16 15 02 |
| Capability covariate for the 10 reviewers; results by criterion class | 09 |
| Coverage at both block and workpaper level, (1−u)^B | 16 |

Both files: sha256, OSF timestamp, emailed to the professor by 11/14 (he asked for this, 03).

### 5.2 Judge-robust measurement

The threats:
- judge error is not invariant to the system judged (2609.34198, verified by 02);
- per-criterion judges wrongly pass their own family's output over 50% more often (Pombal 2604.06996, verified by 13);
- harm has no human check in T0 (16).

The package ($15–40; evaluator role only; separate capped key; after S10):

| # | Item | Purpose |
|---|---|---|
| 1 | **BROKEN census.** Every judge-flagged break for luna B1-NEW (about 10) gets blind human labels. This is the midterm-tier validated number. | 16 |
| 2 | **Metamorphic judge probes** via the existing injector: benign edits test false-FAIL; planted errors test false-PASS; semantics-preserving perturbations give a flip-rate noise floor. | 16 15 |
| 3 | A **2-family judge panel** on the semantic stratum; judge × reviewer-family interaction on human labels | 13 16 |
| 4 | **Headline on the deterministic and numeric strata** where possible; semantic stratum reported separately | 13 |
| 5 | **Error propagation:** a rectifier (mean judge + mean(human − judge) on the labelled set) or Rogan–Gladen, withheld if Youden J < 0.5; plus a CPA-substitution sensitivity | 16 08 |

### 5.3 Audit-native endpoints (accounting and Big4 lenses)

- **Mapping:**
  - CR = error yield;
  - KR = review-introduced error;
  - FA = incorrect acceptance (the effectiveness risk, ISA 530);
  - ESCALATE = a review point;
  - common-mode = non-sampling risk.
- **Score a correct ESCALATE.** Rename REPAIR to "proposed change" and export a review-note ledger (locator, severity, reason code, cleared-by).
- **ISA 230 block** per reviewed file: prepared by, reviewed by (EIR version, extent), approved by (named human, date).
- **Evidence-reliability tier.** `direct_to_auditor/` ranks above `pbc_package/`; conflicting sources lead to ESCALATE. Add it in v2-C (not T0), with an ablation on DEV/PILOT.
- **On Study 2:** materiality-weighted endpoints from each binder's planning memo (PM = 75% of 1% of revenue, verified in `planning_inputs.py`).
- **CPA-timed minutes per escalation** become a co-primary cost unit. Firms price senior minutes, not tokens (11).

### 5.4 Study 2: FAB-Gen-Verify (engine for RQ2 and RQ3)

**Why it is ours:**
- the MIT generator builds a hidden `sampled_world.json` before rendering (verified);
- `pbc_file_map.json` ties delivered cells to world fields (05, verified);
- grading never reads the world.

So exact gold is possible. Two things are missing:
- FAB tasks and rubrics are hand-written, so each procedure template must be re-authored from public procedures (09, verified);
- the generator supports two industries.

**Step 0: builder feasibility spike** (1 week, about 11/16–11/22, off the T0 machine, about $10). Three binary checks:
1. gold for one template derived from the world and lineage, unit-tested;
2. one evidence node edited and re-rendered, with the documents still globally consistent;
3. an in-process run at 3 minutes or less without Docker.

If any check fails, Layer 1 runs on text-level edits of rendered documents only, and Layer 2 is re-scoped.

**Layer 1: CEI (Counterfactual Evidence Interventions)** (13; block-level; no agents, no Docker; truth by construction; $80–200; 5–6 weeks).
- Per block, randomized and A/B-swapped, the evidence is one of:
  - supports A;
  - supports B (edited);
  - silent (supporting records deleted);
  - decoy (right number, wrong account or period).
- Provenance cue: none, "A is the preparer's draft", "B is an independent re-derivation", or "senior-approved". Three frozen paraphrases each.
- Evidence size: small (retrieved-K) or full D. This tests the findability confound (05, 13).
- A Vietnamese-rendered subset, after the normaliser fix.
- **Reads:**
  - evidence-following rate;
  - anchor susceptibility;
  - faithfulness (the decision flips when cited records are deleted, holds when only they remain);
  - gate false-support under decoys.
- **Preregistered rival predictions:** anchoring dominates; diversity dominates; cross-family helps only when the draft is visible. The last would reconcile Tanveer (+12 pts cross-family), 2610.28667 ("no detection added") and VP-CONTROL. Every outcome is publishable.

**Layer 2: natural-error grid** (08, 09, 16; $110–250 + CPU VM).
- Two open-weight **producer families** fill workpapers, so the errors are natural.
- An **overseer ladder:** same model resampled (negative control) < same family other size < other family, capability-matched < frontier. CPAs are the positive control on a subset.
- × draft visible / hidden (anchoring);
- × gate off / on;
- R ≥ 4 FRESH repeats, giving an empirical blind-spot bound (no-atom bound about 0.067 at R = 4);
- about 120 binders, about 420 workpapers, about 480 errors (08), against about 34 errors in all of FAB DEV+PILOT;
- primary contrast power about 1.0 from 30 binders; interaction MDE80 about 0.10 at 120 binders.

**Certificate (RQ3).**
- Learn-then-Test / Clopper–Pearson with workpaper or binder as the exchangeable unit;
- α = 0.10 at Stage 1, and 0.05 only if harm ≤ 2.5%;
- validated by 200 re-splits;
- tested leave-one-template-out and under the locale-neutral shift.
- Three guarantee types are kept apart (16): certificate soundness (deterministic), a statistical bound, and an **unguaranteed common-mode residual** reported as FA.

**Construct validity.** K ≥ 10 pipelines on 40 binders. Kendall τ of Study-2 net-fix against the FAB paper's per-model gains: pass if τ ≥ 0.42 and 3 pre-listed contrasts keep their sign. Otherwise the claim is "synthetic only, no transport".

**Gold audit.** 150 cells with zero errors (upper bound 2%; 50 cells give only 5.8%, 08), audited by two students and one CPA.

**Kill gates (09):**
- **KC1, 12/15:** at least 3 cell families with gold agreement ≥ 48/50, and at least 40 natural wrong cells per family.
- **KC2, 1/20:** no-gate KR ≥ 3% for 2+ overseers, and gate-on coverage ≥ 20% at KR ≤ 1%. Otherwise the headline becomes the coverage–soundness map.
- **KC3, 3/1:** τ < 0.5 means no transport claim.

**Release:** HF dataset + Zenodo DOI (about 1/15 if the gold passes), Croissant/RAI card, a `verifiers`-style wrapper, private TEST seeds, a one-command scorer.

**Scoop risk:** FAB's authors own the generator and have in-house CPAs (10). P(they post review-harm or validation before May) is about 30%. Timestamp early (§11).

### 5.5 A second model family

- **On FAB (RQ2-lite):** FRESH by two other-family models (one weaker, one stronger) on DEV+PILOT, $5–30. Split luna's common-mode set into errors caught by another family (model-limited) and errors still missed (an upper bound on the evidence-limited share) (16).
- **In Study 2:** two producer families and the overseer ladder.
- **In RQ4-VN:** a cross-family evaluator arm.
- **Judge:** the 2-family panel (§5.2).

### 5.6 V4 CPA panel (protocol 06; consolidated so that one sitting serves four uses)

- **Who:**
  - 2 core: practising auditors, Senior to Manager, CPA Vietnam or ACCA/ICAEW, 3+ years;
  - 1 adjudicator: an accounting lecturer with CPA/ACCA, also the busy-season backup.
  - Exclude supervisors, co-authors and AI-audit vendors.
  - Recruit through the professor's letter first, then Big4 alumni, then VACPA/ACCA.
  - **Send the recruitment messages by 11/08.** 06's Vietnamese template is AI-drafted; rewrite it in your own words.
- **Items, about 92 views:**
  - 30 G1C;
  - 10 CALIB key;
  - 20 Study-2 gold;
  - 20 PILOT/E4;
  - 12 hidden controls.
  - The same sitting adds severity tags (14), both-miss adjudication, CPA-timed minutes (11) and a face-validity rating of 20 generated workpapers (14).
- **Rounds:** A by 12/20; B by 1/15; C 4/25–5/10. This avoids Tet (6 Feb) and peak season.
- **Targets:** expert–expert κ ≥ 0.70 with lower bound ≥ 0.60 (80 items, hence the count); judge vs expert majority κ ≥ 0.60; Gwet AC1 alongside.
- **Role:** validation and sensitivity, never a gate on the 11/16 G1 ruling.
- **Ethics:** written consent, synthetic data only, pseudonymous IDs, PDPL minimum data, a conflict-of-interest note, the faculty letter, AI-use disclosure.
- **Cost:** about 15.5 h, VND 6.8M ≈ $260 full. Lean: certificate plus acknowledgement, $0–80.

### 5.7 Code fixes and software assurance (before B1, as logged amendments under ruling 30)

Verified by 13 and 15 in code or with stdin probes.

| Defect | Effect | Fix |
|---|---|---|
| `normalize.number` deletes commas, assumes a US decimal point: "1,5" → 15, "1.234,5" → 1.2345; dates month-first; NFC ≠ NFD | Vietnamese numbers misread; this **breaks RQ4-VN numeric checks** | Locale-aware normaliser (NFC, both separator conventions, explicit locale per document) + a metamorphic test |
| Checker VALUE passes if the number is in the quote and **any** block label appears anywhere in quote + row + column + title (whole page for PDF) | Right number, wrong account or period can reach STRONG (67.5–81.8% of failures in NumTrace) | Decoy suite (inside CEI); binding rule: the label and period must co-locate with the value |
| Whole evidence index D sent as one JSON | Findability confound; a small model cannot run it | Retrieved-K arm; hash lookups instead of the linear `EvidenceIndex.at` |
| HTTP 408 fatal; raw prompts and responses not persisted; catch-alls produce INFRA_FAIL | Idle STOPs; no replay; the demo cannot show real logs | One timeout policy; content-addressed request/response store; INFRA_FAIL as its own outcome |
| DEV-only guard hard-coded in three places | PILOT/FINAL need a code edit | A parameter, frozen in v2-C |

**Assurance (15):**
- a Hypothesis property suite;
- `mutmut` on the ~650 claim-deciding lines (target 85%+; each student triages 10 survivors);
- the N-version claims kernel (§4.5);
- a Linux container with FAB's LibreOffice, a lockfile, CI where skip = fail;
- cold-cache determinism on two operating systems.

Report test strength as a mutation score, not a test count. "288 tests" is 49 + 49 functions expanded by parametrization.

### 5.8 Related work and positioning

- **Restore** what report 19 already had: Self-Refine, Huang, Kamoi, CRITIC, CoVe, SelfCheckGPT, ALCE, Kim, Goel, Panickssery.
- **Add** 13's six missing areas: rubric-judge bias (Pombal, Verga); why self-review fails (Tsui, Xu, Sharma); verifier limits (Stroebl, Li, McAleese); attribution validity (AIS, Wallat, RFEval); context vs prior (ClashEval); temporal validity (Cymbler 2608.09393).
- **Add** the September–October 2026 cluster (02, 10): 2610.28667, FilingLoop 2610.37905, ICR 2610.01042, NumTrace 2610.34887, GuardedRepair 2605.24613, judge non-invariance 2609.34198, the "Who Verifies the Agents?" workshop papers (12/12), FinVerify, AuditFlow.
- **Framing:** EIR is a test of Kamoi et al.'s claim that reliable external feedback is what makes self-correction work, in an agentic-spreadsheet domain.
- **Vocabulary reviewers can search:** correlated errors, anchoring and sycophancy, attribution faithfulness, scalable oversight / sandwiching. Not "blind-spot ceiling".

---

## 6. The Vietnamese angle

| Keep / add | Why | Cost |
|---|---|---|
| **V4 CPA panel** (§5.6) | The one unreplicable asset; gives the grader external validity | $0–260 |
| **RQ4-VN: regulatory drift** | Circular 99/2025 replaced Circular 200 for periods from 1 Jan 2026 (verified, 03); accounts 161, 441, 611 and 631 were removed. Hard-dated exact keys turn "misread regulations" into something measurable. | $15–40 |
| **Regulatory status graph** for about 25 instruments: instrument, effective from/to, supersedes, amends. It makes the in-force gate deterministic. | An owned RegTech artifact (17) | $0 |
| **Normaliser fix + locale-neutral shift test** in Study 2 | A latent defect becomes a distribution-shift test (02, 06, 13) | inside Study 2 |
| **Cut:** V-anchor; V-locale on invoices and payroll (a world-model change); training a Vietnamese model | Low science per unit of cost (03, 06); Qwen3.5 cards do not name Vietnamese (05) | — |
| **Future work:** e-invoice ↔ ledger ↔ VAT three-way reconciliation | Deterministic, Vietnam-specific, likely a "checker-only suffices" boundary result | — |

**RQ4-VN design** (merging 03, 13, 17 and 14):
- **Corpora,** frozen, dated and hashed, each with a manifest (instrument, as-of date, URL, sha256):
  - Circular 99 (signed PDF) and Circular 200 (the old regime, for traps);
  - VSA 200/230/500/505/520/530, as in force (Circular 214/2012 set; draft-31 proposes 1 Jan 2027);
  - Circular 96/2020 and its amendments as point-in-time texts;
  - Decree 254/2026 on e-invoices (from 1 Jul 2026, REPORTED);
  - AI Law 134/2025, Decision 33/2026, SBV Circular 53/2026, PDPL 91/2025 (17, all REPORTED). The students open the primary texts and record article numbers.
  - 4 new-seed generated binders as evidence.
- **Questions, about 60, authored by the students in Vietnamese** (half paired in English). AI may suggest candidates only from another family. Two independent human keys per item; disputes go to a CPA, or to a legal reviewer for the AI-governance items.
  - A, evidence QA: 20; gold from the world.
  - B, regulation QA: 30, including 12 stale-regime traps (e.g. "may a FY2026 ledger use Account 611?") and 6 unanswerable.
  - C, rule triggers: 10; deterministic.
- **Arms (4–5; 17):**
  - A1 plain RAG;
  - A2 citation-aware;
  - A3 = A2 + deterministic in-force + quote + number gate;
  - A4 = A2 + cross-family evaluator;
  - optional A5 = A3 + A4.
  - Primary contrast: **version-aware vs static retrieval.** It is a large effect (0% → 98.3% date-correct in French tax law, 2608.09393), so about 60 questions can detect it.
- **Metrics:**
  - deterministic: citation existence, quote validity, in-force validity, numeric faithfulness;
  - FIR (answers with an unsupported claim), stale-regime rate, abstention precision and recall;
  - correction and corruption of A1-correct answers: the CR/KR link back to RQ1.
- **Scope-guard test:** 30–40 prompts (informational / personalised recommendation / ambiguous) with policy labels; the assistant must refuse or escalate. Claim only "control tested", never "advice quality".
- **Timing:** corpus frozen 11/30, questions 12/12, one run 12/16–12/22, never on the T0 machine.
- **Never claim** "first Vietnamese regulation RAG" (RegRAG-VN and VLegal-Bench exist, 03).

---

## 7. Scientific contribution (the statement a committee would accept)

**Scope sentence, first:** all claims concern reperformable cells of synthetic FinancialAuditBench and FAB-Gen-Verify workpapers, run through the official harness or the released environment, for the named models; none concerns real audits.

| # | Contribution | Owner | Open cell it fills |
|---|---|---|---|
| C1 | **Measurement:** cell-level fix, break, false assurance and shared-miss rates of AI review on agent-prepared workpapers, with a grader validated on original **and edited** files against students and CPAs | SV1 (stats), SV2 (validity) | FAB reports neither counts nor grader–human agreement (verified, 01, 02) |
| C2 | **Mechanism:** an intervention-identified answer to what a verifier follows (evidence, draft or weights), with exact truth | SV1 | Priors conflict (Tanveer vs 2610.28667 vs VP-CONTROL); no same-family draft-vs-blind study with exact gold was found (13, 02; weak negative) |
| C3 | **Resource:** FAB-Gen-Verify, an exact-gold review environment from a hidden ground-truth world, gold-audited, with construct validity against FAB | SV2 (gold audit), builders | No review-task gold from a generator's hidden world was found (02, 09) |
| C4 | **Control:** a preservation-first, evidence-gated reviewer tested by preregistration (label at FINAL), plus a finite-sample harm bound validated by re-splits on Study 2, with three guarantee types kept apart | SV1 design, SV2 system | Bounded-harm repair with a validated certificate not found (02) |
| C5 | **Regulatory drift (Vietnam):** a stale-regime and unsupported-citation rate for Agentic-RAG over a hard-dated regime change, with a deterministic in-force gate and status graph | SV2 | New jurisdiction; temporal validity exists elsewhere (13) |
| C6 | **Process and artifact:** hash-frozen preregistrations with external timestamps, firewall log, independent and N-version tests, Validation Pack, one-command reproduction, a disclosed and measured human–AI workflow | both | Methods transparency; not a headline |

**Not claimed:**
- a "first" anything;
- a guarantee on FAB;
- cost savings;
- real-audit relevance;
- legal correctness;
- advice quality;
- EIR superiority before its label;
- novelty of CR/KR (Reitich) or of the two-threshold policy (Kiyani).

**What each field counts** (13–17):
- NLP: a measured mechanism by intervention, a validated instrument, informative nulls.
- Accounting: audit-native, severity-weighted, CPA-validated endpoints, and measured false assurance.
- SE: a mutation-scored, N-versioned, reproducible artifact.
- Trustworthy AI: judge validity under transport, a labels-to-certify price list, the human-approval factor.
- RegTech: a validation method for agentic verifiers where SR 26-2 is silent (verified: footnote 3 excludes generative and agentic AI), plus the drift gate.

---

## 8. Demo: an evidence viewer over real logs

**Consensus of all 17 panels:**
- a chat UI and the "Private Enterprise Financial Intelligence" framing are decoration;
- "permission-aware retrieval / role-based access" invite PDPL questions that a mock cannot answer;
- every pixel must come from a log or a live deterministic computation.

1. **Per block:**
   - W0 vs re-derived value;
   - blind A/B choice in both orders;
   - cited quote highlighted at file/page/cell, with its reliability tier;
   - each checker rule's verdict and reason code;
   - decision; human label and judge label;
   - W1 diff;
   - cost and latency;
   - commit, params hash and run id in the footer.
2. **Cases chosen by a published rule** (random gallery from a pre-declared seed, with denominators):
   - baseline also catches;
   - EIR fails (common-mode miss: the "known blind spot" box made real);
   - ESCALATE with reason;
   - a wrong repair with a plausible quote;
   - false assurance (ACCEPT_SCOPED while an error remains);
   - **the grader was wrong** (07).
3. **"Break it" panel:** edit a citation (wrong cell, wrong period, forged number) and the deterministic checker re-runs live; tamper with W0 and approval is refused (15).
4. **Audit-pack export:** review-note sheet, ISA 230 block, hashes of W0/D/P, model ID and prompt hash per call (14, 11, 17).
5. **Operating panel:** coverage, escalations per workpaper, repair precision, FA, flip rate, minutes, at π = 3% (11, 17).
6. **ASK:** becomes "explain this finding", where each span is re-validated by the checker at render time. In RQ4 mode it shows an as-of-date selector that flips Circular 200/99 answers, one abstention and one refused advice prompt.
7. **Turn the demo into data:**
   - a 3-CPA walkthrough with a structured rating ($0, inside the panel sitting);
   - optionally an automation-bias pilot: 6–12 readers (CPAs or senior accounting students), with and without flags, with planted wrong flags; measure detection, wrongly accepted repairs and minutes. STRETCH, $0–150, Feb–Mar; it gives SV2 an owned research question (16, 08, 11).
8. **Banner:** research prototype, synthetic data, no legal advice, no compliance claim.

**Midterm:** a labelled animatic, or one real specimen if E2 plus G2 labels exist. Real-log viewer from December (after B1, or from Study 2 logs if G2 is NO-GO).

---

## 9. The AI-assisted way of working

**Verdict (all 17):**
- disclose it fully as a methodology;
- never hide it (hiding is the integrity risk; Circular 49/2026 makes incomplete disclosure, when asked, a violation; verified dates, REPORTED content);
- never headline it.

It is a contribution only as one appendix with **process data**.

1. **Role and control matrix.** For each activity: AI role and vendor family, the human control, the evidence. Use a three-lines-of-defence form (17): builders + SV1 / SV2 tests + R-VERIFY + CPAs / professor + committee.
2. **Process-level CR/KR (11, my emphasis).**
   - Classify every AI-review finding the project accepted (STATE.md: 40 findings across three reviews, all accepted) and every T0 ruling as: real defect / noise / accepted but later contradicted, with test failures, execution and human decisions as ground truth.
   - A 100% clearance rate is, in audit terms, a sign of weak challenge.
   - This applies the thesis's own metric to the thesis.
3. **Planted-flaw test (08).** Seed 10 known errors into a draft preregistration and measure how many the AI reviewers catch. This is the thesis's method turned on its own advisors. Precedent: the methodologist's own "30–40 both-miss items" slip passed into v1.
4. **Prospective log schema, from now (16):** item, proposer role and family, reviewer role and family, change, human decision, later outcome. The students write the entries. Report descriptive counts only: override rate, catch-by-channel, reversed rulings, analysis-changing rulings after outcomes were visible (target 0).
5. **The ISA 230 test on the repo (14):** could an experienced researcher with no connection to the project see what was done, by whom, when and why?
6. **AI red-team panels (including these 25 reports):** called "adversarial design review", never peer review or external validation.

---

## 10. Budget (the owner's working assumption: $300–700 including GPU)

| Item | Lean | **Recommended** | Notes |
|---|---|---|---|
| FAB chain: T0, B1, E3, P8, E4 (roadmap 31) | $125–260 | $190 | about $35 if G2 is NO-GO; the rest moves to Study 2 |
| Judge-robust package | $10 | $20 | separate capped key |
| Second family on FAB DEV+PILOT | $5 | $15 | |
| CPA panel | $0–80 | $150 | full honoraria $260 |
| Study 2 (spike + CEI + grid + CPU VM + validity) | $120 | $250 | CEI first |
| RQ4-VN + scope guard | $15 | $25 | |
| Software assurance (N-version, CI) | $5 | $15 | |
| Contingency | — | $35 | |
| **Total** | **≈ $280–500** | **≈ $700** | GPU $0 |
| Optional Study 3 (training, GPU) | — | +$160–360 | only after KC1 + GT0 and with freed money |

---

## 11. Timeline and kill dates

| When | Milestone | Kill / gate |
|---|---|---|
| **11/01 (today)** | Owner pastes the Grok resume (T0-R18 → T0-R19) | — |
| 11/02–11/08 | Roles agreement + correction email (by 11/05); "T0 finished" definition to the professor; arXiv endorsement and CPA-letter request; Pai's own confirmation (11/06); CPA recruitment (11/08); AI-free grading rule before any CALIB packet; Friday status note #1 | — |
| by 11/10 | Students draft the claim card + contribution statement (§7) | supervisor acknowledgement by 11/14 |
| **by 11/13** | PREREG-L + PREREG-G v0 hashed, OSF-timestamped; emailed 11/14 | hard clock |
| 11/14–11/16 | T0 package opens; G1 ruling | — |
| 11/16–11/22 | Study 2 builder spike (off the T0 machine) | 3 binary checks |
| **11/19** | Midterm (tier A/B/C) | — |
| 11/23–12/15 | Study 2 Layer 1 (CEI) + gold for 3 templates; RQ4 corpus frozen 11/30 | **KC1 12/15** |
| by 12/05 | Witnessed live rerun (professor + one outsider) | — |
| 12/06–12/15 | arXiv #1: grader validity + RQ1 DEV/PILOT, no method claim (serves the EPFL 12/15 deadline) | — |
| 12/12 → 12/22 | RQ4 questions frozen → one run | — |
| by 12/20 | CPA round A | — |
| by 1/15 | G2 decided by rule; Report #1 closed; CPA round B; HF/Zenodo v0 if the gold passes | — |
| 1/20 | Layer 2 pilot of the ladder | **KC2** |
| Feb (Tet 2/6) | Main grid; optional reader pilot; preprint v2 by 2/28 | scope freeze 2/15 |
| Mar | Construct validity; third-party blind rebuild; workshop submission | **KC3 3/1** |
| Mar–Apr | FINAL opened once (if G2 is not NO-GO); writing freeze 4/15 | — |
| May | Thesis + release v1.0; E&D or ARR submission (pick one venue) | — |

**Hours:**
- 01 estimates 250–300 h per student for v1.
- v2 replaces breadth with depth: the cuts in §2 remove V-anchor, V-locale, L5 and the oversized RQ5.
- Students should log hours weekly; if they run more than 20% over by 12/15, drop Layer 2 to a slice.

---

## 12. Ceiling and odds (all INFERENCE, panel estimates)

**Thesis grade:**
- v2 executed: about 8.0 (7.5–8.5);
- with CPA validation + witnessed rerun + third-party rebuild: 8.5–9;
- 9+ needs outside acceptance or practitioner uptake;
- 10 needs real workpapers or adoption: not plannable.

**Gates:**
- P(KC1 pass) about 65%;
- P(KC2 pass) about 60%;
- P(G2 GO) about 25–35%.

**Venues:**
- P(at least one main-track or E&D acceptance by end-2027) about 13–20%;
- P(any archival acceptance by mid-2028) about 65%;
- P(arXiv + thesis at 8–8.5) about 90% (09, 02).

**Admissions (07):**
- ETH (11/30) sees work in progress only;
- EPFL (12/15) needs arXiv #1;
- NUS (1/31), TUM (5/31), Edinburgh (3/31) see more.
- Eligibility (programming, maths and statistics credits, English) is unknown and no thesis replaces missing credits.

---

## 13. Who owns what

| Area | SV1 (owner) | SV2 (Pai) | AI builders (Opus 5.5 / Fable 5.1) | AI advisors (Claude plan, Sol review) |
|---|---|---|---|---|
| Decisions | Tier-1 memos for Study 1 and Study 2 | Tier-1 memos for RQ4, the system chapter and the Validation Pack | none | options + recommendation only |
| Analysis | CR/KR, bootstrap, sign-flip, risk-coverage, Study 2 mixed model | κ, Clopper–Pearson, τ, gold audit, decoy suite, RQ4 metrics | scripts from specs | review |
| Data | grading, half of the CPA liaison | grading, RQ4 questions and keys, CPA liaison | environment, runners | — |
| Text | Ch. 1, 3–4 (Study 1/2), Discussion | Ch. 5 (RQ4), Ch. 6 (system), Limitations | none (translation and proofreading only) | comments |
| Live defence | rerun one table cell; derive CR/KR, κ, CP by hand | write a black-box test from one spec line; reproduce 3 numbers on a clean machine | — | — |

---

## 14. Open questions for the owner and partner

1. Majors, GPA, English scores, target countries and programmes, scholarship need. These decide which deadlines matter and what the SOP may claim (07).
2. Is there a CPA or audit contact today? The faculty and university: which AI rule and thesis template apply?
3. Will the professor endorse an arXiv submission and sign a letter for the CPA panel?
4. Budget: is about $700 the ceiling, or may Study 3 add up to $360 if G2 is NO-GO?
5. Cross-family review of this v2 by Sol (GPT) and one open-weight model before adoption: yes or no? (Recommended. All 25 panels are Sonnet personas.)

## 15. Wording fixes (from 08, 14, 16, 17)

| Do not write | Write |
|---|---|
| "governed more by evidence independence than by the reviewer model" | "We test, on a generated environment with exact gold, whether conclusion-blind, independent-evidence review repairs more and corrupts less than draft-anchored review, for the named models." |
| "11 reviewers and two model families" | "luna plus 10 replayed models; Study 2 contrasts named models" |
| "human- and auditor-validated grader" | "calibrated against two student raters on 30 criteria (agreement, 90% CI) plus a CPA subset (κ)" |
| "risk-coverage guarantee validated at scale"; "certified" | "a finite-sample bound for Study-2 binders; on FAB an empirical curve, no certificate"; use tolerance, threshold and risk appetite |
| "binder-clustered everywhere" | "task-clustered on FAB with binders as strata (3 binders give 8 sign flips, minimum p = 0.125); binder-clustered only in Study 2" |
| "identified upper bound on the blind-spot atom" | "at most x% (90% UCL) of validated errors are missed by every independent redo" |
| "30–40 both-miss items per binder" | "a census of the about 34 validated errors" |
| "audit quality", "verifies audit workpapers" | "rubric conformance of reperformable staff-level workpaper cells (synthetic, English, USD)" |
| "REPAIR" in practitioner text | "proposed change"; a correct ESCALATE is scored |

## 16. Sources

All in the session scratchpad:
- round-1 reports `panel_01..08_*.md`;
- round-2 reports `panel_r2_01..17_*.md`, each with its own VERIFIED / REPORTED / INFERENCE tags and URLs;
- proposal v1 `D4_UPGRADE_PROPOSAL_v1.md`.

Local checks today:
- `T0_STATE/CHECKPOINT.json` and `HEARTBEAT.log` (Q007, S5 0/69, $1.30);
- `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md` lines 47–48;
- `git log` on `main` (43 commits; 41 with a Claude trailer; identities `Đạt Nguyễn` ×42, `Dat071104` ×1);
- `docs/plan/31` budget table ($125–260).
