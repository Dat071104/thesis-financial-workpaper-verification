# FAB D4: verification and risk-controlled repair of LLM-generated financial workpapers

Graduation-thesis planning and experiment repo. Benchmark: FinancialAuditBench (FAB).

**Roles:**
- Claude (plan owner) writes the plans and PREREGs.
- Sol (`gpt-6.1-sol`) is the controller and reviewer.
- Workers are `gpt-6-luna` subagents.
- The owner makes the decisions.

| Path | Content |
|---|---|
| `00_README_VA_DOI_CHIEU.md` | Status, checklist trace, owner decisions |
| `01_PLAN_LOI_D4.md` | Core plan (DRAFT) |
| `02_REGISTRY_LOI_D4.md` | Conditions and contrasts registry (DRAFT) |
| `03_PROMPT_SOL_PREP1_COORDINATOR.md` | PREP-1 prompt for Sol |
| `.agents/skills/` | Reusable Codex skills (`d4-*`) |
| `PREP1/` | PREP-1 outputs (created by the run) |
| `_handoff/` | Zips for relay (git-ignored) |

**Rules:**
- No secrets in this repo.
- No FAB data, trajectories or binders are copied in; they are referenced by local path.
- Hidden-rubric-derived files are labelled as such.
