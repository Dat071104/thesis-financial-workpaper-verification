---
name: "d4-fab-harness-facts"
description: "Known facts and file locations for FinancialAuditBench (FAB): local data layout, code routing in llms.py, trajectory schema, cost and inspection tables, binder and task structure, and integrity hazards. Use when inspecting the FAB harness, data or trajectories for D4, to avoid re-discovering them and to cite file:line correctly."
---

# FAB facts for D4

These facts were verified by Claude on 2026-10-07 to 10-08. The routing section was corrected on 10-10 (PREP-1b R11 patch) and a harness-run section was added the same day. If you find something different, re-verify and report the discrepancy.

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
  - performs model-string normalization: with `api_base`, slash-qualified names stay unchanged and other names get `openai/` prepended; without `api_base`, names beginning `openrouter/`, `openai/`, `gpt-`, or `claude-` stay unchanged and other names get `openrouter/` prepended.
- Client selection is separate: `complete` and `acomplete` use the OpenAI Responses API only for `gpt-` models when `api_base is None`; every other model, including `claude-`, uses LiteLLM `completion` / `acompletion`. A non-None `api_base` keeps the call on LiteLLM and is included in its request.
- `cache_control: ephemeral` is set only when the model string starts with `claude-` or `anthropic/`. So `openrouter/anthropic/...` gets **no** cache_control.
- DeepSeek models get `reasoning_effort` added to `allowed_openai_params`.
- Measured cached share in FAB review runs: 86–96% of prompt tokens. Costs in the trajectories already include caching.

## Running the harness (PREP-1 T6, PREP-1b T11, P0 A3; added by Claude 2026-10-10)

- Run: `uv run fab run --model <model string> --reasoning-effort medium [--review] --task <id> --max-model-calls 200 --n-attempts 1 --num-workers 1`. Omit `--grade` to skip grading. Jobs go to `jobs/`.
- `--tasks-dir` must point to a dataset root that contains `tasks/`, `review_tasks/` and `inputs/`. There is no `--instruction` or `--workbook` flag. Custom variants (FRESH, MERGE-AGENT) are task-folder copies under such a root.
- The CLI has no provider-order or fallback flag. The injection point is the agent's `model_kwargs` (cli.py:104–111 → agent.py → `_request`). Example: `{"provider": {"order": ["OpenAI"], "allow_fallbacks": false}}`. Whether LiteLLM forwards it is NOT VERIFIED until E0.
- The current source sets no default `max_tokens`. The 128000 value appears only in the published trajectories' `agent.extra`.
- `openrouter/openai/gpt-6-luna` goes through LiteLLM and gets no `cache_control`. Bare `gpt-6-luna` goes to the OpenAI Responses API directly.
- Judge = source constant `gpt-5.6-luna`, medium. P0 A3 dry run (`FAB_P0_2026-10-06\A3_JUDGE\work\dry\run_summary.json`): one pass over the 45 W0 = 346 requests, 6,075,206 input tokens, about **$2.18** at $0.20/$1.20 per M (1k output assumed). 6 requests exceed 272k tokens.
- Public OpenRouter base prices, snapshot 2026-10-07 (`PREP1\PRICES\prices_table.csv`):

  | Model | Input $/M | Output $/M | Cached read $/M |
  |---|---:|---:|---:|
  | gpt-6-luna | 0.10 | 0.50 | 0.01 |
  | gpt-5.6-luna | 0.20 | 1.20 | — |
  | gpt-5.6-luna `:batch` | 0.10 | 0.60 | — |

## Integrity hazards

- 23 of the 450 published review runs probed rubric files or their own trajectory: deepseek 15, gemini 6, grok 2 (`FAB_P0_2026-10-06\A1_REPLAY\integrity_runs.csv`).
- Replay once escaped its sandbox (`os.walk('/')`). Replay only inside a container.
- The agent may see `/logs/agent/trajectory.json` during a run. Check which paths are mounted before any new run.
