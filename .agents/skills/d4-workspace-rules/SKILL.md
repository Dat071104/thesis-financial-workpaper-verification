---
name: "d4-workspace-rules"
description: "Invariant rules for every FAB D4 thesis task (coordinator or worker): spending and API limits by phase, credential ban, read-only paths, where outputs go, evidence labels, the hidden-rubric firewall and the one-writer-per-folder rule. Load this first in any D4 task, before reading or writing files."
---

# D4 workspace rules

Repo root: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (private GitHub repo `Dat071104/thesis-financial-workpaper-verification`; renamed from `FAB_D4_PLAN_CORE_2026-10-08` on 2026-10-22, see `PATH_MAP.md`).

## Spending and calls

- Your phase prompt states the phase budget. If it says **$0**, you may **not**:
  - call any LLM or provider API (OpenRouter, OpenAI, Anthropic, judge);
  - run Docker;
  - replay trajectories;
  - grade anything;
  - run any agent.
- Web search and fetch are allowed only for tasks that the prompt names.
- Paid phases log every billable call to `COST_LEDGER.csv`. Stop at 80% of the phase cap and report.

## Secrets

- Never read, print, copy, commit or transmit `.env`, `auth.json`, keys or tokens.
- Never send an auth header to a public endpoint.
- If a key is needed, it arrives as an environment variable set by the owner. Use it only by name; never echo its value.

## Paths

- **Read-only:**
  - `runs\FAB_GATE_M1_*`, `runs\FAB_P0_*`, `runs\FAB_D4_E0_*` (also reachable at the old `D:\GRADUATION_THESIS\<name>` paths through junctions), everything under `history\`, and `D:\GRADUATION_THESIS\AUTO_69\`;
  - any frozen PREREG, manifest or receipt;
  - the plan files `docs\plan\00_`–`02_`, `docs\prompts\03_` and `.agents\`.
- **Writable:** only the phase folder named by your prompt (for example `evidence\PREP1\` or `runs\FAB_D4_T0_<date>\`), and `_handoff\` for zips. `runs\` and `_handoff\` are git-ignored.
- **Repo hygiene:**
  - never copy FAB datasets, trajectories or binders into the repo; reference them by path;
  - keep any single output file under 5 MB;
  - text formats only (md, csv, json, py).

## Firewall

- The rubric (`tests\`), gold files, grader reports, prior scores, annotations and any rubric-derived map never enter the method (M), the baselines, the demo, or any context used to build them.
- If you must touch rubric files (only where the prompt allows: counts or hashes), label every derived file `HIDDEN-RUBRIC-DERIVED` and never print rubric content.
- **FINAL split outcomes are sealed.** Never compute or display them unless the prompt explicitly says FINAL has been unsealed.

## Evidence labels (on every claim)

| Label | Meaning |
|---|---|
| `V` | Seen in the primary source |
| `V-pdf` | Seen in the primary PDF |
| `U` | Snippet or secondary source only |
| `NOT VERIFIED` | No source found |
| `INFERENCE` | An estimate |

A number with no source or recomputation is `NOT VERIFIED`.

## Collaboration

- One writer per folder. Subagents never spawn further subagents.
- Every report starts with an ISO timestamp and the sha256 of each file produced. Use the skill `d4-receipts-manifest`.
- Do not propose or change the method, baselines, gates or thresholds. Report concerns as findings.
- Name models exactly. "Sol" means the advisor/controller, which runs as `gpt-6.1-sol`. The FAB reviewer model `gpt-5.6-sol` is a different thing.
