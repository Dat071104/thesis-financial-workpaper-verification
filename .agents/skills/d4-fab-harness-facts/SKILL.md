---
name: "d4-fab-harness-facts"
description: "Known facts and file locations for FinancialAuditBench (FAB): local data layout, code routing in llms.py, trajectory schema, cost and inspection tables, binder and task structure, and integrity hazards. Use when inspecting the FAB harness, data or trajectories for D4, to avoid re-discovering them and to cite file:line correctly."
---

# FAB facts for D4

These facts were verified by Claude on 2026-10-07 to 10-08. If you find something different, re-verify and report the discrepancy.

## Locations (read-only)

| What | Path |
|---|---|
| Data | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\`: `tasks\<id>\` (task.toml, instruction.md, `environment\workspace\` starting workbook, `tests\rubric.json` = **hidden rubric**), `review_tasks\<id>_review\`, `inputs\<binder>\` (evidence), `data\completion.parquet`, `data\review.parquet` |
| Code | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\src\financial_audit_bench\`: `llms.py` (routing), `benchmark\agent.py` (agent loop), `benchmark\grading\judge.py` (judge) |
| Review trajectories | `...\data\traj\review\<model>\<effort>\<task>\attempt-01\trajectory.json.gz`. ATIF-v1.7; `agent.extra` has `max_model_calls` (200), `reasoning_effort`, `max_tokens` (128000). |
| Completion trajectories | `D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY\data_completion\<model>\...` |
| Per-run metrics (review) | `...\W2\review_inspection.csv`: columns include `cost_usd`, `prompt_tokens_sum`, `cached_tokens_sum`, `completion_tokens_sum`, `model_calls`, `wall_s` |

## Structure

- 6 binders = manufacturing_v1_01/02/03 (8 tasks each, including accounts payable) + staffing_v1_01/02/03 (7 tasks each, no AP).
- 45 review tasks. The review template equals the completion template and the rubrics are equal (reported 45/45; T3 re-verifies).
- 10 reviewer models with 1 review attempt each. 11 completion models × 8 attempts (gpt-6-astra has 5 efforts).

## Routing (`llms.py`)

- `routed_litellm_model`:
  - prefixes `gpt-` and `claude-` are called directly (OpenAI Responses API / Anthropic);
  - `openrouter/...` goes through LiteLLM;
  - other names get `openrouter/` prepended.
- `cache_control: ephemeral` is set only when the model string starts with `claude-` or `anthropic/`. So `openrouter/anthropic/...` gets **no** cache_control.
- DeepSeek models get `reasoning_effort` added to `allowed_openai_params`.
- Measured cached share in FAB review runs: 86–96% of prompt tokens. Costs in the trajectories already include caching.

## Integrity hazards

- 23 of the 450 published review runs probed rubric files or their own trajectory: deepseek 15, gemini 6, grok 2 (`FAB_P0_2026-10-06\A1_REPLAY\integrity_runs.csv`).
- Replay once escaped its sandbox (`os.walk('/')`). Replay only inside a container.
- The agent may see `/logs/agent/trajectory.json` during a run. Check which paths are mounted before any new run.
