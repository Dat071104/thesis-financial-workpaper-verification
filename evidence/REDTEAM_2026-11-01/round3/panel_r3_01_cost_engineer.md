# Panel R3-01 (cost engineer and free-resource scout)

Labels: PROVEN = disk or query, today. VERIFIED = official page fetched today (12 web calls, all used). REPORTED = third-party or earlier report. INFERENCE = mine. Not verified: per-model availability on OpenRouter, Anthropic/OpenAI snapshot IDs, official Kaggle/Colab docs.

## 1. Verdict

The structure is right; the cost model is wrong both ways. Ranked:

1. **MAJOR: dollars do not bind K4; repaired-block count does.** A block call costs about $0.0012 (5a). LTT at alpha 0.10 needs 52 repaired blocks at 2.5% harm, 128 at 5% (R2-08). At 10-20% repaired per filled block (INFERENCE) that is 600+ natural blocks, and strong preparers give too few errors (KC1 wants 40 wrong cells per family). Use deliberately weak preparers.
2. **MAJOR: no pin plan.** DeepSeek's legacy name `deepseek-v4-flash` is retired and silently routes to V4.1-Flash-1017 (VERIFIED). OpenAI's pricing page lists no dated snapshot for luna (VERIFIED absence). Add a drift canary (5d).
3. **MAJOR: Haiku 5.5 cliff.** Prompts above 100K tokens cost 5x ($0.50/$2.50, VERIFIED). Keep full-D at or below 90K, or luna-only.
4. **MAJOR: stale forecasts.** T0 settled $1.298 over 1,020 PRE-1 plus 525 DEV/PILOT judge requests (PROVEN: `CHECKPOINT.json`, `HEARTBEAT.log`): $0.00084 per request, about 7.5x below the `08` forecast ($0.048 per workbook-round). Probable cause is caching (INFERENCE). Agent $/run is unmeasured (slots 0/69), so K10's $90-140 is unreliable. The $23.7 hold will probably leave $15-25 unspent on the T0 key (INFERENCE).
5. **MINOR: restore a cheap second-family judge on everything.** Haiku 5.5 does it for $1.4-2.8; Sonnet would be about $55.
6. **MINOR: stale DeepSeek price.** Round 2: $0.14/$0.28 (REPORTED). Official today: $0.15/$0.60 off-peak, $0.30/$1.20 peak.

Expected grade, /10 (INFERENCE): lean as written 8.0-8.3; v2 8.5-8.8; lean with these fixes at about $45 is 8.3-8.6.

## 2. Plans at three caps (= deliverable e)

Hours are SV1/SV2/builder; dates follow v2 §11.

| Cap | What runs | Spend | Hours | Dates | Grade |
|---|---|---|---|---|---|
| **$0** | K1, K2, K7-K9. K3 human census plus T0 replay. K4 = 30-block CEI on local pinned Qwen 4B plus an exploratory `:free` second family, no certificate. K5 = 40 questions, 3 arms, free/local. K6 acknowledgement only. K11 on Kaggle if the gold passes. | $0 | 90/90/100 | PREREG 11/13; pilot 11/16-22; KC1 12/15 | 7.5 |
| **$50** | $0 plan plus K3 probes and Haiku judge-2 ($4); K4 = 80 CEI blocks x 3 families + 600 natural blocks + alpha-0.10 certificate ($17-35, key cap $40); K5 at 60 questions ($4-8, cap $10); K6 small gift ($0-25). Batch plus reasoning cap. | $35-50 | 130/120/150 | CEI by 12/15; certificate by 1/20 (KC2); RQ4 run 12/16-22 | 8.3-8.6 |
| **$150** | $50 plan plus K4 extension (Vietnamese subset, +40 blocks, Sonnet rung, alpha-0.05 attempt at about 280 repaired blocks, about $45); K6 honoraria $50; if G2 = GO, K10 B1 + E3 (about $35-50 measured). | $100-150 | 170/150/220 | Jan-Mar | 8.6-9.0 |

The first $50 buys about +0.8 over $0; the next $100 about +0.3.

## 3. Ranking and cuts

- **Score per dollar:** K1/K2/K9 (free) > K11 Kaggle pilot (free, conditional) > K3 ($4) > K4 first $15 (CEI) > K5 ($6) > K4 next $15 (certificate) > K6 gift > K10.
- **Score per student-hour:** K2 (2 days) > K3 census (6-8 h each) > K4 factor table and analysis (20 h each) > K5 authoring (20 h each) > K6 (6 h) > K11 (10-15 h each, high risk).
- **Cut:** Sonnet as bulk adjudicator ($0.024 per small call, 20x Haiku); full-D on 3 families (52% of Layer-1 cost; luna only); any `:free` model in a preregistered primary; paid GPU unless Kaggle fails; any K10 commitment before E2 measures agent $/run.
- **Keep:** K2 hashed by 11/13; K3 plus Haiku judge-2 gated on kappa; K4 Layer 1 with 3 families; the weak-preparer natural-error pipeline; drift canary; one ledger per key.

## 5. Persona deliverable

### (a) Token-math cost model

Prices, $/M in/out, VERIFIED today: gpt-6-luna 0.10/0.50; gpt-5.6-luna 0.20/1.20; gpt-5-nano 0.05/0.40; Haiku 5.5 0.10/0.50 (up to 100K prompt); Sonnet 5.5 2/10; Opus 5.5 4/20; deepseek-flash 0.15/0.60 off-peak. Anthropic and luna batch are 50% off; DeepSeek off-peak is 50% off.

**Reasoning assumption:** R = 1,500 reasoning tokens per call, billed as output (central). T0 shows reasoning positive on 978 of 1,020 PRE-1 votes (PROVEN) but not its size. Stress R = 4,500. Mitigation: cap max tokens so R <= 2,000.

Call shapes: small adjudication 3K in, 300 + R out; full-D 60K in; preparer 8K in, 400 + R out. Small call: luna/Haiku $0.0012, DeepSeek $0.0015, Sonnet $0.024. Full-D luna call $0.0069.

| Item | Calls x tokens | $ central | Stress / cap |
|---|---|---|---|
| **K3** | Probes: 30 workbooks x 4 perturbations x k=3 x 7.6 requests at the measured rate. Haiku judge-2: 137 workbooks, 18.3M in, 1.6M out. Sonnet judge-2: 80 items x 5K in, 1.8K out. | probes $2.3; Haiku $2.8 ($1.4 batch); Sonnet $2.2 | probes $17 at the old forecast; cap $5 |
| **K4** | below | $17.5 batch / $35 no batch | $37 stress (batch); cap $40, kill $32 |
| **K5** | 60 questions x 3 reps x 5.5 calls at 6.3K in, 2.2K out (Vietnamese 1.8x token inflation, INFERENCE); Haiku judge on 720 answers; Sonnet audit on 120 | luna $1.7; Haiku $1.4; Sonnet $4.6; pilot $0.4; total $8.1 ($4 batch) | cap $10 |
| **K6** | no API; 2 experts x 4 h | $0 (+ gift $0-50) | |
| **K10** | E3 270 runs, E4 396 runs, k=3 judge; agent $0.04-0.10 per run (REPORTED, E0 n=2); B1 capped $20 | E3 $16-32; E4 $23-47; with B1 about $60-100 | $130-190 at old judge forecast |
| **K11** | 3K examples x 1.5K tokens = 4.5M tokens per epoch; about 2 h per epoch on a T4, 3 epochs plus eval 8 h (INFERENCE, 6N-FLOPs estimate) | $0 on Kaggle | paid fallback L40S $0.79-1.09/h x 8 h = $6-9 (round-1 price) |

**K4 fits $40:**
- Layer 1: 80 CEI blocks x (16 small cells x 3 families [luna, Haiku, DeepSeek] + 4 full-D cells on luna) = 4,160 calls, $7.2.
- Layer 2: 600 natural blocks, each with a nano preparer and a local-Qwen preparer, then 4 cells x 2 preparers x 2 families (luna, Haiku) = 10,200 paid calls, plus 960 DeepSeek calls on 120 blocks. $13.7.
- Pilot of 20 blocks: $2.2. Retries and repeats x1.2. Core: $27.8 no batch, $13.9 batch. About 20,000 paid calls in total.
- Optional Sonnet rung (300 calls on the hardest natural-error blocks): $3.6-7.2. The 80% kill stops it first.
- Yield (INFERENCE): about 240 error blocks of 1,200 fills, so about 100-140 repaired. That clears 52 and 128 for alpha 0.10 at harm <= 5%, not the roughly 282 for alpha 0.05. The cluster is the binder: 600 blocks over about 75 binders.
- Rules: batch everything offline; cap R at 2,000 ($21 with batch); run DeepSeek off-peak only (peak is 08:00-11:00 and 13:00-17:00 ICT, weekdays).

### (b) Cheapest terms-compliant model per role

| Role | Pick | Second family | Pinnable? |
|---|---|---|---|
| Preparer (weak, more errors; about $0.0012 per fill) | local Qwen 4B Q4 (Apache-2.0, REPORTED), $0 | gpt-5-nano $0.05/$0.40 | Local: yes, GGUF sha256. Nano: no listed snapshot. |
| Adjudicator (backbone stays luna, OD-T0-6) | gpt-6-luna 0.10/0.50 | Haiku 5.5 0.10/0.50; DeepSeek 0.15/0.60 | luna: no. Haiku: probably, verify via model list (INFERENCE). DeepSeek: alias only. |
| Second-family judge | Haiku 5.5 if its kappa on G1C is within 0.05 of luna; else Sonnet 5.5 on <= 80 items | Sonnet 2/10 | as above |
| RQ4 answerer | gpt-6-luna (Vietnamese check on the 12-question pilot) | Haiku or DeepSeek slice | |
| Cross-family evaluator | Haiku 5.5; Sonnet audit on 25% | | |

Terms: outputs of Anthropic/OpenAI models must not become K11 training data. K11 labels come from the hidden world; preparer errors come from local Qwen (or DeepSeek, whose ToU allows distillation, R2-05 REPORTED). Evaluation use is fine.

### (c) Free resources

- **OpenRouter `:free`:** 20 requests per minute; 50 per day below $10 all-time purchases, 1,000 per day at or above (VERIFIED). Negative balance errors even free models (VERIFIED). The privacy page is silent on free-provider logging or training (VERIFIED absence); free tiers commonly log (INFERENCE). The account training opt-out exists (VERIFIED). Free models rotate without warning (REPORTED).
- **Kaggle:** about 30 GPU-h per week, T4/P100, 9-12 h sessions (REPORTED). Colab free: T4 if available, no guaranteed limits, 12 h maximum (REPORTED). One account per person; each student uses their own.
- **This machine (PROVEN query):** i7-12700H (14 cores, 20 threads), 15.7 GB RAM, RTX 3050 Ti Laptop (WMI reports 4,293,918,720 bytes, capped at 4 GB, so probably 4 GB: INFERENCE), Iris Xe. A 4B Q4 model (about 3 GB) should run at about 40 tok/s decode, so about 10 s per small call, 1,200 preparer fills in about 5 h (INFERENCE, unmeasured). 8B offloads partly; training does not fit. It is probably the T0 machine: run local inference only when T0 lanes are idle.
- **Free is unsafe for any preregistered primary:** no version pin, silent rerouting, daily caps, unknown data use. Use it for builder smoke tests, prompt debugging and pilot dry runs. A free robustness arm must be labelled exploratory, with raw outputs, dates, provider and `generation_id` archived.

### (d) Spend-control policy

- **Keys:** one hard-limited OpenRouter key per study (VERIFIED: `limit`, `limit_remaining`, `limit_source=openrouter_key_limit`). Proposed: D4-T0 $33 (exists), D4-BUILD $20, D4-S2 $40, D4-RQ4 $10, D4-JUDGE $8, D4-K10 funded only on a G2 = GO ruling. Deposit only the sum of live caps. Never rotate keys or open extra accounts. One 1-call preflight per model before the prereg freeze.
- **Ledger:** reuse the T0 service (one writer, reserve then settle, `generation_id` reconciliation) with a `study_id` column. Reservation = price x (counted input + max tokens).
- **80% kill:** stop new reservations, finish those in flight. Order: pilot, Layer 1, Layer 2, Sonnet rung last.
- **402:** stop all lanes; read `limit_source` (key limit versus negative balance). No provider or model switch mid-cohort (T0 rule). Resume only by ruling.
- **429:** exponential backoff with jitter, honour Retry-After, at most 4 concurrent calls per key, log per lane, pause the lane above 5% in 10 minutes. No evasion.
- **5xx/timeouts:** at most 2 retries keyed by request fingerprint, so no double pay.
- **Drift canary:** 20 fixed temperature-0 prompts per model, re-run at start, midpoint and end. Agreement below 95% flags the stage. Run each cohort inside a 48 h window.

## 6. Sources

- PROVEN: repo `HANDOFF.md`; `docs/plan/08`, `23` §7, `31`; T0 `CHECKPOINT.json` and `HEARTBEAT.log`; CIM query; round-2 reports 03, 05, 08, 13; `plans/02_PROPOSAL_v2.md`.
- VERIFIED: https://developers.openai.com/api/docs/pricing ; https://platform.claude.com/docs/en/about-claude/pricing ; https://api-docs.deepseek.com/quick_start/pricing ; https://openrouter.ai/docs/api/reference/limits ; https://openrouter.ai/docs/features/privacy-and-logging
- REPORTED: https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ ; https://aimultiple.com/free-cloud-gpu ; https://www.hivenet.com/post/google-colaboratory-gpu-complete-guide-to-free-cloud-gpu-access-and-limitations
