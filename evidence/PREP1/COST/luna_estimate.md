Generated: 2026-10-07T19:16:03.314813+00:00
Author: controller (gpt-6.1-sol, effort max)
Files produced: numeric CSV hashes are listed below; this report is hashed in PREP1/MANIFEST.sha256.

# Luna per-run estimate

Label: INFERENCE. Re-pricing observed FAB token profiles does not predict Luna behavior, call counts, reasoning usage or reliability; E0 must measure those.

V: Public base prices are input $0.1/M, output $0.5/M, cached-read $0.01/M. Source: PRICES/prices_snapshot.json; https://openrouter.ai/api/v1/models.

INFERENCE: Cost = (prompt − cached) × input + cached × cache-read + completion × output. Prompt includes cached tokens, confirmed in FAB agent.py:118–130. No extra cache-write, request, tool or search fees are inferred. Empty request price is unknown, not zero.

V: The public snapshot contains a 272000-prompt-token tariff override (input $0.20/M, output $0.75/M, cached-read $0.02/M). Completion projection preserves each call and applies this threshold per call; review_inspection.csv only provides aggregate totals and max prompt, so its base re-price is a lower-tier scenario, not a proven billed cost.

| workload | model | setting | runs | median base USD | mean base USD | p90 base USD | median tiered USD |
|---|---|---|---:|---:|---:|---:|---:|
| completion | claude-opus-5-5 | medium | 360 | 0.087122 | 0.105375 | 0.175387 | 0.087122 |
| completion | gpt-5.6-sol | medium | 360 | 0.021061 | 0.020985 | 0.027212 | 0.021061 |
| completion | gpt-5.6-terra | medium | 360 | 0.016962 | 0.017655 | 0.023440 | 0.016962 |
| review | claude-opus-5-5 | medium | 45 | 0.076871 | 0.088349 | 0.143723 | NOT VERIFIED (aggregate only) |
| review | gpt-5.6-sol | medium | 45 | 0.019593 | 0.021929 | 0.032721 | NOT VERIFIED (aggregate only) |
| review | gpt-5.6-terra | medium | 45 | 0.014944 | 0.015487 | 0.020313 | NOT VERIFIED (aggregate only) |

INFERENCE: Selected individual-run base-price span $0.009626–$0.248333; this is an observed-profile scenario span, not a confidence interval or a spending cap.

## Processing receipts

V: Python 3.14.4; script SHA256 83be7c7393ceedd76a08f5b73e739b63e428f525b726d7644b6ad033c65f8223; review CSV SHA256 ff84b4b70f0f1a875b7fee78d689cd74a8361e29880a8f67ecfb76b78579826b; price snapshot SHA256 99dbbf1d0b794306e274156e55312d8d81243e48896ad0e883e4431163a67a6b.
V: 5850 projected runs; 25 model × setting × workload groups. No pass/fail, score, transition, workbook value or command text is emitted. Completion JSON input is scanned for numeric metrics only; no rubric files or judge outputs are opened. A schema-key inspection preceded this projection and emitted field names only.

V: p90 uses linear interpolation at index (n−1)×0.9. Missing per-call costs make the entire run cost unknown; costs are summarized only over known runs, with denominator recorded. This script needs no API calls or imports beyond the Python standard library.
Files produced: usage_projection.csv sha256=77e0fd122d1caa2ce4421e40a84c3b6fd88bb74420650a573bb06c120e7866fa
Files produced: token_profile.csv sha256=0df4e34a5b35bb1a0b8138bf5b5b9406282b9de49fbc7155515a7c554db06880
