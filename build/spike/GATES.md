# Review gates R1–R4 (P-GEN-1 run 2)

To request a gate, append a block: date, gate, requester, commit hash, evidence paths. Claude replies here within 24 h with `GATE Rn PASSED` or `GATE Rn NOT PASSED` and the reasons. No step behind a gate starts before `PASSED`. See `DECISIONS_IN_FORCE.md` §7.

| Gate | Before | Status |
|---|---|---|
| R1 | Part D freeze + held-out run 2 | open |
| R2 | Paid pilot | open |
| R3 | Release of the C2 packet | open |
| R4 | Close of Step 3 | open |

## R2 request — Pai's Q3 and Q4 work

- Date: 17 Nov 2026
- Gate: R2 (Pai's part; paid pilot)
- Requester: Pai
- Commit hash: `231a4f2717ce28bc09ca8a5fff76ece2e7d6b3e7` (Q4; Q3 is parent commit `11f1b0e`)
- Evidence paths:
  - `build/spike/ENV_PAI_SETUP_2026-11-17.json` (Q3 solver parity: hash diff empty, summary `MATCH`)
  - `build/spike/trial/TRIAL_MANIFEST.json` and `build/spike/trial/TRIAL_MANIFEST_A1_FALLBACK.json` (Q3 selection and A1 fallback)
  - `src/d4s2/part_e_trial.py` and `tests/spike/test_part_e.py` (Q3 selection and payload check)
  - `src/d4s2/part_e_runner.py` and `src/d4s2/part_e_scorer.py` (Q4 runner and scorer)
  - `build/spike/trial/SCORING_RULES.md`, `build/spike/trial/PREPARER_PROMPT.md`, and `build/spike/trial/TRIAL_CONFIG.template.json` (Q4 rules and safe template)
  - `tests/spike/test_part_e_q4.py` and `build/spike/trial/Q4_MOCK_TEST_LOG.txt` (14 passing offline tests, UTF-8 log)
- Dat's Q5 config, capacity, and `PILOT_ESTIMATE.md` remain pending for the full R2 review. No paid call is authorized by this request; wait for `GATE R2 PASSED` and Dat's written GO.

## R1 request — Pai's Q1 DEV assay and lock

- Date: 22 Nov 2026
- Gate: R1 (Part D freeze and held-out run 2)
- Requester: Pai, prepared by AI session B
- Commit hash: `19e148111371214a34b6769e1177319a84e8eca6` (Pai's Q1 DEV submission; base checkout `3d08688cbbcc81090f3f34b886f1fc60ee86bcb7`).
- Lock SHA-256: `eb4fd482b03e00a4ce25126644e0bbf1f7211c256e19307be8c307660a2f2b7b`.
- Evidence paths:
  - `build/spike/PART_D_LOCK.md` and `build/spike/CASE_BUILDER_PROVENANCE.md`
  - `src/d4s2/case_builder_r2.py`, `src/d4s2/case_dev_inputs_r2.py`, `src/d4s2/case_score_r2.py`, `src/d4s2/case_dev_r2.py` and `tests/spike/test_case_builder_r2.py`
  - `build/spike/part_d_dev_r2/DEV_REPORT.md`, `checker_table.csv`, `checker_table_by_family.csv`, `pack_funnel.csv` and `counterexamples.csv` in the same folder
  - `build/spike/part_d_dev_r2/verification.txt`, `dev_case_receipts.csv` and `MANIFEST.sha256` in the same folder
  - `build/spike/handwritten_cases/README.md`
- Review the 3,707 DEV cases, the 40 observed counterexamples, session-B input disclosure and the locked seed range of 7,100,230–7,100,259. The case and decision shards are retained locally under `_handoff/part_d_dev_r2/` and can be reproduced from the registered DEV inputs.
- R1 is pending. Freeze and held-out work await Claude's written pass.
