# Red-team ROUND 3: lean optimisation. Common rules and task

F = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\evidence\REDTEAM_2026-11-01\`

## Context and the owner's new instruction (2026-11-01)

Two Vietnamese undergraduates are doing graduation thesis D4 on professor topic #4, "verification and risk control of LLM outputs in finance": SV1 is the owner, SV2 is the partner Pai.
- They do not code. Frontier AI builders write all code from specs: Claude Opus 5.5 and Fable 5.1 via Claude Code, and GPT via Codex, all on subscriptions.
- An AI executor (Grok) runs the preregistered T0 measurement.
- Midterm is about 2026-11-19 and must include T0. Final thesis is due about May 2027.
- **Primary goal now: the best possible THESIS grade**, with master's admission second and a paper third.
- Press and dissemination are **not** a priority.

The owner judged proposal v2's budget (about $700) **too high**. New target:
- **new money ≤ about $100–150 in total beyond the T0 key** (≤ $33 cap, $1.30 spent so far);
- GPU $0 by default;
- the score kept as high as possible.

Main resources:
- the students' time (assume about 10 h per week each, more in December–January);
- the AI builders on subscription, at $0 marginal API cost.

Owner's original reference levers (Claude's first message, 11/01):
- **L1** blind-spot science on T0 data ($0);
- **L2** certified repair, a conformal / Learn-then-Test layer ($0 API);
- **L3** a 2×2 test of model family × evidence independence (+$20–50);
- **L4** an own auto-gold environment from the FAB generator's hidden `sampled_world.json` ($0 API, weeks of code);
- **L5** an own small trained verifier (rented GPU; high risk).

Recommendation at the time: L1 + L2 (+ L3) for the thesis/paper; L4 in parallel; L5 only as a master's proposal unless time and GPU allow.

## The lean candidate to optimise or attack (v3-lean candidate, by Claude Opus 5.5)

Principle: **spend money only where it buys a claim.** Everything else is human time plus subscription builders.

| # | Item | Maps to | New $ |
|---|---|---|---|
| K1 | Integrity and authorship package (roles agreement email, Tier-1 student memos, AI-free grading attestation, Pai's own receipt, `AI_PROVENANCE.md`) | v2 §4.5 | $0 |
| K2 | PREREG-L + PREREG-G v0 hashed and OSF-timestamped by 11/13 | v2 §5.1 | $0 |
| K3 | Study 1 = T0 on FAB: fix/break/FA/shared-miss for luna + 10 replayed reviewers; human BROKEN census; metamorphic judge probes; error-density sensitivity | L1, v2 §5.2–5.3 | ≤ $5 |
| K4 | **Study 2-lean, block-level only.** Generator (no API) makes new-seed binders; gold comes from the hidden world; blocks are extracted; cheap-model "preparers" fill single cells, giving natural errors; cheap-model adjudicators decide under counterfactual evidence interventions (CEI: evidence supports A / B / silent / decoy; draft visible or hidden); the deterministic checker gates; a Clopper–Pearson / LTT certificate is computed on block-level repairs. **No agent harness, no Docker.** | L4 + L3 (as CEI) + L2 | key cap $40 |
| K5 | RQ4-VN lean: 40–60 student-authored Vietnamese questions on regulatory drift (Circular 200 → 99, etc.); 4 arms; cheap model; local BM25 retrieval; scope-guard test | v2 §6 | key cap $10 |
| K6 | CPA-lean: 2 volunteer experts (via the professor / faculty), 40–60 blind items, certificate plus acknowledgement | v2 §5.6 | $0–50 |
| K7 | Software assurance: property tests, mutation testing, N-version claims kernel by a different-vendor builder, Linux container locally | v2 §5.7 | $0 |
| K8 | Demo = evidence viewer over real logs | v2 §8 | $0 |
| K9 | Process appendix (role/control matrix, process-level CR/KR of AI-review findings) | v2 §9 | $0 |
| K10 | Conditional: FAB method chain B1 → E3 → E4 only if G2 = GO; no P8 augmentation | roadmap 31 | ≤ $20 + $30–50 + $40–70 |
| K11 | Conditional: training only as a $0 free-GPU pilot if gate GT0 passes; otherwise written up as a master's research proposal | L5 | $0 |

**Cut from v2:**
- P8 augmentation;
- the agent-produced Layer-2 grid;
- K ≥ 10 agent-pipeline construct validity;
- full CPA honoraria;
- a paid legal reviewer;
- a second-family judge on everything;
- paid-GPU Study 3;
- dissemination work.

**Rough total new money:** about $60–110 if G2 is not GO; about $150–250 if G2 = GO (most of it the conditional K10).

## Read

1. `F\plans\02_PROPOSAL_v2.md` (the full-budget plan), and this file.
2. The round-2 reports named in your prompt (`F\round2\panel_r2_*.md`). Skim the others only if useful.
3. Optional, read-only:
   - the repo `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\`: `HANDOFF.md`, `STATE.md`, `docs/plan/01`, `23`, `31`, `docs/prompts/25`, `docs/rulings/*`, `deliverables/partner/29`, and `runs\FAB_D4_T0_2026-10-29\T0_STATE\CHECKPOINT.json` + `HEARTBEAT.log` only;
   - the D4 build `D:\GRADUATION_THESIS\d4-build\src\d4\`;
   - the FAB repo copy `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\` (generator under `src\financial_audit_bench\synthetic_binders\`).

## Hard rules

**Never open, list or read:**
- anything under `SEALED_FINAL\` or `EVAL\`;
- any `rubric.json`;
- any FAB task `tests\` folder;
- any `.env`, `_keys`, `*.key` or `auth.json`.

**Files:** create exactly one file, your report in `F\round3\`. Edit or delete nothing. No temp files.

**Forbidden actions:**
- experiments, Docker, model API calls, package installs;
- state-changing git commands; read-only git is fine;
- touching the running T0 process.

A read-only hardware query (CPU, RAM, GPU model) is allowed only if your prompt asks for it.

**Ignore** `D:\GRADUATION_THESIS\AGENTS.md`; it belongs to another project. Never recommend multi-account key rotation, rate-limit evasion, or any use of a service that breaks its terms.

**Web:** at most about 8 WebSearch / WebFetch calls, unless your prompt allows more. Reuse sources from the round-2 reports.

**Claims:** mark every factual claim VERIFIED / REPORTED / INFERENCE and cite URLs or file paths.

**Tone:** be blunt and concrete. Classify issues FATAL / MAJOR / MINOR. Give numbers: $, hours, dates. Do not drift toward consensus unless you are convinced.

## Report

English, ≤ 1,500 words, written to `F\round3\panel_r3_<NN>_<role>.md`. Return the same text as your final message.

1. **Verdict on the lean candidate** from your lens: what is right, what is wrong (ranked), and the expected thesis grade (/10, Vietnamese scale) under it vs v2.
2. **Your direction's optimal plan** at three caps: $0, about $50 and about $150 of new money. For each: what to do, cost, hours (SV1 / SV2 / builder), dates, and the expected grade effect.
3. **Score-per-dollar and score-per-hour ranking** of the items you touch.
4. **Cut list and must-keep list.**
5. **Persona deliverable** (see your prompt).
6. **Sources.**

## Round 3b: role reviewers (panels 08 onward)

The owner added an instruction: keep the lean budget, but **performance and quality must still be the best possible.** Role reviewers judge the lean candidate the way their real counterpart would judge the **final thesis product**: thesis, demo, defence, and any preprint.

If other round-3 reports already exist in `F\round3\`, you may skim them. Keep your own view.

Replace report sections 1–5 above with these:
1. **Formal assessment in your role:**
   - strengths and weaknesses (FATAL / MAJOR / MINOR);
   - 5–8 questions you would ask the students;
   - a provisional grade /10 under (i) the lean candidate, (ii) v2, and (iii) the lean candidate plus your fixes.
2. **Where the lean plan under-performs** from your lens, ranked by grade impact.
3. **Performance boosters at low cost:** the top 5–7 changes that raise quality most for ≤ $20 each, preferably $0. For each give cost, hours (SV1 / SV2 / builder), date, and expected grade gain.
4. **Must-not-cut:** what the lean plan must keep even if money is tight, with its $.
5. **Persona deliverable** (see your prompt).

Section 6, sources, stays. Length is ≤ 1,500 words.
