Generated: 2026-10-08T02:29:32+07:00
Author: PREP-1 T2 executor (gpt-6-luna, effort max)
Files produced:
- INPUT_HASHES.csv sha256=a7f91e7265fbe50d2a1e65086527d8290d8d79b6755cbe41e0f3b0a2d2b88568

# PREP-1 T2 verification — FinancialAuditBench

All paper page numbers below are printed one-based PDF pages; source locators are included so the arXiv PDF can be reopened directly.

## Scope and handling

This verification uses arXiv v1 of [FinancialAuditBench](https://arxiv.org/abs/2609.32835), its [PDF](https://arxiv.org/pdf/2609.32835v1), the 45 local review-task directories, `data\fab\data\review.parquet`, and the local grading source. The attached `INPUT_HASHES.csv` contains 144 SHA-256 receipts: 135 task inputs (task.toml, instruction.md, environment Dockerfile for each of 45 tasks), the Parquet file, three grading/routing sources, the three assigned D4 skills, their manifest script, and the executor contract.

Per the root assignment, this worker had no inherited memory; the owner waived only the neutral-V2 AGENTS check. No LIT material was opened. No credentials, `.env`, auth files, hidden rubric content, tests, trajectory outputs, or workbook values were read. No provider call, Docker run, replay, grading, or agent experiment was run. No local score, pass/fail result, or workbook comparison was computed or reported.

## Paper claims and verdicts

| Claim | Verdict | Evidence and finding |
|---|---|---|
| Completion metric and repeated attempts | MATCH | V-pdf: The completion experiment used “eight independent runs” per model-task pair. Strict pass requires all applicable rubric checks; partial credit is the proportion of applicable criteria met. Table 1 averages the pass and partial-credit measures across tasks and runs, and reports cost/runtime means per trajectory. [PDF, printed p. 7, lines 260–283](https://arxiv.org/pdf/2609.32835v1). |
| Review attempt count | MATCH | V-pdf: The review experiment covers 45 tasks and 10 models, with “one run per model-task pair.” All reviewers receive the same task-specific starting workpaper and supporting files. [PDF, printed p. 7, lines 262–263](https://arxiv.org/pdf/2609.32835v1); [Appendix D.2, printed p. 15, lines 671–678](https://arxiv.org/pdf/2609.32835v1). |
| W0 selection rule | MATCH for the reported rule; NOT FOUND for exact provenance | V-pdf: For each task, a completed workpaper from a “randomly chosen model” in the main completion experiment is used as the “same starting workpaper” for all reviewing models. The paper does not specify the eligible model pool, selected model, effort, attempt, random seed/procedure, or whether selection was conditioned on the source workpaper’s outcome. [PDF, printed p. 8, lines 353–358](https://arxiv.org/pdf/2609.32835v1); [Appendix D.2, printed p. 15, lines 671–678](https://arxiv.org/pdf/2609.32835v1). |
| W0/before-review strict and partial results | MATCH for the reported percentages; NOT FOUND for a literal 13/45 count | V-pdf: Table 4 reports 28.89% strict pass and 87.34% partial credit before review; the baseline is shared by all reviewing models. The paper prints the percentage, not the fraction 13/45. [PDF, printed p. 16, lines 696–709](https://arxiv.org/pdf/2609.32835v1). |
| Strict eligible denominator of 44 | NOT FOUND | NOT VERIFIED: The paper describes 45 review tasks and reports Table 4 percentages, but gives no 44-task eligible denominator. [PDF, printed p. 8, lines 353–358](https://arxiv.org/pdf/2609.32835v1); [printed p. 16, lines 696–709](https://arxiv.org/pdf/2609.32835v1). |
| JE-risk-specific W0 status as UNDETERMINED | NOT FOUND | NOT VERIFIED: The paper does not report a task-specific JE-risk W0 review status. [PDF, printed p. 8, lines 353–358](https://arxiv.org/pdf/2609.32835v1); [Appendix D.2, printed p. 15, lines 671–678](https://arxiv.org/pdf/2609.32835v1). |
| Rubric correctness scope | MATCH | V-pdf: Strict pass requires “all applicable criteria are met.” Rubrics cover an auditor-guided sample of data points, calculations, and conclusions (about ten checks per workpaper on average); a pass does not establish there are no errors outside the “rubric’s scope.” [PDF, printed p. 4, lines 146–155](https://arxiv.org/pdf/2609.32835v1); [printed p. 19, lines 801–818](https://arxiv.org/pdf/2609.32835v1). |
| Judge model and effort | MATCH | V-pdf: The paper identifies GPT-5.6 Luna with medium reasoning effort for LLM-based grading. V: `judge_request.py:12–13` sets `JUDGE_MODEL = gpt-5.6-luna` and `JUDGE_REASONING_EFFORT = medium`; `judge.py:98–105` passes those settings into request construction. [PDF, printed p. 19, lines 816–818](https://arxiv.org/pdf/2609.32835v1). |

## Local W0 provenance search

V: The 45 task directories contain 135 inspected-and-hashed metadata files: one `task.toml`, `instruction.md`, and `environment\Dockerfile` per task. A metadata-only search for W0, model, attempt, seed, trajectory, random selection, source/run identifiers, provenance, and related terms returned zero hits.

V: The `review.parquet` file is 12,310 bytes (SHA-256 in `INPUT_HASHES.csv`). Footer-only schema inspection found 17 schema elements: a root plus 16 columns (`task_id`, `base_task_id`, `industry`, `binder_id`, `workpaper`, `instruction`, `starting_workbook`, `engagement_binder`, `rubric`, `rubric_criteria`, `supporting_file_count`, and path fields). There is no explicit model, attempt, effort, seed, or provenance column. The `rubric` and `rubric_criteria` columns were identified by name only and never projected or read as values. No `w0_provenance.csv` was created because no provenance field was present in the inspected metadata/schema.

V: The available bundled Python has pandas but no PyArrow, fastparquet, DuckDB, Polars, or Parquet module, so no row projection was performed. This is a schema-level finding: it does not establish whether an unstructured workbook or instruction value encodes provenance implicitly.

## Judge implementation facts

V: Local source receipts and line locators:

- `repo/src/financial_audit_bench/benchmark/grading/judge_request.py:12–13`: model and effort constants; `:16–40`: the three system-prompt templates; `:210–350`: request construction, template selection, schema, and fingerprint.
- `repo/src/financial_audit_bench/benchmark/grading/judge.py:37–95`: judge request execution, response JSON decoding, and validation; `:98–106`: per-request construction and scheduling.
- `repo/src/financial_audit_bench/llms.py:56–72`: routing and synchronous call; `:90–121` and `:157–193`: request defaults and OpenAI Responses formatting.

V (computed from source): Template hashes below are computed from the exact Python string constants returned by `ast.literal_eval`, encoded as UTF-8, preserving source newlines and whitespace with no trim/dedent. They hash each system template only, not the dynamic user message or response schema:

| Template | UTF-8 bytes | SHA-256 |
|---|---:|---|
| `PROMPT` | 279 | `8366abef186e5ffa2fa7014adf56b6556f9a397da66700fcb907bda35ac5da27` |
| `TABLE_PROMPT` | 414 | `fb6a8d94086f1c20965aa0e97d422ede120571a8091a83e45fa1d8b9f44465cf` |
| `FULL_TABLE_PROMPT` | 721 | `3b07e59fe1ca8dc96f4a9ccdd13244c60ee3626a463647c8c633dac1120ff43d` |

V: `judge_request.py:339–343` computes its request fingerprint from JSON serialization of `[model, api_base, reasoning_effort, messages, schema]`, sorted by keys with `default=str`; the selected template is in `messages`, alongside the dynamic comparison. The prompt-template hashes above are separate source-template receipts.

V: No explicit temperature is passed by the judge call. `llms.py:94` defaults `temperature` to `None` and `:120`/`:185` only adds it when non-null; therefore the judge code leaves temperature to the SDK/provider default. No vote count or aggregation exists: one call is made per supplied uncached judge request, with SDK retries for request failures. The response is parsed with `json.loads` and validated for expected check IDs, Boolean verdict, non-empty reason, and allowed evidence-cell IDs (`judge.py:89`; `judge_request.py:80–133`).

V: The configured GPT-prefixed judge model with `api_base=None` routes through `OpenAI(...).responses.create(...)` (`llms.py:69–71`). The inspected source has no API-key presence check or provider fallback; when no OpenAI key is configured, the source still chooses the OpenAI client path. Runtime credentials were not inspected and no request was made.

## Receipt and limitations

V: `INPUT_HASHES.csv` is the local-input hash ledger. The required paper source is arXiv v1 at [2609.32835](https://arxiv.org/abs/2609.32835); PDF passages are cited above by printed page and extracted line. The PDF was accessed via web and no local PDF copy was created. The sibling `MANIFEST.sha256` records hashes for the final text outputs, including this report; the report’s own hash is intentionally held in that manifest rather than embedded in itself.

