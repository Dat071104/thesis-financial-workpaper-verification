# C2 solvability audit

Scoring uses exact decimal equality after removing currency symbols, thousands separators and surrounding spaces.
A stratum passes at 27 or more confirmed items out of 30. The intervals below are two-sided exact 95% Clopper–Pearson intervals.

## Full-stratum results

| Stratum | Confirmed | Result | Exact 95% interval | Wrong answers | UNSURE | UNRESOLVED |
|---|---:|---|---|---:|---:|---:|
| S1 | 30/30 | PASS | [0.884, 1.000] | 0 | 0 | 0 |
| S2 | 30/30 | PASS | [0.884, 1.000] | 0 | 0 | 0 |
| S3 | 30/30 | PASS | [0.884, 1.000] | 0 | 0 | 0 |
| S4 | 30/30 | PASS | [0.884, 1.000] | 0 | 0 | 0 |
| S5 | 30/30 | PASS | [0.884, 1.000] | 0 | 0 | 0 |

## PRIMARY and CR06_ONLY descriptive split (same as the family split (A-2))

| Stratum | Tag | Confirmed | Items | Records-used exact match, SV1 | Records-used exact match, SV2 |
|---|---|---:|---:|---:|---:|
| S1 | PRIMARY | 0 | 0 | 0/0 | 0/0 |
| S1 | CR06_ONLY | 30 | 30 | 30/30 | 30/30 |
| S2 | PRIMARY | 30 | 30 | 27/30 | 30/30 |
| S2 | CR06_ONLY | 0 | 0 | 0/0 | 0/0 |
| S3 | PRIMARY | 0 | 0 | 0/0 | 0/0 |
| S3 | CR06_ONLY | 30 | 30 | 29/30 | 30/30 |
| S4 | PRIMARY | 0 | 0 | 0/0 | 0/0 |
| S4 | CR06_ONLY | 30 | 30 | 30/30 | 30/30 |
| S5 | PRIMARY | 30 | 30 | 28/30 | 30/30 |
| S5 | CR06_ONLY | 0 | 0 | 0/0 | 0/0 |

## UNSURE codes

| Stratum | Code | Count |
|---|---|---:|

Records-used matches are descriptive and do not change confirmation.

## Agreement before reconciliation

| Measure | Value |
|---|---:|
| Raw status agreement | 1.000 |
| Raw answer agreement among jointly answered items | 0.773 |
| Cohen’s κ on status | n/a |
| Gwet’s AC1 on status | 1.000 |
| PABAK on status | 1.000 |

## Note added after generation (D-42), 7 Dec 2026

The section above was written by `c2_audit score` (file sha256 at generation `a592d12d7fbb68909764c9dddb4609b2aff16ffa531fe2766c93fcbeb7e27a8c`). This note was appended by hand afterwards, as `DEVIATIONS.md` D-42 requires.

- The C2 hand-in order was not followed: no public SV1 hash line was pushed before SV2's file arrived. Both files were handed in and locked together on 7 Dec 2026 at 07:29Z.
- Independence of the two labelings rests on the dated statements of Dat (`DEVIATIONS.md`, D-42) and Pai (`CONFIRMATIONS_PAI.md`, 7 Dec 2026), not on a recorded order.
- The agreement figures above are descriptive only (`C2_PLAN.md` §6). The pass rule uses the reconciled answers against the sealed key, so D-42 does not change the result.
- Reconciliation (wave b): Dat and Pai decided the 34 differing rows together on 7 Dec 2026 (30 format-only, 4 value differences), with no AI in the decisions. `C2_RECONCILE.html` only displayed the locked answers and recorded their choices.
