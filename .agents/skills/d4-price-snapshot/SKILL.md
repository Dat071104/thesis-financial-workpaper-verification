---
name: "d4-price-snapshot"
description: "Take a keyless snapshot of public OpenRouter model prices (and endpoint/provider listings where public) for a given list of model ids, using the bundled script. Use for D4 budgeting or price checks; never use an API key for this."
---

# OpenRouter public price snapshot

Run:

```
python .agents/skills/d4-price-snapshot/scripts/price_snapshot.py --out <folder> openai/gpt-6-luna openai/gpt-5.6-luna openai/gpt-5.6-luna:batch anthropic/claude-sonnet-5.5
```

**What the script does:**
- Fetches `https://openrouter.ai/api/v1/models` with **no auth header**.
- Writes:
  - `prices_snapshot.json`: raw entries for the requested ids;
  - `prices_table.csv`: id, $ per 1M input / output / cache-read tokens, request price, context length, `supported_parameters` includes `reasoning`.
- Then tries `https://openrouter.ai/api/v1/models/<id>/endpoints` for each id. If that returns 401/403, it records `NOT AVAILABLE WITHOUT KEY`.

**Rules:**
- Never add a key.
- Prices are per token. Cost per run depends on token usage. Combine with FAB token profiles and label the result INFERENCE.
