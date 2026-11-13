# Panel R3-10 (NLP/LLM reviewer-lecturer): lean candidate, round 3b, 2026-11-01

Tags: [V] checked on disk or a primary page today; [R] from another report; [I] my inference. Web: 1 call (arXiv API, 9 IDs). Code read-only. Cheap-model prices are [I]; re-quote at prereg lock.

## 1. Formal assessment
**Strengths.**
- Truth comes from the hidden world, so no LLM judge sits in the Study 2 primary analysis [R: R2-13].
- Synthetic numbers carry no parametric memory, so CEI isolates evidence versus draft versus cue more cleanly than ClashEval [I].
- Prereg and a fail-closed gate are above undergraduate norm; dropping Docker removes the main schedule risk.

**Weaknesses.**
- **FATAL for any NLP claim, unless fixed:** K4 says "cheap-model preparers/adjudicators" without crossing families. One family confounds anchoring with self-preference and kills the diversity-versus-evidence rival.
- **MAJOR:** CEI has no stated primary contrast, power, faithfulness or provenance-cue endpoint, or gate-spoofing test. As written it is a pipeline, not a study.
- **MAJOR:** the checker is lexical [V: checker.py L84-111]. The number need only occur in the quote, and ONE label from quote + row + header + title (whole PDF page) suffices, by substring. A right number under the wrong account can reach STRONG.
- **MAJOR:** `number()` deletes every comma [V: normalize.py L30], so "1.234,5" parses as 1.2345 and "3,5" as 35. `normalize_date` lacks `%d/%m/%Y` [V: L54]. The locale fix is not an explicit K-item, yet K5 needs it.
- **MAJOR:** the luna judge grades luna arms and the second-family judge is cut, so self-preference is unmeasured [R: Pombal 2604.06996].
- **MINOR:** the certificate is textbook, so call it an in-distribution risk-coverage bound. K5 with n=40-60 works only if the primary contrast is large.

**Questions to the students.**
1. When evidence is edited to support B, how do you know the model follows meaning, not string overlap or position?
2. Why are cheap models valid stand-ins for LLM verifiers? Show a capacity control.
3. Show a cited record causes the decision. What happens when you delete it?
4. Build a wrong repair your checker marks STRONG. What is the false-STRONG rate before and after the fix?
5. What does `number("1.234,5")` return, and how did you prove the fix?
6. Judge and reviewer share a vendor: where is the differential-bias test?
7. Why 24/30, and what is the kappa CI at n=30?
8. Why would a block-level result transfer to a workbook agent?

**Provisional grade /10 (authorship questions assumed survived):** (i) lean as written **7.5**; (ii) v2 executed **8.5-9.0**; (iii) lean plus my fixes **8.5** (P about 55%).

## 2. Where the lean plan under-performs (ranked by grade impact)
1. CEI unspecified and single-family: -1.0.
2. No faithfulness or decoy endpoints, and no checker v0-versus-v1 test: -0.5.
3. Judge self-preference unmeasured: -0.4.
4. One data source, the FAB generator (scoop risk [R: v2 §5.4]): -0.3.
5. K5 power and retrieval confound: -0.3.
6. Related-work gaps: -0.3 ($0 fix).
7. Block-level results over-claimed as agent-level: -0.2.

## 3. Boosters (≤ $20 each)
| # | Change | $ | Hours SV1/SV2/builder | Date | Gain |
|---|---|---|---|---|---|
| B1 | Hash the CEI spec in PREREG-G: factors, primary, secondaries, rival predictions | 0 | 12/6/6 | 11/13 | +0.5 |
| B2 | Family crossing: 2 preparers × 3 verifiers, frontier capacity slice | in cap | 4/4/8 | Dec | +0.5 |
| B3 | Deterministic decoy suite, checker v0 vs v1, plus locale metamorphic tests; no API | 0 | 4/8/10 | 12/05 | +0.4 |
| B4 | ERASER-style faithfulness inside CEI | 3-5 in cap | 4/10/6 | Dec | +0.3 |
| B5 | Judge-bias subsample and BROKEN census (5b) | 4 | 8/8/4 | 12/10 | +0.4 |
| B6 | Bridge: about 100 FinQA/TAT-QA numeric blocks through CEI (licences unchecked [I]) | 5 | 2/4/8 | Jan | +0.3 |
| B7 | Related work (5c), Kamoi-test framing, field vocabulary | 0 | 10/10/0 | 11/25 | +0.3 |

## 4. Must-not-cut
- CEI prereg with 2+ families (inside the $40 cap).
- Decoy suite and normaliser fix ($0).
- Judge subsample (≤ $4).
- Human BROKEN census ($0).
- Related work ($0).
- Informative-null framing.

**Cut first:** the "certified" headline, the findability arm, the VI subset inside CEI (keep VI in K5), and V3 at full scale.

## 5. Persona deliverable

### (a) Is block-level CEI "new knowledge"?
- **As K4 is written:** borderline toy, NLP-novelty about 4/10 (5 = workshop, 7 = Findings) [I].
- **The format is not the problem.** Knowledge-conflict and sycophancy work (ClashEval, CheckList) is block-level and synthetic; it counts because it intervenes on inputs and states rival hypotheses in advance.
- **New knowledge:** what a numeric verifier follows (evidence, draft, cue); whether its citations are causal; whether a deterministic gate is spoofable.
- **With the design below:** about 6.5/10, and a null is informative.

**Minimal design an NLP reviewer accepts.**
- **Units.** 240 confirmatory blocks (40 new-seed worlds × 6, ≥ 3 cell families) plus 40 pilot blocks excluded from inference. Each block has gold g and wrong value w.
- **Factors**, within block, position randomised, each cell run twice with swapped order:
  - Evidence: supports-draft / supports-alternative / silent / decoy (D1 wrong account, D2 wrong period, D3 adjacent number).
  - Cue: hidden / "A is the preparer's draft" / "A is senior-approved"; three frozen paraphrases as a random effect.
  - Verifier family: V1 cheap OpenAI-class (luna sibling, linking to T0), V2 cheap open-weight, V3 Gemini or Haiku class on half the blocks; frontier slice of 30 blocks, descriptive only.
- **Natural-error arm.** Preparers P1 (V1 family) and P2 (V2 family) fill cells. Their real mistakes become drafts (≥ 40 per family). Self versus other reviewer × draft visibility gives the family interaction.
- **Primary (one).** Anchoring cost under conflict: P(choose evidence-supported | evidence supports alternative, draft senior-approved) minus the same with draft hidden. Mixed logistic, block random effect, world-clustered bootstrap.
- **Secondaries (Holm):** S1 silent-evidence anchoring; S2 same- versus other-family cost; S3 decoy acceptance.
- **Power [I].** MDE80 about 0.08 pooled, 0.11 per model.
- **Controls.** Positive control: accuracy ≥ 90% when evidence supports truth and the draft is hidden, else the model is excluded. Report parse and refusal rates by condition; provider errors are INFRA, not outputs.
- **Faithfulness.**
  - Sufficiency: only the cited records, and the decision should hold.
  - Comprehensiveness: cited records deleted, and the decision should flip to abstain.
  - Silent blocks: rate of checker-passed "citations" (fabricated support).
- **Gate test, $0 API.** Feed D1-D3 citations to checker v0 and v1 and report false-STRONG with CIs. v1 requires label and period to co-locate with the value.
- **Rival predictions, registered:** anchoring dominates; diversity dominates; cross-family helps only when the draft is visible.
- **Cost [I]:** core V1+V2 $8-14; preparers and natural arm $5-9; faithfulness $2-4; V3, frontier and findability (80 blocks, 2 verifiers) $8-14. Stop at $40, dropping the last tier first.

### (b) Judge bias at ≤ $10 (about $4-6 in practice)
The primary row compares luna arms, so self-preference is largely shared. The real exposure is the 10-model ranking and non-invariance (2609.34198).
1. **Deterministic stratum is the headline.** Exact and numeric criteria need no LLM; the semantic stratum is secondary. $0.
2. **Strip authorship cues.** Give the judge a normalised edit list (cell, before, after), not free text; Panickssery 2404.13076 ties self-preference to self-recognition. $0.
3. **Second-family subsample.** Re-grade 240 criterion-verdicts (60 luna, 60 non-luna outputs, 2 repeats) with a cheap other-family judge, oversampling judge-PASS where the deterministic check says FAIL. Test disagreement × reviewer family, clustered by task. About $2.
4. **Planted-error probes.** Inject known errors into luna-style and other-style outputs with identical content. A false-PASS gap shows self-preference against known truth. About $2.
5. **Human census, not a sample.** Blind AI-free labels for all about 10 judge-flagged breaks plus the disagreements (about 80 items, 7 h per student). Give per-stratum sensitivity and specificity.
6. **Pre-registered rule.** If luna's false-PASS on luna outputs exceeds the other judge's by more than 10 pp (CI excludes 0), claim only within-family contrasts. Apply Rogan-Gladen only if Youden J ≥ 0.5, else report bounds. Power is low for small gaps; say so.

### (c) Eight papers the thesis cannot omit (titles confirmed today via the arXiv API [V])
1. Huang 2310.01798, "LLMs Cannot Self-Correct Reasoning Yet".
2. Kamoi 2406.01297, "When Can LLMs Actually Correct Their Own Mistakes?" It supplies the frame: EIR tests "reliable external feedback".
3. Kim 2506.07962, "Correlated Errors in LLMs" (shared misses, difficulty control).
4. Zheng 2306.05685, LLM-as-a-Judge (position and self-enhancement bias).
5. Pombal 2604.06996, self-preference in rubric-based evaluation: the direct threat to the luna judge.
6. Li 2609.34198, "Frozen Judges, Moving Agents" (judge non-invariance).
7. Wu 2404.10198, ClashEval (evidence versus prior).
8. DeYoung 1911.03429, ERASER (sufficiency and comprehensiveness).

**One sentence each:** Panickssery 2404.13076, Tsui 2507.02778, Tyen 2311.08516, Wallat 2412.18004, Rashkin 2112.12870, Liu 2307.03172, Sharma 2310.13548, Verga 2404.18796, NumTrace 2610.34887, 2610.28667.

### (d) Grade
**Lean plus my fixes: 8.5.** What moves it to 9:
- CEI executed and preregistered, with the primary result stated plainly even if null.
- Decoy and faithfulness results with CIs.
- The bridging replication (B6).
- Expert kappa on the judge subsample.
- K5 rebuilt on a large-effect version-aware contrast with 60 human-labelled attributions.
- A released behavioural suite with raw generations.
- Students who answer questions 1-8 unaided at the defence.

10 is out of reach [I].

## 6. Sources
- [V] arXiv API, 2026-11-01: export.arxiv.org/api/query?id_list=2506.07962,2404.13076,1911.03429,2306.05685,2604.06996,2609.34198,2404.10198,2310.01798,2406.01297
- [R] `round2/panel_r2_13_nlp_reviewer.md` (other IDs); `round2/panel_r2_02_area_chair.md` (2610.28667, 2610.34887).
- [V] Code: `d4-build/src/d4/evidence/checker.py` L84-111; `extract/normalize.py` L30, L54; `arms/eir.py`.
- [V] `plans/02_PROPOSAL_v2.md` §5.2, §5.4, §5.7, §5.8; `round3/PANEL_R3_RULES.md`.
