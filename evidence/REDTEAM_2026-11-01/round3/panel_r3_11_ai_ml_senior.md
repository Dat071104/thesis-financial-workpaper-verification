# Panel R3-11: senior AI/ML researcher (area chair; scalable oversight, LLM evaluation)

Tags: V = verified (disk, or arithmetic I ran), R = reported, I = inference. One Sonnet persona: not independent evidence.

## 1. Formal assessment of the lean candidate
**Strengths.** Preregistration plus firewall. Money goes only where it buys a claim. Exact gold from the hidden world is a judge-free anchor (rare; R2-02, 09, 16). No Docker.

**Weaknesses.**
- **FATAL for an ML reviewer:** K4 has no falsifiable headline, no Figure 1, no headroom gate. If G2 is INCONCLUSIVE (65-75%, R3-05), K4 is the scientific core. A two-choice task with evidence supplied sits near 100% in the supports-A/B cells, so a null there says nothing (I; R3-07 #5).
- **MAJOR, certificate cosmetic as scoped.** A fixed three-tier checker gate has no threshold to learn, so LTT collapses to a binomial interval. V (computed, δ=0.10, 0 harms): 12/20/45/60 repairs give UCL 17%/10.9%/5.0%/3.8%. K4 at 100-150 blocks yields about 12-18 repairs (R3-07). Blocks share binder, preparer and world, so the exchangeable unit is the binder. The bound covers the generator distribution (two industries, V `models.py` L7) only.
- **MAJOR:** unpinned cheap models give no capability axis and no rerun (free-tier removals/429s on 9/28, V memory; R3-07).
- **MAJOR:** "sandwiching" is unearned: no expert-human arm; weak-to-strong unclaimable.
- **MAJOR:** harm in Study 1 is judge-only (R2-16 #1); the K3 BROKEN census is the minimum fix.
- **MINOR:** the stock generator deletes `sampled_world/` after each run (V, `fsm.py` L110-113): name the patch in PREREG-G. K11 distracts.

**Questions I would ask.**
1. Show Figure 1 and what result falsifies your mechanism claim. When was it hashed?
2. Which unit is exchangeable? Derive the UCL for 0/45 by hand. What changes at 2 harms?
3. What does LTT add over a binomial bound for a three-tier gate?
4. Accuracy in the supports-A/B cells is about 100%: what is left to measure?
5. Which weights and provider build produced row 3? Can I rerun it?
6. How do you know the model is not reading generator artifacts? Show the shuffled-evidence control.
7. Show one bug in AI-written code that you caught.

**Grade /10 (ML lens, I):** (i) lean as written **7.3**; (ii) v2 executed **8.0** (7.7 risk-adjusted); (iii) lean plus my fixes **7.9** (8.3 only if the human arm and 3 CPAs land).

## 2. Where the lean plan under-performs (by grade impact)
1. No headline, Figure 1, falsifiers or equivalence margins in PREREG-G: -0.4.
2. Certificate vacuous, unvalidated: -0.3.
3. CEI at ceiling; unpinned models: -0.25.
4. No human arm; oversight framing unearned: -0.15.
5. Study 1 judge-harm unvalidated: -0.1.

## 3. Boosters (each at most $20)
| # | Change | $ | h SV1/SV2/builder | Date | Gain |
|---|---|---|---|---|---|
| B1 | Headline, falsifiers, margins, Fig 1 skeleton in PREREG-G v0 | 0 | 6/3/1 d | 11/13 | +0.25 |
| B2 | Headroom gate on 20 blocks; silent/decoy strata | 1 | 2/2/2 d | 11/22 | +0.2 |
| B3 | Certificate redesign (b) | 5 | 14/4/1 wk | Jan | +0.25 |
| B4 | Pinned ladder (c), cassette store | 15-20 | 3/3/1 wk | Dec-Jan | +0.2 |
| B5 | Human reader arm, exact gold | 0-20 | 8/12/3 d | Feb or Mar | +0.25 |
| B6 | Known-bad verifiers (rubber-stamp, draft-copier, citation-faker) as controls | 0 | 2/6/2 d | Dec | +0.1 |
| B7 | Different-vendor rebuild of the headline figure | 0-10 | 2/4/1 wk | Mar | +0.15 |

## 4. Must-not-cut
K1 and K2 ($0). K3 BROKEN census ($5). B1+B2 ($1). K4 floor: 300 blocks, pinned ladder, cassettes ($35-45). At least 3 CPA raters ($0-75). K7 different-vendor kernel ($0). Cut K11 and the K8 animatic.

## 5. Persona deliverable

### (a) Headline and Figure 1
**H:** *Draft visibility, not model family, governs wrong acceptance. When evidence is silent or a decoy, showing the preparer's draft raises wrong-accept by at least 15 pp at every rung of a four-rung ladder; switching family moves it under 5 pp.* The 15 and 5 are my placeholders; the students set them.
**Falsified if:** the draft effect is under 5 pp at 2+ rungs; the family effect is 5 pp or more; or silent/decoy cells sit at floor (report "no anchoring on this task").
**Figure 1:** small multiples, one panel per rung plus gate. x = evidence state (supports draft / supports alternative / silent / decoy). y = P(accept draft value), 90% binder-clustered CI. Solid = draft visible, dashed = hidden. Grey marks correct behaviour (100/0/0/0). **Fig 2:** risk-coverage with CP band.

### (b) Is the certificate real?
Cosmetic as a "guarantee"; real as a **labels-to-certify price list plus a shift-failure map**. Minimum design:
1. Unit = binder. At least 45 repairs from at least 20 binders, none above 10%. Plan 300 (an injected-error supplement counts only toward size).
2. A real knob: at least 12 configurations (checker tier x two-order agreement x two-family agreement x evidence gap), fixed-sequence LTT. Otherwise call it a CI.
3. Arithmetic, V: zero harms certify α at δ=0.10 with ln δ/ln(1-α) = 22/45/76/114/230 repairs for α=10/5/3/2/1% (δ=0.05: 29/59/99/149/299). Three harms in 150 give 5.1%.
4. 200 random re-splits: violation rate at most δ. Leave-one-template-out and leave-one-industry-out (two folds). Reporting where it fails is the result.
5. Gate-on vs gate-off at matched coverage; KC2 coverage at least 20%.
6. Keep the three guarantee types apart; report the common-mode residual FA (R2-16 §6.1).

### (c) Sandwiching and the ladder
The strict form does not survive: no expert arm, and exact gold makes the CPA a validity check, not the truth. What survives is **oversight-protocol evaluation** (draft hidden/visible, gate on/off) across a capability ladder against exact gold. Do not write "sandwiching" unless B5 lands.
**Ladder (I; prices R):**
- R0: same model resampled (negative control), $0.
- R1: Qwen3.5-4B, pinned HF revision, Kaggle (R: about 30 GPU-h/week, T4x2/P100), $0.
- R2: 9B-class 4-bit, local, $0. Fallback Qwen3-8B (R2-05 tooling risk).
- R3: DeepSeek V4 Flash, $0.14/$0.28 per M (R), dated, fallbacks off, about $6.
- R4: luna, $0.20/$1.20 (R, HANDOFF), about $12.
- Positive control: students/CPAs.
Pinned open weights also fix R3-07's drift problem at $0. **B5:** 10-12 accounting classmates, 24 blocks each, crossover draft visible/hidden, consent. It is the cheap human side of sandwiching and gives SV2 an owned result.

### (d) Free-GPU verifier pilot
**Mostly a trap.** It is worth a capped half-pilot only after KC2 (1/20). Reasons (I unless noted):
- A model trained on generator data scores about 99% in distribution; that proves nothing. Deterministic lookup is already near agents (86.7 vs 87.7, AuditFlow, R2-05).
- T4 has no bf16; Qwen3.5 is a hybrid with RL-tooling caveats (R2-05).
- Thesis gain about +0.05; time cost about -0.3 if it eats K4.

**Gate GT0-lean (about 2/15):** gold audit at least 48/50; recall@8 at least 0.90; prompted 9B-or-smaller gated-correct at most 0.85 on 150 VAL blocks; controls hashed. Any miss: stop, no training.
**Experiment (at most 10 days; stop 3/1):**
- Model: one plain decoder of 2B or less, LoRA fp16 (or a DeBERTa-v3-base classifier) on Colab/Kaggle.
- Input: draft value plus at most 8 retrieved records. Output: accept / use alternative / escalate.
- Data: 1,500-3,000 TRAIN blocks from new seeds, programmatic corruptions, $0 API. TEST-natural = K4 preparer errors (a real shift), plus one held-out template.
- Arms: prompted, SFT, shuffled-label SFT, evidence-ablated SFT. Four runs of at most 2 GPU-h each.
- Win: SFT at least +10 pp over prompted on TEST-natural, harm UCL at most 5%, both controls within 5 pp of chance. Otherwise report the null.
- Hours: SV1 8, SV2 8, builder 12 days.

If gated out: write a two-page master's proposal ("Can exact-gold worlds supervise small verifiers that transfer to natural errors?") reusing R2-05 GT0-GT4. Claim no training result.

### (e) What earns my letter
I can only write what I observed. AI-built code is irrelevant if the student can do the following on a closed laptop in a 30-minute oral.
- **Both:** derive CP by hand; rerun one table cell; explain one failing test; five logged overrides of AI advice later confirmed; a killed-ideas log; own Vietnamese prose plus a 4-page English note.
- **SV1:** owns the certificate analysis (derivation notebook, re-split script, price list); hashes the headline and falsifiers before data; answers a miss with a dated memo, not rationalisation; one idea of theirs traceable to their own commits.
- **SV2 (Pai):** owns the 150-cell gold audit with an error log; hand-authored decoy suite; κ/CP script; five cases where the judge was wrong; the B5 design and analysis; own written confirmation of role.
- I would write "specified, preregistered, audited, defended". I would not write "designed" or "built".

## 6. Sources
- V local: `plans/02_PROPOSAL_v2.md`; `round2/panel_r2_02, 05, 09, 16`; `round3/panel_r3_05, 07`; `fsm.py` L110-113; `models.py` L7. Computed: Clopper-Pearson bounds (pure Python).
- R: https://arxiv.org/abs/2110.01052 (Learn then Test; abstract only); https://arxiv.org/abs/2211.03540 (sandwiching); https://arxiv.org/abs/2602.17633.
- R: Kaggle quota about 30 GPU-h/week, session length disputed 9-12 h: https://gpuperhour.com/blog/free-cloud-gpus-and-credits. Prices from R2-05 and HANDOFF.
