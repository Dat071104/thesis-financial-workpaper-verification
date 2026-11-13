# Red-team and upgrade record, 2026-11-01

> **This folder holds NO rulings.** Only `docs/rulings/T0_R*.md` binds the T0 run. The T0 executor (Grok / Luna) must not read or act on any file in this folder.
>
> The folder contains:
> - advisory proposals, written by Claude Opus 5.5 as plan owner;
> - adversarial design reviews, written by Claude Sonnet 5.5 subagents in assigned personas.
>
> None of it is peer review or external validation. All panelists come from one model family, so treat them as roughly 1–2 independent reviewers.
>
> Nothing here changes `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (frozen), prompt `25`, gates, caps, pins or seeds.

## Why it exists

On 11/01 the owner (SV1) and partner (SV2, Pai) felt D4 had "nothing of our own" and was not impressive enough for master's admission and a top-tier paper. Three red-team rounds were run on the whole final thesis product. The plan went v0 → v1 → v2, then to a lean v3 because the owner judged v2's budget (about $700) too high.

## Cross-review packet: send this folder, or the zip, to outside reviewers

Read these in this order:
1. `00_START_HERE.md`: brief for reviewers from other model families (GPT, open-weight) and for human readers. It covers the task, background, rules and settled items.
2. `02_REVIEW_POINTS.md`: the 12 load-bearing decisions to review, with nitpicks excluded.
3. `01_DECISIONS_REGISTER.md`: 40 decisions with source, dissent and confidence, and how panel disagreements were resolved.
4. `03_PANEL_INDEX.md`: one line per report (38 reports).

If only one file can be sent, use `CROSS_REVIEW_BUNDLE.md`, which joins 00 + 02 + 01 + the v3 plan.

## Read order

| # | File | What it is |
|---|---|---|
| 0 | `plans/04_ADVANCED_PLAN_v4.1_FINAL.md` | **Current plan (plan owner's final recommendation, 11/01 evening).** Adopts Sol's v4 as the base, with amendments A1–A8 (symmetric Study 2, a realistic writing budget, an hours gate, the midterm package, a $0 VM option). It takes effect once the students' adoption record (D1) and the supervisor's response are in. |
| 0c | `plans/05_PLAN_v4.2_DELTA.md` + `cross_review_audit/` | **v4.2 delta** after the independent audit. Adds Study 2b (cell-level EIR ablation, judge-free, under $3), fixes the π* analysis plan, adds a K4-D v1.5 baseline, removes the RQ4 metadata confound, unifies the cash forecast and VM rule, states the final scope |
| 0b | `D4_ADVANCED_PLAN_v4.1_CONSOLIDATED.pdf` (HTML source alongside) | **19-page English PDF:** the professor's six proposal items (problem / input-output, RQs / scope / gap, formulation, related work, data / baselines / metrics, method / plan), "what is ours", budget, hours, calendar, review process and evidence status |
| 0a | `cross_review_sol/` | GPT-6.1 Sol cross-review (4 workers + root): 12 RP verdicts, 5 major issues, v4 proposal, primary-source checks (TT108/2026, TT46/2025) |
| 1 | `plans/03_MASTER_PLAN_v3_LEAN.md` | Superseded by v4.1. Consolidated v0, v1, v2 and round 3 under a low budget. |
| 2 | `plans/02_PROPOSAL_v2.md` | Full-budget plan after round 2 (17 panels); scores, decisions, designs |
| 3 | `plans/01_UPGRADE_PROPOSAL_v1.md` | "Do No Harm" RQ1–RQ5, written after round 1 |
| 4 | `plans/00_UPGRADE_DRAFT_v0.md` | First web scan and the levers L1–L5 |
| 5 | `round3/` | Lean-optimisation panels (Sonnet 5.5, effort high or xhigh) and `PANEL_R3_RULES.md` |
| 6 | `round2/` | 17 panels on v1 (effort max) and `PANEL_R2_RULES.md` |
| 7 | `round1/` | 8 panels on the original plan |
| 8 | `SESSION_LOG_2026-11-01.md` | Orchestration log: agent ids, quota stops, T0 checks |

Older files cite paths as `S\...`, meaning the session scratchpad where they were first written. Those paths now map to this folder:
- `S\panel_0*` → `round1/`
- `S\panel_r2_*` → `round2/`
- `S\D4_*` → `plans/`

## Scores at a glance (v1, round 2)

| Measure | Score |
|---|---|
| Mean of all 17 panels | 5.7 / 10 |
| Panels 01–08 only (they also scored round 1) | round 1: 4.9 current plan → 7.1 forecast; round 2: v1 = 6.2 |
| Five reviewer-lecturers' provisional thesis grade | 6.2 as planned → 8.25 as upgraded |

The panels put the ceiling without real workpapers at about 8.5–9.

## Scores at a glance (round 3, on the lean plan)

| Plan | Mean of 13 panels |
|---|---|
| Lean as written | about 7.3 |
| Lean + fixes (= v3) | about 8.0 (Vietnamese committee scale about 8.5–8.8, R3-03) |
| v2 | about 8.0 nominal; 7.7 risk-adjusted, for about $700 |

v3's new money is about $25–80, with a hard maximum of about $100.

## Round-3 panels

| # | Role | Lens |
|---|---|---|
| 01 | Cost engineer | Prices, free resources, spend control |
| 02 | Study 2 architect | Code-grounded spec |
| 03 | VN committee grade | Real UIT and UFM rubrics |
| 04 | Methodologist | Minimal PREREG-L, sizes |
| 05 | Critical path | Week plan, workflow |
| 06 | Domain validity | CPA-lean, RQ4-VN |
| 07 | Red team of the lean plan | — |
| 08 | Committee chair | — |
| 09 | Supervising professor | — |
| 10 | NLP reviewer | — |
| 11 | Senior AI/ML | — |
| 12 | Practising auditor | — |
| 13 | SE reviewer | — |

## Status

- **2026-11-01, evening:** rounds 1–3 done (38 reports). `plans/03_MASTER_PLAN_v3_LEAN.md` is the current plan.
- T0 is handled by a separate session. This folder does not track it.

## Verification labels

The reports mark every factual claim as one of:
- **VERIFIED:** a primary source or local file was checked;
- **REPORTED:** secondary or search text;
- **INFERENCE:** the author's own estimate.

Students must open the primary sources before citing anything here.
