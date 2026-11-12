# P-GEN-1 C2: solvability audit (frozen independent solver)

Solver: `src/d4s2/solver_displayed.py` at the frozen commit 2817d50, sha256 `dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86`; run unedited, no crash. Rules: `SOLVABILITY_RULES.md` as committed in 3d8f687, applied by `src/d4s2/audit.py`. The harness, not the solver, assigns the classes. Nothing is reclassified; the sub-counts are breakdowns only. UNMAPPED in the coordinator's wording is split here into `BUILDER_UNMAPPED` (no pack could be built, counted before any solver run) and `NO_FIT` (the solver found no fitting record).

## PRIMARY: original selection, `spike_out/packs/dev` (alone sets the label)

| Industry | Family | BUILDER_UNMAPPED | Packs built | SOLVED_MATCH | SOLVED_MISMATCH | of which value correct, citation set differs | AMBIGUOUS | NO_FIT | SOLVER_ERROR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 0 | 57 | 57 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC_DEGENERATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 120 | 237 | 237 | 0 | 0 | 0 | 0 | 0 |

AMBIGUOUS breakdown (diagnostic only): 0 of 0 have every non-gold candidate written as a number inside a text cell of a record that carries a declared operand (for example a support-reference note listing partial shipments); the classification is unchanged.

SOLVED_MATCH per family across both industries, ARITHMETIC_DEGENERATE excluded: AGGREGATE 117, COPY 60. Families with at least 30: 2 (AGGREGATE, COPY).

## SECONDARY: CR-06 selection, `spike_out/packs/dev_cr06` (what would move the label up)

| Industry | Family | BUILDER_UNMAPPED | Packs built | SOLVED_MATCH | SOLVED_MISMATCH | of which value correct, citation set differs | AMBIGUOUS | NO_FIT | SOLVER_ERROR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 0 | 60 | 47 | 0 | 0 | 13 | 0 | 0 |
| manufacturing | AGGREGATE | 0 | 57 | 57 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 0 | 48 | 48 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC_DEGENERATE | 0 | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC_DEGENERATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 0 | 357 | 344 | 0 | 0 | 13 | 0 | 0 |

AMBIGUOUS breakdown (diagnostic only): 13 of 13 have every non-gold candidate written as a number inside a text cell of a record that carries a declared operand (for example a support-reference note listing partial shipments); the classification is unchanged.

SOLVED_MATCH per family across both industries, ARITHMETIC_DEGENERATE excluded: AGGREGATE 117, ARITHMETIC 48, COPY 107. Families with at least 30: 3 (AGGREGATE, ARITHMETIC, COPY).

## SECONDARY-CONFIRM: CR-06 selection on the untouched CONFIRM pool, `spike_out/packs/confirm_cr06`

| Industry | Family | BUILDER_UNMAPPED | Packs built | SOLVED_MATCH | SOLVED_MISMATCH | of which value correct, citation set differs | AMBIGUOUS | NO_FIT | SOLVER_ERROR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 0 | 60 | 39 | 0 | 0 | 21 | 0 | 0 |
| manufacturing | AGGREGATE | 0 | 38 | 38 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC_DEGENERATE | 0 | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC_DEGENERATE | 0 | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 0 | 338 | 317 | 0 | 0 | 21 | 0 | 0 |

AMBIGUOUS breakdown (diagnostic only): 21 of 21 have every non-gold candidate written as a number inside a text cell of a record that carries a declared operand (for example a support-reference note listing partial shipments); the classification is unchanged.

SOLVED_MATCH per family across both industries, ARITHMETIC_DEGENERATE excluded: AGGREGATE 98, ARITHMETIC 50, COPY 99. Families with at least 30: 3 (AGGREGATE, ARITHMETIC, COPY).

## Provisional outcome label (prompt 37 section 5; README_PAI section 6)

- PRIMARY: 2 family(ies) with at least 30 SOLVED_MATCH cells, so the provisional label is **NARROW** (W1 passes, see the report; if the evidence fell between labels the lower one would be reported).
- SECONDARY (CR-06): 3 family(ies) would give **PASS**; it does not set the label.
- SECONDARY-CONFIRM (CR-06 on the untouched CONFIRM pool): 3 family(ies), PASS; confirmation only, and with 10 binders per industry the bar of 30 is checked against a pool of that size.

## Failure examples (PRIMARY first, then the secondary runs; at most two per industry and family)

### SOLVED_MISMATCH

- none in any run.

### AMBIGUOUS

- SECONDARY_CR06, manufacturing COPY, pack `PK-2e012f63`, key INV-60181: answer None, gold '1.84', cited ['r7'], required ['r7'], candidates ['1.21', '1.84']
- SECONDARY_CR06, manufacturing COPY, pack `PK-2e45cea4`, key INV-60185: answer None, gold '0.47', cited ['r2'], required ['r2'], candidates ['0.29', '0.47']

### NO_FIT

- none in any run.

### SOLVER_ERROR

- none in any run.

### BUILDER_UNMAPPED

- PRIMARY, manufacturing ARITHMETIC, cell Q318: `NO_OPERAND_RECORD` (DETAIL); the delivered binder has no record for this key in that document.
- PRIMARY, manufacturing ARITHMETIC, cell Q325: `NO_OPERAND_RECORD` (DETAIL); the delivered binder has no record for this key in that document.
- PRIMARY, manufacturing ARITHMETIC, cell Q325: `NO_OPERAND_RECORD` (DETAIL); the delivered binder has no record for this key in that document.
- PRIMARY, manufacturing ARITHMETIC, cell Q326: `NO_OPERAND_RECORD` (DETAIL); the delivered binder has no record for this key in that document.
- PRIMARY, manufacturing ARITHMETIC, cell Q327: `NO_OPERAND_RECORD` (DETAIL); the delivered binder has no record for this key in that document.
