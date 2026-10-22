---
name: thesis-direction4-verification-blindspots-2026-10-05
description: "10/05 owner pivot back to professor's topic #4 (LLM output verification/risk control in finance) via DR \"verification blind spots\" on FinancialAuditBench; verified facts + my critique of GPT plan"
metadata:
  node_type: memory
  type: project
  originSessionId: e6966467-0614-48a7-b16c-5a2e52b56efe
  modified: 2026-10-08T17:38:07.425Z
---

**10/05: the owner left the "ideal replacement" search and went back to the professor's topic #4.** Topic #4 is "Nghiên cứu kỹ thuật kiểm chứng và kiểm soát rủi ro đầu ra của LLM trong tài chính". The professor's own text lists the outcome as "một khung đánh giá" (an evaluation framework).
- The basis is `D:\GRADUATION_THESIS\deep-research-report.md`. Verdict: CHARACTERIZATION-PROMISING, METHOD NOT YET JUSTIFIED. Candidate: verification observability gaps, C0–C3 ladder.
- The partner's framing: audit the weaknesses → publish → fix; if it can't be fixed, explain why, give possible solutions and say why it matters.
- The goal is a 9.5–10 grade.
- The owner said "tạm thời chưa làm gì" (do nothing yet): analysis only.

**Facts I verified on the web (10/05):**
- FinancialAuditBench is arXiv 2609.32835, submitted 26/9/2026 (UIUC Hockenmaier + Modus Audit). It has 90 tasks (45 completion + 45 review), 6 engagements and 11 models.
- Best model is Opus 5.5: 95.84 partial / 69.17 strict / pass^8 44.44.
- Review with Opus 5.5: strict 28.89 → 62.22 and partial 87.34 → 94.57. That leaves about 17/45 workpapers still failing.
- Some workpapers got worse after review.
- The grader's LLM judge is GPT-5.6 Luna (medium). The starting review workpaper came from a randomly chosen main-experiment model.
- HF `modusaudit/FinancialAuditBench`: the README says private, but the file listing is visible without login. MIT licence. Download not tested.
- Trajectories: 5,850 in 453 MB. The viewer is broken and the schema is unknown.
- Grader code: github.com/modus-audit/financial-audit-bench.

**My critique (given to the owner 10/05):**
- The DR's C1 gate is almost passed already by the paper's own numbers. The real gates are:
  - whether the residual is real or grader noise / strictness (cf. the REOPEN-2 F lesson);
  - a verification-miss funnel (available → inspected → recognized → repaired → preserved);
  - deterministic absorption, also given AuditFlow 2606.03031, which the DR missed.
- H2 ("trace helps") may come out null. Agent-as-a-Judge: gray-box vs black-box was only 92.07 vs 90.44 for the agent judge.
- Controls needed:
  - clean negatives (13/45 starting workpapers already strictly pass);
  - a placebo trace;
  - splitting actions-only from reasoning traces;
  - a finding → criterion matcher spec.
- Cost: the plan needs a frontier reviewer. Cheaper backbone: retrospective mining of the 450 published review trajectories, if the schema allows.
- SSB2 is reserved for P1 if P1 is alive.

**Open questions to the owner:**
- Is the algorithmic-M bar still binding?
- What budget and model access do they have?
- What is the timeline?
- What is P1's status?
- Has the professor seen the reframing?

Related: [[thesis-owner-definitions-2026-09-23]], [[thesis-salvage-d0-state-2026-09-30]], [[thesis-no-guess-ask-for-context]].

**Gate −1 result, 10/05 evening (Sonnet workers W1/W2/W4, $0): PASS WITH CONDITIONS.**
- Root: `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\`.
- Handoff for Sol: `HANDOFF_SOL_2026-10-05.zip` (sha 6cf58909…9696, 240 files). Start with `00_GATE_M1_SYNTHESIS_FOR_SOL.md`.

Facts:
- Both HF datasets are public.
- 533 criteria; 346 (65%) are graded by the LLM judge (gpt-5.6-luna, no seed, no majority vote).
- No per-run grades are released.
- Replaying bash commands recovers post-review workbooks: 75% clean.
- Linkage to the generator: content fingerprint + replay resolved 1 of 2 cases.
- Traces store no reasoning text; median 90k tokens.
- Reviewers open a median 14.6% of the inputs (~2 of ~7 confirmations).
- 15–16 DeepSeek/Gemini review runs probe rubric/gold files or their own trajectory.
- Replay escapes the sandbox on the host: `os.walk('/')` was killed. Run replays in a container or WSL only.

Next:
- W3 grader noise + calibration against the paper's 28.89/87.34: ≈$2.2 with the official judge; `W1/scripts/regrade.py` is ready. Awaiting GO from Sol/owners.
- Then Phase 0 (≈$25): grade the replayed 450 published review runs.
- My position: a two-tier bar (floor = characterization + miss funnel; ceiling = M chosen by the funnel). Stop the replacement search.

**Sol's reply, 10/05 late (owner relayed in chat; not on disk).**
- GO on #4; stop the replacement search.
- Gate −1 = PASS WITH CONDITIONS. The two conditions are W3 judge noise and replay fidelity (a stricter trust cohort plus 5–10 completion-replay checks).
- Funnel = available → inspected → recognized → repaired → preserved. Correction/residual/corruption rates.
- Leading M = ODEV (Obligation-Driven Evidence Coverage Verification), unfrozen. Baselines B0–B6, including a simple "open all d2a" rule and an oracle.
- Exclude flagged runs from the primary analysis. RQ1–4. Six contributions, including an external validation.

**My additions (10/05):**
- PROVEN: 99.8% of runs list `direct_to_auditor` (median 7 seen) but open 2. The problem is selection/stopping, not discovery.
- PROVEN: judge criterion IDs carry a layer namespace (evidence 49, disclosure 27, confirmation 24…), a free first-pass taxonomy. Binder file names are descriptive, so there is a risk of BM25 absorption.
- INFERENCE: only about 60–80 distinct pre-review errors exist (12.66% × 457 pts), and that is the real N.
- In FAB, "available" is degenerate. The P0 rubric→evidence map must never feed M (firewall). FalseAcceptance and Recognized cannot be measured in P0.

**Owner answers (10/06):**
- OpenRouter top-up of about $10–20, with an "optimal, not many runs" rule.
- Docker allowed for everything.
- Deadline: ASAP.
- The professor has not seen the reframing; fine, since it is the professor's own topic.
- P1 is still running.
- Prefer spawning agents for the checks.

**P0 launched 10/06.**
- Root: `D:\GRADUATION_THESIS\FAB_P0_2026-10-06\`. `00_PREREG_P0_v0.md` is frozen (sha 5c5bc644…7f03), written before any judge call.
- Judge policy: k=3 pre-review majority, fingerprint gating, sequential confirmation for post-review grades, `:batch` endpoint if it passes the smoke test.
- Calibration STOP rule: strict pass outside 9–17 of 44.
- Caps: W3 ≤ $3.5, P0-b ≤ $15. If over budget, drop tasks, not reviewers.
- Workers:
  - A1 replays the 450 runs in Docker with LO 7.4.7 and builds the trust tiers and integrity flags;
  - A2 builds the criterion→evidence map, coverage and BM25 absorption test;
  - A3 runs W3 and builds `grade_post` (no paid post-review grading without my GO);
  - A4 blind-recodes 60 criteria and audits the extractor on 20 runs.
- Docker hazard:
  - The daemon died at 13:05 on 10/05 on its own (before our gate work), and again at 15:10 during W1's LibreOffice image build.
  - P1 needs Docker (its H1 check). P1 has had no progress since q92 launched at 14:39 on 10/05, and its stop date is 10/07.
  - Rules: no heavy builds, never restart Docker.

**10/06 early-morning results.**

A3 is blocked by the permission classifier ("Credential Exploration") when loading the key from the project `.env`. I surfaced this to the user with 3 options. Do not work around it.
- Balance: account $10 credited, $4.30 used, $5.70 left.
- Key limit $4, key usage $0.

A2 is done (PROVEN; my recomputation matches):
- 533 criteria: SOURCE_REQUIRED 241, SOURCE_HELPFUL 145, ARTIFACT_LOCAL 147.
- SOURCE_REQUIRED (criterion, run) pairs: listed 99.9%, opened_any 95.3%, opened_all 77.2%. By reviewer, opened_all runs from gpt-5.6-terra 0.56 to Opus 0.92.
- `direct_to_auditor` holds a decisive file for only 17% of evidence-dependent criteria. So the "14.6% / 2-of-7" signal was misleading.
- H-A at file-open level looks weak, which tilts the decision toward H-B (anti-anchoring / re-performance) or the floor thesis. It now hinges on A4's VISIBLE audit (opened ≠ content seen).
- Absorption recall@5: BM25 names 0.45, names+text 0.49. The workbook's own Source Index parser reaches 0.68 (≥1 decisive file in the top 5 for 84%), a strong deterministic baseline against retrieval-ODEV.

Other:
- W2 tables have an `openrouter/` model-name prefix mismatch.
- A1 started Docker at 00:10, built a light image in 40 s, and is replaying with ETA ~02:50; it flagged 23 runs.

**A4 is done.**
- Map agreement with A2: dependency 3-class κ 0.69, binary κ 0.92, layer κ 0.82, decisive-file overlap 93%.
- Extractor: precision 0.99, d2a recall 0.85; recall depends on the model (gemini 0.47).
- Opened but not visible: 17%. A fingerprint VISIBLE rule has precision 1.0 and recall 0.82.
- My brief's flaw: re-seeding per model put all models on the same 2 tasks.
- PREREG v1 amendment (sha 82add1ee…) defines evidence-dependent = REQUIRED ∪ HELPFUL and reports inspection as an interval [VISIBLE_fp, OPENED_v2].
- H-A is ROBUST only at the conservative end.
- Next: A5 builds extractor v2 on A4's dev runs; A4 labels 20 held-out runs (seed 20261007, distinct tasks); I evaluate the result.

**STOPPED 10/06 01:10 by the owner; handed over to Luna.**
- Checkpoint: `FAB_P0_2026-10-06/CHECKPOINT_P0_2026-10-06_0110.md` (sha 1fdcc6e4…).
- Prompt: `PROMPT_LUNA_P0_RESUME_2026-10-06.md` (sha 7273af74…). It covers Phase A → Gate G1 with roles R0 coordinator, R1 replay, R2 judge, R3 extractor v2, R4 held-out labeller, R5 auditor; ≤ 3 concurrent; STOP at G1.
- State at handover:
  - A1 replayed 91/450 runs; 4 job dirs were killed in flight and must be deleted.
  - A3 has spent $0; the key route is blocked.
  - A4's held-out labels are partial (12 files); A5's extractor v2 is not frozen.
  - Docker is left running for P1.
- Pending decisions D1–D4: key/limit, flag freeze, P0-b GO, and telling Sol about the ODEV downgrade.

**Owner, 10/06: scope limited to Step 0.**
- Luna gets `PROMPT_LUNA_P0_STEP0_CLOSEOUT_2026-10-06.md` (sha e2f67e67…): verify, inventory, PRE-REG readiness, facts sheet, zip. No experiments, API or Docker.
- The Phase-A prompt is DEFERRED (banner added).
- Next: the closeout zip comes to me, then Claude + Sol settle the direction (CS problem, RQs, gap, M) before any further P0 execution.

How-to lessons:
- Custom agent types in `~/.claude/agents/sonnet-gate-{medium,high,xhigh}` load only after a restart.
- Agents resumed via SendMessage keep their context.

**10/06 P0 closeout received (zip sha 6d721859…9e59): ACCEPTED.**
- R1: 22 MATCH / 0 MISMATCH / 4 NOT VERIFIED. R2: 68 rules = 37 INVARIANT / 8 DIRECTION-DEPENDENT / 23 DEFECT. Scope respected.
- **I retracted "93% decisive-file overlap"**: exact-path any-overlap is 17/42 (40%), Jaccard 16%. The map is reliable only for the binary "needs source?" question (κ .92), not at file level.
- "Opened but not visible" is 17% only on the A+B subset; the wider labelled set gives 28%.

**My position for Sol (file `FAB_P0_2026-10-06/ADVISOR_DIRECTION_2026-10-06/01_CLAUDE_POSITION_DIRECTION_6_ITEMS.md`):**
- Merge the partner's Agentic-RAG diagram (topics 1+4) as the system/demo shell. The research core is the verification layer, evaluated on FAB.
- Method M: obligation extraction (visible only), blind re-performance with prior values masked (AS 1105.20), adjudication, a preservation gate, and escalation.
- RQ1 diagnosis / RQ2 method vs same-backbone review / RQ3 calibrated escalation. Floor = diagnosis + evaluation framework.
- Plan E1 (W3) → E2 (trimmed P0-b, 3–4 reviewers) → E3 pilot (terra, ~10 tasks) → E4 full → E5 → E6 demo.
- Published review cost per 45 runs (from trajectory metrics): deepseek $14.9, terra $15.9 … opus $123, astra $134. E1–E4 ≈ $35–60, while the $10–20 top-up only covers E1–E3.
- Next: owner relays to Sol, then shows the professor the 6 items, then D1 + budget, then I write PREREG v2 + the Luna E1/E2 prompt.

**10/06 evening: Sol's reply (relayed in chat, not on disk) and my D4 package.**

Sol's reply:
- Accepts P0 and STOP on the replacement search; #4 is PRIMARY; ODEV demoted.
- Anchoring stays a HYPOTHESIS only. Method = EIR (Evidence-First Independent Reperformance).
- Drop the λ metric in favour of max CR s.t. KR ≤ ε and cost ≤ B.
- A criterion typology is needed, since EIR is not for every criterion.
- E4 needs a stronger-model subset beyond terra; RQ3 is secondary.

My package: `D:\GRADUATION_THESIS\FAB_D4_PROPOSAL_2026-10-06\` (00–06) plus `.zip` (sha 913c215e…aaba).

New facts:
- VERIFIED: the review template is the blank completion template (45/45), and completion trajectories exist for all 10 reviewers (×8 attempts).
- VERIFIED, my computation of median completion $/run: terra 0.39, sol 0.91, opus 2.85, deepseek 0.11.
- REPORTED (WebFetch summary; Opus matches): paper Table 1 vs Table 4. Opus, Sol, Astra and Grok score ≤ their own completion after review; weaker models score above. ρ ≈ −0.83.
- A1 linkage screen (unconfirmed): sol generated 5 and terra 4 of the 24 confidently screened W0s.

My proposals:
- EIR phase 1 = the published completion (PUB, $0 agent).
- New baselines: B3 FRESH, B4 NAIVE-ADJ, UB1 ORACLE-MERGE, B5 compute-matched. These answer the owner's "glue" bar.
- Source-blind adjudication.
- E2 = completion-conditioned diagnosis (FFP / KBM / FBR / OM) as a headroom gate G2 before building M.
- DEV/TEST split by binder.
- Collision precedents: CoVe factored, MT-Bench reference-guided judge, self-preference.
- Budget corrected: full design ≈ $95–165, tiered. Tier 0 (E1+E2) costs $7–19.
- PREP-0 Luna prompt ($0) drafted.
- Pending: Sol's answers to the 5 questions; D1; owner sends file 03 to the professor.

**10/07: Sol's compiled reply + my package `D:\GRADUATION_THESIS\FAB_D4_ADVISOR_2026-10-07\` (00–05) + `.zip` (sha c7f5add1…5716).**
- Sol (file `SOL_COMPILED_RESPONSE_TO_CLAUDE_2026-10-07.md`): DEV1/PILOT2/FINAL3 binders; fresh attempt-01 fixed; OMP diagnostic; B4E; masked-vs-unmasked new paired runs; noise ≠ KR margin; HV ≥80% point / LB ≥70%; G3 Pareto (no Net, strict secondary); B3 mandatory numeric; B5 by E4.
- My reply: agree all 10 (7 with amendments); retracted ρ-as-evidence, δ-as-margin, skip-if-equal, ORACLE-MERGE-as-UB, $95–165 budget.
- VERIFIED today: 6 binders = 2 industries × 3, identical task types (mfg 8 incl AP, staffing 7) → split DEV=1 mfg, PILOT=1+1, FINAL=1 mfg+2 staffing (8/15/22), seed 20261007; no task-level grade exists yet → seal FINAL from E1; review $ means (terra .35, sol .95, opus 2.73, kimi .55, glm .73, deepseek .33), cached 86–96%; deepseek 15/45 integrity flags; FAB harness calls gpt-*/claude-* DIRECT, cache_control only for `claude-`/`anthropic/` prefix → Opus via OpenRouter loses caching; no NEW agent run ever done → added E0 smoke (~$1).
- New proposals: N1 W0 augmentation by FAB's own rule (power: FINAL ~34 errors → MDE 19–24pp; K=2 → 13–17pp); shared-draw (FRESH = M step 1); RQ3 confirmatory pair in E4; HV n≈30 (n=20 needs 17/20); judge-family audit; provider pinning; RQ1-FULL 10 reviewers (US/CN) after M freeze; kimi-k3 = CN model; drop UB oracle-evidence.
- Budget: Standard terra ≈$285 (+20% ≈$340); sol backbone ≈$545/$655; at-risk before G3 ≤$78. Owner decisions B-1…B-6 (incl. direct OpenAI/Anthropic key). PREP-1 Luna prompt ($0) supersedes unsent PREP-0. Next: Sol answers 5 Qs → Claude drafts PREREG v2-A/B, registry, split.
- **10/07 late: handoff `FAB_D4_HANDOFF_SOL_2026-10-07\` + zip (sha b0eef7c3…bd72)**: plan v2 (`01_KE_HOACH_D4_V2_CLAUDE.md`, optimized ≈$206/+15% ≈$237 terra; dropped B4 & UB; B2/B5/MU only on official W0; Opus 8 tasks; judge `:batch`; optional gpt-6-luna backbone probe ≈$5), PREP-1 prompt, pipeline. VERIFIED OpenRouter prices 10/07 (public endpoint): gpt-6-luna $0.10/$0.50; gpt-6.1-sol = gpt-5.6-sol in/out; Opus 5.5 $4/$20; gpt-5.6-luna:batch half; no "deepseek v4.1 pro". CN models not cheaper per run than terra (token usage). Next session: read FAB_D4_PIPELINE/01_STATE_D4.md, Sol review + PREP-1 report → write PREREG v2-A/B, registry, split, E0/E1/E2 prompts.
- **10/07 night (chat only, NO project edits; everything HOLD incl. PREP-1):** Sol reviewed handoff → APPROVE WITH CHANGES (B01 B4E def + forced-choice log → NAIVE-MERGE offline replaces B4; B02 B5 = "budget-matched", full M cost; D01 W0 extra = "controlled augmentation", official W0 primary, K=2 extension; S01 cluster by task, power = INFERENCE, gates = investment; F01 seal all FINAL outcome fields; C01 core = efficacy only). I accepted all 6. Core baselines frozen-in-principle: M, B0, B1-NEW, FRESH, B2, B4E(+NAIVE-MERGE), B5, B3-numeric; extensions X1 M-UNMASKED, X2 transfer, X3 K=2, X4 RQ1-FULL, X5 cross-family judge. **Owner switched primary backbone to gpt-6-luna** (effort medium; E2 via NEW runs; same-family judge caveat; claim scoped to low-cost backbone; fallback terra vs floor = owner TBD). Core est ≈$25–60 (INFERENCE). When reopened: record in FAB_D4_PIPELINE/01_STATE_D4.md, write PREREG v2.
- **10/08: advisor loop CLOSED.** Sol final handoff `FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07.zip` (sha 307cf83c…40bc; required J01 = X5 minimal in core + FFP/H_CR fix). My answer `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\` (00 checklist C01–C16 all APPLIED, no BLOCKER; 01 core plan; 02 registry) + zip → "PLAN CONSOLIDATED / EXECUTION HOLD". Key choices: M = A/B selection per block, REPAIR only if STRONG after deterministic citation check; B4E gate = HIGH self-confidence; NAIVE-MERGE from forced_choice; X5 judge 2 = claude-sonnet-5.5, census discordant ≤60 + blind humans, Δ_hc rule; G1 human check 24/30; E4 95% task-cluster bootstrap, ε_KR=0, MME 5pp, Holm over 5 secondaries; core cost ≈$50–125 incl. contingency (INFERENCE). Everything HOLD incl. PREP-1; STATE not updated (do it when owner reopens).
- **10/09: PREP-1 judged ACCEPTED (PASS WITH ISSUES); Sol 6.1-max second review (chat only, S1–S7) → Amendment A1, plan/registry v3 edited in place (10/08 version = git 36deb1b; A1 NOT committed).** Files: repo `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md` (decision table, D1–D4 disagreements), `05_PROMPT_SOL_PREP1B_ADDENDUM.md` ($0: lit addendum RARR/CRITIC/V&E, AUG feasibility, D extractability, template profile, skill fix). Key A1: B2→B2-LV (RARR/CRITIC-style, same evidence contract+gate+budget; default S*); MERGE-AGENT (blinded A/B files); NAIVE-MERGE & B4E descriptive only; new arm **M_R = EIR on W_B1** (my answer to Sol S4: Sol's complementarity example doesn't apply to M since CR_M ≲ FFP; G2 now two routes R-M H_CR / R-MR G_R=FSRM/#err); E4 mutually exclusive labels (HARM first; POSITIVE needs LB ΔCR>0 & point ≥ MME 5pp & UB ΔKR ≤ NIM_KR 2pp & severe ≤), fixed-sequence H1 (M* vs B1) → H2 (M* vs S*), Holm only over real competitors; inference = task sign-flip + test-inversion CI (percentile bootstrap → sensitivity); R=2 for M*,B1,S* in FINAL; G-POWER (δ*=10pp, power .8) → owner AUG-ON/OFF (replay FAB completions preferred, never luna W0); typed evidence contract VALUE/COMPUTED/TEXT (+independent TEXT support check, gate precision audit); ABL-PRES≡ABL-ESC (verified) → ABL-NOGATE/NOCHECK/SELFCONF; ACCEPT_SCOPED, miss funnel F0–F6, FA/coverage/workload. VERIFIED today: D = 1,029 files (684 PDF all with /Font, 0 images; 336 xlsx). Cost core ≈$55–165 (+AUG $30–85); human ≈25–35 h/person (the real bottleneck). Next: owner OD-1..3 → PREP-1b ‖ Claude writes PREREG v2-A/B → Sol one combined review round. STATE file updated 10/09.
- **10/08 later:** `FAB_D4_PLAN_CORE_2026-10-08\` is now the project REPO (future GitHub): README.md, .gitignore (ignores .env, _handoff/, *.zip), MANIFEST.sha256, `03_PROMPT_SOL_PREP1_COORDINATOR.md` (controller = Sol running **gpt-6.1-sol**; workers gpt-6-luna, effort chosen by Sol; outputs → `<repo>\PREP1\`, zip → `<repo>\_handoff\`), and repo-scoped Codex skills in `.agents\skills\` (d4-workspace-rules, d4-coordinator-verify, d4-receipts-manifest + make_manifest.py, d4-lit-collision-audit, d4-fab-harness-facts, d4-price-snapshot + price_snapshot.py). Old plan zip moved into `_handoff\`.
