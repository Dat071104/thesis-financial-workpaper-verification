Generated: 2026-10-07T19:16:32.732234+00:00
Author: controller (gpt-6.1-sol, effort max)
Files produced: hashes below; report self-hash in PREP1/MANIFEST.sha256.

# Public prices and route snapshot

V: Bundled price_snapshot.py was run unchanged, with the four specified experiment model IDs and the controller ID for the delegation cost ceiling. The initial run performed 6 keyless GETs (models + 5 endpoints); this independent audit performed 4, for a total of 10/20 T5 fetches. No auth header or credential access.

| model | input USD/M | output USD/M | cache-read USD/M | context |
|---|---:|---:|---:|---:|
| openai/gpt-6-luna | 0.1 | 0.5 | 0.01 | 1050000 |
| openai/gpt-5.6-luna | 0.2 | 1.2 | 0.02 | 1050000 |
| openai/gpt-5.6-luna:batch | 0.1 | 0.6 | 0.01 | 1050000 |
| anthropic/claude-sonnet-5.5 | 2 | 10 | 0.2 | 1000000 |
| openai/gpt-6.1-sol | 2 | 10 | 0.1 | 1050000 |

V: Price source https://openrouter.ai/api/v1/models; snapshot and independently re-fetched Luna/Sonnet entries agree on complete pricing dictionaries. Model/request pricing is absent where not listed; absence is NOT VERIFIED, never a zero fee.

V: The bundled script strips :batch before requesting endpoints. Its endpoints under the batch key therefore describe the BASE model, not proven batch routing. This audit separately fetches the exact :batch URL and preserves the result in independent_checks.json; provider_routes.csv uses that exact result for the batch variant.

V: Endpoint lists expose provider/tag, quantization (often literally unknown), cache-read/write tariffs, supports_implicit_caching and reasoning_effort support. A listed tariff does not establish an achieved cache hit. Advertising reasoning_effort does not verify any particular effort value or successful tool use; E0 remains required.

V: Providers have different tags/tariffs, including flex, standard and priority entries. Pinning only a provider name can leave tier selection unspecified. Explicit route/tier and billing policy must be fixed before budgeting. OpenAI Luna models also advertise price overrides above 272000 prompt tokens.

V: The delegated gpt-6-luna ($0.10/$0.50 per M input/output) is cheaper on both axes than controller gpt-6.1-sol ($2/$10), verified against exact IDs in the same public current price source. This is the public provider price comparison; actual Codex subscription allocation is not a per-token bill and is NOT VERIFIED here.

INFERENCE: No runtime inference was performed. Public endpoint availability supports route planning only; it is not an execution test.
Files produced: prices_snapshot.json sha256=99dbbf1d0b794306e274156e55312d8d81243e48896ad0e883e4431163a67a6b
Files produced: prices_table.csv sha256=b30441fae37a56961a9b9c7d9fcb9f06809247b6cf071618a408812c29408e51
Files produced: independent_checks.json sha256=2871406c92fabccbb2c77f63aaf86d873859e23417af4145c7a9a932322f8367
Files produced: provider_routes.csv sha256=201b5ed0e5cba70e302b8c9dbc0c742e50412d67fcadf628cc5fa54a9d0ee4f7
