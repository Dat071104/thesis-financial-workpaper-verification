# Decisions register: D4 plan v3

This register covers every load-bearing decision. For each one it records who proposed it, who dissented, how Claude (the plan owner) resolved it, and how confident we are.

**Sources:**
- `R1-xx`, `R2-xx`, `R3-xx` refer to `round1/panel_0xx`, `round2/panel_r2_xx` and `round3/panel_r3_xx`.
- "Owner" is SV1's explicit instruction.

**Confidence:** H = high, M = medium, L = low.

**RP** gives the linked review point in `02_REVIEW_POINTS.md`.

## A. Framing and scope

| ID | Decision | Status | Proposed or decided by | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D01 | Reframe from "a method (EIR) on a borrowed benchmark" to **measurement + mechanism + control**; EIR is a preregistered hypothesis, not the contribution | adopted (v2) | R2 consensus (02, 09, 13, 16); Claude | none major | H | RP-2 |
| D02 | Title "Fix or Break? Measuring When AI Reviewers Repair or Corrupt Agent-Prepared Audit Workpapers"; tagline "Do no harm, measured" | adopted | R2-04; Claude | R2-01 preferred a plain question title | M | — |
| D03 | Remove "evidence independence decides", "certified" and "guarantee" from the title and claims; construct renamed "conclusion-blind re-derivation" | adopted | R2-01/02/03/04/08/13/16/17 | none | H | — |
| D04 | Scope sentence: reperformable cells of synthetic, staff-level workpapers (English, USD); no claim about real audits, law or advice quality | adopted | R2-14, R3-12 | none | H | — |
| D05 | **Lean budget:** new money ≤ about $100 (expected $25–80); GPU $0 | adopted | Owner | v2's $700 | H | RP-10 |
| D06 | Committed core: K0 packaging, K1 integrity, K2 registration, K3 Study 1, K5 RQ4-VN, K6 auditors, K7 code assurance, K8 demo, K12 defence kit, plus the supervisor loop | adopted | R3-05, R3-08, R3-03; Claude | R3-03 wanted K7 demoted (judged invisible to a committee) | M | RP-1, RP-10 |
| D07 | **Study 2 gated:** spike 11/22, KC1 12/15, KC2 1/20; the deterministic layer K4-D ($0) runs once the spike passes | adopted | R3-05, R3-08, R3-03, R3-09; Claude | R3-11 and R3-10 treat Study 2 as the scientific core | M | RP-1 |
| D08 | FAB method chain (B1 → E3 → E4) only if G2 = GO, re-costed after E2 measures agent $ per run | adopted | R3-01, R3-05 | none | H | — |
| D09 | Small-verifier **training cut from the thesis**, turned into a master's proposal; optional ≤ 10-day Kaggle half-pilot only after KC2 | adopted | R3-11, R3-07, R2-09, R2-10 | R2-05 proposed a gated SFT → DPO → GRPO track | M-H | RP-12 |
| D10 | Thesis written in English by the students; no page cap; AI only proofreads (disclosed); about 110–130 main pages | adopted | Owner (11/01); Claude | none | H | — |
| D11 | Press and dissemination out of scope; arXiv optional; OSF timestamp mandatory | adopted | Owner; R3-03 (arXiv alone does not move the grade) | R2-10 and R2-04 wanted an early arXiv for scoop protection | H | — |

## B. Study 1 (T0 data)

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D12 | **Headline estimands:** human-confirmed BROKEN count (CP bound); fix rate bracketed by human and judge labels; shared-miss census (CM_F); break-even KR* arithmetic | adopted | R3-04, R2-16, R2-11 | R2-04 wanted the 11-reviewer figure as headline | M | RP-2 |
| D13 | 10-model replay table → appendix, coverage-conditional, with a 50% fidelity drop rule | adopted | R2-08, R3-04, R3-07 | R2-04, R2-10 | M | RP-2 |
| D14 | Drop IPW, tipping point, atom bound, CAPA, the KR significance test and binder p-values; Rogan–Gladen as one appendix example | adopted | R3-04, R2-01, R2-09 | R2-08 had these in its long outline | H | — |
| D15 | **False assurance is undefined on T0**; report the residual miss rate; FA only in Study 2 and EIR | adopted (corrects v2) | R3-04 | v2 §5.1 had FA as co-primary on T0 | M-H | RP-5 |
| D16 | Judge bias: deterministic stratum as headline; cue-stripped edit lists; **Haiku 5.5** as judge-2 (κ-gated, else Sonnet on ≤ 80 items); planted probes; pre-registered 10 pp rule | adopted | R3-10, R3-01 | R2-13 and R3-07 wanted a 2-family judge more broadly | M | RP-5 |
| D17 | PREREG-L filed in full + PREREG-G as a one-page stub by **11/13**; full PREREG-G before the first Study-2 adjudicator call | adopted | R3-04 | R2-08 wanted both in full by 11/13 | H | RP-10 |
| D18 | 13 numbers need student Tier-1 memos (R3-04's defaults: BROKEN cap 25, 10 hidden controls, CM_F, CP 90%, …) | adopted | R3-04, R2-12 | — | M | RP-11 |

## C. Study 2 (gated)

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D19 | Block-level only: no agents, no Docker, no world re-render; **Record-level edits on a retrieved-K = 8 pack** | adopted | R3-02 (verified in code: re-render gives no consistency) | v2 assumed re-render | H | RP-3 |
| D20 | Patch **P-GEN-1** (the generator deletes the world, `fsm.py` L73, L110–116). Registered by: upstream commit + lockfile; wrapper hash; equivalence test; `WORLD_MANIFEST` with commit-reveal. Seed ranges DEV 7,100,000+ and TEST 7,230,017+ | adopted | R3-02, R3-07; verified by Claude | none | H | — |
| D21 | Gold only for COPY, AGGREGATE and ARITHMETIC cells with a unit-tested template (≤ 6 operands, equal to the world on 100% of cells); 150-cell gold audit with 0 errors | adopted | R3-02, R2-08 | none | H | — |
| D22 | Natural errors from **two weak preparer families** (local Qwen3.5-4B Q4, gpt-5-nano or DeepSeek Flash); ≥ 240 discordant blocks | adopted | R3-01, R3-02 | R3-12: model errors ≠ junior errors | M | RP-9 |
| D23 | At least 2 reviewer families + a same-model resample (negative control); optional pinned ladder from Qwen 4B to luna | adopted | R3-10 (FATAL otherwise), R3-11 | none | H | RP-3 |
| D24 | **Primary = anchoring cost on natural-error blocks** (draft visible vs hidden, evidence supports gold). Secondaries: silent anchoring, family cost, decoy acceptance | adopted (Claude's merge) | R3-02, R3-04 | R3-10: "senior-approved" cue under conflicting evidence; R3-11: draft effect in silent or decoy cells | M | RP-3 |
| D25 | Headline and falsifiers registered (R3-11 template: "draft visibility, not model family, governs wrong acceptance"); Figure-1 skeleton in the PREREG-G stub | adopted | R3-11 | — | M | RP-3 |
| D26 | Certificate = one-sided CP on binder units (one repaired block per binder), α = 0.10, δ = 0.10 (≥ 22 repairs at 0 harms); LTT only with a real ≥ 12-config knob; 200 re-splits; leave-one-template-out and leave-one-industry-out | adopted | R3-11, R3-04, R3-02 | v1 and v2 called it "LTT certified repair" | M | RP-4 |
| D27 | Checker binding v2 (label in row or header, period co-located, reject sibling labels, reject bare-operand COMPUTED) + ≥ 220 decoys; v1 vs v2 reported | adopted | R3-02, R3-10, R3-13 | none | H | — |
| D28 | Reproducibility: pinned open weights; provider pin with fallbacks off; cassette store; drift canary; `:free` models never in primaries | adopted | R3-01, R3-07 | — | M | RP-8 |

## D. RQ4-VN and domain validity

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D29 | RQ4-VN committed and owned by SV2: about 46 items (≥ 24 stale-regime, 8 near-miss, 6 opening-balance mapping, 6 unanswerable, 8 stable) + 6 English twins. Arms A1 / A2 / A2b / A3 / A4. One primary: A3 vs A1 on stale-regime items. ≤ $10 | adopted | R3-09, R3-06, R3-12 | R3-07: primary partly tautological; R3-07 wanted ≥ 100 templated items; R2-03 had 72 items and 7 arms | M | RP-6 |
| D30 | AI-governance texts (AI Law, SBV Circular 53, PDPL, Decree 254) left out of the RQ4 item set; Ch. 2 context only | adopted | R3-12, R3-06 | R2-17 wanted them as the "most topical" corpus | M | RP-12 |
| D31 | "Unsuitable advice": a scope-guard test only (36 prompts, regex + human check); claim "control tested", never advice quality | adopted | R2-03, R2-17, R3-06, R3-09 | none | H | — |
| D32 | Auditors: recruit 4, keep 2–3; 36–40 balanced items; judgement tasks only; claim agreement % with a CP CI; window 11/28–12/13 | adopted | R3-12, R3-06, R3-07, R3-09 | R3-07, R3-09, R3-11 wanted 3 raters minimum; R2-06 wanted 80 items and about $260 | M | RP-7 |
| D33 | Correct ESCALATE is scored; "REPAIR" becomes "proposed change" in practitioner text; assertion × procedure map | adopted | R2-14, R2-11, R3-12 | none | H | — |

## E. System, demo, process

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D34 | **Five code fixes before any new paid run.** By 11/19: 408/INFRA + cassette store; DEV guard. By 12/04: locale normaliser; binding v2; retrieved-K | adopted | R3-13 (code-referenced) | none | H | — |
| D35 | Assurance ranked: CI (ubuntu + windows, skip = fail) > cassette store > property tests > mutation testing > narrow differential kernel (called a "differential test", not independence). Local Linux container cut | adopted | R3-13 | R2-15 had a fuller N-version plan | H | — |
| D36 | Demo = an evidence viewer over real logs (6 screens; review-note sheet; sign-off block; "grader was wrong" case; live checker; recorded model output); NO-GO fallback to Study-2 logs; video fallback | adopted | all panels; R3-13 spec; R3-12 audit objects | none | H | — |
| D37 | Builders off the T0 laptop: a GCP CPU VM or a rented remote desktop (VM capped at about $30); local inference only when T0 is idle | adopted | Owner; R3-05, R3-01 | — | H | — |
| D38 | Integrity package K1 (see RP-11) plus ≥ 2 outside signals (professor's written acknowledgement, auditor agreement, witnessed rerun, outsider rerun) | adopted | R2-12, R3-08, R3-03, R3-09 | none | H | RP-11 |
| D39 | Supervisor loop: Report #1 by 11/08; Friday status; conditions C1–C8 for his sign-off | adopted | R3-09 | — | H | — |
| D40 | Workflow: one-page builder specs; acceptance tests by a different vendor; every bug ships with a failing test; three advisor sessions per week; **no new safeguard without a stated STOP cost** | adopted | R3-05 | — | H | — |

## Panel disagreements and how Claude resolved them

1. **Study 2: committed or gated.**
   - R3-10 and R3-11 see it as the core; R3-05, R3-08, R3-03 and R3-09 say option.
   - **Resolved:** gated, with K4-D at $0 as a guaranteed partial result. → RP-1.
2. **Study 2 primary.**
   - R3-02 / R3-04: natural-error anchoring. R3-10: senior-cue under conflict. R3-11: silent and decoy draft effect.
   - **Resolved:** the natural-error anchoring cost is primary (natural, powered at N ≥ 80); the others are secondaries. → RP-3.
3. **Number of auditors.**
   - 2 (R3-06, R3-12) vs 3 (R3-07, R3-09, R3-11).
   - **Resolved:** recruit 4, keep 2–3; the claim is percent agreement, not κ. → RP-7.
4. **RQ4 size.**
   - 44 (R3-06), ≥ 46 with ≥ 24 stale (R3-09), ≥ 100 templated (R3-07).
   - **Resolved:** about 46, with templated extension optional if the headroom check shows a smaller effect. → RP-6.
5. **AI-governance corpus.**
   - In (R2-17) vs decoration (R3-12).
   - **Resolved:** context only. → RP-12.
6. **LTT vs CP.**
   - **Resolved:** CP by default; LTT only with a real knob (R3-11). → RP-4.
7. **11-reviewer replay as headline.**
   - Yes (R2-04, R2-10) vs appendix (R2-08, R3-04).
   - **Resolved:** appendix.
8. **Grade scales.**
   - R3-03 uses a Vietnamese committee scale (higher); others use a rigour scale.
   - **Resolved:** report both.
9. **FA on T0.**
   - v2 had it; R3-04 showed it is undefined.
   - **Resolved:** removed. → RP-5.

## Decisions Claude made beyond any single panel

- **Merging the Study 2 designs** of R3-02, R3-04, R3-07, R3-10 and R3-11 into one spec, `plans/03` §4.
- **Committed core plus outside signals** as the grade lever. This synthesises R3-03, R3-07, R3-08 and R3-09 into an explicit rule: a 9 needs ≥ 2 outside signals.
- **Closing a T0 STOP that Claude had caused.** T0-R19 §1 added a hash check that caused STOP Q008. Claude answered it in T0-R20 with a standing rule for unreadable files. Lesson D40: no safeguard without a stated STOP cost.
- **Scope of this session.** From 11/01 13:00 a separate session handles T0. This register covers only the upgrade plan.
