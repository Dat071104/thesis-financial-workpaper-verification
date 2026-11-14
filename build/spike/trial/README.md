# Part E 100-pack preparer trial package

This package is **prepared, not a paid pilot result**. No real preparer or reviewer has been called. The fake run checks file handling, the two-model loop, the budget gate, and scoring only.

## Inputs and selection

- `TRIAL_MANIFEST.json` fixes 100 distinct PRIMARY, nondegenerate `SOLVED_MATCH` DEV packs by SHA-256 rank with seed `20261114`: 34 manufacturing COPY, 33 manufacturing AGGREGATE, and 33 staffing AGGREGATE. It lists public pack hashes and no answers.
- `spike_out/part_e/public_packs.jsonl` contains only the displayed task and eight records. The runner reads this file and `PREPARER_PROMPT.md`.
- `private/PART_E_TRIAL_GOLD.jsonl` holds the exact answer and required record IDs. Only `d4s2.part_e_scorer` reads it. Both generated files are Git-ignored and can be rebuilt from the DEV packs with `python -m d4s2.part_e_trial`.
- The primary pool has no usable staffing COPY or ARITHMETIC packs. This 100-pack trial is therefore restricted to the three observed primary strata. CR-06 is not substituted for the primary selection.

## Offline verification already run

From the repository root, with `PYTHONPATH=src` and the pinned FAB Python environment:

```powershell
_upstream\fab\.venv\Scripts\python.exe -m d4s2.part_e_capacity
_upstream\fab\.venv\Scripts\python.exe -m d4s2.part_e_trial
_upstream\fab\.venv\Scripts\python.exe -m d4s2.part_e_runner --out-dir spike_out/part_e/fake_run_ready
_upstream\fab\.venv\Scripts\python.exe -m d4s2.part_e_scorer
```

The fake runner returns `ABSTAIN` for all items. `FAKE_DRY_RUN.md` reports 200/200 completed slots and 200 abstentions; it is **not** a preparer error-rate estimate. The runner refuses an existing output directory, so use a new `--out-dir` for another plumbing check.

## Paid mode, only after the owner's separate GO

The template proposes two inexpensive models from different families: [DeepSeek V4 Flash 0731](https://openrouter.ai/deepseek/deepseek-v4-flash-0731) and [Gemini 3.1 Flash Lite](https://openrouter.ai/google/gemini-3.1-flash-lite), through OpenRouter's Chat Completions endpoint. Listed prices on 2026-11-14 were about $0.042/$0.30 and $0.25/$1.50 per million input/output tokens respectively; the template uses higher budgeting rates of $0.15/$0.35 and $0.30/$1.75 to allow for provider routing and price movement. These are trial defaults, not a permanent provider decision.

After the owner's GO, recheck model availability and prices, then copy `TRIAL_CONFIG.template.json` to an ignored local path such as `spike_out/part_e/live_config.json` and update it if needed. The template points to OpenRouter's [Chat Completions endpoint](https://openrouter.ai/docs/api/api-reference/chat/send-chat-completion-request?explorer=true); `PART_E_OPENROUTER_ENDPOINT` can override it. Set `PART_E_OPENROUTER_API_KEY` in the environment. The endpoint must return `choices[0].message.content` as text. Keep credentials in environment variables, never in JSON.

The runner requires both `--live` and `--paid-go`. Before each request it reserves a conservative input-byte ceiling plus 2,048 wrapper tokens and the configured maximum output tokens against the `$3.00` code-side cap. It stops before a request whose reservation would exceed the cap, records completed calls and reserved dollars, and refuses to repeat an output directory. The provider account should also have its own spending limit because provider billing behavior is outside the runner's control.

When authorized, use a new ignored output directory and pass `--config spike_out/part_e/live_config.json --live --paid-go` to `d4s2.part_e_runner`. Then run `d4s2.part_e_scorer` with `--responses` pointing to that run's `responses.jsonl` and `--out-prefix` pointing to a new local result path. The scorer reports exact-value and citation outcomes by preparer, family, and industry; it never sends gold to the models.
