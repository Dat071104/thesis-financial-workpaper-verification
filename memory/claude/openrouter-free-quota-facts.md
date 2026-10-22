---
name: openrouter-free-quota-facts
description: Measured OpenRouter free-model behaviour (2026-09-28) and the rewritten project .env; counting rules, dead/blocked models, working models
metadata:
  type: reference
---

**Measured 2026-09-28** on the project key (`AUTO_69_R417_CODEX/.env`; the key in shared_runtime returns 401):
- Only successful responses count toward `free_model_daily_requests`. 429 and 403 failures were not counted.
- A request using a `models` fallback array counts as 1 request.
- The counter in `/api/v1/key` lags about 1 minute.
- A dead model at the head of a fallback chain adds about 100 s of latency.

**Model status on 2026-09-28**
- Working, with a correct tool call: nemotron-3-ultra (best), dots-3-note-preview, nemotron-3-super, ling-3.0-flash-fin, nemotron-3.5-lightning.
- Returned upstream 429 at test time: qwen3.8-27b, laguna-s-2.1, gemma-4-31b.
- Blocked with 403 ("only available on agentic harnesses"): inkling and inkling-small.
- Removed from the free list: nex-n2.5-pro/mini, minimax-m3, gpt-oss-120b, qwen3-coder.

**The .env I rewrote** (at the user's request; key line preserved; redacted backup `.env.pre-2026-09-28.redacted`):
- reserve 40 and soft limit 960;
- hourly and 15-minute soft limits of 150 and 45;
- no rotation;
- native `models` chains of at most 3 models;
- response cache and batching for AUX work;
- `THESIS_EXPERIMENT_ALTERNATE_MODEL` = nemotron-3-super.

Codex was told about the alternate through `OWNER_NOTE_A4_N1`. Related: [[thesis-p1s-zero-budget-2026-09-28]].

**10/03 (REPORTED by the owner): the key limit was raised to $4.** The owner's wording ("free model but cache hits still count") was not yet clarified. Nothing currently uses OpenRouter (D0 is closed, P1-S released). Do not read `.env`.
