# Panel 02 (Senior Area Chair, ACL/EMNLP/NeurIPS) - D4 review, 2026-11-01

Labels: VERIFIED = primary page or local file read; REPORTED = aggregator or secondary summary; INFERENCE = my estimate.

## 1. Verdict
As written, D4 is a carefully preregistered but thin study: one backbone family, one benchmark, 22 FINAL tasks from only 3 binders, a method assembled from known parts, and the two method authors as the only human graders. It is a defensible master's thesis and a workshop or Findings-level paper at best; a top-tier paper only exists if it is reframed as an empirical measurement paper (who fixes and who breaks agent-made workpapers, and why evidence independence decides), with a second model family, a power-fixing environment (L4) and external expert validation.

## 2. Novelty map (searched 2026-11-01)
| Paper | What it does / how D4 differs | Threat |
|---|---|---|
| Reitich 2604.18245 (VERIFIED) | Correction and corruption rates; GSM8K, MBPP | HIGH for framing: CR/KR is no longer a contribution, only the domain is |
| Tanveer 2609.04270 (VERIFIED) | Execute-review-revise, 100 olympiad problems; cross-family reviewer +12 pts with zero damage; self-review falsely rejects 35%; low damage was "revision inertia" | HIGH: a cross-family reviewer is a cheap rival to EIR and must be a baseline; also forces D4 to log whether edits were applied |
| DELEGATE-52, 2604.15597 (REPORTED, IBM write-up) | Round-trip document corruption, 19 LLMs, 52 domains incl. ledgers | MEDIUM |
| VP-CONTROL 2609.10969 (VERIFIED) | Evidence source effect 40.9 pts vs model diversity 11.3; synthetic; FinQA check did not reproduce | HIGH conceptually; L3 on real artifacts is the differentiator |
| Han 2607.13918 (VERIFIED) | Blind-spot ceiling theory; synthetic only; two verdicts identify rho | MEDIUM: supplies the estimator D4 could use empirically |
| Arslan 2609.07680 (VERIFIED) | Audit layers relay conclusions; removing the conclusion field +41.2 pts | MEDIUM-HIGH: pre-empts "hide W0" as novel, supports it as design |
| Li, HCOMP 2026, "From Answers to Audit Opinions" (VERIFIED abstract) | Audit certificates, blind re-audits, expert adjudication of agent financial artifacts | MEDIUM: closest framing; has no repair policy or fix/break |
| AuditFlow 2606.03031 (VERIFIED) | Checker-only 86.7 vs agents 87.7 | HIGH as baseline: deterministic checks do most of the work |
| Verification Mirage 2605.10850 (VERIFIED) | Verifier errors and agreement bias rise when generator is wrong (medical VQA) | MEDIUM for RQ1b |
| CRC: 2607.24343, 2606.29054, 2604.09155 (REPORTED) | Revert-or-abstain per tool-call field; certification impossible when base risk exceeds alpha | MEDIUM for L2; no repair-specific CRC paper found (INFERENCE from negative search) |
| Era by Eon 2609.09853 (VERIFIED abstract) | Generated estate with exact ground truth; no audit tasks | MEDIUM for L4 as precedent, LOW as overlap |
| FAB 2609.32835 (VERIFIED) | Review tasks are agent-output based; no grader-human study; generator MIT | Scoop risk for L4: its authors own the hidden world |

No paper found on distilled financial verifiers with checker rewards (INFERENCE; generic verifier-reward GRPO work is crowded).

## 3. Top weaknesses, ranked
1. MAJOR: single family plus same-family judge (`gpt-5.6-luna` grades `gpt-6-luna`). A reviewer will say the result is an OpenAI artifact or self-preference. 22 tasks, 3 FINAL binders, cluster-correlated; all synthetic.
2. MAJOR: graders are the method's authors, non-auditors. G1 PASS (24/30, CP bound 0.70) validates agreement with students, not with auditors.
3. MAJOR: baseline set misses a cross-family reviewer, k-sample vote at matched compute, and a strong checker-only arm. H1 (vs official review, not cost-matched) is a low bar and cannot be a headline.
4. MAJOR: E1b headline ("11 reviewers fix X, break Y") rests on replay-reconstructed workbooks, different LibreOffice, a 50% fidelity cut, DEV+PILOT only. Honest, but reviewers will call it non-reproducible.
5. MAJOR: power. With Ĥ_CR >= 0.05 and n = 22, INCONCLUSIVE at E4 is a plausible branch (INFERENCE).
6. MINOR: operations fragility (15 resumes, executor swap, 6 STOP questions) is fine for a thesis but needs released logs for reproducibility claims.

## 4. Acceptance analysis (probabilities are INFERENCE, rough)
| Package | ACL/EMNLP main | Findings | NeurIPS E&D | Workshop |
|---|---|---|---|---|
| As written, H2 positive | 5% | 20% | 10% | 55% |
| As written, G2 NO-GO (RQ1 + grader) | 2% | 20% | 20% | 50% |
| L1+L2(+L3) | 12-15% | 35% | 25% | 65% |
| L4+L5 alone | 3% | 15% | 25% | 45% |
| L1+L3+L4+external experts (best) | 20% | 45% | 40-45% | 75% |
| Vietnamese angle added | +0-3 pts | | | helps low-resource/regional venues only |

Single sentence that would survive review: "On agent-produced audit workpapers, whether review repairs or corrupts work is governed by the independence of the evidence the reviewer uses, not by the reviewer model, measured across 11 reviewers and two model families with a human-validated grader." If G2 is NO-GO: "Reviewers recover only the fraction of errors that are not common-mode with the generator; we give the first empirical estimate on real agent artifacts."

Mandatory for main-track accept: at least 2 backbone families (one open-weight) plus judge diversity; a second evaluation set (L4 auto-gold or an external spreadsheet benchmark); binder-clustered inference; baselines official review, cross-family reviewer, k-vote at matched cost, checker-only (AuditFlow-style); at least one external expert on a blind subset with kappa; ablations (gate off, blind off); cost accounting.

D&B (NeurIPS renamed it Evaluations & Datasets for 2026, explicitly welcomes negative results and evaluation-validity work; VERIFIED): yes, an L4+L1 paper is stronger there than EIR is in main track, but only if auto-gold scores are shown to rank reviewers like the FAB rubric (construct validity), with Croissant/RAI metadata and hosting. L4 alone is "engineering with synthetic realism risk".

## 5. Upgrades, ranked by impact x feasibility (all inside draft §4)
1. **Second family as first-class factor (L3 promoted).** Cross-family reviewer baseline plus cross-family backbone on PILOT/FINAL; judge-2 earlier. +$20-50 (draft estimate). Goes into v2-C, which is unfrozen; PREREG 23 untouched.
2. **External expert labels (V4 re-scoped).** 2-3 CPAs or accounting lecturers label a blind subset (G1C 30 + about 40 E4 items); report kappa against SV1/SV2. $0, about 1 week of their time; they see only item packets, no rubric.
3. **Make L1 the lead contribution.** Cite 2604.18245 and 2609.04270 as formalism, add "edit applied vs ignored" diagnostic, preregister in v2-C. $0.
4. **L4 restricted.** 3-4 numeric procedure templates, new seeds only (never FINAL binders), exact gold from `sampled_world.json`, validate against FAB rankings. 4-6 builder-weeks, about $30-80 API (INFERENCE). Starts now, robust to NO-GO.
5. **L2 only after L4**, with block-level labels, binder-clustered calibration (LTT/CRC); report coverage-risk curve and state when the bound is vacuous (2606.29054). Without L4 it is decoration on 22 tasks.
6. **Release package** (prereg, hashes, logs, Croissant) as part of the E&D submission.

## 6. Cut or demote
- L5 as a thesis deliverable (in-distribution generator inflates results; only future work or a one-run appendix). V2 and V3. The "Sonnet teacher": Anthropic Commercial Terms D.4 bars using the Services "to train competing AI models" (VERIFIED quote); use an open-weight teacher with a licence check.
- H1 as headline. ASK-shell scope beyond what Chapter 6 needs.

## 7. Answers to draft §5
- **Q1:** The worry is half right. External model and public benchmark are normal in eval papers; what a committee finds unimpressive is a method that is an assembly, one backbone, n = 22, student graders, and a plausible null. What impresses: a clean question, rigor, a validated grader, a released artifact, and an honest negative result.
- **Q2:** Keep L1, L3 (promoted), L4 (restricted), L2 after L4; cut L5. Missing: cross-family reviewer baseline, external experts, second evaluation set.
- **Q3 (partial lens):** E2 has not started and S1-S4 took 3 days; G2 by 11/16 is roughly a coin flip (INFERENCE). Midterm should show design, G1, DEV replay (RQ1a) and say G2 is pending; do not show demo numbers.
- **Q4:** Translating the generator is a gimmick. Real science: (a) Vietnamese expert graders; (b) a locale-normalisation stress test of the evidence gate (Vietnamese "." thousands and "," decimals) as an appendix. No Vietnamese finance or audit benchmark found (search), so a VN set would be novel but secondary.
- **Q5:** Feasible but not worth it for the thesis; see §6.

## 8. Deadlines (only items marked VERIFIED are confirmed; check official pages before planning)
| Venue | Date | Status |
|---|---|---|
| ACL 2027, Kyoto, 20-22 Aug | ARR final cycle January 2027; 2027.aclweb.org lists Jan 4 | VERIFIED month (aclrollingreview.org/dates); day REPORTED (one tracker says 16 Feb); commitment TBA. Theme "homogenization and knowledge collapse" (REPORTED) fits the common-mode angle |
| EMNLP 2027 | Early Nov 2027, Mexico/Central America; paper deadline not announced | REPORTED; EMNLP 2026 used ARR 25 May (VERIFIED), so expect ~May 2027 (INFERENCE) |
| NAACL/COLING 2027 | ARR 12 Oct 2026 | VERIFIED, passed |
| NeurIPS 2027 (incl. E&D) | Not announced. 2026: abstract 4 May, paper 6 May, notice 24 Sep | 2026 VERIFIED; 2027 aggregator says 21 May, UNVERIFIED |
| ICML 2027 | Not announced; tracker guesses 16/22 Jan | UNVERIFIED; too early for FINAL results |
| KDD 2027, San Jose, 1-5 Aug | Cycle 2 ~Feb 2027 | Venue VERIFIED; deadline UNVERIFIED (tracker estimate) |
| ICAIF 2027 | Not announced; 2026 was 2 Aug deadline, Milan 14-17 Nov | REPORTED; 2027 INFERENCE ~Aug |
| FinNLP 2027 | Not announced; 2026 deadline 11 Aug | REPORTED |
| ICLR 2027 workshops | Accept notice 29 Nov 2026; workshop paper notice by 26 Feb 2027 | REPORTED; paper deadlines per workshop, not found |

Fit: a thesis-complete result (about mid-Dec at best) misses ACL Jan 4 for anything confirmatory. Realistic: arXiv preprint of T0/RQ1/G1 (useful for admissions), then NeurIPS 2027 E&D (~May) or EMNLP 2027 (~May ARR) with L1+L3+L4.

## 9. Overall final product verdict
**G2 = GO:** seven chapters with EIR confirmed or honestly labelled; strongest claim is the preregistered CR/KR contrast with noise floor; weakest is "EIR beats the strongest rival" on one family and 22 tasks, likely INCONCLUSIVE.
**G2 = INCONCLUSIVE/BLOCKED:** a thesis with a built system, a calibrated grader (if G1 holds) and no confirmatory result; committee will read this as unfinished unless U1-U2 supply a second angle.
**G2 = NO-GO:** RQ1 (11 reviewers fix/break, replay-conditional), common-mode estimate, validated grader, system as engineering. This is actually the most publishable branch for E&D if graders are credible, because the contribution is measurement, not a method that must win.
**Strongest claims:** (i) first human-validated grader check on FAB (paper has none); (ii) fix/break plus noise floor for real agent artifacts; (iii) the preregistration and firewall discipline.
**Weakest claims:** EIR superiority; any "reduces risk in real audits" statement (synthetic, one family); E1b headline numbers (replay).
**Score from my lens:** current plan 4/10 (thesis defensibility 6.5, publishability 3). Best upgraded plan (U1-U4) 7/10 (thesis 8, publishability 6).

## 10. Sources
arxiv.org/abs/{2604.18245, 2609.04270, 2609.10969, 2607.13918, 2609.07680, 2606.03031, 2605.10850, 2609.09853, 2609.32835, 2606.29955, 2605.30907, 2605.29586, 2607.24343, 2606.29054, 2604.09155, 2604.15597, 2606.20158}; sigweb.org/toc/hcomp26.html; aclrollingreview.org/dates; 2027.aclweb.org; aiweekly.co/alerts/acl-2027-opens-submissions-picks-llm-homogenization-theme; neurips.cc/Conferences/2026/Dates and /CallForEvaluationsDatasets; kdd2027.kdd.org; opencurious.com/ai-conference-deadlines/{kdd-2027,icml-2027}; anthropic.com/legal/commercial-terms; ibm.com/think/news/llms-corrupt-documents-does-agentic-ai-make-worse; local: docs/plan/23, 31, deliverables/partner/29, T0_STATE/CHECKPOINT.json.
