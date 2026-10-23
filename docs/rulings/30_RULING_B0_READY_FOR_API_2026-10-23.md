# RULING 30: Phase B0 milestone `READY_FOR_API` (Sol builder)

**Date:** 2026-10-23 | **By:** Claude (plan owner) | **Applies to:** branch `build/sol-dev`, commit `199f7e6`, worktree `D:\GRADUATION_THESIS\d4-build`
**Inputs read:** `build/READY_FOR_API.md`, `build/REPORT_READY_FOR_API_2026-10-22.md`, `build/REPORT_B0_STOP_2026-10-22.md`, `build/STOP.md`, `build/DEVIATIONS.md` (B0-001 … B0-010), `build/B3_REPORT_B0.md`, `build/DETERMINISM_PROOF_B0.json`, `build/PARAMS_SNAPSHOT_B0.json`, `build/RUNBOOK_B0.md`, against prompt `28` §3 (Phase B0 exit list).

## 1. Verdict

**ACCEPTED, PASS WITH ISSUES.** No issue blocks Phase B1. All issues below are MINOR or are answers to the builder's open questions. The builder's numbers are reported as given; the ones Claude re-checked are marked VERIFIED.

## 2. Exit checklist (prompt 28, Phase B0)

| Item | Status | Evidence | Claude check |
|---|---|---|---|
| `pytest` green, output saved | Done, 140 passed | `build/pytest_B0_RELEASE.txt` | **VERIFIED 10/23:** independent re-run in the worktree venv, 140 passed in 40 s |
| Deterministic re-run, identical hashes | Done, 415 artifacts | `build/DETERMINISM_PROOF_B0.json` (tree sha `44e27a8f…84eb` twice) | Read the proof; not re-run |
| Mock pipeline on 8 DEV tasks, every arm and baseline | Done | `B0_PROOF_RUN1/SUITE_REPORT.json` | Not re-run |
| Malformed mock answers end UNRESOLVED/INFRA | Done, 32 of 32 | same | Not re-run |
| `READY_FOR_API.md` with done / not done / issues / choices | Done | `READY_FOR_API.md`, `DEVIATIONS.md` | Read in full |
| Grep proof: no key, no `.env`, network only in `llm/client.py` | Done | `GREP_PROOF_B0.json` | **VERIFIED:** network imports and `os.environ` appear only in `src/d4/llm/client.py`; the key is read only when `enable_network` is true |
| `PARAMS_SNAPSHOT_B0` | Done | `build/PARAMS_SNAPSHOT_B0.json`, sha256 `9444703e…a772`; `params_sha256` `d27c54c2…2dd7`; source tree `5d693c82…081f`; 32 code files, 6 prompts | Hash recorded here (§5) |
| B3 on planted faults | Done, 460/460, clean second pass unchanged | `B3_REPORT_B0.md` | Read |
| Synthetic CI coverage ≥ 0.93 | Done, 0.955 over 2,000 simulations | `synthetic/CI_COVERAGE.json` | Read |
| API spend | $0 | `SPEND_LEDGER_B0.csv` | Consistent with the network check |

**Repository hygiene, VERIFIED on the branch:** 325 tracked files; 0 files over 5 MB; 0 secret-pattern matches; 0 tracked paths under `SHARE_TO_BUILD`, `runs/`, rubric, solution, gold, expected, parquet or `.env`. `tests/` and `tests/fixtures/` contain only builder-authored synthetic tests and small synthetic xlsx/pdf files.

## 3. Findings

| ID | Severity | Finding | Ruling |
|---|---|---|---|
| R30-01 | MINOR | Rulings `28a` (gate-threshold STOP, worktree) and `28b` (export keyword policy, shared DEV binder) were given during the session but are not filed in `docs/rulings/`. | Recorded in Appendix A from the builder's own record (`DEVIATIONS.md` B0-001, B0-004, B0-007). The owner confirms or corrects the wording. |
| R30-02 | MINOR | Export scope incident (B0-007): the `28b` export worker displayed later sections of prompt `25` (T0 governance) in its own context. Only incident metadata reached the builder. No task payload, criterion, verdict, score, credential, PILOT or FINAL artifact was displayed. | **Accepted as logged.** Prompt `25` holds procedure, not evaluator content. No re-export. The incident stays in the receipt and goes into the thesis threats-to-validity list. |
| R30-03 | MINOR | LibreOffice is the official 7.4.7.2 build, but on Windows; FAB grades in its Linux/Docker 7.4.7 runtime. | **B1 entry check:** before any real call, recalculate the 8 DEV W0 files in both runtimes and record cell-level differences. A difference that changes any block decision → STOP and report. |
| R30-04 | MINOR | The proof runs (`B0_PROOF_RUN1/2`, `B3_FIX_CHECK`, the 123 MB `evidence_index.json`) are listed in `MANIFEST_B0.csv` but untracked. They exist only on this disk. | **Correct not to push** (DEV data derivatives, size). Do not delete `D:\GRADUATION_THESIS\d4-build\build\` until the `V2C_INPUT_PACKAGE` is accepted. |
| R30-05 | INFO | Phase B0 was built and reported as one milestone, not M0–M5 of `22d` §6. | Accepted. The partner reviews `READY_FOR_API` once, mapped to Stages 1–7 (roadmap `29` P2.3, updated). |
| R30-06 | INFO | `SV2_PREGRADE_SNAPSHOT` is not complete: `partner_file_list` is empty. Prereg `23` §6.2 forbids any grading packet to SV2, including CALIB, without this receipt. | On the T0 critical path. See §5. |

The builder did not review its own build. Independent review of B0 = this ruling + the partner's black-box tests and review (P2) + the fresh Sol review of PREREG v2-C.

## 4. Answers to the builder's open questions (binding for Phase B1)

1. **T0 token pin and B2-LV-BLIND prompt.** Pin provider, model, effort and token settings exactly as recorded in the T0 launch receipt (prompt `25`); the T0 export carries them. The first real version of each prompt (including B2-LV-BLIND) is the B0 version in `PARAMS_SNAPSHOT_B0`; any change after the first real call counts as one of the 3 tuning edits.
2. **Official FAB harness adapter.** Not needed in B1. B1-NEW and FRESH on DEV come from the audited T0 E2 export (prompt `28` §3, Phase B1). M_R uses the E2 B1-NEW workbook as W_B1. A harness adapter for PILOT/FINAL is scoped in PREREG v2-C, not by the builder.
3. **False-reject sample.** A REPAIR-only sample measures false support, not false rejection. Add a second stratum: **20 blocks drawn from evidence-gate rejections** (blocks where the arm proposed a change and the gate refused it), seed `20261009`, stratified by `evidence_type` where possible, same 2 blind graders. Report false-reject from this stratum and false-support from the 30 REPAIR blocks, each with its own CI. This is a DEV audit, descriptive only; it touches no gate, threshold, seed or split of `23`.
4. **Final-design planning assumptions (G-POWER).** Not the builder's job. Claude supplies them in PREREG v2-C from the permitted aggregates. The builder delivers the validated simulation code only (done).
5. **Partner file list.** Comes from the partner via the owner (§5). The builder does not wait for it.

## 5. `SV2_PREGRADE_SNAPSHOT` receipt (to be completed before CALIB)

The partner wrote no method code, parameters or prompts (role change, ruling `26` appendix 3). The receipt is therefore:

```
SV2_PREGRADE_SNAPSHOT
  method_snapshot      = build/PARAMS_SNAPSHOT_B0.json  sha256 9444703ef863a753f8382f40da57eb8ada9e24714456b74cc095de03690aa772
  source_tree_sha256   = 5d693c8250414f33e9ad7110fc668a571f85630b765771521ad0dc2c2f8e081f   (commit 199f7e6)
  partner_method_files = NONE   (partner declares: no method code, parameter or prompt authored)
  partner_other_files  = <path, sha256> for tests/independent/* and src/d4/demo/* at that moment (may be empty)
  signed               = SV2 (partner) + SV1 (owner), date
```

File it as `docs/receipts/SV2_PREGRADE_SNAPSHOT_<date>.md` on `main`. T0's R-EVAL checks it before issuing CALIB. Partner tests and the demo may continue after the snapshot; they are not method parameters.

## 6. What happens next

1. Push `build/sol-dev` to `origin` (no merge into `main` until the `V2C_INPUT_PACKAGE` is accepted).
2. Partner: P2 (independent tests, one B0 review, demo on mocks) and the snapshot receipt (§5). Only the receipt is on the T0 critical path.
3. Owner: fund the key(s) (OD-T0-2). This sets **D**. Then Luna runs T0 with prompt `25`.
4. Phase B1 opens when all three hold: key `D4-BUILD` funded ($20 hard limit); T0 export with E2 DEV outputs exists; G2 is not NO-GO. The owner then tells the same builder line: "Continue with Phase B1 per prompt `28` §3 and ruling `30` §3–§4." No new build prompt is needed.

Roadmap: `docs/plan/31_ROADMAP_2026-10-23.md`.

---

## Appendix A: Rulings 28a and 28b (recorded 10/23 from the builder's record)

**28a (2026-10-22), answer to `REPORT_B0_STOP_2026-10-22.md`.**
- The difference between plan `01` §7.2 (H_CR ≥ 0.10; G_R ≥ 0.10, LB80 ≥ 0.05) and frozen `23` §5.7 (≥ 0.05; LB80 > 0) is an **explained amendment** (A3-05), not a live conflict. Frozen `23` §5.7 is current. Prompt 28's STOP rule applies to live conflicts only.
- G2 belongs to T0 (Luna). The builder does not implement G2. Analysis thresholds are config values that cite their current source.
- Resume B0 in a dedicated worktree `D:\GRADUATION_THESIS\d4-build` on `build/sol-dev`; the main checkout stays on `main`. The first, interrupted export is void.

**28b (2026-10-22), export policy.**
- The eight W0 paths are identified; ordinary financial keywords found inside task files are informational, not blocking. `rubric` and `tests/` remain blocking terms; path exclusions stay absolute.
- The shared binder `inputs/manufacturing_v1_01` is exported once and mapped to all eight DEV tasks. No other binder is admitted.
- The builder root re-checks every admitted file hash and scans each unique content hash (`EXPORT_CERTIFICATION_28B.json`).
