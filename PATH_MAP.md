# PATH MAP: old paths → new paths (consolidation of 2026-10-22)

Older files, receipts and prompts still cite the old paths. They are left unchanged on purpose: frozen receipts must keep their bytes. Use this table to resolve them.

Abbreviations: `G` = `D:\GRADUATION_THESIS`, `R` = `G\Thesis-financial-workpaper-verification` (this repo).

## Junctions (old path still works)

| Old path | Now | Mechanism |
|---|---|---|
| `G\FAB_GATE_M1_2026-10-05\` | `R\runs\FAB_GATE_M1_2026-10-05\` | junction |
| `G\FAB_P0_2026-10-06\` | `R\runs\FAB_P0_2026-10-06\` | junction |
| `G\FAB_D4_E0_2026-10-11\` | `R\runs\FAB_D4_E0_2026-10-11\` | junction |
| `G\FAB_D4_PLAN_CORE_2026-10-08\` | `R\` | junction to the repo root. `.agents\…` and `_handoff\…` still resolve; the files below **moved inside the repo** |

## Moved inside the repo (old PLAN_CORE root → new)

| Old (PLAN_CORE root) | New |
|---|---|
| `00_README_VA_DOI_CHIEU.md`, `01_PLAN_LOI_D4.md`, `02_REGISTRY_LOI_D4.md`, `08_BUDGET_INVENTORY_2026-10-10.md`, `23_PREREG_V2_T0_2026-10-19.md` | `docs\plan\` |
| `04_…`, `07_…`, `12_…`, `14_…`, `18_…`, `22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md` | `docs\rulings\` |
| `03_…`, `05_…`, `05b_…`, `10_…`, `17_…`, `24_…`, `25_…` | `docs\prompts\` |
| `06_…`, `11_…` | `docs\handoffs\` |
| `_reviews\*` | `docs\reviews\` |
| `09_…`, `13_…`, `15_…`, `19_…`, `21_…` | `deliverables\advisor\` |
| `16_…`, `20_…` | `deliverables\expert\` |
| `22b_…`, `22c_…` | `deliverables\partner\` |
| `PREP1\`, `PREP1B\`, `REDTEAM_2026-10-11\` | `evidence\PREP1\`, `evidence\PREP1B\`, `evidence\REDTEAM_2026-10-11\` |

## Moved from the thesis root

| Old | New |
|---|---|
| `G\FAB_D4_PIPELINE\00_PIPELINE_D4.md` | `R\PIPELINE.md` |
| `G\FAB_D4_PIPELINE\01_STATE_D4.md` | `R\STATE.md` |
| `G\FAB_D4_PROPOSAL_2026-10-06\`, `G\FAB_D4_ADVISOR_2026-10-07\`, `G\FAB_D4_HANDOFF_SOL_2026-10-07\`, `G\FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07\` | `R\history\<same name>\` |
| their `.zip` (+ `.sha256`), `G\VERIFY_MODE_EIR_PDF.zip` | `R\_handoff\` |
| `G\SOL_COMPILED_RESPONSE_TO_CLAUDE_2026-10-07.md` | `R\history\` |
| `G\deep-research-report.md` | `R\history\deep-research-report_2026-10-05.md` |
| `G\THESIS_PROPOSAL_FREEZE_AND_EXPERIMENT_ROADMAP_2026-10-06.docx` | `R\history\` |
| `G\FAB_D4_PLAN_CORE_2026-10-08$f.pdf` | `R\history\FAB_D4_PLAN_CORE_export_2026-10-11.pdf` |
| `G\D4-detail.pdf` | `R\deliverables\advisor\D4-detail_proposal_v3_2026-10-11.pdf` |
| `G\DIRECTION4_Sum.pdf` | `R\deliverables\advisor\DIRECTION4_Sum_2026-10-11.pdf` |
| `G\VERIFY_MODE_EIR_PDF\VERIFY_MODE_EIR_Workflow_Research_Gap.pdf` | `R\deliverables\advisor\VERIFY_MODE_EIR_Workflow_Research_Gap_2026-10-19.pdf` |
| `G\THESIS_EIR_ADVISOR_DEFENSE_2026-10-19.pptx` | `R\deliverables\slides\` |
| `R\Research_slides_10slide_revised.{pdf,pptx}` (owner, 10/22) | `R\deliverables\slides\` |
| `G\D4_THESIS_IDEA_PARTNER_DISCUSSION_EN_2026-10-08.docx`, `G\DIRECTION_4_PARTNER_ROADMAP_SIMPLE_2026-10-07.docx` | `R\deliverables\partner\` |

## Not moved (not D4, or governance)

`G\AGENTS.md` (Groq directive of another project; D4 prompts waive it), `G\AUTO_69\` (FinchAudit backup, read-only), `G\AUTO_69_R417_CODEX\` (topic-search history and the executor contract `ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`, still cited by `25`), `G\shared_runtime\`, the RAD tutorial decks, `FinchAudit_Partner_Brief_English.docx`.

## Paths updated in place on 2026-10-22

Only files that are still active: `docs\prompts\24`, `docs\prompts\25` (T0 OUTPUT DIR is now `R\runs\FAB_D4_T0_<date>\`; PREREG path; skills path), `.agents\skills\d4-workspace-rules\SKILL.md`, `PIPELINE.md` §6, and `STATE.md`. `23` is unchanged. Its sha256 is taken at freeze, so the move does not affect it.
