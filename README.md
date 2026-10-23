# FAB D4: verification and risk-controlled repair of LLM-generated financial workpapers

Graduation-thesis planning and experiment repository. Benchmark: FinancialAuditBench (FAB, 45 audit tasks). Method under test: **EIR** (Evidence-First Independent Reperformance): redo the workpaper independently from the source documents, compare, let a blinded LLM decide each difference with citations, check every citation in code, and apply only verified corrections.

## Status (2026-10-23)

| Layer | Status |
|---|---|
| 1. Engineering core | **DONE** (mock only; ruling `30`) |
| 2. Independent verification | **PENDING** (partner: snapshot receipt, black-box tests, review, mock demo) |
| 3. Paid scientific evaluation | **NEXT** (T0, prompt `25`, starts when the keys are funded) |

No scientific result exists yet. Details: [`STATE.md`](STATE.md).

## Start here

| If you are… | Read |
|---|---|
| New to the project | [`docs/plan/31_ROADMAP_2026-10-23.md`](docs/plan/31_ROADMAP_2026-10-23.md): plain-language plan, phases, checklists |
| The partner (SV2) | [`deliverables/partner/32_PARTNER_HANDBOOK_PAI_EN_2026-10-23.pdf`](deliverables/partner/32_PARTNER_HANDBOOK_PAI_EN_2026-10-23.pdf), then [`29`](deliverables/partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md) and the spec [`22d`](deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md) |
| An advisor session (Claude) | [`HANDOFF.md`](HANDOFF.md) → [`STATE.md`](STATE.md) → [`PIPELINE.md`](PIPELINE.md) |
| Looking for an old path | [`PATH_MAP.md`](PATH_MAP.md) |

## Branches

| Branch | Content |
|---|---|
| `main` | Plans, rulings, prompts, reviews, deliverables (this branch) |
| `build/sol-dev` | Method code built by the Sol builder (`src/d4/`), B0 = commit `199f7e6`. Unmerged on purpose until `V2C_INPUT_PACKAGE` |

## Roles

- **Owner** (SV1, with the partner SV2): decisions, money, keys, relaying files.
- **Claude** (plan owner): plans, PREREGs, rulings, prompts.
- **Sol** (`gpt-6.1-sol`): reviewer; in a separate session, the method builder (prompt `28`).
- **Luna** (`gpt-6-luna`, max): executes experiments (T0, E3, E4).
- **Partner** (SV2): independent tests, review, demo, blind human grading.

## File index

Numbers are stable: a reference such as "file `23`" or "ruling `30`" always finds the file. **Language:** every file written from 2026-10-23 is in English. Older numbered files marked *VI* are in Vietnamese and keep their original bytes on purpose: several are frozen by hash (`23`), cited by receipts, or were already sent to their readers. The English title below says what each one is; ask Claude for an English reading copy when needed.

### `docs/plan/`: plans

| File | What it is | Lang | Status |
|---|---|---|---|
| `00_README_VA_DOI_CHIEU.md` | Plan README and cross-check trace (10/08) | VI | historical |
| `01_PLAN_LOI_D4.md` | Core plan v3 + A2 (method, metrics, statistics) | VI | reference |
| `02_REGISTRY_LOI_D4.md` | Registry of conditions, metrics and gates | VI | reference |
| `08_BUDGET_INVENTORY_2026-10-10.md` | Three budget tiers | VI | superseded by `31` §8 |
| `23_PREREG_V2_T0_2026-10-19.md` + `.sha256` | **PREREG for T0** (E1, E1b, E2; gates G1, G2) | VI | **FROZEN r3, 10/22** |
| `31_ROADMAP_2026-10-23.md` | **Current roadmap** P2–P10, pre-payment readiness | EN | **current (r3)** |

### `docs/rulings/`: Claude's rulings and amendments

| File | What it is | Lang |
|---|---|---|
| `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md` | Ruling on PREP-1 + Sol 6.1 review; Amendment A1 | VI |
| `07_PHAN_QUYET_PREP1B_2026-10-10.md` | Ruling on PREP-1b; Amendment A2 | VI |
| `12_PHAN_QUYET_E0_2026-10-11.md` | Ruling on the E0 smoke test ($0.17) | VI |
| `14_PHAN_QUYET_REDTEAM_A3_2026-10-11.md` | Red-team ruling; Amendment A3 | VI |
| `18_PHAN_QUYET_SOL_V2_A4_2026-10-11.md` | Ruling on Sol review v2; Amendment A4 | VI |
| `22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md` | Professor GO; Amendment A5 (fast track, two keys) | VI |
| `26_PHAN_QUYET_SOL_T0_2026-10-22.md` | Ruling on Sol's T0 review and closure check (appendix 3: builder role) | VI |
| `30_RULING_B0_READY_FOR_API_2026-10-23.md` | **B0 build accepted**; snapshot receipt template (§5) | EN |

### `docs/prompts/`: prompts sent to Sol and Luna

| File | What it is | Lang |
|---|---|---|
| `03`, `05`, `05b` | PREP-1 / PREP-1b coordinator prompts | EN |
| `10_PROMPT_LUNA_E0_SMOKE.md` | E0 smoke test (also the firewall-audit procedure reused by T0) | EN |
| `17_PROMPT_SOL_REVIEW_V2_…` | Sol review of report v2 | VI |
| `24_PROMPT_SOL_REVIEW_T0.md` | Sol review of the T0 PREREG | VI |
| `25_PROMPT_LUNA_T0.md` | **T0 run prompt** (Step 0, preflight, caps, steps) | EN |
| `27_PROMPT_SOL_CLOSURE_T0.md` | Sol closure check of the T0 fixes | VI |
| `28_PROMPT_SOL_BUILD_DEV.md` | **Sol builder prompt** (B0 no-API, B1 on DEV) | EN |

### `docs/reviews/`: Sol's reviews (written by Sol)

`SOL61_REVIEW_PLAN_2026-10-09.md` (plan v2), `SOL_REVIEW_V2_2026-10-11.md` (report v2), `SOL_REVIEW_T0_2026-10-22.md` (T0 PREREG), `SOL_CLOSURE_T0_2026-10-22.md` (closure check). Mixed VI/EN.

### `docs/handoffs/`

`06`, `11`: old advisor handoffs (VI), superseded by `HANDOFF.md`.

### `docs/receipts/`

Signed receipts, starting with `SV2_PREGRADE_SNAPSHOT_<date>.md` (template: ruling `30` §5). Empty until the partner signs.

### `deliverables/`

| Folder / file | What it is | Lang |
|---|---|---|
| `partner/32_PARTNER_HANDBOOK_PAI_EN_2026-10-23.{html,pdf}` | **Partner handbook** (10 pages): science, status, first tasks, money | EN |
| `partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md` | Partner manual: role, grading workload, chapter split | EN |
| `partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md` | Engineering spec + firewall rules (the spec the partner tests against) | EN |
| `partner/22c_SO_DO_KIEN_TRUC_EIR_FIXED_2026-10-19.{html,png}` | EIR architecture diagram | EN |
| `partner/22b_*` | Partner next-step package (10/19) | EN, superseded by `29`/`32` |
| `partner/*.docx` (10/07, 10/08) | Early partner documents | EN, historical |
| `advisor/09`, `13`, `15`, `19`, `21` | Brief and reports for the professor (`19` v3 = baseline sent; `21` short plan) | VI |
| `advisor/D4-detail_…`, `DIRECTION4_Sum_…`, `VERIFY_MODE_EIR_…` | Proposal v3 (26 pp), 3-page summary, EIR handout | EN |
| `expert/16`, `expert/20` | Finance-expert packets v1, v2 | VI |
| `slides/` | 40-slide defense deck (10/19), 10-slide revised deck (10/22) | EN |

### Other folders

| Path | Content |
|---|---|
| `evidence/` | Accepted outputs: `PREP1/`, `PREP1B/`, `REDTEAM_2026-10-11/` (read-only) |
| `history/` | Packages from 10/05–10/07, Sol's compiled reply, deep-research report, early exports, first version of the partner handbook (read-only) |
| `memory/claude/` | Snapshot of Claude's project memory |
| `.agents/skills/` | Reusable agent skills (`d4-*`) |
| `runs/` | **git-ignored, local only**: FAB data and run outputs (`FAB_GATE_M1_…`, `FAB_P0_…`, `FAB_D4_E0_…`, future `FAB_D4_T0_<date>`) |
| `_handoff/` | **git-ignored**: zips for relay |
| `MANIFEST.sha256` | sha256 of every tracked file on `main` |

## Rules

- No secrets in this repo. `runs/` contains an env copy and FAB data, which is why it is git-ignored.
- No FAB data, trajectories or binders are committed; they are referenced by local path.
- Hidden-rubric-derived files are labelled as such.
- Each folder has one writer (`PIPELINE.md` §6).
- Every new file is written in English.
