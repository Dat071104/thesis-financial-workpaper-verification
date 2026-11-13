# Panel 05 (senior ML engineer, post-training): P2 / P3 / L5 and overall verdict

Labels: VERIFIED = primary page fetched today; REPORTED = secondary or aggregator source; INFERENCE = my estimate. Gaps: OpenAI's own terms pages returned HTTP 403, so the OpenAI wording is only REPORTED. I did not run any experiment.

## 1. Verdict
Fine-tuning a student on Sonnet 5.5 traces is **not allowed without Anthropic's written authorization**, so that exact plan is dead. L5 is technically feasible with an open-weight teacher, but it adds little ML value to this thesis. Cost is not a selling point, because the API adjudicator already costs about one cent per task. On-prem privacy is the only real story, and it only works if the whole pipeline runs on-prem. L5 is worth doing only in a cheap tier (no GRPO) and only after L4 exists. The most defensible "ours" is L4 plus an adjudicator-scaling study, with SFT as a bonus.

## 2. Legal (done first)
- **Anthropic Usage Policy** (https://www.anthropic.com/legal/aup, VERIFIED). Under "Do Not Abuse Our Platform": "Use outputs to train an AI model (e.g., 'model scraping' or 'model distillation') without prior authorization from Anthropic". The page shows effective date "Nov 12, 2026". That is after today, so it is probably a scheduled revision. An aggregator reports the same clause in a May 2026 version (REPORTED). The clause has no "competing" qualifier and no academic exception.
- **Anthropic Commercial Terms D.4** (https://www.anthropic.com/legal/commercial-terms, VERIFIED, effective Jun 17 2025): the customer may not "access the Services to build a competing product or service, including to train competing AI models". Read alone, a non-commercial task-specific verifier arguably does not compete. The AUP clause is broader, so the safe reading is "needs authorization".
- **Anthropic Consumer Terms** (https://www.anthropic.com/legal/consumer-terms, VERIFIED, effective Oct 8 2025): no use "to develop any products or services that compete with our Services, including to develop or train any artificial intelligence or machine learning algorithms or models".
- **OpenAI** (REPORTED only, via https://conductatlas.com/platform/openai/terms-of-use-row/): Terms of Use bar using Output "to develop models that compete with OpenAI". The scope for a narrow verifier is ambiguous. Treat gpt-6-luna logs as non-trainable too.
- **OpenRouter** (https://openrouter.ai/terms, VERIFIED): §5.1 says you must "comply with the applicable terms for each Model", and §5.5 says you are solely responsible for violations. Routing through OpenRouter is no loophole.
- **Published FAB trajectories** of Opus 5.5 and the other nine models are also provider outputs. Do not train on them.
- **What is allowed:** using Sonnet 5.5 as a judge or evaluator, not as a data source. Judge-2 is fine.
- **Safe route:**
  1. Use an open-weight teacher. DeepSeek V4 Flash is MIT (VERIFIED, https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash). GLM-5 is MIT (VERIFIED, https://huggingface.co/zai-org/GLM-5). Qwen3.5 is Apache 2.0 (VERIFIED, https://huggingface.co/Qwen/Qwen3.5-9B). Kimi is modified MIT, and Gemma 4 and Mistral Small 4 are reportedly Apache 2.0 (REPORTED, https://datanorth.ai/blog/the-best-open-source-llm-in-2026).
  2. Or ask Anthropic in writing for research authorization.
  3. Or skip the teacher entirely. L4 has exact gold, so self-generated rejection sampling or pure RLVR needs no teacher.

## 3. Top weaknesses and risks (ranked)
1. **FATAL for the cost story.** gpt-6-luna costs $0.10/$0.50 per M tokens. A whole agent run is $0.027–0.038, and one adjudication session is about 0.3 run, roughly $0.01 (`docs/plan/08`, VERIFIED locally). A claim like "8B matches the API adjudicator at x% of cost" saves under one cent per task. One H100-hour costs more than 100 adjudications. Drop the cost claim and keep only "on-prem".
2. **MAJOR: the on-prem story is incoherent.** The expensive and error-prone parts are FRESH (agentic re-derivation) and the grader. An 8B adjudicator does not make the pipeline private. Either show a fully local pipeline, or call it a "local adjudication module" and be honest.
3. **MAJOR: gold derivation is not built.** Hidden-world truth exists, but no one has mapped it to the cells of each workpaper type. This is the critical path for L4 and L5. INFERENCE: 2–3 weeks of AI-builder work for 2–3 cell types, with human spot-audit of about 30 gold cells.
4. **MAJOR: synthetic-to-real shift.** Injected errors are not the errors FRESH or W0 actually make. Fix: generate blocks by running the real agent on new seeds (luna at about $0.04/run, so 300 runs cost about $12), and take gold from the world only where it is derivable. Evaluate on human-labelled real DEV/PILOT blocks.
5. **MAJOR: reward hacking** (see §4).
6. **MAJOR: the human bottleneck.** Both graders already face 25–35 hours each. L5 must not add human labelling.
7. **MINOR:** Qwen3.5-4B/9B show 80–82% hallucination on AA-Omniscience (REPORTED, https://artificialanalysis.ai/articles/qwen3-5-small-models). Citation fabrication is exactly the failure mode here, but the deterministic checker catches it.

## 4. Concrete optimal plan
**Students.** Qwen3.5-9B (main) and 4B (smoke and GRPO), Apache 2.0, March 2026 (REPORTED, https://rits.shanghai.nyu.edu/ai/qwen-3-5-small-models-9b-parameters-that-beat-120b). The model card claims 201 languages and dialects but does not name Vietnamese (VERIFIED page text; Vietnamese ability is INFERENCE). Gemma 4 (12B class) is the alternative. I found no verified Vietnamese-specific small model for 2026.

**Data.**
- Size (INFERENCE, with no primary reference): about 3–6k filtered blocks for SFT, and 2–4k prompts for RL. Roughly 1k high-quality traces is already enough to teach format and citation style; more helps the hard strata.
- Source: run FRESH and a W0 producer on about 150–300 new L4 binders. Align, build blocks, and keep gold only where the world gives it.
- Hold out entire binders and one workpaper type for test, to stop generator-artifact learning.
- Randomize A/B order and train on both orders.
- Teacher traces come from DeepSeek V4 Flash, or from the student itself. Accept a trace only if the choice equals gold and the citations pass the checker. Rejection sampling of this kind is reported to rival GRPO on math (REPORTED, arXiv 2504.11343, per a course summary). That is a lead, not a verified result.

**Training.**
- SFT with LoRA on the filtered traces, then GRPO.
- Reward = correct choice × deterministic checker pass (VALUE and COMPUTED only) − λ × (repairing a gold-correct cell).
- Leave the LLM-judged TEXT check out of the reward. It is noisy and hackable.
- Hack mitigations:
  - Add an abstain/keep-W0 option with a calibrated reward, or the policy collapses to "always keep".
  - Require the cited quote to contain the claimed value tokens, and COMPUTED expressions to reference quoted values, so tautologies do not pass.
  - Cap length. Add canary blocks with no evidence.
  - Evaluate on held-out binders with the checker-version frozen.
- Alternatives: DPO on (accepted, rejected) pairs is cheap and stable. Pure RLVR from the base model works as an ablation.

**Tiers** (INFERENCE for GPU-hours; prices VERIFIED on https://www.runpod.io/pricing, H100 SXM $2.69 community / $3.99 secure, A100 SXM $1.39–1.79, L40S $0.79–1.09; Lambda https://lambda.ai/pricing H100 SXM $3.99–4.29, A100 SXM 80GB $2.79):

| Tier | Contents | GPU-hours | Cost |
|---|---|---|---|
| 0: no training | Prompt 4B, 9B, 30B-class open models, and luna/Sonnet as adjudicators on L4 plus real DEV blocks. Scaling curve and CR/KR on blocks. | 0 | under $15 API |
| 1: smoke | 4B LoRA SFT on 300 traces plus 20 GRPO steps (L40S/A100). Validates the pipeline. | about 10 | $15–40 |
| 2: main | 9B LoRA SFT (6–10 H100-h), then 4B or 9B GRPO 200–300 steps (40–70 H100-h), plus evals and teacher API. | 60–90 | $200–400 |
| 3: repeat | Second seed or ablation (SFT-only vs SFT+GRPO). | 40–60 | +$150–250 |

Tier 2 alone costs about as much as the entire API programme ($125–260). It is spent only after Tier 0 and the data audit pass.

**Timeline.** All code is by AI builders (spec → builder → independent tester → ruling).
- **Before 11/19, doable:** the legal memo, the L4 spec and a prototype (about 20 binders, gold for 2–3 cell types, 30-cell human audit), and Tier 0 on DEV blocks if T0 logs exist. Nothing trained.
- **Not doable before 11/19:** SFT or GRPO. T0 owns the humans and the builder attention.
- **INFERENCE for the rest:** L4 at scale and Tier 1 by early December, Tier 2 SFT by mid-December, GRPO plus eval by late January to February 2027, paper draft by March 2027.

## 5. What to cut
- Cut Sonnet 5.5 as teacher, GRPO as a day-one commitment, the "x% of cost" claim, V1 (FAB-VN generator localization: a large build with weak science), and V2/V3 as fine-tuning targets.
- Keep Vietnamese as a small add-on only: a test set of about 30–50 Vietnamese vs English blocks for cross-lingual robustness of the adjudicator, if the owner wants the angle. Do not fine-tune for it.

## 6. Answers to the draft §5
**Q4 (Vietnamese).** For my lens it is a gimmick unless it is real data (V2) used as an evaluation set. Fine-tuning Vietnamese variants has no verified base to stand on.

**Q5 (teacher–student).**
- **Feasible:** yes, with an open teacher or no teacher.
- **Legal:** not with Sonnet 5.5 or luna.
- **Worth it:** moderately. The result is impressive only as "small local adjudicator closes most of the gap to the frontier adjudicator at lower corruption on held-out binders and real blocks". It is not impressive as a cost saving.
- **Minimum viable experiment:** Tier 0 plus a Tier 1 LoRA-SFT-only run on 9B, with blocks from L4 and one real-DEV transfer test.
- **Cheaper alternative if fine-tuning is not worth it:** an adjudicator-scaling study (Tier 0). It is nearly free and publishable inside the L1 and L4 story.

## 7. Overall final product verdict (ML lens)
**Finished thesis under each G2 outcome:**
- **GO:** a full confirmatory study. FINAL has 22 tasks and about 34 errors, so H1/H2 will likely read INCONCLUSIVE or marginal. It is a solid but small applied study.
- **INCONCLUSIVE:** a narrower P5, with the same power ceiling.
- **NO-GO:** RQ1 plus a validated grader plus a demo. For a master's application this is thin: measurement only, with no artifact that is clearly the authors' own, unless L4 plus Tier 0 is added.
- **BLOCKED:** a grader-reliability paper.

**Strongest claims.**
1. Human-validated agreement of the FAB grader. The paper reports none (REPORTED in the draft).
2. Fix/break rates (CR/KR) of 10 reviewers via replay.
3. The deterministic evidence-checker gate with typed citations.

**Weakest claims.**
1. EIR beats review at n = 22.
2. Any cost or on-prem claim.
3. Generalization beyond one cheap backbone (luna) and one benchmark with 6 binders.
4. Synthetic-to-real transfer if L5 is added.

**Score from my lens.**
- Current plan: **4.5/10**. It is rigorous and honest, but it is evaluation-only with no trained artifact.
- Best upgraded plan (L1 + L4 + Tier 0 scaling study + Tier 1/2 SFT, with GRPO only as an optional ablation): **6.5–7/10**. It could reach 7.5 if GRPO plus held-out transfer works, but I would not budget for that outcome.
- The dominant risk to either score is the gold-derivation build.

## Sources
- https://www.anthropic.com/legal/aup
- https://www.anthropic.com/legal/commercial-terms
- https://www.anthropic.com/legal/consumer-terms
- https://openrouter.ai/terms
- https://conductatlas.com/platform/openai/terms-of-use-row/
- https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- https://huggingface.co/zai-org/GLM-5
- https://huggingface.co/Qwen/Qwen3.5-9B
- https://www.runpod.io/pricing
- https://lambda.ai/pricing
- https://artificialanalysis.ai/articles/qwen3-5-small-models
- https://rits.shanghai.nyu.edu/ai/qwen-3-5-small-models-9b-parameters-that-beat-120b
- https://datanorth.ai/blog/the-best-open-source-llm-in-2026
- Local: `docs/plan/08_BUDGET_INVENTORY_2026-10-10.md`, `docs/plan/31_ROADMAP_2026-10-23.md`
