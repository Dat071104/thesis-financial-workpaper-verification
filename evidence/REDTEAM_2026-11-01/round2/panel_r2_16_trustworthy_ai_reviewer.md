# Panel R2-16: Trustworthy-AI, ML-evaluation and AI-safety reviewer (round 2b, new member)

Tags: [V] verified this session (local file or fetched abstract); [R] reported (search summary, other panel, literature not re-fetched); [I] inference. Read locally: proposal v1, PREREG 23, plan 01, roadmap 29, diagram 22c, VERIFY_MODE PDF, CHECKPOINT.json (T0 BLOCKED_SCOPE, S5 0/69 [V]; untouched). Web calls: 14. I am one Sonnet-5.5 persona, so panel agreement is not independent evidence.

## 1. Score of v1: 5.5/10 (no round-1 score; research-contribution lens, thesis grade in (a))
The principle is sound; the claims, guarantee object and causal construct are not yet. Credit: preregistration, firewall, noise floor and no optimisation against the judge (PREREG §6 [V]) are far above student norm. Penalties: harm lacks human validation in T0, "evidence independence" is unidentified, "guarantee" is undefined; all cheap to fix.

## 2. What is still wrong (ranked)
1. **MAJOR [V]: "do no harm" has no human validation inside T0.** G2's frame is the error cohort z0=0 (PREREG §5.6); G1(c) relabels 30 criteria on W0 verdicts only (§3.4); E1b KR for the 10 reviewers is judge-only, k=1 (§4.1). The headline "reviewers break correct work" has no blind human check before G3. A judge false-FAIL on an edited cell counts as corruption, and judge error is not invariant to the system judged (2609.34198, via R2-02 [V]); B0-REJUDGE bounds random noise, not sensitivity to edit style.
2. **MAJOR: "evidence independence" is a construct mismatch.** Preparer and FRESH both read D and P; FRESH mainly differs by not seeing W0 (PDF p.3, plan §2.1 [V]). EIR manipulates anchor removal, not independence of the evidence base; v1's RQ2 varies adjudicator family at fixed evidence, i.e. model diversity. VP-CONTROL's source effect (40.9 vs 11.3 pts) arises in a synthetic benchmark with six fault regimes, and its FinQA check did not reproduce [V abstract]; such effects partly hold by construction [I]. The title overclaims.
3. **MAJOR: guarantee object undefined.** v1 mixes KR (conditional on truth), harm among repairs, block- and workpaper-level risk, certificate soundness and conformal coverage. Calibrating on judge labels bounds the judge's risk, not the truth [I]; the fix needs human labels to estimate judge error (Noisy-but-Valid, 2601.20913 [V]).
4. **MAJOR: ten reviewers ranked by a same-vendor judge.** Judges favour similar models (Goel 2502.04313 [V]); judge-2 covers at most 80 G2 items, not the E1b table (§7.2 [V]).
5. **MAJOR: the human-approval factor is unmeasured.** Deployed harm = P(AI proposes harm) × P(human approves | harm). Explanations raise acceptance of wrong AI advice (Bansal 2021 [R]); the demo's evidence quotes are such explanations.
6. **MINOR:** a CPA panel is face validity: κ on 30 items has a CI of about ±0.3 [I]. Register it as sensitivity ("conclusions invariant to CPA substitution"), CPAs sampling disagreements plus 20% random agreements, which also tests whether students follow the judge.
7. **MINOR:** W0 provenance is unknown (plan §8.2 [V]), so no capability axis and no weak-to-strong claim. Coverage compounds: one UNRESOLVED block escalates the workpaper (plan §2.5 [V]), so workpaper coverage is (1−u)^B for B blocks [I]; report both levels.

## 3. Path to 9/10 and 10/10
| # | Condition | Class | Cost / time [I] |
|---|---|---|---|
| 1 | Claims contract: the 6.1 formalisation; "evidence independence" renamed "conclusion-blind re-derivation" until 4 or 5 supports it; supervisor-acknowledged by 11/10 | FEASIBLE | $0 / 1 wk |
| 2 | Independent harm labels, registered in PREREG-L by about 11/14 as S-tier packets after G1/G2: (a) judge metamorphic probes via the existing injector (benign edits expose false-FAIL; planted errors, false-PASS); (b) blind census of judge-flagged BROKEN items, luna B1-NEW first (about 10, midterm tier); (c) rubric-free audit of 40-60 reviewer-changed cells (CPA plus one student); (d) judge-2 on a stratified E1b sample | FEASIBLE | $3-10; 6-8 h per grader |
| 3 | Propagation: rectifier θ̂ = mean(judge, all) + mean(human − judge, labelled), or Rogan-Gladen (2601.05420 [V]); CPA-substitution sensitivity | FEASIBLE | $0 / 2 wk |
| 4 | FAB-level RQ2-lite: FRESH by two other-family models (weaker, stronger) on DEV+PILOT; split luna's common-mode set into caught by another family (model-limited) vs still missed (upper bound on evidence-limited); union-of-families curve; same-family excess error correlation across the 11 reviewers given item difficulty (X-tier) | FEASIBLE | $2-6 / 2 wk, off the T0 machine |
| 5 | L4 oversight testbed per 6.4, two producer families, kill gates 12/15 and 1/20 | STRETCH | $120-260 / 8-10 builder-wk |
| 6 | Human-oversight uplift with canaries (d), CPAs as gold | STRETCH | $0-150 / 3-4 wk |
| 7 | Two-layer guarantee validated on L4: ≥45 audited repairs with 0 harms certify 5% at δ=0.1 (computed 4.99%; 40 give 5.6%) | FEASIBLE once 5 exists | $0 / 2 wk |
| 8 | Prospective AI-oversight log (e), ≤4 pages | FEASIBLE | $0 / 15-20 h |
| 10/10 | Third-party replication of the decomposition; second domain or producer reproduces it; tight identified bound on the evidence-limited share. Real audit workpapers under NDA and top-venue acceptance are OUT OF REACH | STRETCH | $10-80; needs a statistician |

## 4. The ceiling
Yes. The most ambitious credible version is an oversight lab for agent-produced audit documents on the MIT hidden-world generator: exact-gold natural errors from two producer families; the 6.4 factorial with a diversity ladder; a certificate gate; judge validity under transport against exact gold (the only judge-free anchor); a CPA uplift study with canaries; FAB T0 as the real-data validation panel. Thesis ceiling about 9.0; E&D or an oversight workshop viable (35-40% if items 2-5 land [I]); 10 is not plannable.

## 5. Highest-leverage addition; most important cut
- **Add:** items 2+3 by 11/14. Cheap and FEASIBLE, they protect the title claim in every G2 branch and give the midterm one validated headline number. If only one: the BROKEN census plus metamorphic probes.
- **Cut:** "evidence independence decides" and "certified/guarantee" from the title and contribution sentence until items 4-5 and 7 support them.

## 6. Persona deliverable
### 6.1 Is "do no harm" principled? A formalisation
Blocks b have hidden status s_b ∈ {OK, ERR} against truth T (exact on L4; CPA and judge on FAB). A policy maps (W0, D, P) to a_b ∈ {KEEP, REPAIR(v), ESCALATE}. Harm h_b = 1[REPAIR ∧ OK], severity-weighted w_b; fix f_b = 1[REPAIR ∧ ERR ∧ v correct].
- **Objective:** max E[Σ f_b].
- **Constraints:** (C1) E[Σ w_b h_b] ≤ α·E[#REPAIR], or P(any harm in a workpaper) ≤ α; (C2) E[#ESCALATE] ≤ H human minutes; (C3) cost ≤ B. KEEP is the null action (Neyman-Pearson: type-I error = harming a correct block) [I].
- **Guarantee types, kept apart:** (a) certificate soundness: deterministic for VALUE/COMPUTED, adversarially testable, silent on whether the certified claim is the right one; (b) statistical bound (CRC/LTT, Clopper-Pearson) with workpaper or binder as exchangeable unit and gold on OK blocks; (c) none for the common-mode residual: errors invisible to both W0 and the verifier cannot be certified from their information; bound them by independent audit sampling and show the false-acceptance rate FA beside ACCEPT_SCOPED.
- **Verdict:** principled as a constraint, a slogan as written. Lineage: reject-option selective prediction; Kiyani's two-threshold weak/strong-verifier policy with controlled incorrect acceptance and strong-verification frequency (2602.17633 [V]); trusted editing, edit-or-defer with limited human labour (2312.06942 [V]); safe policy improvement [R]. The harm-over-miss asymmetry rests on silence and irreversibility; with W0 immutable and a change log it is an estimated weight, not dogma. So no formal-novelty claim.

### 6.2 Scalable oversight and selective prediction
- **Selective prediction:** the score is a discrete evidence tier (a small threshold family). Evaluate with AUGRC, "the average risk of undetected failures" (Traub 2407.01032 [V]), with cluster CIs. The human's accuracy on the escalated residue, the hardest cases, is never measured (learning-to-defer [R]).
- **Verifier-generator gap:** the typed contract is a certificate cheap to check, costly to find (prover-verifier split [R]). The gap holds for VALUE/COMPUTED; it closes for TEXT and for "right number, wrong context" (67.5-81.8% of failures in NumTrace, via R2-02 [V]).
- **Weak-to-strong:** not claimable on FAB; L4 with a weak and a strong producer is the cell that matters. **Debate:** swap-and-agree A/B compares independent derivations, not adversarial arguments. **Sandwiching** (Bowman 2022 [R]): students ± AI evidence against CPA gold is the human-side test.

### 6.3 Is G1 plus a CPA panel sufficient for an AI-safety audience?
Necessary, not sufficient. Add: (i) validity on edited artifacts and the harm side (item 2); (ii) per-reviewer judge audits, since judge error varies with the system judged; (iii) error propagation (item 3), student-derivable; (iv) a judge-free anchor, L4 exact gold; (v) human-human agreement as the ceiling for judge-human agreement; (vi) the Bean et al. validity checklist (NeurIPS 2025 [R]) as scaffold.

### 6.4 RQ2: general, and a clean causal design
It is general: whether oversight fails through shared information or shared priors matters beyond finance. Mistakes grow more similar with capability (Goel [V]); coding-agent versions fail in common yet voting still helps (2606.20158 [V]); Tanveer, 2610.28667 and VP-CONTROL conflict (via R2-02 [V]). Classical frame: independent versions still fail together because inputs differ in difficulty, Cov = Var θ(X) (Eckhardt-Lee); forced diversity can make it negative (Littlewood-Miller) [R]. So effects are regime-dependent: report by difficulty stratum (the three criterion classes).

Clean design, on L4, intervening on the world, not prompts:
- **F1 information channel:** corrupt a node the preparer reads; the verifier gets the same corrupted node or an independent corroborating document.
- **F2 verifier similarity as a dose, not "family":** same model resampled (negative control) < same family other size < other family capability-matched on a calibration set < CPA (positive control). Randomise the model; analyse detection against measured similarity (CAPA [V]) and capability.
- **F3 anchoring:** W0 visible or hidden.

Two producer families, compute-matched, exact-gold outcome. Error origin (upstream vs slip) is known by construction, but its natural prevalence must come from unplanted errors, since the generator sets the injected mix. World-clustered mixed model; directional predictions with equivalence margins, so a null on diversity is informative. Estimand: origin × similarity interaction. General statement: the residual error no verifier family removes is the evidence-limited share; only an independent channel moves it. Cheap FAB version: item 4.

### 6.5 Results that matter beyond finance
(i) A diversity-saturation floor on exact-gold natural errors, and the channel that moves it. (ii) Judge-versus-gold harm discrepancy per reviewer, and edit-harm against reviewer capability. (iii) A labels-to-certify price list for AI edits. (iv) The human-approval factor with canaries. Not interesting here: EIR beating baselines on 22 tasks.

## 7. Round 2b sections
### (a) Formal reviewer's assessment
**Strengths:** preregistered, firewalled protocol with honest outcome labels; instrument-first design (G1, noise floor); preservation-first policy with scoped acceptance and a stated common-mode blind spot; no optimisation against the judge. **Weaknesses:** §2 items 1-5, plus n=22 from 3 binders and one family (other panels). **Questions to the students:**
1. Define "harm" in one sentence: per cell, repaired block or workpaper? Who labelled the correct cells?
2. FRESH reads the same documents as the preparer: in what sense is the evidence independent?
3. The judge was validated on W0: why is its error the same on an edited workbook? Show five cases where it was wrong.
4. Zero harms in 40 repaired blocks: what bound can you claim, derived by hand?
5. When a human approves your repair, how often is that right? What did you measure?

**Provisional grade** (Vietnamese 10-point scale; 8 good, 9 excellent): as planned 7.0 (6.0-8.0); as upgraded 8.5 (7.5-9.0), conditional on the authorship defence (R2-01, R2-12).

### (b) What my field would count as a contribution
(i) An intervention-identified decomposition of correlated oversight failure (information channel, prior, anchoring). (ii) Judge validity under transport, against exact gold and CPAs. (iii) An independently labelled edit-harm audit with a labels-to-certify price list. (iv) A measured human-approval factor. Not contributions: CR/KR as metrics (Reitich), the two-threshold policy (Kiyani), LTT, EIR superiority on FAB.

### (c) Top three changes
1. Re-found the claim on an intervention testbed with RQ2 as headline; rename the construct meanwhile (items 1, 4, 5). 2. Independently labelled harm plus judge-error propagation, registered by 11/14 (items 2-3). 3. A two-layer risk ledger (certificate soundness / statistical bound / unguaranteed residual with measured FA), shown in the demo (items 1, 7).

### (d) Demo
The shell has the right safety skeleton (roadmap 29 P2.4, diagram 22c, PDF pp.1-5 [V]): immutable W0, W1 as a new version, per-block evidence trail, ESCALATE queue, human sign-off, ASK read-only and "not evaluated", and "EIR is not a guarantee or audit opinion". It is decorative unless it:
1. Runs on real logs and shows, beyond the three planned cases, a persuasive wrong repair (gate passed, gold says wrong) and a false-assurance ACCEPT_SCOPED (shared error).
2. Shows a risk-coverage panel from real logs: threshold, share applied vs escalated, harm among applied with a Clopper-Pearson interval, and "common-mode residual: FA = x% (n audited)" beside every ACCEPT_SCOPED.
3. Is an instrument: commit-first on a random 10% of blocks, vigilance canaries (known-wrong proposals), logged override rate, time and agreement with AI; then the uplift study (item 6), which gives SV2 an owned research question. Precedents: human+critic teams matched a critic's bug count with fewer hallucinated bugs (McAleese 2407.00215 [V]); cognitive forcing beat explanations (Buçinca 2021 [R]).
4. Makes abstention first-class in ASK (unanswerable: abstain with reason), with a risk-coverage curve over RQ5 items; otherwise ASK is a chatbot.

### (e) The AI-assisted way of working
**Verdict:** a methodology to disclose and, at most, a short reflexive case study; never a contribution claim; a distraction beyond about 4 pages or 20 h, or if it reaches the abstract.
- **Why usable:** a real scalable-oversight setting: strong planners and builders (Claude, Sol, Luna/Grok) overseen by weak humans through gates. Data exist: red-team panels and cross-family Sol review of successive plan versions (Sol: 0 FATAL, 10 MAJOR, 4 MINOR [V PREREG §11]), an RQ2 analogue if reviewer families are logged; an independent test suite (148) beside the builder's (140), a verifier-generator-gap sample; seven STOP questions, mostly infrastructure: defects only execution revealed [R].
- **Why risky:** n tiny, non-random, evolving; the authors are the subjects; interpretive authority over frozen rules sits with the overseen planner (rulings R2, R9, R13, R17 per R2-12 [R]), a structural flaw to report. The firewall is procedural (PREREG §8.1 [V]): an untrusted executor under logged monitoring; report the access-log audit.
- **Make it defensible:** fix a prospective log schema now (item, proposer role/family, reviewer role/family, change, human decision, later outcome: test, execution, professor or CPA); descriptive counts only (override rate, catch-by-channel table); students write the entries.
- **Present it** as a "human-AI research protocol with measured oversight": methods transparency plus one table, not a finding. This panel is one model family with personas; the independent channels are the professor, CPAs and cross-family review.

## 8. Sources
[V] fetched abstracts: arxiv.org/abs/{2502.04313, 2312.06942, 2601.20913, 2601.05420, 2407.01032, 2407.00215, 2606.20158, 2609.10969, 2602.17633}. [R]: Bansal CHI 2021 and Buçinca 2021 via https://www.koji.so/docs/ai-overreliance-automation-bias-research; Bowman 2022 https://arxiv.org/abs/2211.03540; Bean et al. https://arxiv.org/abs/2511.04703; Eckhardt-Lee (1985), Littlewood-Miller (1989), IEEE TSE, not re-fetched. [V] local: PREREG 23 (§3.4, 4.1, 5.1, 5.6, 6, 7.2, 8.1, 11), plan 01, roadmap 29, diagram 22c, VERIFY_MODE PDF, CHECKPOINT.json, panels R2-02/08/09/12.
