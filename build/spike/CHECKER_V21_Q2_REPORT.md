# Q2 checker v2.1 evidence (AI session A)

Date: 2026-11-22. Branch: `spike/p-gen-1-r2`.

## Implementation

`src/d4s2/checker_v21.py` adds `check_v21(case)`. For VALUE and AGGREGATE it applies the frozen v2 decision, then checks the identity of every cited row. For ARITHMETIC it binds each displayed Gross, Discounts, Freight, Rebate, and Taxes operand by record ID and field label, requires each one exactly once (including displayed zeroes), checks the fixed signs in `expression`, and recomputes the claimed Total with exact `Decimal` arithmetic. A component absent from the displayed pack cannot be certified as an operand. This excludes the tagged staffing degenerate arithmetic packs, whose four non-gross components are absent.

The sibling rule examines all `fields` on a cited row and optional structured `header_fields` on that record. A conflicting invoice, SKU, or customer identity is rejected. An explicit `Account`/`Account name`/`Account label` field is accepted only when the case supplies matching `account_label`; otherwise it is rejected. The existing public pack format has no separate account/header field, so `header_fields` and `account_label` are the explicit extension for a future case builder. The checker reads only the case's displayed records; it reads no private data.

## Frozen byte check

The checkout had CRLF line endings in 38 of 39 frozen `src/d4` files despite a clean initial Git status. Each mismatch was verified to be CRLF-only against `build/spike/SRC_D4_SHA256.txt`; those files were restored to their committed LF bytes. All 39 now match the snapshot, with no Git diff in `src/d4`. The frozen checker files match `HEAD` byte for byte:

| File | SHA-256 |
| --- | --- |
| `src/d4/evidence/checker.py` (v1) | `a3e59250e237aca9713a06efc6b31e2eadc235904519d8a484e2457cbfb2eefd` |
| `src/d4s2/checker_part_d.py` (v1.5/v2) | `1a7a951c0f4e208a8bef934be25474a65e553fc9f0b51b3c371e3f9548e6e4ab` |
| `src/d4s2/checker_cases.py` | `b216283071a7391e43afbed0857d6fb26864b267bfa4454ded596822a8c6d328` |
| `src/d4s2/checker_assay.py` | `4ba80617fae87df056218317e0cd44b6c16443830d5ca2b3736ac0a1918d2f35` |

## Verification

`tests/spike/test_checker_v21.py` uses only the public solver-brief example packs. It covers accepted ARITHMETIC, COPY and AGGREGATE cases; missing or repeated operands; incorrect values, quotes, signs, periods, keys, fields and evidence types; and conflicting row/header identities. `build/spike/CHECKER_V21_Q2_TEST_LOG.txt` records 18 passing tests and a clean Ruff check. No paid call or held-out case was run.

This is session A. The Q1 case builder must be written in a fresh session B that has never seen checker code. Pai will commit Q2 changes separately.
