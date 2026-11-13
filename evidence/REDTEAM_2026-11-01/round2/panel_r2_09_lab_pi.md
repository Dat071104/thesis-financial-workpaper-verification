# Round 2, member 09: Lab PI ("most ambitious version that is still credible")

Labels: VERIFIED (primary checked), REPORTED (secondary or search summary), INFERENCE (mine). P01-P08 = round-1 panels.

## 1. Score of v1: 6.0/10 (no round-1 score; hire-signal 5.5)
Rare assets, wrong shape. v1 owns a hidden-world generator, a deterministic evidence checker, preregistration/firewall discipline and human graders, but spreads them over five RQs with no claim whose failure would kill the paper. Its best claim (evidence independence beats model identity, RQ2) is registered SECONDARY on FAB (paired MDE80 about 0.24, P08) and rescued only by L4, which does not exist yet. As a thesis: strong (about 7.5). As a paper path: workshop-grade plus a lottery ticket. I sit below the round-1 upgraded-plan mean (about 7) because v1 is still an assembly that has not chosen.

## 2. What is still wrong in v1 (ranked)
1. **MAJOR: no single falsifiable, general headline; no Figure 1.**
2. **MAJOR: no capability axis, no producer diversity.** Every agent arm runs one backbone (VERIFIED: PREREG 23 section 1); RQ2 varies family at fixed capability; no second producer for L4. "Weak overseeing strong" is untestable as written.
3. **MAJOR: L4 is a single point of failure with no kill date.** The generator stops at world plus rendered PBC documents and supports two industries (VERIFIED on disk: `synthetic_binders` stages `_1`..`_6`, `SUPPORTED_BUSINESS_TYPES`); FAB tasks and rubrics are hand-written (P06), so each procedure template must be re-authored. About 300 agent runs is 40-75 h wall-clock at T0's pace (INFERENCE from P08's 9-17 h per 69 runs), on a machine whose Docker failed at resumes 8 and 11 (VERIFIED: CHECKPOINT.json).
4. **MAJOR: authorship is structural.** Claude is plan owner issuing rulings T0-R1..R18, Sol reviews/builds, Luna executes (VERIFIED: STATE.md decisions table, git log). The repo does not show which ideas the students originated. A ledger documents this; it does not create taste.
5. **MAJOR: over-built identification.** The atom bound Var(p)/E[(1-p)^2], Rogan-Gladen, IPW and tipping points patch the absence of gold on FAB. Exact gold on L4 removes the problem, and the students cannot defend the patches.
6. **MAJOR: the FAB confirmatory chain** (v2-C, PILOT, FINAL: 22 tasks, 3 binders, two 120-200-item human waves) is the costliest, least informative part, and v1's timeline puts the paper behind it.
7. **MINOR:** venue hedging ("NeurIPS or EMNLP"), no workshop stepping stone, no release format. T0's overhead (15 resumes, 7 STOP questions, S5 at 0/69 on 11/01; VERIFIED) must not be copied into Study 2.

## 3. Path to 9/10 and 10/10
| # | Condition | Rating | Cost / time |
|---|---|---|---|
| | **9/10** | | |
| 1 | Claim card, falsifier, empty Figure 1, kill dates, written by the students, hash-committed before any L4 run | FEASIBLE | $0 / 1 wk |
| 2 | L4: 3+ cell families (cash/bank, AR-AP subledger, payroll or inventory), 150+ binders, natural errors from 2+ producer families, gold audited 48/50 by two students and one CPA | FEASIBLE, risky (KC1) | $40-100 + CPU VM $20-60 / 6-8 builder-wks |
| 3 | Grid: 5+ overseers (4B to frontier) x gate x evidence independence; risk-coverage at matched coverage; binder-clustered CIs; 60-binder frontier-producer slice | FEASIBLE | $50-150 / 3 wks |
| 4 | Panel A on FAB-real: 10 published reviewers vs a capability proxy fixed in PREREG-L; CPA kappa on 40-60 blind items; Kendall tau >= 0.5 against L4 | FEASIBLE-STRETCH (replay fidelity) | $0-150 / 4 wks |
| 5 | Gate soundness on L4 (Clopper-Pearson, 45+ repaired blocks, 0 harms); update test on FAB PILOT | FEASIBLE (L4) / STRETCH (FAB) | $0 / 2 wks |
| 6 | Release: Environments Hub/verifiers wrapper, Croissant+RAI, one-command repro, 6+ reviewer leaderboard | FEASIBLE | $0-20 / 2 wks |
| 7 | A third party rebuilds the headline number from the spec alone | FEASIBLE | $10-30 / 2 wks |
| 8 | One script each, 5+ logged overrides of AI advice, two closed-laptop defences | FEASIBLE | about 100 h each |
| | **10/10** | | |
| 9 | Second domain (non-audit hidden world, or DELEGATE-52-style documents) shows the same pattern | STRETCH | $30-80 / 4-6 wks |
| 10 | Predictive model of fix/break, validated on a held-out industry | STRETCH | $0-30 / 4 wks |
| 11 | Small trained verifier beats larger zero-shot overseers on held-out worlds | STRETCH; non-coders, $200-400, teacher licence (P05); do not budget | |
| 12 | Real de-identified workpapers; top-venue acceptance; outside adoption | OUT OF REACH | |

## 4. The ceiling
Yes: topic #4 can carry an oversight-science paper, not just a finance-LLM paper. The most ambitious credible version is a **sandwiching experiment** (Bowman 2022) in audit: overseers of rising capability review one agent's workpapers; truth comes from the hidden world (exact) and from CPAs. Exact gold means blind spots are observed, not estimated. T0's replay of 10 published reviewers becomes Panel A (real, human-validated, a free capability axis); L4 is Panel B (why, with n in the hundreds). Report CR/KR/coverage by the prereg's three criterion classes (23 section 3.3) as a free "verifiability map". Scoop risk is real: ground-truth-audited verifiers are already a NeurIPS 2026 workshop genre (VERIFIED page), and Kiyani et al. supply weak/strong verification guarantees (VERIFIED abstract); cite and apply them, with the CPA as the strong verifier and CPA-minutes as cost.

## 5. Highest-leverage addition and most important cut
- **Addition:** the overseer-capability ladder crossed with the certificate gate, on L4 with 2 producer families. It turns "does EIR help?" into "what governs safe oversight?". Cost $50-150. Zero-cost companion: pre-declare the capability covariate in PREREG-L before the T0 package opens (~11/14).
- **Cut:** the FAB confirmatory chain as the paper's spine (with the atom-bound machinery). Run FINAL once, sealed, as an appendix; EIR becomes one protocol on the frontier. ASK-eval (at most $10), locale and L5 leave the paper; ASK-eval stays as a thesis chapter for topic fit.

## 6. Persona deliverable

### 6a. Three alternative framings
| | **F1 Oversight by certificate** | **F2 Assurance by reliance on controls** | **F3 Verifier gym** |
|---|---|---|---|
| Claim | Capability buys coverage; certificates buy safety. Reviewer capability raises fixes, not breaks; machine-checkable certificates cap breaks; blind redo reaches errors the producer cannot see. | An AI reviewer's evidence gate can be assured like an internal control: estimate its false-accept rate once on an exact-gold population, rely on it to cut human reperformance on real files, state when transport fails. | An exact-gold review environment lets small open verifiers, trained against hidden truth, beat larger zero-shot reviewers on held-out worlds with fewer breaks. |
| Beyond finance | Any agent-works, AI-reviews pipeline (code, documents, coding): edit freely or justify checkably. First sandwiching-style measurement in a professional domain; tests the generation-verification gap (Song 2025). | Every LLM-reviewer deployment needs a human-label budget. Auditing has attribute sampling (59 items for 0 deviations at 5% tolerable rate, 95% confidence; ln0.05/ln0.95 = 58.4) and tests of controls; no sample-size framework for LLM test results found (REPORTED). IAASB's Aug 2026 ISA 500 draft redefines digital audit evidence (REPORTED). | World-documents-agent-review pattern is reusable for any records-heavy domain; supplies RLVR rewards for oversight. |
| Extra work | Promote L4 to the experiment; ladder, second producer, frontier slice; FAB replay as Panel A. $100-250. | Sampling simulations, PPI estimators (REPORTED, exist), CPA reperformance trial; still needs L4. | SFT/RL pipeline, GPU Tier 1-2 ($15-400), open-weight teacher, legal memo. |
| Venue | NeurIPS 2027 E&D (stretch), workshop (likely), TMLR | TMLR, evaluation/accountability workshops; E&D unlikely | E&D; main track only if training works |
| Main risk | Gate saturates (checker-only 86.7 vs agents 87.7, AuditFlow); gold build slips | "Applied statistics"; synthetic-to-real transport is the weak joint | RL by non-coders; reward hacking; half-finished fine-tune is a trap (P07); P(success) about 25% |

Rejected as umbrellas: selective prediction (Kiyani et al. own the machinery), blind spots across domains (diffuse; no gold elsewhere), "audit trail of AI-run research" (cheap workshop by-product of T0 logs).

### 6b. Pick F1
It is the only framing whose Figure 1 can exist by 20 January with assets in hand. Its null still yields a verifiability map. It is inference-only (no GPU, no training-terms exposure). It uses the unfair advantage: hidden world, checker, CPAs, preregistration habit. F2's sampling arithmetic and CPA panel become F1's transport method; F3's Hub wrapper becomes F1's release format. **Figure 1:** x = coverage, y = break rate KR, one curve per overseer, gate off (dashed) vs on (solid). **Preregistered predictions:** P1 gate-off KR is not monotone in capability; P2 gate-on KR <= 1% at every capability while coverage rises; P3 blind redo beats anchored review at fixed capability by more than swapping family.

### 6c. Six-month plan (INFERENCE for dates and costs)
| When | Milestone | Kill criterion | Builders / students |
|---|---|---|---|
| Nov 1-19 | T0 tiers A/B untouched; PREREG-L adds capability covariate and by-class tables; claim card; L4 spec from DEV only; CPAs approached | none | spec / claim card, PREREG-L text, outreach |
| Nov 20-Dec 20 | L4 v0: 100 binders, 3 families, 2 producers on a rented CPU VM (rent CPUs, not GPUs); read the NeurIPS "Who Verifies the Agents?" papers (workshop around Dec 11-12, REPORTED) | **KC1 Dec 15:** fewer than 3 families at 48/50 gold agreement, or fewer than 40 natural wrong cells per family: drop exact-gold claim, fall back to v1 RQ1 + grader | extractors, packaging / gold audit, FIX/BREAK codebook |
| Dec 21-Jan 20 | 40-binder pilot of full ladder; 3-page Study-2 prereg, hashed and emailed | **KC2 Jan 20:** need no-gate KR >= 3% for 2+ overseers and gate-on coverage >= 20% at KR <= 1%; else headline becomes the coverage-soundness map | harness / prereg text, pilot analysis |
| Jan 21-Feb 28 | Main grid (150 binders); Panel A; CPA panel; preprint by Feb 28 (NUS, Jan 31, uses the pilot figure) | **Feb 15** scope freeze, no new factors | runs / labels, kappa, scripts |
| Mar 1-31 | Construct validity; blind-rebuild replication; workshop submission | **KC3 Mar 1:** tau < 0.5, no transport claim, L4 stands alone. **Mar 31:** grid unfinished, arXiv/workshop only | replication / tau, CP scripts |
| Apr-May 15 | FINAL once as appendix (if G2 is not NO-GO); thesis; release v1.0; E&D submission about mid-May (unannounced) | none | release / writing, defence |

**Students must own:** claim card, falsifiers and KCs; the FIX/BREAK severity codebook; every human label and the CPA panel; one script each (SV1: CR/KR, cluster bootstrap, risk-coverage; SV2: kappa, tau, Clopper-Pearson, audit-sample-size calculator), re-runnable live; Intro, Related Work and Threats prose in their own words; a log with 5+ overrides of AI advice. Plan ownership of Study 2 moves from Claude to them; Claude and Sol become red-team reviewers. **Builders do:** extractors, task packaging, harness, VM orchestration, release, replication from spec.

**Cost:** central about $380 (range $190-610), GPU $0. **Odds (INFERENCE):** KC1 pass about 65%, KC2 pass about 60%, E&D accept about 30-35% if both pass, so about 13% unconditional (P02's 40-45% assumes a flawless package); workshop about 65%; arXiv plus thesis at 8-8.5 about 90%.

### 6d. 9/10 as "would I hire them as RAs?"
Today: 5.5. At 8 I would interview; at 9 I would offer an RA slot within a week of reading a 4-page note containing: (1) a claim card dated before the data, and a visible moment where KC2 forced them to rename a belief; (2) 300+ hand labels with kappa and five cases where the LLM judge was wrong, found by them; (3) a script each that I can break live (swap to cluster bootstrap and explain why); (4) an outside signal: CPA kappa or a blind rebuild reproducing the number; (5) a killed-ideas log (L5, Vietnamese model) with reasons; (6) no claim beyond preregistered evidence. 10 is not plannable.

## 7. Sources
VERIFIED: local HANDOFF.md, STATE.md, docs/plan/23 (sections 1, 3.3, 4.1), docs/plan/31, T0_STATE/CHECKPOINT.json, HEARTBEAT.log; generator `synthetic_binders/` (README, models.py, `priors/graph/construct.py`, `graph_construction/`); https://neurips.cc/virtual/2026/173003 (ground-truth-audited agent verifiers); https://arxiv.org/abs/2602.17633 (Kiyani, weak/strong verification).
REPORTED: https://arxiv.org/pdf/2312.06942 (AI control, trusted editing); https://arxiv.org/pdf/2211.03540 (Bowman, sandwiching); https://arxiv.org/pdf/2312.09390 (Burns, weak-to-strong); https://arxiv.org/abs/2412.02674 (Song, generation-verification gap); https://neurips.cc/virtual/2026/workshop/137488 (Who Verifies the Agents?); https://docs.primeintellect.ai/tutorials-environments/environments (Environments Hub); https://arxiv.org/pdf/2606.05308 and https://arxiv.org/html/2511.21140v3 (PPI for LLM judges); https://www.accountingweekly.com/trending-news/iaasb-rewrites-audit-evidence-what-accountants-must-know (ISA 500 draft; consultation date unconfirmed); https://www.bdo.com/getmedia/2444fe7c-c0fc-4c8e-9b2f-6ca3032eaf54/AASSR-TPA-IT-Audit-Considerations-insight-V-1.pdf (practitioner view, no sample-size framework); https://arxiv.org/pdf/2606.29955, https://arxiv.org/pdf/2605.22664 (no exact-gold review environment found; negative search, INFERENCE).
