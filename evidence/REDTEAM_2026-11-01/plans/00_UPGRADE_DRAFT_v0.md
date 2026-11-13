# D4 upgrade proposal v0 (draft for a red-team panel)

**Date:** 2026-11-01. **Author:** Claude (plan owner, advisor role). **Status:** DRAFT for critique only. Nothing here is decided.
**Labels:** VERIFIED = checked on local files or a primary web page; REPORTED = read in a secondary source; INFERENCE = estimate.

---

## 0. Context

### 0.1 The assigned thesis topic (professor's topic #4, translated)
"Research LLM and Agentic-RAG techniques to develop Agentic AI systems for financial problems. Topic 4: verification and risk control of LLM outputs in finance. Focus on reliability, verifiability and safety of agentic AI in finance. Candidate techniques: citation-aware generation, fact-checking against financial sources, self-verification, critique-and-revise, numeric consistency checking, an independent evaluator agent that detects unsupported answers. Expected result: an evaluation framework that reduces the risk of false information, misread regulations or unsuitable financial advice."

### 0.2 What D4 is today (VERIFIED from the repo)
- Repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification` (read `HANDOFF.md`, `STATE.md`, `docs/plan/01_PLAN_LOI_D4.md` (Vietnamese), `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (Vietnamese, FROZEN), `docs/plan/31_ROADMAP_2026-10-23.md`, `docs/prompts/25_PROMPT_LUNA_T0.md`, `deliverables/advisor/VERIFY_MODE_EIR_Workflow_Research_Gap_2026-10-19.pdf`).
- Benchmark: FinancialAuditBench (FAB; Huang et al., arXiv 2609.32835, Sept 2026, MIT). 6 synthetic audit engagements (manufacturing, staffing), 45 completion + 45 review tasks; the agent fills Excel audit workpapers from ~179 source files per binder; graded by auditor-written rubrics + an LLM judge (`gpt-5.6-luna`). Review results in the paper: Claude Opus 5.5 strict pass 28.89% → 62.22%; other 9 models +4 to +18 pts; "some individual workpapers received lower scores after review". The paper reports **no** grader–human agreement and **no** counts of fixed vs broken cells; review output workbooks were never released (only trajectories).
- Method EIR (Evidence-First Independent Reperformance): (1) FRESH: re-derive the workpaper from evidence without seeing W0; (2) deterministic alignment of W0 vs W_fresh into discrepancy blocks; (3) blind A/B adjudication by an LLM with typed citations (VALUE / COMPUTED / TEXT); (4) deterministic evidence-contract checker (quote must exist in the file; COMPUTED recomputed with a restricted grammar; TEXT checked by a separate blind LLM pass); (5) preservation policy: REPAIR only with STRONG evidence, else keep W0 and flag; ESCALATE if anything unresolved. Arms: M (on W0), M_R (on the reviewed workbook). Baselines: B1-NEW (official FAB review), FRESH, B2-LV, MERGE-AGENT, B5 (budget-matched chain), B3 (deterministic numeric), B0, ablations.
- Metrics: correction rate CR (fixed / originally failing criteria) and corruption rate KR (broken / originally passing), cost. H1: EIR vs official review; H2: EIR vs strongest same-budget rival.
- Split: DEV 8 / PILOT 15 / FINAL 22 tasks (FINAL sealed, used once). Single backbone `gpt-6-luna` (effort medium). Two human graders (owner SV1, partner SV2).
- Gates: G1 (is the LLM grader reliable vs humans?), G2 (headroom: does a fresh redo catch errors official review misses?), G3 (PILOT), E4 (FINAL confirmatory). Money follows evidence: if G2 = NO-GO, EIR stops and the thesis continues as RQ1 + validated grader + system/demo.
- Engineering: core built on mocks by an AI builder ("Sol"), 140 builder tests + 148 independent tests pass; nothing scientific measured yet.
- Budget (INFERENCE): T0 ≤ $33 (hard key cap), B1 ≤ $20, PILOT ≈ $30–50, augmentation $0–85, FINAL ≈ $40–70; total ≈ $125–260.

### 0.3 Where T0 is right now (VERIFIED from `runs/FAB_D4_T0_2026-10-29/T0_STATE/CHECKPOINT.json` and `HEARTBEAT.log`; do NOT open `SEALED_FINAL\` or `EVAL\`)
- T0 = PREREG `23` (frozen) executed by prompt `25` (must not be edited during T0). Executor = Grok Build `grok-4.7`, running independently; Claude only answers STOP questions with numbered rulings (latest T0-R17).
- Steps: S1 working copies ✔, S2 firewall ✔, S3 route probes ✔, **S4 E1 grader calibration: PRE-1 done (45/45 W0, k = 3), PRE-2 next (blocked on a code-change question, answered by T0-R17 today)**. Then B0-REJUDGE, CALIB packet. **S5 E2 agent runs (69 slots: 23 tasks × {B1-NEW, FRESH, FRESH-s2}) have not started** (prompt allows them in parallel with S4). S6 E2 judging, S7 E1b replay of 230 published review trajectories of 10 models (DEV + PILOT, $0 replay + paid gated grading), S8 G2 items + judge-2 (`claude-sonnet-5.5`), S9 human label waves (wave 1 CALIB: 10 items per grader; wave 2: G1C 30 items + G2 strata FB/BF ≤ 30 each + 20 CTRL, both graders, then reconciliation), S10 gates, S11 independent verification, S12 package.
- Spend so far: S = $1.30 settled of the $33 cap. The pace so far: S1–S4(PRE-1) took 3 days (10/29–10/31) with 6 STOP questions (infrastructure: Windows long paths, HTTP 408, cache keys…).

### 0.4 Owner's situation and constraints (from the owner, 2026-11-01)
- The owner and partner feel "nothing in the project is truly ours: the model is an API, the benchmark exists; looked at directly, nothing is impressive". Both need the work to be impressive for **master's admission** and a **top-tier paper** for their careers.
- **Midterm submission ≈ 2026-11-19.** Content must include T0 finished.
- GPU can be rented. Make an optimal plan.
- Publication venue and timing: decide later; optimize the current work first.
- The professor accepts scope changes as long as the result is impressive enough. The owner also floated **teacher–student fine-tuning** (e.g. Sonnet 5.5 as a teacher directly guiding a smaller model).
- **The owner and partner do not code.** All code is delegated to frontier models (Claude Opus 5.5, Claude Fable 5.1, GPT builders), with humans reviewing.
- The owner asked to consider a **Vietnamese angle** (Vietnamese data, Vietnamese models) if it adds real value.

### 0.5 Close related work found on the web (2026-11-01; REPORTED from arXiv abstracts)
- **VP-CONTROL** (arXiv 2609.10969, Sept 2026): commit gates for agentic actions; shared-evidence cross-model voting approved 62.9% of unsafe proposals vs 22.9% with an independent evidence source; evidence-source effect 40.9 pts vs model-diversity 11.3 pts; synthetic benchmark (2,880 scenarios); a FinQA check did **not** reproduce the effect.
- **AuditFlow** (arXiv 2606.03031, rev. Oct 2026): XBRL consistency verification; two auditor agents + a senior agent on disagreement + deterministic typed tools; 87.7% vs single agent 68.6% vs checker-only 86.7% (deterministic checks do most of the work).
- **N-Version Programming with Coding Agents** (arXiv 2606.20158): Knight–Leveson replication with agents; failures correlated, majority voting still helps.
- **Han, Partially Correlated Verifier Cascades** (arXiv 2607.13918): theory of blind-spot ceilings for correlated verifiers; synthetic experiments only; 2 repeated verdicts per instance identify the correlation parameter.
- **Kim et al., Correlated Errors in LLMs** (ICML 2025): models agree on the same wrong answer ~60% of the time when both err; stronger models more correlated. **Goel et al., Great Models Think Alike** (ICML 2025): CAPA similarity, judges favour similar models.
- Conformal risk control for agents: **CORA** (2604.09155, GUI actions, abstention), **Role-Stratified CRC for tool calls** (2607.24343), **When can CRC certify LLM outputs** (2606.29054: impossible when base risk ≫ α). No paper found on risk-controlled **repair/edits** of agent artifacts.
- Finance/spreadsheet benchmarks: FinVerBench (2605.29586), BlueFin, SpreadsheetBench 2 (best debugging 12%), Finch (ACL 2026), MBABench (2605.22664), AuditFraudBench (2606.08345), FinRegQA-EU (2609.36856; GRPO/DPO for citation F1).

### 0.6 A local finding (VERIFIED in the FAB source code)
The FAB synthetic binder generator (MIT, no API calls, `fab generate-synthetic-binder <type> <out> --seed N`) first builds a hidden "private financial world" (`sampled_world/sampled_world.json`: the true ledger) and only then renders the client documents. FAB grading never reads this world (rubrics are hand-written). So new binders with **exact ground truth for numeric quantities** can be generated for free, but no one has built gold derivation for workpaper cells.

---

## 1. The owner's explicit points (first priority)

**P1. Finish T0 before the midterm (≈ 11/19).** Proposed critical path (INFERENCE):
- Now: PRE-2 (per T0-R17) → G1(a)/(b) → B0-REJUDGE → CALIB packet. **Start S5 (69 agent slots) immediately in parallel** (allowed by prompt `25` §S5), and S7 replays ($0) in parallel.
- Humans: wave 1 CALIB (10 items each) as soon as released; wave 2 (G1C 30 + G2 ≤ ~80 items each + reconciliation) needs a fixed time block for both graders (estimate unknown; must be measured on CALIB).
- Targets: T0 package ≈ 11/14; Claude's G1/G2 ruling + Report #1 ≈ 11/16; midterm deck ≈ 11/18.
- Fallback content for the midterm if S10 is late: G1(a)/(b) grader-noise results, RQ1a for luna B1-NEW, E1b replay fidelity, system demo (mock-labelled), the upgrade plan.

**P2. Rented GPU plan.** Only needed for L5 (below). Tiered: smoke on a small model, then one 7–8B LoRA run, then at most one repeat. Cost and provider to be verified (INFERENCE: tens to low hundreds of USD).

**P3. Teacher–student fine-tuning.** Distil an adjudicator/verifier into a small open-weight model:
- data = synthetic discrepancy blocks from L4 (auto-gold) + DEV blocks;
- stage 1: SFT on teacher traces **filtered by the deterministic evidence checker** (rejection sampling: keep only traces whose citations pass and whose choice matches gold);
- stage 2: GRPO/RLVR with reward = evidence-checker pass × correct choice − penalty for repairing a correct cell (directly optimizes low corruption);
- teacher: Sonnet 5.5 as the owner suggested, **but provider terms may forbid training models on outputs** → verify; fallback to an open-weight teacher with a licence that permits distillation.
- Story: audit firms cannot send client data to external APIs, so an on-prem small verifier matters.

**P4. Scope change allowed if impressive.** All additions must leave PREREG `23` and prompt `25` untouched; they go into v2-C (not yet written/frozen) or into a separately preregistered Study 2.

**P5. No human coding.** Builders = frontier models (Opus 5.5 / Fable 5.1 / GPT); protocol already used in B0: written spec → builder → independent tester (different model/person) → Claude ruling → frozen snapshot hash.

---

## 2. Upgrade levers

| # | Lever | What becomes "ours" | Cost (INFERENCE) | Risk |
|---|---|---|---|---|
| L1 | **Blind-spot science** | Fix/break (CR/KR) of 11 reviewers (luna + 10 published models via replay), common-mode rate (E1b(b)), CAPA-style error similarity, first **empirical** estimate of a blind-spot ceiling on real agent artifacts (FINAL already runs R = 2 repeats for key arms) | ≈ $0 (T0/E4 data) | Low; replay fidelity limits |
| L2 | **Certified repair** | Conformal / Learn-then-Test layer: repair only if a calibrated block score passes a threshold guaranteeing **KR ≤ α with prob ≥ 1−δ**; risk–coverage curve; calibrate DEV+PILOT, test FINAL | ≈ $0 API; block labels needed | Medium: small n → loose bound; exchangeability across tasks/blocks |
| L3 | **2×2 independence test** | {same family (luna), other family (e.g. DeepSeek V4.1 Flash / GLM-5.2)} × {shared evidence (review W0), independent evidence (FRESH)}: does VP-CONTROL's claim hold on realistic audit artifacts? | +$20–50 | Medium: budget |
| L4 | **Auto-gold environment ("FAB-Gen-Verify")** | Generate new binders from new seeds, derive exact gold for numeric workpaper cells from the hidden world, inject controlled errors (incl. common-mode-type) → hundreds of auto-graded verification tasks; fixes the n = 22 power problem; a releasable dataset | $0 API, weeks of builder time | Realism critique; gold only for numeric cells; must never touch FINAL binders |
| L5 | **Own small verifier** | P3 above: open-weight 4–8B adjudicator trained with checker-as-reward | GPU rental; 1–2 months | High; depends on L4 |

**Draft recommendation:** core paper = L1 + L2 (+ L3 if budget allows); start L4 now in parallel (robust to G2 = NO-GO); L5 if time and GPU permit, otherwise as the master's research proposal.

---

## 3. Vietnamese angle candidates (unvalidated)
- **V1. FAB-VN:** localize the generator to Vietnamese Accounting Standards (VAS; Circular 200/2014/TT-BTC chart of accounts), VND, Vietnamese-language documents → does verification (and the evidence gate) hold cross-lingually?
- **V2. Real Vietnamese public data:** audited financial statements of HOSE/HNX listed companies; many publish both Vietnamese and English versions → a natural parallel corpus for **cross-lingual numeric consistency** checking with real-world (not injected) discrepancies.
- **V3. Vietnamese-capable student model** for the on-prem verifier (L5).
- **V4. Vietnamese expert validation:** auditors/accounting lecturers as additional human graders.

---

## 4. Hard rules (not negotiable)
- PREREG `23` frozen; prompt `25` not edited during T0; FINAL sealed; never open `SEALED_FINAL\` or `EVAL\`; rubric/gold/grader text never enters the method, baselines or demo; no rescue spending to make EIR win; every repository file in English.

## 5. Questions for the panel
1. Is the owner's worry right? What exactly would a committee / reviewer / admissions officer find unimpressive?
2. Which levers to keep, cut, reorder? What is missing?
3. Is T0-by-11/19 realistic? What must the midterm contain?
4. Is the Vietnamese angle real science or a gimmick? Which version, if any?
5. Teacher–student: feasible, legal, worth it?
