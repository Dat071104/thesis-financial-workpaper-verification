# FAB D4: verification and risk-controlled repair of LLM-generated financial workpapers

Graduation-thesis planning and experiment repo. Benchmark: FinancialAuditBench (FAB). Method under test: EIR (Evidence-First Independent Reperformance).

> **On branch `spike/p-gen-1-r2` (Step 3, run 2)?** Start at [`handoff_spike/README_PAI.md`](handoff_spike/README_PAI.md). The only spec is [`build/spike/DECISIONS_IN_FORCE.md`](build/spike/DECISIONS_IN_FORCE.md). Ignore `HANDOFF.md`, `STATE.md` and `PIPELINE.md` below; they describe work on `main`.

**Start here (main):** [`HANDOFF.md`](HANDOFF.md), then [`STATE.md`](STATE.md). Process and roles: [`PIPELINE.md`](PIPELINE.md). Old path to new path: [`PATH_MAP.md`](PATH_MAP.md).

**Roles:**
- Claude (plan owner) writes the plans and PREREGs.
- Sol (`gpt-6.1-sol`) is the reviewer.
- Luna (`gpt-6-luna`, max) executes; its subagents are also `gpt-6-luna`.
- The owner makes the decisions.

## Layout

| Path | Content |
|---|---|
| `HANDOFF.md`, `STATE.md`, `PIPELINE.md`, `PATH_MAP.md` | Entry point, current state, process, path map |
| `docs/plan/` | `00` status and checklist trace · `01` core plan (v3 + A2) · `02` registry · `08` budget inventory · **`23` PREREG-T0 (DRAFT)** |
| `docs/rulings/` | `04` PREP-1 + A1 · `07` PREP-1b + A2 · `12` E0 · `14` red team + A3 · `18` Sol v2 + A4 · **`22` professor GO + A5** |
| `docs/prompts/` | `03` PREP-1 · `05`/`05b` PREP-1b · `10` E0 smoke · `17` Sol review v2 · **`24` Sol review T0** · **`25` Luna T0** |
| `docs/handoffs/` | `06`, `11` (superseded by `HANDOFF.md`) |
| `docs/reviews/` | Sol reviews (`SOL61_REVIEW_PLAN`, `SOL_REVIEW_V2`; T0 review goes here) |
| `deliverables/advisor/` | `09` brief · `13`/`15`/`19` reports v1–v3 (**`19` current**) · **`21` short plan** · `D4-detail` (26 pp proposal v3) · `DIRECTION4_Sum` (3 pp) · `VERIFY_MODE_EIR` handout |
| `deliverables/partner/` | **`22b` roadmap (7 pp, EN)** · **`22c` fixed architecture diagram (PNG + HTML source)** · older partner docx (10/07, 10/08) |
| `deliverables/expert/` | `16`, **`20`** finance-expert packets (panel D) |
| `deliverables/slides/` | 40-slide defense deck (10/19) · 10-slide revised deck (10/22) |
| `evidence/` | `PREP1/`, `PREP1B/`, `REDTEAM_2026-10-11/` (accepted run outputs; read-only) |
| `history/` | Packages from 10/05–10/07 (proposal, advisor, Sol handoff, final advisor handoff), Sol's compiled response, deep-research report, early exports |
| `memory/claude/` | Snapshot of Claude's project memory (2026-10-22) |
| `.agents/skills/` | Reusable Codex skills (`d4-*`) |
| `runs/` | **git-ignored, local only.** `FAB_GATE_M1_2026-10-05`, `FAB_P0_2026-10-06`, `FAB_D4_E0_2026-10-11`, and future `FAB_D4_T0_<date>` |
| `_handoff/` | **git-ignored.** Zips for relay |

Numbered files keep the names they had in the plan, so a reference such as "file `23`" still finds them.

## Rules

- No secrets in this repo. `runs/` contains an `env_copy` and FAB data, which is why it is git-ignored.
- No FAB data, trajectories or binders are committed; they are referenced by local path.
- Hidden-rubric-derived files are labelled as such.
- Each folder has one writer (see `PIPELINE.md` §6).
