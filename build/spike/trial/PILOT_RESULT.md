Generated: 2026-11-25T18:44:38+07:00
Author: Codex (pilot executor)
Files produced or updated:
- build/spike/trial/PILOT_SCORE.json sha256=aa689d1b233c77a1e8ac7843e8e973d148360bb57dcee7ee246d81d04dc9d92e
- build/spike/trial/PILOT_SCORE.md sha256=da475e094cac2f2e1502ee3c8babfa54b7c846f11886f1220871331617635926
- build/spike/STEP3_CHECKLIST.md sha256=355a5042864b54dd029d915a4f3400bf8c4228bb39741c1ae1f3c48866075153
- build/spike/ACCESS_LOG.csv sha256=2a2d46bc99637b9084730a512d333a88f008c4dec0bca6a14cc899465f9e681e

# Q5 paid pilot result

## Run and routing

- **V** Run ID `845bb1bc01e7468593378b2e3ac6ab2c`. Sources: `spike_out/part_e/pilot_q5b/STARTED.json` and `spike_out/part_e/pilot_q5b/RUN_SUMMARY.json`.
- **V** Config SHA-256 `45ec766e197324216de6b85d2f22c6c2f8cadfed587cd21ef036175972f7bdec`.
- **V** Prompt SHA-256 `6ed243bc58c91dbe368db43466c1ac1992877ded043220f2581c90cad32f6824`.
- **V** Public-pack SHA-256 `3178e6d3b9cf184a7b86c7ad1b4e85506a0b9bccde9cf89071385bdecae59fa3`.
- **V** Egress via Google Cloud Shell (`loc=SG`, `colo=SIN`, from `spike_out/part_e/Q5B_FINAL_PROXY_TRACE.txt`) CONNECT proxy, because the direct HKG path returned 400 'Request path cannot be relayed'; model, provider pin and request config as in `build/spike/trial/TRIAL_CONFIG.json`.
- **V** Earlier failed attempt `9281e60449d74d1981972b427aad8fc2` retained in `spike_out/part_e/pilot_q5/RUN_SUMMARY.json` and the shared ledger. D-41 in `build/spike/DEVIATIONS.md` records the proxy, the Mistral substitution, and the Together pin.
- **V** The model check confirmed both provider pins. The frozen runner stores the configured model key, content, and usage. The provider and model returned by individual pilot responses are unavailable for independent verification. Source: `src/d4s2/part_e_runner.py`.

Model-check output from `spike_out/part_e/Q5B_FINAL_MODEL_CHECK.txt`

```text
egress: loc=SG colo=SIN | HTTPS_PROXY = http://127.0.0.1:8899
PASS [preparer_a] deepseek/deepseek-v4.1-flash-1017 via ['together'] reasoning={'enabled': False}
     provider=Together text='OK' usage={'prompt_tokens': 11, 'completion_tokens': 2, 'total_tokens': 13, 'cost': 5.7e-06, 'is_byok': False, 'prompt_tokens_details': {'cached_tokens': 0, 'cache_write_tokens': 0, 'audio_tokens': 0, 'video_tokens': 0}, 'cost_details': {'upstream_inference_cost': 5.7e-06, 'upstream_inference_prompt_cost': 3.3e-06, 'upstream_inference_completions_cost': 2.4e-06}, 'completion_tokens_details': {'reasoning_tokens': 0, 'image_tokens': 0, 'audio_tokens': 0}}
PASS [preparer_b] mistralai/ministral-8b-2512 via ['mistral'] reasoning={'enabled': False}
     provider=Mistral text='OK' usage={'prompt_tokens': 10, 'completion_tokens': 2, 'total_tokens': 12, 'cost': 1.8e-06, 'is_byok': False, 'prompt_tokens_details': {'cached_tokens': 0, 'cache_write_tokens': 0, 'audio_tokens': 0, 'video_tokens': 0}, 'cost_details': {'upstream_inference_cost': 1.8e-06, 'upstream_inference_prompt_cost': 1.5e-06, 'upstream_inference_completions_cost': 3e-07}, 'completion_tokens_details': {'reasoning_tokens': 0, 'image_tokens': 0, 'audio_tokens': 0}}
```

## Calls and spend

- **V** 200/200 completed response rows, 0 pending or uncertain, 0 failed slots, and 200 reserved attempts (HTTP failures none; 0 transport errors). Sources: `spike_out/part_e/pilot_q5b/RUN_SUMMARY.json` and `spike_out/part_e/ledger.jsonl`. Runner spend-cap stop: False.
- **V** Pilot spend from the run's ledger result `usage.cost` values was **$0.09422022**. Run reservations totaled $0.48156813. Shared-ledger SHA-256 `66621e530ff6981376ebf76fbc8ac521af67e29aeb5d30b334c7e9bd51135c0a`. The first two ledger rows match the pre-run ledger hash.
- **V** Key usage rose from $0.0000165 to $0.07494471, a change of **$0.07492821**. Model-check calls cost $0.0000075 outside the ledger, so the key delta less those calls is **$0.07492071**. This is $0.01929951 below pilot ledger spend. Sources: `spike_out/part_e/Q5B_FINAL_KEY_BEFORE.json`, `spike_out/part_e/Q5B_FINAL_KEY_VERIFICATION.json`, `spike_out/part_e/Q5B_FINAL_MODEL_CHECK.txt`, and `spike_out/part_e/ledger.jsonl`.
- **V** Post-run key usage increased across snapshots. It showed $0.0315372 immediately after the run and $0.06355044 on refresh before the final check. Sources: `spike_out/part_e/Q5B_FINAL_KEY_AFTER.json` and `spike_out/part_e/Q5B_FINAL_KEY_AFTER_REFRESH.json`.
- **NOT VERIFIED** The key counter and response-level billing differ. The source of the difference is unverified.
- **Restated 7 Dec 2026 (owner reading, $0).** Dat read the OpenRouter Activity page for the pilot key (`d4 spike`). All of its usage falls on 25 Nov (about 422K tokens), and its total spend shows **$0.094** at the page's display precision. That equals the ledger spend ($0.09422022) plus the model-check calls and the $0.0000165 already on the key before the run. The 25 Nov gap is therefore read as counter lag: the snapshots were still rising ($0.0315 → $0.0636 → $0.0749) when the final check was taken. The settled key spend agrees with the ledger; the ledger figure stands. No API call was made for this reading. The `D4-T0` key on the same page belongs to Study 1 T0 (12 Nov), not to the pilot.

### Smoke test

**V** Both responses scored `CORRECT_VALUE_AND_CITATION`. Source: `spike_out/part_e/SMOKE_Q5B.json`.
Both were under three times their model's expected cost per call from `build/spike/PILOT_ESTIMATE.md`, which estimated a mean of 2,159 prompt tokens.

| Model | Prompt tokens | Completion tokens | Actual USD | Expected USD |
|---|---:|---:|---:|---:|
| preparer_a | 2213 | 25 | $0.0006939 | $0.000955 |
| preparer_b | 2327 | 31 | $0.0003537 | $0.000399 |

Smoke token and cost source: the two T001 results in `spike_out/part_e/ledger.jsonl`.

## Outcomes and gate (b) forecast

**V** The scorer found 21 usable wrong drafts in 200 responses.
**V** Outcome counts are from `build/spike/trial/PILOT_SCORE.json`, under `build/spike/trial/SCORING_RULES.md`. Only `WRONG_VALUE` counts as usable. All scored outcomes remain in the rate denominator.
**INFERENCE** Capacity is the nondegenerate `SOLVED_MATCH` count under `cr06` in `build/spike/part_d_dev_r2/pack_funnel.csv`, divided by 10 DEV binders per industry. The 10- and 30-binder counts and threshold are specified in `build/spike/trial/Q5_PILOT_RUN_PROMPT.md`.

Expected usable targets per model = Σ over the five strata of (WRONG_VALUE / scored responses) × usable cells per binder × 30 TEST binders of the stratum's industry. The combined forecast is the unweighted mean of the two model projections. Each rate has a two-sided 95% Wilson binomial interval.

| Model | Stratum | Correct value and citation | Correct value, wrong citation | Wrong value | Abstain | Invalid output | Wrong-value rate | Wilson 95% interval | Usable cells per binder | Expected targets |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| preparer_a | manufacturing COPY | 20 | 0 | 0 | 0 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 4.7 (47/10) | 0.00 |
| preparer_a | manufacturing AGGREGATE | 20 | 0 | 0 | 0 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 5.7 (57/10) | 0.00 |
| preparer_a | manufacturing ARITHMETIC | 20 | 0 | 0 | 0 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 4.8 (48/10) | 0.00 |
| preparer_a | staffing_services COPY | 20 | 0 | 0 | 0 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 6.0 (60/10) | 0.00 |
| preparer_a | staffing_services AGGREGATE | 16 | 0 | 4 | 0 | 0 | 4/20 (20.0%) | 8.1%–41.6% | 6.0 (60/10) | 36.00 |
| preparer_b | manufacturing COPY | 6 | 0 | 0 | 14 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 4.7 (47/10) | 0.00 |
| preparer_b | manufacturing AGGREGATE | 11 | 0 | 7 | 0 | 2 | 7/20 (35.0%) | 18.1%–56.7% | 5.7 (57/10) | 59.85 |
| preparer_b | manufacturing ARITHMETIC | 2 | 1 | 6 | 0 | 11 | 6/20 (30.0%) | 14.5%–51.9% | 4.8 (48/10) | 43.20 |
| preparer_b | staffing_services COPY | 12 | 0 | 0 | 8 | 0 | 0/20 (0.0%) | 0.0%–16.1% | 6.0 (60/10) | 0.00 |
| preparer_b | staffing_services AGGREGATE | 4 | 0 | 4 | 0 | 12 | 4/20 (20.0%) | 8.1%–41.6% | 6.0 (60/10) | 36.00 |

- preparer_a: **36.00** usable targets (below the ≥ 40 threshold).
- preparer_b: **139.05** usable targets (meets the ≥ 40 threshold).
- Mean forecast: **87.525** usable targets (meets the ≥ 40 threshold).

The forecast uses 20 DEV items per stratum and one run per model. The rate intervals reflect binomial sampling uncertainty for each rate. The projection can change with binder mix and model behavior on TEST packs.

## Verification

**V** `pytest tests/spike/test_part_e.py tests/spike/test_part_e_q4.py`: **28 passed**. Source: `spike_out/part_e/Q5B_FINAL_PYTEST.txt`.
Claude reviews the Q5 evidence before R4.
