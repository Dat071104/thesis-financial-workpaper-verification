# P-GEN-1 spike, run 2: final report

Date: 7 Dec 2026. Branch `spike/p-gen-1-r2`. This report replaces the run-1 report, which stays on tag `spike-p-gen-1-run1` (`1576a8c`). It collects results already recorded in the files it links; it adds no new analysis. Status: **gate R4 PASSED, 7 Dec 2026** (fresh-session review of `12a3429`; `GATES.md`, "R4 reply, 7 Dec 2026"). Step 3 is closed once both repositories are pushed.

## Outcome

- **Phase C label: NARROW (primary, unchanged from run 1).** On the original selection, Part B kept 357 exact cells in 20 DEV binders; 237 packs were built, 120 cells were `BUILDER_UNMAPPED`, and all 237 built packs were `SOLVED_MATCH`. With the 60 degenerate staffing ARITHMETIC packs excluded, two families clear 30: AGGREGATE 117, COPY 60, ARITHMETIC 0. Evidence: [Phase C report](PHASE_C_REPORT.md), [solvability](SOLVABILITY.md), [funnel](PACK_FUNNEL_DEV.md).
- **CR-06 is the selection for Study 2** (decision E-3, `DECISIONS_IN_FORCE.md`). Under CR-06 three families count (secondary label PASS); this does not change the primary NARROW label.
- **Part D (checkers), run 2:** held-out run once on 10 binders (seeds 7,100,230–241, 2 FAB generation failures consumed), 1,780 cases, 7,120 checker decisions. The held-out matrix replicates the DEV rehearsal cell for cell. v1.5, v2 and v2.1 accept no headline decoy in any supported cell. Evidence: [Part D report, run 2](CHECKER_PART_D_REPORT_R2.md).
- **Part E (pilot), CR-06:** 200/200 paid calls completed, $0.09422022 ledger spend. 21 usable wrong drafts. Gate (b) forecast: mean 87.5 usable targets (≥ 40 met); preparer A 36.0 (below 40), preparer B 139.05. Evidence: [pilot result](trial/PILOT_RESULT.md).
- **C2 human solvability audit:** 150 items, 5 strata of 30, two independent labelers, reconciled. **30/30 confirmed in every stratum: PASS** (rule ≥ 27/30). The hand-in order was not followed (D-42); independence rests on both labelers' statements. Evidence: [C2 report](C2_REPORT.md), `GATES.md` (7 Dec).
- **Reproducibility (W6):** two isolated replays matched 1,183 deterministic artifact hashes; `src/d4` and the frozen run-2 checker files verified; full test suite 320 passed, 0 skipped; spike suite 180 passed.

## Roadmap checkbox audit

`PASS` means the action was done and its evidence exists. `PARTIAL` records a measured shortfall or an action that is still open. Paths under `private/` and `spike_out/` are local, ignored outputs, not publication files. "Run 1" rows rest on run-1 evidence that is unchanged on this branch. The W6 replay regenerates the registered DEV binders and the deterministic pipeline outputs, but it does not repeat every run-1 check (for example the stock-versus-wrapper comparison and the pack statistics); those rows rest on the run-1 records.

| Roadmap item | Result | Evidence and actual result |
|---|---|---|
| A: retain world, validation and planning inputs without changing the delivered binder | PASS | Run 1, unchanged: [Part A result](PART_A_RESULT.md); `src/d4s2/gen_keep.py` |
| A: stock versus wrapper, same-seed repeatability | PASS | Run 1, unchanged: [Part A result](PART_A_RESULT.md); `tests/spike/test_gen_keep.py` |
| A: 20 DEV binders, seeds, hashes and seconds | PASS | [world manifest](WORLD_MANIFEST_DEV.csv); [cross-machine check](CROSS_MACHINE_HASH_COMPARISON.txt); Pai's machine regenerated all 20 and matched the manifest, 17 Nov (D-37) |
| B: lineage inventory, formulas, exact world/formula/display agreement | PASS | Run 1, unchanged: [coverage](COVERAGE.md), [lineage inventory](LINEAGE_INVENTORY_DEV.csv); 357/357 exact |
| B: three families with at least 30 exact Part B cells | PASS | [coverage](COVERAGE.md): COPY 120, AGGREGATE 117, ARITHMETIC 120 at Part B |
| C: eight-record pack for each selected target | PARTIAL | [funnel](PACK_FUNNEL_DEV.md): primary 237/357 built, 120 unmapped, no replacements. CR-06 builds every eligible cell ([capacity](CAPACITY_CR06.md)) |
| C: fixed answer-free task text; hidden gold; leakage test | PASS | [solver brief](SOLVER_BRIEF.md), `src/d4s2/packs.py`, `tests/spike/test_packs.py`, [solver provenance](SOLVER_PROVENANCE.md) |
| C: separate displayed-only solver, match-only retention | PASS | [rules](SOLVABILITY_RULES.md), [results](SOLVABILITY.md); Pai's machine matched all 357 CR-06 DEV pack hashes (D-37) |
| C: 150-item human check of solvability | PASS | Rebuilt as the C2 audit on CR-06 ([plan](C2_PLAN.md), [build report](C2_BUILD_REPORT.md)); [result](C2_REPORT.md): 30/30 in all five strata. Order deviation D-42 |
| C: pack character sizes | PASS | Run 1, unchanged: [pack statistics](PACK_STATS.md) |
| D: protocol locked before any held-out data | PASS | [lock](PART_D_LOCK.md) (sha256 `33a189f1…`); gate R1 passed 25 Nov; this corrects D-33 |
| D: DEV assay and byte-identical rehearsal, then freeze | PASS | [DEV report](part_d_dev_r2/DEV_REPORT.md); [rehearsal receipt](PART_D_R2_REHEARSAL_RECEIPT.json): 3 tables, 3,707 case IDs, 39 shard hashes identical; freeze receipt [CHECKER_FREEZE_R2.json](CHECKER_FREEZE_R2.json) for code `fc6286d`, committed in `9b83d06` |
| D: 10 held-out binders, at least 200 cases, run once | PASS | `part_d_heldout_r2/`: 10 binders, 1,780 cases; `--heldout` refuses a second run; zip hash in `PART_D_HELDOUT_R2_ZIP.sha256`, verified by W6 |
| D: counts and rates by checker and case type | PASS | [Part D report, run 2](CHECKER_PART_D_REPORT_R2.md) §3–4; only headline false rejects are original × VALUE × `real_support` (30/30 for v1.5, v2, v2.1) |
| E: seconds per binder and generation success | PASS | [capacity](CAPACITY_CR06.md): success 41/42 manufacturing, 41/44 staffing |
| E: usable cells per binder and binder needs (CR-06) | PASS | [capacity](CAPACITY_CR06.md), Study 2 rule: 15.2 and 12.0 usable per binder; TEST 31 and 33 attempts for 30 binders; TRAIN 68 and 91 attempts for 1,000 cells (D-34) |
| E: 100-pack two-model trial with cap, scorer and dry run | PASS | [trial README](trial/README.md), [estimate](PILOT_ESTIMATE.md); fake run 200/200 at $0 and gate R2 passed 25 Nov (`GATES.md`, R2 request and reply and the R2 amendment of 25 Nov) |
| E: paid pilot | PASS | [pilot result](trial/PILOT_RESULT.md): 200/200, $0.09422022, run `845bb1bc…`. Rechecked 7 Dec by Claude: rescoring the responses gives a byte-identical score JSON; the forecast table and ledger spend recompute exactly. Network path and preparer B change: D-41 |
| W6: one rebuild command, two runs with equal deterministic hashes | PASS | `src/d4s2/rebuild_spike.py` (reworked for run 2); [comparison](W6_REPRO_COMPARISON.json): 1,183 hashes equal; [log](W6_REPLAY_LOG_2026-12-07.txt) |
| W6: `pytest` passes | PASS | [full suite](PYTEST_FULL_2026-12-07.txt): 320 passed, 0 skipped, separate environment ([packages](ENV_W6_FULLSUITE_2026-12-07.txt)); [spike suite](PYTEST_SPIKE_2026-12-07.txt): 180 passed (FAB environment), 7 Dec |
| W6: `src/d4` byte-identical; frozen files intact | PASS | [static verification](W6_STATIC_VERIFY.json): 39 `src/d4` files, 37 frozen run-2 files, 12 held-out outputs, zip matched |
| W6: final report and repository manifest | PASS | This report and [source manifest](MANIFEST_SPIKE.sha256), generated last. Scope: SHA-256 over LF-normalised bytes for text files; it leaves out (among local-only paths) `_handoff/`, `private/`, `spike_out/`, `_upstream/`, `.agents/`, `build/tooling/`, the git-ignored `c2_lock/*.csv` and the worktree `.git` pointer. The `src/d4` snapshot and the zip checks in `verify` use raw bytes. `verify` reports, but does not fail on, a missing held-out zip; the zip was present and matched on 7 Dec |
| W6: push branch | PARTIAL | Committed locally on 7 Dec (`1e893dd`, then `3bb02aa` and the cross-check fixes); not pushed yet, by the owner's instruction |

Rebuild commands (Python 3.12 FAB environment, `PYTHONPATH=src`, `PYTHONUTF8=1`): `python -m d4s2.rebuild_spike replay --label run1`, then `--label run2`, then `python -m d4s2.rebuild_spike compare`; `python -m d4s2.rebuild_spike verify` checks the static receipts without held-out seeds. The full suite needs the extra packages in `ENV_W6_FULLSUITE_2026-12-07.txt` and LibreOffice 7.4.7.2 at `build/tooling/lo747` (git-ignored).

## Scope and limits

- **Primary label.** NARROW stands. CR-06 was adopted after the primary problem was seen; its evidence is reported as a sensitivity and, from E-3, as the Study 2 selection, never as a change to the Phase C label.
- **Checkers.** Part D uses constructed claims over synthetic eight-record packs. Its rates describe these constructed failure modes, not auditor or preparer error rates, and the aggregates depend on the case-type mix (report §4). Ten held-out binders.
- **Pilot.** 20 items per stratum, one run per model; the forecast can move with binder mix and model behaviour. The key-usage counter rose less than the ledger spend ($0.0749 vs $0.0942); the source of the gap is not verified, and both are far below the $3.00 cap.
- **C2.** The pass rule uses reconciled answers against the sealed key. Agreement figures are descriptive. Independence rests on statements, not on recorded order (D-42).

## Deviations

The full register is [DEVIATIONS.md](DEVIATIONS.md). D-01 to D-31 belong to run 1 and are on the tag. Run 2 adds:

| Entry | Deviation or recorded choice |
|---|---|
| D-32 | Old audit answers remain readable in git history |
| D-33 | Part D run 1 had no pre-run lock (corrected by the run-2 lock) |
| D-34 | Part E moved to the CR-06 selection |
| D-35 | Case-construction defects in Part D run 1 |
| D-36 | Part D held-out run 2; run 1 superseded |
| D-37 | P-0 replay PARTIAL; targeted parity check accepted (E-1) |
| D-38 | C2 spike-suite verification PARTIAL at build time |
| D-39 | C2 plan amended after the packet was built, before any label |
| D-40 | Division of work and AI assistance |
| D-41 | Q5 pilot: network path, preparer B and an account setting |
| D-42 | C2 hand-in order not followed |

Open after R4 (the conditions in `GATES.md`, "R4 reply, 7 Dec 2026"):
- **Dat:** push both repositories; Step 3 is then closed.
- **Dat, before R5:**
  - make off-machine copies of the three `_handoff` zips and send the Part D zip to Pai;
  - save the supervisor's 22 Nov message;
  - re-read the key usage (A6).
- **Dat and Pai:** the Step 3 report prose, citing D-42 next to any C2 agreement figure.
- **Claude:** the PREREG-G draft, carrying D-42.
