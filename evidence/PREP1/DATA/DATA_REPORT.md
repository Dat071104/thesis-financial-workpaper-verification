Generated: 2026-10-08T02:32:37+07:00
Author: bounded offline executor (gpt-6-luna, effort max)
Files produced:
- prepare_t3.py sha256=ae8dfa048a0106dd96dbed65418b7f43fe9168d069bb1e212429d4f2c1ab25c6
- pairing.csv sha256=cf9390c26a331fa4d36cb8aef5a89f75a41ba8420b02f659fe84b4e5ab23fb6d
- binders.csv sha256=ca11c1476c5f92e11faeae148894ace7231db36f949e897c01fe82892cd0fa36
- criteria_counts.csv sha256=c0223fca9e97ddd513d7df6931930b6a8f2286f4b6052ebdb21a0cece9e6587a
- INPUT_HASHES.csv sha256=353969609bce5ca00229ed38ce314536f43974d3bef9b2a8a9e9d6d7989f4fe5

HIDDEN-RUBRIC-DERIVED: pairing.csv (rubric hashes/equality), criteria_counts.csv, rubric hash rows in INPUT_HASHES.csv, and the corresponding file-checksum entries in MANIFEST.sha256 are evaluator metadata only; no method use.

V — Pairing basis: each review task's metadata supplies base_task and binder; completion pairs by exact base_task and binder. type/workpaper_type is derived by removing the exact binder + underscore prefix from base_task; setting is review.
V — Recomputed equality: template hashes match for 45/45 paired tasks, and rubric hashes match for 45/45 after removing only root task_id. Exceptions: none. Template and rubric comparisons were hash-only.
V — Review template source: review_tasks/<review-id>/tests/template.xlsx. build.py lines 51–54 select this source when present.
V — Completion template source: tasks/<base-task>/environment/workspace/<artifact-leaf>. build.py lines 51–54 use this fallback when tests/template.xlsx is absent. The input binder folders are copied as evidence by build.py lines 28–31; they are not the template source.
Workbook comparison was hash-only; no workbook cells or values were opened.

V — Rubric hash canonicalization: parse JSON, remove only the root task_id key, then serialize with sorted keys, compact separators, UTF-8, and ensure_ascii=False before SHA-256. Only hashes and equality flags are written.
V — Criterion counting: criterion_count is one per tabs[].checks[] entry. The declared kind is counted as LLM when kind is llm; otherwise the rubric compiler fallback applies: llm if extract exists, row_value if not (rubric.py lines 749–779). deterministic_count is criterion_count minus llm_count.
V — Judge request count basis: judge.py lines 175–223 attempts at most one request per LLM check and appends it only when answer extraction succeeds. The upper bound is llm_count; exact runtime requests are NOT DERIVABLE without submission content and are not computed.
V — Source code SHA-256: build.py=52302757fcd3e2b714afc5a699aca01233f8e45e797c1ea60dbac9bd6ccc6bfd; rubric.py=ece96304404231c2bd0ffd85fdc148e9f5e47e878bf48e9bb55221723a927a19; grade.py=a128e89022a32a5b1e121b26e99554c585363ef8093f53558726c8efd6d0a3e7; judge.py=a109c20033c82b8e5ca91f5060d553ebaed15e9dd428a5702e3d491e03a6f3e6.
V — grade.py lines 142–174 routes declared llm checks to judge.evaluate_checks and all other checks to deterministic.evaluate_check. No grading or judge call was run.

Runtime: Python 3.12.14
Observed rows: review pairings=45, completion tasks=45, review tasks=45, binders=6, binder/workpaper-type/setting cells=90.
Claim labels: V = verified from the cited primary code or recomputation; NOT DERIVABLE = requires runtime submission state.

Input hashes are in INPUT_HASHES.csv. That ledger stores only SHA-256 digests and source paths; rubric rows are classified HIDDEN-RUBRIC-DERIVED.
