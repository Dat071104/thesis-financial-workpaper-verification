# NARROW — 177 usable primary cells in two families

The normal FAB generator and the retained-world wrapper agree on the required equivalence cases. On the **primary, original selection**, Part B kept 357 exact cells across 20 DEV binders. Part C built 237 eight-record packs and counted 120 cells as `BUILDER_UNMAPPED`; the frozen separate solver classified all 237 built packs as `SOLVED_MATCH`. Sixty of those matches are staffing ARITHMETIC with zero adjustments and are excluded as degenerate. The counting result is **AGGREGATE 117, COPY 60, ARITHMETIC 0**: only two families clear 30. The prespecified label is therefore **NARROW**. The later CR-06 sensitivity produces three counting families but does not change this primary label. Evidence: [coverage](COVERAGE.md), [primary and sensitivity solvability](SOLVABILITY.md), [funnel](PACK_FUNNEL_DEV.md).

This is the completed **free spike**. The 100-pack two-preparer trial is packaged and dry-run offline; no paid model call was made. The owner handles Git commit and push.

## Roadmap checkbox audit

`PASS` means the specified free-spike action and evidence exist. `PARTIAL` records a measured shortfall or an owner-dependent later action. Paths under `private/` and `spike_out/` are local, ignored outputs, not publication files.

| Roadmap item | Result | Evidence and actual result |
|---|---|---|
| A: retain world, validation, planning inputs without changing delivered binder | PASS | [Part A result](PART_A_RESULT.md); wrapper `src/d4s2/gen_keep.py`; retained files under local `private/` |
| A: stock versus wrapper, 3 seeds x 2 industries, visible values and file lists | PASS | [Part A result](PART_A_RESULT.md); `tests/spike/test_gen_keep.py` |
| A: same-seed world repeatability | PASS | [Part A result](PART_A_RESULT.md); `tests/spike/test_gen_keep.py` |
| A: 20 DEV binders, seeds, hashes and seconds | PASS | [world manifest](WORLD_MANIFEST_DEV.csv); ten per industry; [cross-machine check](CROSS_MACHINE_HASH_COMPARISON.txt) |
| B: inventory lineage and files without a cell link | PASS | [coverage](COVERAGE.md); [lineage inventory](LINEAGE_INVENTORY_DEV.csv); 350 file entries without a cell or line map |
| B: COPY, AGGREGATE and ARITHMETIC formulas, at most six inputs | PASS | [coverage](COVERAGE.md); `src/d4s2/exact_answers.py` |
| B: exact world/formula/display agreement for every selected cell | PASS | [coverage](COVERAGE.md); 357/357 exact, zero mismatches, no widened tolerance |
| B: three families with at least 30 exact Part B cells | PASS | [coverage](COVERAGE.md); COPY 120, AGGREGATE 117, ARITHMETIC 120 at Part B. Pack solvability is assessed separately below |
| C: eight-record evidence pack for each selected target | PARTIAL | [primary funnel](PACK_FUNNEL_DEV.md); 237/357 built and 120 explicitly unmapped, with no replacements |
| C: fixed, answer-free task text for each family | PASS | [solver brief](SOLVER_BRIEF.md); `src/d4s2/packs.py`; eight displayed records per built pack |
| C: hidden gold/world links and pack leakage test | PASS | `tests/spike/test_packs.py`; gold under local `private/`; [solver provenance](SOLVER_PROVENANCE.md) |
| C: separate displayed-only solver, exhaustive classes and match-only retention | PASS | [solvability rules](SOLVABILITY_RULES.md), [results](SOLVABILITY.md); 237 matches, 0 mismatches/ambiguous/no-fit in the primary built packs; 60 degenerate matches excluded from the outcome |
| C: export 150 items and sealed key for later human check | PASS | local `spike_out/HUMAN_AUDIT_150/ITEMS.html` and `private/HUMAN_AUDIT_150_KEY.csv`; the human grading itself remains later work |
| C: pack character sizes | PASS | [pack statistics](PACK_STATS.md); primary all-pack mean 8,656.8, median 7,778, p95 10,794, max 10,821 characters as written |
| D: at least 200 DEV cases with required true and wrong types | PASS | [checker DEV](CHECKER_DEV.md); 1,656 cases from 237 packs |
| D: develop v1.5/v2 on DEV, then freeze code and hashes | PASS | [freeze receipt](CHECKER_FREEZE.json), [Part D report](CHECKER_PART_D_REPORT.md) |
| D: only after freeze, 10 held-out binders and at least 200 cases; run once | PASS | [held-out receipt](CHECKER_HELDOUT.json), [Part D report](CHECKER_PART_D_REPORT.md); 10 binders, 752 cases; held-out data verified by SHA-256, never regenerated in W6 |
| D: counts and rates by checker and case type | PASS | [held-out table](CHECKER_HELDOUT.md); wrong accepted: v1 376/594, v1.5 0/594, v2 0/594; genuine rejected: v1 0/158, v1.5 49/158, v2 0/158 |
| E: seconds per binder | PASS | [capacity](PART_E_CAPACITY.md); original first-run mean 36.5 s manufacturing, 23.7 s staffing; warm rerun recorded separately |
| E: usable cells per binder/family and binder needs | PASS | [capacity](PART_E_CAPACITY.md), [per-binder counts](PART_E_PER_BINDER.csv); primary means 11.7 and 6.0 usable cells; TEST estimate 32 attempts per industry; TRAIN estimate 92 manufacturing and 178 staffing attempts for 1,000 cells each |
| E: prepare 100-pack/two-model trial, cap, scorer and fake dry run, no paid run | PASS | [trial README](trial/README.md), [offline result](trial/FAKE_DRY_RUN.md); 200/200 fake calls completed with 200 abstentions, a plumbing check only |
| W6: one rebuild command, two runs with equal deterministic hashes | PASS | `src/d4s2/rebuild_spike.py`; [comparison receipt](W6_REPRO_COMPARISON.json): 44 registered binders verified per run, 1,185 deterministic artifact hashes equal in two isolated runs |
| W6: `pytest` passes | PASS | [spike suite](PYTEST_W6_SPIKE.txt): 101 passed; [full repository suite](PYTEST_W6_FULL.txt): 227 passed, 14 skipped where the recorded LibreOffice runtime is unavailable; separate [test environment](W6_TEST_ENV.md) |
| W6: `src/d4/` byte-identical | PASS | [static verification](W6_STATIC_VERIFY.json); all 39 files equal the start-of-spike snapshot; frozen checker and held-out hashes also match |
| W6: final report and repository manifest | PASS | This report and [source manifest](MANIFEST_SPIKE.sha256), generated after the evidence files settled and checked against the checkout |
| W6: push branch | PARTIAL | Owner reserved Git commit and push. No Git mutation was performed in W6 |

The single rebuild command for one isolated run is `python -m d4s2.rebuild_spike replay --label run1` (or `run2`) with Python 3.12, `PYTHONPATH=src`, and `PYTHONUTF8=1`. Run `python -m d4s2.rebuild_spike compare` after both runs to check their hashes. The command regenerates only registered DEV-range binders; `python -m d4s2.rebuild_spike verify` checks frozen Part D and `src/d4` receipts without using held-out seeds. The retained replay roots are local under ignored `spike_out/w6_replay/`.

## Sensitivity, checker scope, and limits

CR-06 is a date-scope rule applied after the primary problem was seen. Its DEV run built 357 packs and gave 344 matches, including 48 nondegenerate ARITHMETIC; 13 manufacturing COPY packs remained ambiguous. The untouched CONFIRM pool yielded 317 matches from 338 packs and 21 ambiguities. It confirms the scope finding under its declared check, but the primary NARROW outcome stands. See [solvability](SOLVABILITY.md) and [CONFIRM result](CONFIRM_POOL_CR06.md).

The checker comparison uses constructed claims over synthetic eight-record packs. Its v2 contract covers COPY and sum AGGREGATE; ARITHMETIC is outside this assay. The measured false-support and false-reject rates describe these constructed failure modes, not live auditor or preparer error rates. See [Part D report](CHECKER_PART_D_REPORT.md).

## Deviations and unfinished work

The complete numbered deviation register is [DEVIATIONS.md](DEVIATIONS.md), D-01 through D-31. It records the external FAB copy and Python route (D-01–04), backward-compatible wrapper and output-path changes (D-05–08), cross-machine and lineage receipts (D-09–13), pack and solver choices including unmapped cells and shortcuts (D-14–21), the secondary CR-06 and CONFIRM design and generator failures (D-22–27), the checker assay boundary (D-28), and W6 rebuild, test-environment, and manifest choices (D-29–31). Material constraints are preserved: the original 357-cell selection was not replaced, failed stock seeds were disclosed and replaced only with new registered DEV seeds, and the held-out checker code and case data stayed frozen.

| Register entry | Deviation or recorded choice |
|---|---|
| D-01 | External FAB clone route and pinned upstream copy |
| D-02 | Python 3.12 environment for FAB |
| D-03 | PyPI access recorded separately from model calls |
| D-04 | Registered DEV seeds and re-roll collision check |
| D-05 | Explicit seed-range guard in the wrapper |
| D-06 | Redirectable Part A rerun manifest |
| D-07 | Redirectable Part B outputs; corrected COVERAGE overwrite |
| D-08 | Windows line-ending differences handled by parsed rows |
| D-09 | Cross-machine DEV hash comparison and separate timing runs |
| D-10 | World re-roll attempt receipts |
| D-11 | Path-normalized file-map hash |
| D-12 | Raw-byte `src/d4` snapshot |
| D-13 | Full-pool Part B exactness diagnostic |
| D-14 | Displayed-row record and column profiles |
| D-15 | Operand-source choices by family and industry |
| D-16 | Fixed first-six selection with unmapped cells unreplaced |
| D-17 | Eight-record pack composition |
| D-18 | Deterministic distractor ranking and pack IDs |
| D-19 | Separate DEV-range binders for solver-brief examples |
| D-20 | Citation condition for a solvability match |
| D-21 | Workbook-only shortcut scan boundary |
| D-22 | CR-06 scope and selection code |
| D-23 | Separate primary and CR-06 DEV packs |
| D-24 | Untouched CONFIRM pool and its scope result |
| D-25 | Disclosed stock generator failures and replacement seeds |
| D-26 | Open-binder shortcut-rate diagnostic |
| D-27 | Gold-equivalent solver answers moved to private storage |
| D-28 | Part D constructed-case scope and checker contract |
| D-29 | W6 local rebuild, deterministic hashes, held-out exclusions |
| D-30 | Isolated W6 full-test dependencies and LibreOffice skips |
| D-31 | Source-manifest exclusions and owner-handled Git actions |

Later work: conduct the 150-item human check after grading, decide separately whether to authorize the paid preparer pilot, and let the owner commit and push `spike/p-gen-1`. The 14 LibreOffice-dependent repository tests remain unexercised in this environment. No Study 2 or Study 3 seed was generated in this free spike.
