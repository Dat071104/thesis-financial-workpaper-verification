# Panel R2-02 (Senior Area Chair): D4 proposal v1, 2026-11-01

Labels: VERIFIED = primary page read (arXiv abstract via API, or policy page); REPORTED = search summary only; INFERENCE = my estimate. Web calls: 17 (2 over budget; one batched arXiv-API call verified 7 abstracts). arXiv-search negatives are weak (exact-term queries).

## 1. Score
**6.0/10.** Round 1: old plan 4.0, my "best upgraded" 7.0. It is +2.0 over the old plan because v1 adopted my ranked fixes (L1 lead, RQ2 promoted, cross-family and checker baselines, CPA panel, binder clustering, PREREG-L). It is not 7.0 because (a) Sept-Oct 2026 papers deflate RQ1-RQ3 novelty, (b) RQ2-at-scale and the RQ3 guarantee hang on an unbuilt RQ4 with no kill gate, (c) a new judge-validity threat is unaddressed. Risk-adjusted: 5.0 (P[clean T0 x built L4 x experts landed] about 25%). Scale (INFERENCE): 6 = 30% top-venue acceptance, 7 = 40%, 8 = 50%, 9 = 60%+, 10 = award level.

## 2. Still wrong in v1 (ranked)
1. **FATAL for the headline.** "Evidence independence decides... validated at scale" needs RQ4, which has no spec, no proof that hidden-world gold maps to review cells, and no kill gate. FAB-only RQ2 has MDE 0.24.
2. **MAJOR, new.** Judge error is not invariant to the system judged: 2609.34198 (VERIFIED) rejects invariance for every judge tested; transported calibration moved error 3.8 to 19.5 points. T0 grades 11 reviewers with one luna judge calibrated on 30 items, so CR/KR contrasts carry differential misclassification.
3. **MAJOR.** One preparer family (luna) and a same-family main judge. Family variation is reviewer-side only, so "common-mode share" is preparer-specific.
4. **MAJOR.** "Evidence independence" is a prompt arm (blind redo), confounded with compute and with redo-versus-review. Reviewers will demand a causal definition.
5. **MAJOR.** The literature now conflicts (Tanveer: cross-family +12 pts; 2610.28667: other provider "added no detection"; VP-CONTROL: evidence 40.9 vs diversity 11.3). v1 does not exploit this.
6. **MAJOR.** The RQ3 guarantee is in-distribution (same generator) and vacuous on FAB; one contribution sentence carries three claims.
7. **MAJOR.** Scope: five RQs, locale and authorship package on a latency-bound T0; L4 builder attention competes with T0.
8. **MINOR.** Auto-gold covers numeric cells only; 3-4 templates invite "toy tasks".

## 3. Path to 9/10 and 10/10
Conditions for 8/10 (P about 25-30%, INFERENCE):

| # | Condition | Class | Cost, time |
|---|---|---|---|
| C1 | L4: 5+ templates, 300+ binders, in-process harness (no Docker, 3 min/run), gold audit 98%+ on 100 cells by 2 graders + 1 CPA, kill gate 12/20 | STRETCH | $30-60; 8-10 builder-weeks, start now |
| C2 | Preregistered L4 factorial: preparer family (2) x reviewer family (3) x evidence path, compute-matched, binder-clustered mixed model | STRETCH | $100-200; Feb-Mar |
| C3 | Evidence-path intervention in the generator (shared vs independent upstream corruption) | STRETCH | 2-3 builder-weeks |
| C4 | Per-reviewer judge calibration: auto-gold plus 8+ CPA-audited transitions per reviewer | FEASIBLE | $20; Dec-Jan |
| C5 | 3 CPAs, 70+ blind items, kappa target preset, CPA labels as sensitivity analysis | FEASIBLE | $0-150; Dec-Jan |
| C6 | Construct validity: Kendall tau 0.8+, auto-gold vs FAB-human, 6+ shared reviewers | STRETCH | $60-150; Feb |
| C7 | E1b replay of FINAL trajectories after E4 locks (register now): RQ1 n 23 to 45 tasks | FEASIBLE | about $10; Apr |
| C8 | RQ3 as protocol: leave-one-template-out, FAB as OOD, VN-locale shift; no "certified" headline | FEASIBLE | about $20; Mar |
| C9 | Release (Croissant, datasheet, hashes, logs, one-command repro); harness fast enough for rebuttal runs | FEASIBLE | $0; Apr |

Adds about $230-450 to the $125-260 baseline: fits $700, not $300 (then drop C6).
**9/10 adds:** a human-reviewer baseline, 2 CPAs x 8 tasks (STRETCH, $150-300); a second artifact source independent of FAB's authors, e.g. MBABench-2.0 2610.31711 (REPORTED, release unverified; STRETCH, $20-60); a replicated non-trivial interaction (uncontrollable). P(9) about 8%.
**10/10:** real audit-firm workpapers under NDA, independent replication, or a sharp identification result validated on L4: OUT OF REACH.

## 4. Ceiling
Yes, topic #4 holds more than v1. Most ambitious credible version: use the hidden-world generator as a causal instrument. For about 300 worlds render (i) a clean twin (gold values), (ii) dirty workpapers from real preparers of two families, (iii) evidence sets where the path to truth either shares the preparer's corrupted upstream node or is independent (a DAG intervention). Score three reviewer families, with and without independent evidence, at matched compute, by exact cell gold; KR on clean twins needs no judge. Anchors: FAB human-graded rankings, a CPA reviewer baseline, per-reviewer judge calibration. Test the repair rule leave-one-template-out and under the Vietnamese-locale shift, which turns the locale "gimmick" into a distribution-shift test. This is a mechanism paper, not a leaderboard: E&D about 40-45%, ACL/EMNLP main about 15-20%.

## 5. Leverage and cut
**Addition:** move RQ2 onto L4 as the preregistered factorial with evidence-path interventions (C1-C3), co-lead with RQ1, kill gate 12/20 (3 templates pass gold audit and producers run on 20 binders); fallback is Study 1 plus FAB-only RQ2 with CIs.
**Cut:** the "certified repair" clause of the contribution sentence, and anything (RQ5, V-anchor) that delays the factorial before 12/20. Keep RQ3 as a risk-coverage section.

## 6. Persona deliverable
### 6a Abstracts
**Best paper (target template; bracketed values are placeholders, not results).**
AI agents now prepare audit workpapers and other AI agents review them, yet it is unknown whether review repairs or corrupts, and why. We measure cell-level correction and corruption rates of 11 reviewers on FinancialAuditBench review tasks under a preregistered protocol with a sealed final split. The LLM grader is validated against two students and three external accountants (kappa = [x]) and calibrated per reviewer, because judge error varies across systems. To identify mechanism we release FAB-Verify: [N] hidden-world audit binders with exact gold from the generator's ground-truth ledger, errors made by real agents, clean twins, and evidence paths that either share or avoid the preparer's upstream corruption. A factorial over preparer family, reviewer family and evidence independence shows that [evidence independence shifts net repair by x points, reviewer family by y], and that [z]% of residual errors are common-mode. Auto-gold rankings track human-graded rankings (tau = [t]). A preservation-first repair rule with a Clopper-Pearson bound keeps corruption below [alpha] at [c]% coverage on held-out templates and under a locale shift. Data, code, preregistrations and logs are public.

**G2 = NO-GO.**
Benchmarks report that AI reviewers improve audit workpapers on average, but not what they fix or break. We audit 11 reviewers on FinancialAuditBench review tasks, cell by cell, under a preregistered protocol. We first validate the LLM grader: agreement is kappa = [x] with two students and [y] with three external accountants, and its error differs across reviewers, so we correct it per reviewer. Reviewers fix [a-b]% of failing criteria and corrupt [c-d]% of passing ones, and many proposed edits are never applied. An independent, evidence-gated re-derivation, the strongest reviewer we could build, adds no headroom over the best published reviewer. A human audit of [n] items missed by every reviewer bounds the common-mode share of residual errors at no more than [p]% (corrected, binder-clustered interval). Reviewers recover mainly the errors that are not common-mode with the preparer. We release grader-validation labels, the replay harness and the preregistration.

### 6b Three simulated reviewers (NeurIPS E&D scale 1-6, best-paper version)
- **R1, statistician (confidence 5): 3, rising to 4.** Objections: n = 22 and 3 binders on FAB; judge non-invariance; L4 is circular (one generator makes errors and gold; few templates); multiplicity over 11 reviewers; replay selection. *Saves it:* per-reviewer judge error against exact gold, tau 0.8+, leave-one-template-out, mixed-model CIs, and a new-preparer run on 100 binders (about $15) inside the response window. *Does not:* "we will add templates" or claims resting on FAB n = 22.
- **R2, audit-domain (confidence 4): 4, rising to 5.** Objections: reperformance, not judgment; synthetic; students as graders; no human reviewer baseline; Vietnamese material irrelevant. *Saves it:* claims scoped to reperformable cells, CPA kappa, error taxonomy, CPA baseline. *Does not:* real-world validity, only softened.
- **R3, novelty/LLM-verification (confidence 5): 3, stays 3 (4 with an interaction).** Objections: CR/KR is standard (Reitich, ICR); evidence over diversity exists (2610.28667, VP-CONTROL); the gate is GuardedRepair; LTT is textbook; "dataset paper with synthetic-realism risk". *Saves it:* only an interaction that reconciles Tanveer with 2610.28667 (e.g. cross-family helps only under shared evidence), replicated on two preparers. Main effects alone will not.

AC meta: mean 3.3 before, 4.0 after rebuttal; P(accept) about 38%.

### 6c Novelty re-check, Sept-Oct 2026 (new searches)
| Paper (2026) | What it shows | Hits |
|---|---|---|
| 2610.28667 (10-16) | Preregistered: fresh-context verifier beat builder tests on 46 seeded faults (p = 0.006); other-provider verifier "added no detection" | RQ2 HIGH (software) |
| 2610.37905 FilingLoop (10-27) | SEC disclosure review and revision; evaluator audits "harmful revisions"; 380 tasks | RQ1 MED (neighbour domain; no 11-reviewer fix/break) |
| 2610.01042 ICR (10-01) | Correction vs preservation on 4 reasoning benchmarks; full reasoning raises correction, lowers preservation | RQ1 formalism now commodity |
| 2609.32379 (09-26) | Synthetic 0/1/2-defect financial tasks; best auditor flags 98/100 clean tasks | RQ1, RQ4 MED |
| 2609.34198 (09-28) | Judge error not invariant across agent versions | Validity threat to T0 |
| 2610.34887 NumTrace (10-26) | Value/binding/support verdicts; right-number-wrong-account is 67.5-81.8% of failures | EIR checker LOW-MED |
| 2610.36405 kw-bench (10-26) | Deterministic VAT-reconstruction tasks | RQ4 LOW |
| 2605.24613 GuardedRepair (May; new to round 1) | Replace only if deterministic checks support it; no broken-correct on GSM8K; re-solve-all breaks 47 | RQ3 principle pre-empted (math, no guarantee) |
| None found | Conformal/LTT-bounded repair; review-task gold from a generator's hidden world (REPORTED negative) | RQ3 guarantee and RQ4 open |

Net: fix/break and evidence-over-diversity each have 2-3 priors. Open cells: the preparer x reviewer x evidence-path factorial with exact gold, a human-validated 11-reviewer audit-workpaper study, bounded-harm repair. Scoop risk on L4 from FAB's authors (they own the generator): about 15% before May (INFERENCE).

### 6d Venue plan (all probabilities INFERENCE) and arXiv-first
| Output | Venue, date | P(ready) | P(accept if ready) | Overall |
|---|---|---|---|---|
| Report #1: grader validity + RQ1 on DEV/PILOT, tiers labelled, no EIR claim | arXiv cs.CL, 5-15 Dec; v2 Jan, v3 May | 60% by 12/15, 80% by 1/15 | n/a | n/a |
| Study 1 workshop version (non-archival) | ICLR/ACL/NeurIPS 2027 workshops, Feb-Jun | 70% | 60% | 42% |
| Study 1 only, ACL 2027 theme track ("homogenization" fits common-mode) via ARR | Jan 4 (REPORTED; one tracker says Feb 16) | 25% (50% if Feb 16) | Findings 30%, main 8% | about 8% Findings |
| **Flagship**, Study 1 + 2 | NeurIPS 2027 E&D, about May (unannounced) | 45% | 35% | 16% |
| Flagship alternative: pick one, never both | EMNLP 2027 via ARR, about May | 45% | main 15%, Findings 40% | 7% / 18% |
| After rejection | ICAIF 2027 (about Aug), TMLR (rolling), COLM 2027 (about Mar) | n/a | 35% / 55% / n/a | +15% |

P(at least one main-track or E&D acceptance by end-2027) about 20%; P(any archival acceptance incl. Findings, ICAIF, TMLR by mid-2028) about 65%. Accept by package (E&D / main / Findings / workshop, %): v1 executed 28/10/32/65; best credible 40/16/40/75; NO-GO Study 1 only 18/4/22/55; NO-GO + L4 factorial 30/10/35/65. Revisit the ACL date on 2027.aclweb.org around 11/20.

**arXiv-first for admissions**
- By 11/10: arXiv accounts on university email. First submission needs endorsement (VERIFIED); automatic only if the account claims a co-authored paper and has institutional email. Ask the professor (needs cs papers 3 months to 5 years old) or an outside co-author; read arXiv's 2026 endorsement post.
- ARR has had no anonymity period since 2024-02-15 (VERIFIED), so a preprint blocks nothing unless the "no non-anonymous preprint" box is ticked. ARR rejects significant overlap with published work (VERIFIED): avoid archival workshops. NeurIPS: confirm the 2027 call.
- Report #1 by 12/15 serves EPFL (12/15) and NUS (1/31); v2 in Jan adds CPA kappa; v3 in May adds FINAL and L4 for TUM (5/31). ETH (11/30) gets "in preparation" only (deadlines REPORTED, panel 07).
- Register PREREG-L and PREREG-S2 on OSF before data (INFERENCE: public timestamp). Keep L4 templates private until the gold audit passes, then release. Disclose AI use (ARR checklist, arXiv comments).

## 7. Sources
arXiv API batch (VERIFIED): https://export.arxiv.org/api/query?id_list=2610.37905,2609.32379,2609.34198,2610.28667,2610.34887,2610.36405,2605.24613 ; https://arxiv.org/abs/2610.01042 ; arXiv listings used for discovery: arxiv.org/search (queries on corrupt/reviewer, verifier independence, conformal repair, financial audit). Policies (VERIFIED): https://aclrollingreview.org/cfp ; https://info.arxiv.org/help/endorsement.html . REPORTED via WebSearch: 2610.31711, 2607.03215, 2609.06386, 2609.26144; https://arxiv.org/pdf/2605.24613 . Round-1 sources reused: arxiv.org/abs/{2604.18245, 2609.04270, 2609.10969, 2609.07680, 2607.13918, 2609.32835}; neurips.cc 2026 dates; panel 07 deadlines.
