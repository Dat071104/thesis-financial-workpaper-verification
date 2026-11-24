Generated: 2026-11-22T00:18:14+07:00
Author: AI session B (Codex, GPT-6, model variant and effort undisclosed)
Files produced: see the SHA-256 evidence list in `PART_D_LOCK.md` and the DEV `part_d_dev_r2/MANIFEST.sha256`.

# Q1 case-builder provenance

Session B started at `3d08688cbbcc81090f3f34b886f1fc60ee86bcb7` on `spike/p-gen-1-r2`. It received this instruction verbatim from Pai:

> I’m Pai. Start Q1 as AI session B on `spike/p-gen-1-r2`. Read the full `build/spike/DECISIONS_IN_FORCE.md` and `handoff_spike/README_PAI.md`, then follow Q1 in order. Never open checker source or `private/`. Record exactly what this session was given in `build/spike/CASE_BUILDER_PROVENANCE.md`. Complete the DEV work and lock, then stop at gate R1. Do not generate held-out data or make paid calls before the required gate passes. Do not commit or push; I’ll handle Git.

The IDE context supplied filenames only. The active tab was `tests/spike/test_checker_v21.py`. Other open tabs were `src/d4s2/checker_v21.py` and `build/spike/check_fab_seeds.py`. Tab contents were not supplied or read. The workspace context named `C:\GradThesis\d4-spike`, PowerShell, and Asia/Bangkok on 2026-11-22.

## Documents and registered inputs

The first two files below were read in full, before Q1 work. Listed digests are the bytes on disk at first read, including line endings. The GATES digest is for its state before this session appended the R1 request.

| File or input | Extent | SHA-256 |
| --- | --- | --- |
| `build/spike/DECISIONS_IN_FORCE.md` | Full authoritative text, 310 lines | `98b5631ae8b5393bbec2613aa7bd14d6f9ddb74f15d1e7e47c93d8bbcb3a2a96` |
| `handoff_spike/README_PAI.md` | Full handoff, 67 lines | `a30d3e2b59374753acd05ce6ba6af3a6571e7127ca2210a92686d738788d6fe7` |
| `build/spike/GATES.md` | Gate state on entry | `cf3764eb8a62d605b967ff2013e55dcba0110cf955999f9d955311f918981108` |
| `build/spike/DEVIATIONS.md` | Historical rulings and D-36 reservation | `f1edf0c70a771a5a0320de577c65a161acfb08c8cc08f63f5bb3aa7a0648d972` |
| `build/spike/CHECKER_V21_Q2_REPORT.md` | Session A's published behavior and interface description | `e61ae80038bb4cd48d3c7a37c6a54c701e58385e7ce3d67916337074641e8e01` |
| `build/spike/SOLVABILITY_RULES.md` | Published audit rules | `169aaa6e132557b2abdabbc68e4caed4080d2f24b9440dafaebc2338466a10e4` |
| `build/spike/CONFIRM_POOL_CR06.md` | Published selection and count-only confirmation | `d1802f0203042dcb17d33ab7696021f739f88828f0674731daee3303344d914b` |
| `build/spike/SOLVER_PROVENANCE.md` | Frozen solver receipt | `d122a5e6272ab396625bfcbae3b2b9b6a2e41a80abf135ecf9070307817988c6` |
| `build/spike/SOLVER_BRIEF.md` | Public payload, requested fields and solver answer contract | `f47538de9141f7227af3e89efbcb1e7bde0b9939f04aba26ce4b08d2b284bf1b` |
| `build/spike/SOLVABILITY_PER_PACK.csv` | Registered original and CR-06 classifications, plus headers and counts | `43cf6e6394c2f216909798f69630eb2e8d7dca0f61bc32234d968287f1ddf80e` |
| `build/spike/PACKS_DEV_HASHES.csv` | Original payload IDs and SHA-256 | `cfbff6c0181ed60d9f9066e663b51d8c9671b8eefa09976251eece1111526751` |
| `build/spike/PACKS_DEV_CR06_HASHES.csv` | CR-06 payload IDs and SHA-256 | `272144514dc87561a93a48fb197a705107c42885183d0512c24478785c4306cc` |
| `build/spike/WORLD_MANIFEST_DEV.csv` | Registered industry and seed pairs for the delivered-workbook recovery | `87ba1cadda55d7870996fdac8db1ea9ae174d9f89a3b77f9361fec461d421edf` |
| `src/d4s2/solver_displayed.py` | Frozen solver source and runtime, CRLF checkout bytes | `e9830fa5a78e2df045e119a59e10233eb7d3b525b4b8b1cfd0c06faa1074a6bb` |

Additional repository inputs at the same starting commit:

- D4 workspace and receipts skills in `.agents/skills/`, the manifest script, `.gitignore`, Git status and history metadata, and path inventories for the named workspace folders.
- The opening of `build/spike/SOLVABILITY.md` for registered counts and the run-1 tag's `build/spike/CHECKER_PART_D_REPORT.md` in full (Git blob `2ec4bd0ea6b4944c184e1db34d093e5f6d86a18e`). The top-level key names and shapes of the tag's `build/spike/CHECKER_DEV.json` were inspected (blob `b67164a7103dc7ad3cfd7de10b034d55e964e9f4`).
- Non-checker D4S2 source read for the reproduction path: `__init__.py`, `pack_run.py`, `selection.py`, `mappable_pool.py`, `delivered.py` and `fileutil.py`, plus relevant portions or symbol inventories of `audit.py`, `packs.py`, `exact_answers.py`, `part_a.py`, `gen_keep.py`, `part_e_trial.py` and `seeds.py`.
- Public examples `copy_1.json`, `copy_3.json`, `aggregate_1.json`, `aggregate_3.json` and `arithmetic_1.json` in `build/spike/solver_brief_examples/` for format and compatibility checks. The full arithmetic example was printed. The focused verification also executed `tests/spike/test_solver_displayed.py`.
- The registered public CR-06 payload bytes under `spike_out/packs/dev_cr06/` and delivered invoice, shipment and revenue-detail workbooks from the 20 existing DEV binders under `spike_out/dev/`. No existing solver output file was opened. The original payloads were recovered by published pack ID from the delivered workbooks or reused from CR-06, then verified against the original manifest.

## Checker interface exposure

Session B made offline runtime calls to the installed checkout as a black box. It collected public callable signatures, key-access traces on session-created example dictionaries, and Boolean results. It intercepted what the existing v1 adapter passed to `check` for public examples to establish the input shape, including one indexed record. It used the run-1 case-builder callable with two public examples and in-memory references assembled from their displayed solver answers to confirm the genuine case schema and expression syntax. Neither that callable's implementation nor any checker or checker-test source was displayed or opened for inspection. The new builder generates its cases independently. Its v1 bridge supplies the requested field in both the actual decision and candidate payload, while the frozen checker retains its decision behavior.

No files under `private/` or held-out output were opened. No new FAB seed was generated. No external services or paid calls were used. Git operations were read-only. Session B stopped at the R1 request before code freeze or held-out execution.

## R1 review clarification (24 Nov 2026)

Dat's R1-2 review describes session B as **code-blind, behaviour-informed**: it did not inspect checker source, but it did read session A's `CHECKER_V21_Q2_REPORT.md` and probe checker interfaces as black boxes. Consequently, the constructed `sibling_account` case is an interface-conformance check, not independent evidence that v2.1 generalizes to account labels in real FAB packs.
