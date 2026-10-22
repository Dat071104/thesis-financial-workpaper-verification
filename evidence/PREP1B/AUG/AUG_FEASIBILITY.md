Generated: 2026-10-09T01:07:46+07:00
Author: PREP-1b T8 worker (gpt-6-luna, effort max)
Files produced:
- AUG_DRAW.py sha256=1fe853ca9ec5fc11caaca0315d0689f440daba06f52feff1a284bfaf044c2c0d
- aug_counts.csv sha256=d335acbab88513b15088e7516f63ffa49857ecd51b19d350e6a59abbc6b3e27f
- aug_draw_K123.json sha256=e95dcb7378f8f77745de80af2a8b36d48cbc17a6062544543fada631280588ce
- session_receipts.json sha256=43d248d430ec828f9a4c16cdd2c9c0cdf0a9982a120d2452d860a6838f919eba

# PREP-1b T8 — AUG source feasibility

[V] SPLIT_MANIFEST_DRAFT.json identifies 22 FINAL completion task IDs; matching task directories exist.
[V] Completion trajectory tree contains 5400 files ({".gz": 5400}). Its 22 FINAL task IDs have 2640 published completion paths.
[V] Pathname fields were parsed as model/effort/task_id/attempt/trajectory.json.gz. No trajectory bytes or messages were opened. There are 120 model-effort-attempt combinations with 2640 paths total; every combination covers all 22 FINAL tasks.
[V] The safe usage_projection.csv metadata projection has 2640 FINAL completion rows and matches the trajectory path counts exactly.
[V] The common eligible model pool has 11 names: claude-fable-5-1, claude-opus-5-5, deepseek-v4.1-flash, gemini-3.8-flash, glm-5.2, gpt-5.6-sol, gpt-5.6-terra, gpt-6-astra, grok-4.6, kimi-k3, muse-spark-1.3. It is 15 model-effort cells × 8 attempts, resulting in 120 run variants per task; the multi-effort model does not receive extra model weight.

## Output artifact and replay evidence

[V] The scoped completion tree has 5400 gzipped trajectory files and no workbook files. Schema-only inspection of completion.parquet and review.parquet found 45 rows and 16 fields each; the safe schema allowlist has no model, effort, attempt, or final-output artifact field. The starting-workbook input field was identified by name only; no field values were read.
[NOT VERIFIED] No separate final binary completion workbook was located in the inspected completion trajectory tree. The permitted metadata does not establish that command replay recovers an equivalent final workbook.
[V] A1_PROGRESS.md snapshot says 450 review replays were in progress, the 5,400 completion trajectories were downloading, and completion fidelity was still a next step. The replay_all.log safe operational projection contains 90 review rows: 90 status=ok and 0 other status rows. This partial operations log is not a completion replay fidelity rate.
[V] trust_cohort_partial.csv contains 28 rows, all claude-opus-5-5 review runs. Its named tiers are TRUSTED_A 9/28 (32.14%), TRUSTED_B 14/28 (50.00%), and UNTRUSTED 5/28 (17.86%). These are tier proportions only. TRUSTED_B equivalence to clean completion replay is not specified in the AUG rule.
[V] The safe operational reason classes are {"blank": 23, "write-command-count-deviation": 5}. Aggregate timeouts=0; identical failed writes=5; static-only writes=5; dynamic-only writes=0. No non-allowlisted workbook-comparison values were projected or emitted.
[V] The 28-row review receipt has median wall time 37.5 seconds and total 1472.4 seconds (0.409 hours). It covers one review model/type. Completion-specific replay fidelity, failure classes, and timing are NOT VERIFIED.

## Seeded draw

[V] §7.6 specifies a random model from main experiments with seed 20261014, but leaves replacement and within-model effort/attempt selection unstated.
[INFERENCE] AUG_DRAW.py uses random.Random(20261014), sorted task/model/effort/attempt options, and three model draws with replacement per task. Every model name has equal probability. For each selected model, effort is uniform among that task's available efforts, then attempt is uniform among attempts not already selected for that task/model/effort. Model repeats are allowed; exact run reuse within a task is prevented.
[V] aug_draw_K123.json stores the three ordered assignments; K_aug=1, 2, and 3 are nested prefixes for 22, 44, and 66 additions. Outcomes, scores, rubric values, fidelity labels, and costs do not affect selection.

## Replay time and new-completion cost

[V] Existing-trajectory Docker replay requires no new agent-model call under this $0 phase: agent spend is $0; local Docker/host cost is not priced.
[INFERENCE, weak transfer] Applying the observed review-receipt median of 37.5 seconds to 22/44/66 completion runs gives 0.229/0.458/0.688 Docker hours. This is a review-to-completion extrapolation, not measured completion replay timing.
[V] T7 has 15 non-Luna completion model-effort rows across 11 models; 14 setting rows have medians and 1 do not. Cost-known medians span $0.114458–$7.856150 per completion. A pool-wide expected cost is NOT VERIFIED because one eligible model has missing median metadata.

| K_aug | Added runs | Selected T7-median subtotal (known rows) | Missing-median draws | Range using known per-run medians only |
|---:|---:|---:|---:|---:|
| 1 | 22 | $32.119302 | 0 | $2.52–$172.84 |
| 2 | 44 | $85.069284 | 1 | $5.04–$345.67 |
| 3 | 66 | $123.861790 | 3 | $7.55–$518.51 |

[INFERENCE] The selected subtotal sums task-level setting medians for this deterministic draw, not observed new-run invoices. The range multiplies the minimum/maximum known setting median by run count; it excludes the model with missing cost metadata and is not a confidence interval.

| Model | Effort | T7 runs | Cost-known runs | Median USD / completion |
|---|---|---:|---:|---:|
| claude-fable-5-1 | medium | 360 | 360 | $5.523583 |
| claude-opus-5-5 | medium | 360 | 360 | $2.850530 |
| deepseek-v4.1-flash | medium | 360 | 360 | $0.114458 |
| gemini-3.8-flash | medium | 360 | 360 | $1.695215 |
| glm-5.2 | high | 360 | 360 | $0.562462 |
| gpt-5.6-sol | medium | 360 | 360 | $0.914956 |
| gpt-5.6-terra | medium | 360 | 360 | $0.389650 |
| gpt-6-astra | high | 360 | 360 | $3.860364 |
| gpt-6-astra | low | 360 | 360 | $1.287479 |
| gpt-6-astra | max | 360 | 360 | $7.856150 |
| gpt-6-astra | medium | 360 | 360 | $2.878172 |
| gpt-6-astra | xhigh | 360 | 360 | $4.307138 |
| grok-4.6 | medium | 360 | 360 | $1.556763 |
| kimi-k3 | medium | 360 | 360 | $0.529024 |
| muse-spark-1.3 | medium | 360 | 0 | NOT VERIFIED |

## Feasibility conclusion

[V] Published completion paths cover all 22 FINAL tasks and support a deterministic metadata-only K=1/2/3 candidate draw.
[NOT VERIFIED] Source (1) is not evidenced as replay-faithful for completion outputs: no completion-specific clean/fidelity rate, failure-class breakdown, final binary workbook artifact, or completion replay timing is available in the permitted receipts. A1 trust evidence is review-only and partial. Replay equivalence remains an open feasibility dependency.

Compliance: no provider/web calls, Docker, replay, grading, benchmark, or agent runs; no workbook contents, trajectory contents, rubric/grader values, scores/outcomes, credentials, or dataset copies. build_token_profile.py was read as source text only and not executed. Parquet column pages were not read or hashed. Text outputs were written only under the AUG folder.

MANIFEST.sha256 is generated after this report and records the report hash plus every other non-manifest file; it does not hash itself.
