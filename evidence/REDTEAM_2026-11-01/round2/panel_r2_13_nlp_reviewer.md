# Panel R2-13 (NLP/LLM thesis reviewer, "giảng viên phản biện"): D4 proposal v1, 2026-11-01

Tags: [V] checked on a primary page (arXiv API abstract) or in a local file or code; [R] search summary or another panel's finding; [I] my inference. 12 web calls; read-only read of `D:\GRADUATION_THESIS\d4-build\src\d4`. Scale: 10 = ACL/EMNLP-main-level new knowledge, 7 = Findings/E&D, 5 = workshop.

## 1. Score of v1: 5.5/10 as research (thesis grade in (a))
No round-1 score. Rigour (hash-frozen prereg, firewall, symmetric re-judging, fail-closed gate) is far above undergraduate norm. But v1 is about 80% evaluation engineering and 20% NLP. Its one real NLP question, what governs a verifier's decision (the evidence, the draft it sees, or its weights), is registered SECONDARY and, as operationalised, cannot be answered. P(ACL/EMNLP main) about 5%, Findings about 20% as written [I].

## 2. What is still wrong (points the other panels did not make)
1. **FATAL for any NLP claim: no causal design for "evidence independence".** E2 contrasts FAB review (B1-NEW) with FAB *completion* plus one sentence (FRESH): task type, compute, edit-versus-generate and blindness are bundled [V: PREREG 23 §5.1]. The plan's mechanism arms (B4E, ABL-*) are descriptive, outside the Holm family, at n = 22 [V: registry 02 L105-106].
2. **MAJOR: the "evidence gate" is lexical co-occurrence, not attribution** [V: checker.py L84-111, 148-160]. VALUE passes if the numeric token occurs in the quote, ANY ONE block label occurs anywhere in quote + row + column header + title block (whole page for PDF), and every period occurs in that union. TEXT is a same-backbone LLM shown only the quotes. A right number under the wrong account or period can reach STRONG; NumTrace (2610.34887 [R]) finds right-number-wrong-account is 67.5-81.8% of failures. The planned precision audit samples natural cases; no decoy test exists.
3. **MAJOR: self-preference in a rubric grader.** Pombal et al. 2026 [V]: per-criterion binary judges are over 50% more likely to wrongly pass their own outputs where the generator fails. FAB's judge `gpt-5.6-luna` grades luna arms and 10 other published models [V: PREREG §2, §4.1]. The bias is differential, so the RQ1 ranking is confounded; G1(c) (24/30 on semantic items) and a Sonnet judge-2 on the G2 sample cannot detect it. Report 19 knows the same-family risk (row 382); it needs measurement, not a sensitivity flag.
4. **MAJOR: independence is confounded with findability.** The adjudicator receives the whole evidence index as one JSON prompt [V: eir.py L63-64]. Lost-in-the-middle effects (2307.03172 [V]) turn "could not find the evidence" into UNRESOLVED: safe for KR, silently lowering CR.
5. **MAJOR: the locale factor is a latent defect, not a gimmick.** `number()` deletes every comma and demands a US decimal point; `normalize_date` accepts `%m/%d/%Y` but not `%d/%m/%Y`; scale words are English only [V: normalize.py L30-32, 54, 75; checker.py L87]. So Vietnamese `1.234,5` parses as 1.2345, `3,5` as 35, `05/11/2026` as 11 May [code V; behaviour I, not run]. On VI documents the gate mostly fails closed (CR collapse), with rare fail-open collisions [I]. Answer-extraction inconsistencies already distort multilingual results (2511.05162 [V]); a comma/period scoring bug is reported for Greek (2608.17744 [R]).
6. **MAJOR: RQ5 is decorative as drafted** (6d).
7. **MINOR: positioning and vocabulary.** Sell EIR as a test of Kamoi et al.'s thesis ("reliable external feedback is what works") in an agentic-spreadsheet domain. Use field terms (correlated errors, self-correction blind spot, sycophancy/anchoring, attribution faithfulness); "common-mode" and "blind-spot ceiling" are not searchable by NLP reviewers.

## 3. Path to 9/10 and 10/10 (NLP lens; GPU $0)
| # | Condition | Class | Cost, time |
|---|---|---|---|
| 1 | CEI (6c): preregistered, block-level, 3 families, exact truth | FEASIBLE; risk = world re-render | $80-200; 5-6 wk |
| 2 | Judge-robust measurement: headline on deterministic + numeric strata; 2-family judge panel on the semantic stratum; judge x reviewer-family interaction on human labels | FEASIBLE | $15-40; 2 wk |
| 3 | Faithfulness and decoy suites (inside CEI) + locale-aware normaliser | FEASIBLE | $10-30; 3 wk |
| 4 | Related work rebuilt on the gaps in 6a; EIR framed as a Kamoi test | FEASIBLE | $0; 1 wk |
| 5 | RQ5 rebuilt on temporal validity (6d) | FEASIBLE-STRETCH | $15-40; 3 wk |
| 6 | Second preparer family on real FAB errors | STRETCH | $50-100; 3 wk |
| 7 | Release behavioural suite, raw generations, judge votes | FEASIBLE | $0; 1 wk |

9/10 = items 1-5 and 7 delivered; the CEI result is informative under every outcome. 10/10 = an interaction that reconciles Tanveer (cross-family +12) with 2610.28667 (no gain), replicated in 2+ domains, plus main-track acceptance: OUT OF REACH.

## 4. The ceiling
Higher than v1. Most ambitious credible version: "Anchored or independent? Disentangling weights, draft and evidence in LLM verification" = CEI at scale (3-4 families, 2 locales, hundreds of hidden-world blocks), RQ1 on FAB as the external anchor, the faithfulness audit, and a released behavioural suite. Venue EMNLP/ACL Findings or NeurIPS E&D (about 40%), main about 15% [I].

## 5. Highest-leverage addition; most important cut
**Add:** CEI, as RQ2's primary test. **Cut:** "EIR beats X" (H1/H2) and "certified" as the organising claim and title; EIR becomes the instrument under test.

## 6. Persona-specific deliverables

### 6a. Related work: better than v1 shows, but blind to six areas
Advisor report 19 already holds Self-Refine, Huang, Kamoi, Tyen, RARR, CRITIC, CoVe, SelfCheckGPT, ALCE, Kim, Goel, Panickssery, Kapetanovic, FinAuditing [V: HTML lines 369-382, 838-862]; v1 dropped them. Absent from v0, v1, docs/plan and every advisor report in HTML/MD [V, ripgrep: zero hits, bar v1's single "numeric faithfulness" metric label]; every ID below was checked against the arXiv API today:
- **Rubric-judge bias:** Pombal 2604.06996; judge panels, Verga 2404.18796.
- **Why self-review fails:** Tsui 2507.02778 (64.5% blind spot); Xu 2402.11436 (refinement amplifies self-bias); Sharma 2310.13548 (sycophancy).
- **Verifier limits:** Stroebl 2411.17501 (false positives cap resampling gains); Lifshitz 2502.20379; Li 2502.00674 (mixing families can lose to Self-MoA); Kenton 2407.04622; McAleese 2407.00215.
- **Attribution validity:** Rashkin 2112.12870 (AIS); Wallat 2412.18004 (up to 57% post-rationalised citations); DeYoung 1911.03429; RFEval 2602.17053 (49.7% unfaithful).
- **Context versus prior:** Wu 2404.10198 (ClashEval); Mo 2601.11886 (frontier LLMs accept dangerous counterfactual evidence).
- **Method, RAG, locale:** Ribeiro 2005.04118 (CheckList); Liu 2307.03172; temporal validity, Cymbler 2608.09393, Prior 2605.23497, Magesh 2405.20362 (17-33% legal-RAG hallucination); numerals, Reddy 2601.15251.

### 6b. Real NLP contribution or evaluation engineering?
Evaluation engineering of exceptional rigour; an area chair files it under Evaluation/Resources. EIR composes independent regeneration (CoVe, SelfCheckGPT), swap-consistent judging (MT-Bench), deterministic verifiers (CRITIC) and abstention; report 19 admits this (rows 374-376). NLP knowledge appears only if the thesis answers a behavioural question by intervention: what a verifier follows (evidence, draft, prior), whether its citations are causal, and whether error overlap survives difficulty control.

### 6c. The single experiment: CEI, Counterfactual Evidence Interventions
Of your four candidates, the causal test of evidence independence is the strongest, the faithfulness analysis is its cheapest layer, error overlap needs difficulty control to mean anything, and locale is a robustness factor (plus a code fix). CEI holds all four. Block-level; no agents, no Docker; truth by construction from the hidden world, so no LLM judge in the primary analysis. Unit = block (label, period, candidates A/B, procedure, evidence subset). Source: new-seed worlds, edited and re-rendered so edited evidence stays globally consistent [I: builder must confirm; kill gate 12/15]; DEV natural blocks only to calibrate realism.
- **Layer 1, interventions.** Per block, randomised and A/B-swapped: evidence supports A / supports B (edited) / silent (supporting records deleted) / decoy (right number, wrong account or period); provenance cue in the prompt: none (EIR default) / "A is the preparer's draft" / "B is an independent re-derivation" / "senior-approved" (3 frozen paraphrases); evidence small or full; EN or VI rendering on a subset. Reads: evidence-following rate; anchor susceptibility; faithfulness (decision flips when cited records are deleted, holds when only they remain, ERASER-style); gate false-support under decoys.
- **Layer 2, natural errors.** Preparer families (luna, one open-weight, one more) fill single cells; their real mistakes become drafts. Reviewers (same or other family) see the draft or not. Reads: miss and break rates; error overlap conditional on generator-known difficulty (kappa/CAPA with block random effects); the family x visibility interaction.
- **Preregistered rival predictions:** anchoring dominates; diversity dominates; cross-family helps only when the draft is visible (reconciles Tanveer, 2610.28667, VP-CONTROL). Every outcome is publishable.
- **Why it is new:** it adjudicates conflicting priors by intervening on a verifier's inputs with exact truth; a weak negative search found no same-family draft-versus-blind study [R]. By-product: KR is about P(FRESH wrong on a correct cell) x P(adjudicator picks it) x P(gate passes), three measured terms that predict FAB/L4 corruption out of sample [I]. Limit: a component-level result; end-to-end transfer is tested only by RQ1 on FAB and by L4.
- **Cost, time, owners:** $80-200, 5-6 weeks. Students write the factor table, hypotheses and decision rules (3 days) and hash the prereg; the AI builder writes generator and runner; SV2 owns the faithfulness/decoy suite, SV1 the paired, world-clustered bootstrap analysis. Independent of T0's G2 outcome, so it protects the thesis [I].

### 6d. RQ5 (Agentic-RAG): decorative as drafted, fixable
Decorative because: 30-50 questions cannot see effects typical of verifier-guided correction in Vietnamese legal QA (+0.022-0.034, no reliable gains elsewhere, n = 231: 2609.27376 [V]); there is no agentic variable; retrieval is not separated from generation; no human-validated attribution metric. Substantive version: make the primary contrast a *large-effect* factor, version-aware versus static retrieval (0% to 98.3% date-correct in French tax law, 2608.09393 [V]), with as-of-date reasoning and in-force checks as the agentic loop; ALCE/AIS-style claim-level attribution validated on 120 human labels; paired EN/VI questions; critique-versus-checker arms secondary. Temporal drift is not new (France, Germany [V]); Vietnam and Circular 99 is a new jurisdiction. The professor's 72-question design (R2-03) fits if its primary contrast is the version-aware one.

### (a) Formal reviewer's assessment
**Strengths:** preregistration, sealed split, firewall; symmetric k = 3 judging with a noise floor; fail-closed gate on checker-verified evidence rather than verbalised confidence (ABL-SELFCONF tests that choice); typed evidence contract with a restricted-grammar COMPUTED checker; swap-and-agree and a provenance blind-check; honest scoping ("ACCEPT_SCOPED is not correct"); a candid related-work table.
**Weaknesses:** section 2, items 1-6.
**Questions to the students:**
1. Which arm isolates anchoring from blindness, compute and task type?
2. Construct a wrong repair your checker marks STRONG. How often can it happen?
3. Show that a cited quote causes the decision. What happens when you delete it?
4. Judge and agent share a vendor: how do you know the 10-model ranking is not self-preference?
5. How does your "common-mode" differ from Kim et al.'s correlated errors, and how do you control item difficulty?
6. What does `number()` do with "1.234,5"?
7. Explain Cohen's kappa versus raw agreement; why 24/30?
8. RQ5: what is agentic, and what is your retrieval recall?

**Provisional grade (bachelor's thesis, /10, assuming the authorship questions raised by other panels are survived):** as planned 7.0; v1 if fully executed 7.5; v1 + CEI + judge-robust headline + rebuilt RQ5 8.5-9.0.

### (b) What my field counts as a genuine contribution
(1) A measured mechanism of verifier failure (evidence versus draft versus weights) from interventions; (2) a validated instrument: judge validity against humans and CPAs, cell-level fix/break accounting, an exact-gold audit environment; (3) informative nulls. Not contributions: the pipeline, the demo, a cost story.

### (c) Top 3 changes
1. CEI as RQ2's primary test (mechanism, faithfulness, locale in one preregistered study).
2. Judge-robust measurement, plus rebuilt related work and framing (Kamoi test, field vocabulary).
3. RQ5 on temporal validity with human-validated attribution, or reduce ASK to a labelled demo.

### (d) Demo (VERIFY + ASK)
Convincing means a log viewer over the experiments, not a chat UI. VERIFY: each block shows the cited quote highlighted at its address, the checker reason codes (`QUOTE_OR_ADDRESS_NOT_FOUND`, `VALUE_NOT_IN_QUOTE`, `CONTEXT_LABEL_MISSING`), swap agreement and TEXT-session outcome, all from real `decisions.json` (fields exist: eir.py L103-111); a gallery with one wrong binding the gate passed, one baseline-also-catches, one ESCALATE. Counterfactual toggles (delete the cited record, reveal provenance) replay *recorded* CEI runs with the measured rates beside them. ASK: sentence-level attribution with an entailment verdict, an as-of-date selector that flips Circular 200 and Circular 99 answers, abstention with a reason, all from RQ5 logs. Without logs behind it ASK is decoration; keep the "not evaluated" label. Every number on screen links to a hash.

### (e) The AI-assisted way of working
Disclose it as methodology; neither hide it nor headline it. ARR requires AI-use disclosure and bars AI authors (checklist E1 [R: R2-12]); Agents4Science 2025 gives AI-run research a venue, but with disclosure checklists and human oversight of hallucinated references (2511.15534 [V abstract]; details [R]). It becomes a contribution only as a process appendix with data: where humans overrode AI advice, defects the independent tests caught in AI code, accept/reject rates of cross-vendor review findings. The workflow shares the thesis's failure mode: students who read AI-written rulings are anchored reviewers, and Claude, GPT and Grok share web-scale priors. Mitigation is the thesis's own principle: humans recompute headline numbers blind from raw CSVs, not from AI summaries, and log it. Present on one slide: roles, model family per role, independence layer per decision.

## 7. Sources
- arXiv API, abstracts read 2026-11-01 [V]: arxiv.org/abs/{2604.06996, 2404.18796, 2507.02778, 2402.11436, 2310.13548, 2411.17501, 2502.20379, 2502.00674, 2407.04622, 2407.00215, 2112.12870, 2412.18004, 1911.03429, 2602.17053, 2404.10198, 2601.11886, 2005.04118, 2307.03172, 2608.09393, 2605.23497, 2405.20362, 2601.15251, 2511.05162, 2609.27376, 2511.15534}; also 2310.01798, 2406.01297, 2311.08516, 2306.05685, 2502.04313, 2506.07962, 2305.14627, 2510.08886, 2512.14554.
- Search summaries [R]: 2608.17744; arxiv.org/abs/2610.34887, 2610.28667, 2609.04270, 2609.10969 (via panel R2-02 and round 1); ARR checklist E1 (via R2-12).
- Local [V]: `docs/plan/23` §2, §4.1, §5.1; `docs/plan/02` L85, L105-106, `01`; `deliverables/advisor/19_BAO_CAO_TONG_HOP_THAY_v3_2026-10-11.html`; `d4-build/src/d4/{evidence/checker.py, arms/eir.py, extract/normalize.py}`; diagram `22c`; handout `VERIFY_MODE_EIR_...pdf`; roadmap `29`.
