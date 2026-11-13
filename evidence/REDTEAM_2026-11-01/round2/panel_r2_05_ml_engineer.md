# Panel R2-05 (ML engineer, post-training): training track for D4 v1

Labels: VERIFIED = primary page or file read today; REPORTED = secondary or search summary; INFERENCE = my estimate. No experiments run; no sealed path opened.

## 1. Score of v1: 6.0/10 (round 1: 4.5, +1.5)
v1 adopted my round-1 fixes: open-weight or no teacher, cost claim dropped, real-agent errors, held-out binders, abstain option, training gated on L4. It stays at 6.0 because its training track is a cost table, not a design, and the problems below are open. With the §6 track I would score the package 7.5.

## 2. What is still wrong in v1
1. **MAJOR, interface mismatch.** The EIR adjudicator gets the whole evidence index D as JSON in one prompt (VERIFIED: `arms/eir.py` sets `context['D']=index.payload`; `llm/client.py` sends it). A 4-9B student cannot train on or run that. It needs a retrieval front-end (top-K records), which changes what is tested. Add an arm "luna with retrieved-K vs full D".
2. **MAJOR, GRPO-first economics.** Rejection-sampling SFT is competitive with GRPO/PPO (arXiv 2504.11343, VERIFIED abstract). In finance-citation training, SFT alone had the lowest citation F1 (about 3x more citations, mostly unsupported) while DPO and GRPO fixed it (arXiv 2609.36856, VERIFIED abstract). So: checker-filtered SFT, then on-policy DPO, then gated GRPO.
3. **MAJOR, tooling risk unmentioned.** Qwen3.5-9B is a Gated DeltaNet hybrid, thinks by default, needs transformers v5. Unsloth's page says vLLM fast inference is unsupported for Qwen3.5 RL and discourages QLoRA (VERIFIED pages, possibly stale). TRL release notes list Qwen3.5 fixes (REPORTED). v1 has no fallback.
4. **MAJOR, legal residue.** If luna writes the training workbooks, they are OpenAI outputs used as training inputs. Use open-weight producers; luna only as test input. DeepSeek's Terms of Use §4.2(3) allow outputs for "training other models (such as model distillation)" (VERIFIED, updated 2026-03-27); separate API terms not found.
5. **MAJOR, real-data transfer is unmeasurable.** Real DEV/PILOT truth is criterion-level judge/human labels (about 80 human-labelled items, `23` §5.6, VERIFIED) on 23 tasks. Only a descriptive system-level bridge is possible; claims must rest on held-out L4 axes.
6. **MAJOR, no pre-registration or null control.** Random rewards lifted Qwen2.5-Math by 21.4 points (arXiv 2506.10947, VERIFIED abstract).
7. **MAJOR, L4 run count.** "300 runs, $12" fits evaluation. Training needs about 1,500 producer runs (INFERENCE: $50-80, 100+ machine-hours at T0's pace). Not on the T0 machine.
8. **MINOR.** `eir.py` hard-codes a DEV-only guard (VERIFIED), so L4 needs a new package importing `align`, `check`, `decide` unchanged. `EvidenceIndex.at` is a linear scan (VERIFIED), so the reward needs hash lookups. A 50-cell gold audit certifies only >= 94% even with zero errors (computed); rely on lineage ties. Qwen3.5 cards do not name Vietnamese (VERIFIED).

## 3. Path to 9/10 and 10/10 (my lens)
| # | Condition | Status | Cost, time |
|---|---|---|---|
| 1 | L4 gold from world plus lineage; 100 cells audited by CPAs | FEASIBLE | $0-15, 4 wk (critical path) |
| 2 | PREREG-TRAIN hashed before data freeze, with kill rules | FEASIBLE | $0, 1 wk |
| 3 | Lookup plus 6-model prompted scaling table; retrieval validated | FEASIBLE | $20-40, 2 wk |
| 4 | Trained 4B/9B (SFT, DPO), binder-clustered CIs, 4 held-out axes | FEASIBLE | $80-180, 5 wk |
| 5 | Shuffled-reward control; SFT/DPO/GRPO ablation; 2 seeds on 4B | STRETCH | +$60-120, 3 wk |
| 6 | Second family (Gemma 4 E4B) | STRETCH | +$40-90, 2 wk |
| 7 | Student inside EIR on DEV/PILOT, human-validated grading | STRETCH | $10-20 + 4-6 grader-h |
| 8 | Release: HF dataset, `verifiers` environment, weights, Croissant/RAI, one-command rerun | FEASIBLE | $0, 2 wk builder |
| 9 | Each student reruns a 4B SFT smoke live; derives the reward break-even and CP bounds | FEASIBLE | $5, 30-40 h each |
| 10 | Outside group trains on the environment; main-track acceptance | OUT OF REACH | not controllable |

9/10 needs 1-9 (5-7 are the stretch). 10/10 adds 10.

## 4. The ceiling
Higher than v1. The generator's private world keeps every book layer "for grading", including the auditor's `final_adjusted` AJEs (VERIFIED code comments), and `pbc_file_map.json` ties each delivered cell or line to a world field (VERIFIED). Most ambitious credible version: a verification gym with exact gold, lineage-based evidence provenance, the deterministic checker as reward, two industries (VERIFIED: manufacturing, staffing_services), 3-4 templates, two locales, eight baselines, two trained open-weight students, risk-coverage guarantees validated at scale (hundreds of repairs, which FAB cannot give), a human-validated bridge to FAB DEV/PILOT, and a public environment. Finding-level gold from the AJE layer (one procedure) is a STRETCH pilot, not a promise. Ceiling on my lens: 8.5/10.

## 5. Highest-leverage addition and cut
**Add:** lineage-derived gold plus checker-as-reward, packaged as an RLVR-ready environment, with a pre-registered headroom gate (GT0) that decides whether any GPU money is spent.
**Cut:** GRPO as a committed line (v1 Tiers 2-3) and the on-prem/cost story. Keep GRPO as a gated 4B ablation.

## 6. Deliverable: the optimal training track

### 6.1 Choice (all numbers INFERENCE)
| Option | Cost | P(useful result) | Verdict |
|---|---|---|---|
| (a) scaling only | $20-40 | 95% | Tier 0 of every plan; no trained artefact |
| (b) SFT only | $60-120 | 85% in-distribution, 50% held-out template | Stage 1 of (d3) |
| (c) SFT + GRPO | $200-450 | GRPO beats DPO out of distribution ~35% | Dominated |
| (d1) locator | $15-40 | 90%, low novelty | Only if recall@24 < 0.90 |
| (d2) process verifier | $150-400 | ~30% | Cut: new modelling problem, unexplainable |
| **(d3) gym + SFT, DPO, gated GRPO** | $80-360, stops early | >= 80% (informative null counts) | **Choose** |

Why: the world's exact gold plus the deterministic checker is the owned asset, and every ordering of {lookup, prompted, SFT, DPO, GRPO} is a publishable measurement in this thesis's honest-null style. Gates stop spending where headroom is absent. Honest limit: deterministic lookup may already solve VALUE blocks (checker-only 86.7 vs agents 87.7 in AuditFlow, REPORTED via panel 02), so headroom is in COMPUTED and ambiguous blocks. Do not mention training in applications before GT2.

### 6.2 Recipe
- **Students.** Qwen3.5-4B (iterate) and 9B (main), Apache 2.0 (9B card VERIFIED), bf16 LoRA r=64 on all linear layers, lr about 10x full fine-tuning (LoRA matches full fine-tuning in RL even at rank 1; VERIFIED blog), `enable_thinking=False`, output <= 300 tokens. Fallback if the Day-1 tooling gate fails: Qwen3-8B (Apache 2.0, REPORTED). Replicate: Gemma 4 E4B (Apache 2.0, REPORTED).
- **Teacher.** None by default: supervision is the oracle decision derived from the world (exact, free, legal). A teacher is an arm: Qwen3.5-27B self-hosted (Apache 2.0, VERIFIED) or DeepSeek V4 Flash (MIT; ~$0.14/$0.28 per M tokens, REPORTED), keeping only gold-correct, checker-passing traces. Sonnet 5.5 and luna: evaluation only.
- **Data.**
  1. Seeds for both industries; hash held-out seeds.
  2. Gold cells from `sampled_world.json`; evidence addresses from lineage maps; 3-4 templates written from public procedures, not FAB tasks.
  3. Two open-weight producers make W0 and FRESH workbooks (real errors).
  4. Existing `align` makes blocks; label W0-right, FRESH-right, both-wrong; add 5-10% canaries (every supporting record deleted).
  5. Deterministic retriever, top-24 records (value tokens, label/period, BM25); log recall@24.
  6. Targets: decision JSON in the exact `validate_decision` schema, both A/B orders.
  7. Preference pairs: programmatic corruptions (wrong side, wrong period, stuffed quote) plus the student's own samples.
- **Reward** (GRPO; also ranks DPO pairs). Invalid schema -1. Supported verdict with checker pass: correct side +1, wrong side or no-gold -lambda, lambda = 4. Abstain or check fail: +0.5 if gold is none, else 0. Break-even confidence p* = lambda/(1+lambda) = 0.8, derivable by hand. No TEXT check or LLM judge in the reward. GRPO uses only prompts with mixed outcomes in 8 samples (the part of GRPO that matters; 2504.11343).
- **Anti-hacking.**
  1. Frozen checker plus rules: the quote contains the chosen value and not the rival; operands differ from the result; no identity expressions.
  2. Canaries: any supported verdict is a hack flag.
  3. Every 20 steps: gold-only accuracy and a stricter checker v2; alarm if reward exceeds gold accuracy by > 3 pp.
  4. Shuffled-reward control, same compute.
  5. Monitor escalation rate, P(choose A), entropy, length; KL beta > 0.
  6. Both orders with swap-and-agree.
  7. World file never in prompts; TEST seeds sealed from the trainer.
- **Splits.** TRAIN 200 binders; VAL 20; TEST-binders 60 unseen; TEST-template (one never trained); TEST-industry (train manufacturing only, if both built); TEST-producer (luna plus one unseen open model); TEST-locale (Vietnamese rendering, if built); REAL: DEV/PILOT through EIR, descriptive, no tuning, FINAL never.
- **Metrics.** Primary: gated-correct rate with harm (wrong REPAIR) <= 2%. Also repair recall, escalation, citation validity, risk-coverage by logprob margin with Clopper-Pearson bounds (0 harms in 300 repairs gives <= 1.0%, computed). Binder-clustered paired bootstrap.
- **Baselines.** Lookup; prompted 4B, 9B, 27B; DeepSeek V4 Flash; luna (retrieved-K and full D); SFT-only; shuffled-reward GRPO. Win = +8 pp over same-size prompted at equal harm and within 3 pp of luna. GRPO is claimed only if it beats DPO by 3 pp.

### 6.3 Cost tiers (GPU-h INFERENCE, with 2x debugging margin; RunPod H100 $2.69-3.99/h, A100 $1.39-1.79, L40S $0.79-1.09; Lambda H100 $3.99-4.29; VERIFIED round 1)
| Tier | Contents | H100-h | Cost | Cumulative |
|---|---|---|---|---|
| T0 | Lookup, prompted 4B/9B/27B/DeepSeek/luna, retrieval check | 3-6 | $20-40 | $20-40 |
| T1 | 4B oracle-SFT, tooling smoke | 4-8 | $12-30 | $32-70 |
| T2 | 9B SFT, two on-policy DPO rounds, teacher arm | 14-24 | $50-110 | $82-180 |
| T3 | GRPO 4B plus control; 9B only if 4B gains | 20-45 | $80-180 | $160-360 |
| T4 | Gemma 4 E4B or second seed | 12-25 | $40-90 | spare budget only |

Cap T0-T3 at $360 (stop at 80%). Take T3 only if the API programme is <= $200 of the $300-700.

### 6.4 Timeline (Monday starts; Tet is 2027-02-06, INFERENCE)
| Week | Work | Gate |
|---|---|---|
| W1-2 (11/02, 11/09) | $0 only, off the T0 machine: licence memo; students write 30 reward cases; free-Colab 0.8B LoRA drill; template spec | none |
| W3 (11/16) | Midterm shows design and lookup baseline only; no training claim | none |
| W4-6 (11/23-12/07) | Gold and lineage for 3-4 templates; 20-binder prototype; lookup baseline; headroom test | GT0 12/13 |
| W7-9 (12/14-12/28) | 280 binders; producers on rented CPU boxes; retriever; canaries; Tier 0 table; freeze data and PREREG-TRAIN | GT1 1/3 |
| W10-11 (1/4, 1/11) | Day-1 tooling smoke; 4B SFT; 9B SFT | GT2 |
| W12-13 (1/18, 1/25) | DPO rounds; teacher arm. NUS file (1/31) cites only design, Tier 0, smoke | GT3 |
| W14-15 (2/1, 2/8) | Tet: unattended jobs only | none |
| W16-19 (2/15-3/8) | Gated GRPO 4B plus control; OOD evals; DEV/PILOT bridge | GT4 |
| W20-22 (3/15-3/29) | Failure taxonomy, ablations, release, mock defences | GT5 |
| W23-26 (4/5-5/3) | Writing; no new runs | none |

### 6.5 Stop/go gates (thresholds are pre-registered starting points)
- **GT0:** gold unit-tested against lineage (audit 50/50); recall@24 >= 0.90; prompted 9B gated-correct <= 0.90 on 300 VAL blocks. Fail: ship T0 and the environment, no training.
- **GT1:** zero seed or hash overlap; canaries 5-10%; hashed PREREG-TRAIN.
- **GT2:** 4B SFT >= +8 pp over prompted 4B on TEST-binders (CI > 0), harm not worse. Fail: one data fix, then stop.
- **GT3:** 9B SFT+DPO >= +3 pp over prompted 9B on TEST-template (CI > 0), harm <= 2%. Within 3 pp of luna: stop, no GRPO. Gap 3-10 pp: GRPO. Drop > 15 pp out of distribution: stop, report non-transfer.
- **GT4 (steps 60, 120):** reward up; gold accuracy +2 pp over DPO; canary hacks <= 1%; divergence < 3 pp; entropy >= 30% of start; shuffled control gains < 1/3 of real.
- **GT5:** report whatever happened.

### 6.6 What the AI builder must be told
1. Students write a one-page Training Card before each run: goal, data hash, model, settings, expected result, kill rule.
2. Reward <= 60 lines with hash lookups, differential-tested against `d4.evidence.check` on 10k cases by a second model; the students' 30 reward cases are the unit tests.
3. One YAML for all settings. Each run writes a CSV (loss, reward, KL, entropy, hack flags, escalation, P(A)) and a 10-line plain-language note.
4. After each stage, export 20 best, 20 worst, 20 random outputs with checker reasons; students must explain five failures.
5. Never edit `arms/eir.py`; the new package imports pinned modules.
6. Trainer and evaluator are separate sessions; the trainer never sees TEST seeds.
7. Pods get a disposable token, no closed-model keys, auto-stop at 80% budget.
8. Deliver a one-command 4B smoke rerun, a notebook recomputing harm rate and Clopper-Pearson bounds, and a plain-language glossary (LoRA, SFT, DPO, GRPO, KL).
9. SV1 owns the reward and metrics; SV2 owns the gold audit, failure gallery and locale test; both give closed-laptop mock defences on this track.

## 7. Sources
- Local VERIFIED: `d4-build/src/d4/{arms/eir.py,llm/client.py,evidence/checker.py,extract/index.py,align/core.py,patch/policy.py}`; FAB `synthetic_binders/{models.py,_5_project_binder,_6_validate_pbcs/mapped_artifacts.py,priors/graph_construction/projection/__init__.py}`; `docs/plan/{01,08,23}`.
- https://huggingface.co/Qwen/Qwen3.5-9B ; https://huggingface.co/Qwen/Qwen3.5-27B ; https://unsloth.ai/docs/models/qwen3.5/fine-tune
- https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html
- https://arxiv.org/abs/2504.11343 ; https://arxiv.org/abs/2506.10947 ; https://arxiv.org/abs/2609.36856
- https://thinkingmachines.ai/blog/lora/ ; https://www.mintlify.com/primeintellect-ai/verifiers (REPORTED)
- https://www.techwyse.com/news/ai-search/google-deepmind-gemma-4-open-models-apache-2-0-release (REPORTED) ; https://zenmux.ai/blog/deepseek-v4-flash-api-pricing (REPORTED)
- Round 1: runpod.io/pricing, lambda.ai/pricing, anthropic.com/legal/aup, huggingface.co/deepseek-ai/DeepSeek-V4-Flash.
