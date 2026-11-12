# P-GEN-1 solvability audit: exclusion rules (fixed before any solver exists)

Written and committed in Phase C1, **before** any pack was built on all 20 DEV binders and before any solver code exists. The rules decide which cells stay. They are not changed after the first solver run; any later change is a deviation recorded in `DEVIATIONS.md` with the reason, and the run before the change is kept.

## 1. Two stages, two kinds of exclusion

**Stage 1, builder side (no solver involved).** Starts from Part B's kept cells (first six eligible per family per binder; the selection is not widened and no excluded cell is replaced).

| Code | Meaning | Counts toward the family bar |
|---|---|---|
| `BUILDER_UNMAPPED` | The cell cannot be given a pack whose operands are displayed records (see 2). Counted, with a reason code, never dropped silently. | No |
| `ARITHMETIC_DEGENERATE` (tag, not an exclusion) | ARITHMETIC cell whose non-gross components (discount, freight, rebate, tax) are all zero in the world. A pack is still built. | No (reported on a separate line; not used for the outcome label) |

`BUILDER_UNMAPPED` reason codes: `NO_OPERAND_RECORD` (no delivered record found by the key), `OPERAND_VALUE_MISMATCH` (a record is found but its displayed value differs from the world operand value under the numeric rule), `OPERAND_COUNT_MISMATCH` (AGGREGATE: the number of displayed records for the key differs from the number of world operands), `TARGET_ROW_UNREADABLE` (the target row cannot be read back from the delivered file).

**Stage 2, solver side.** A separate solver sees only a pack payload and its task text. Each built pack is put into exactly one class:

| Class | Definition |
|---|---|
| `match` | The solver reports status `ANSWER`, its answer equals the gold value under the numeric rule, and the records it cites include every record that carries a declared operand and none of the distractor records. |
| `mismatch` | The solver reports `ANSWER` but the answer differs from the gold value, or the answer equals the gold value while the cited records do not satisfy the `match` citation condition (right number, wrong evidence). |
| `ambiguous` | The solver reports `AMBIGUOUS`: two or more different candidate answers are supported by different fitting records. |
| `no fitting record` | The solver reports `NO_FIT`: no record in the pack fits the task. |

Only `match` cells stay in the kept set. Cells in the other three classes are excluded and counted, with examples, in `SOLVABILITY.md`. A solver crash or timeout may be retried; a returned answer is never re-run, edited, or reclassified by hand, and the solver is frozen (file hash recorded) before it is run on DEV.

## 2. The numeric rule (used for the display check and for scoring)

- Values are compared as exact `Decimal` numbers: `Decimal(str(displayed))` against the world value. There is no tolerance. `72.5` and `72.50` are equal.
- **Displayed rounding.** The delivered manufacturing invoice register shows Price rounded to cents while the world unit price has many more decimals. A displayed value with fewer decimal places than the world value counts as displaying it only if it equals the world value rounded half-up to the displayed number of decimal places; such cells are counted separately as `displayed_rounded`. No manufacturing template uses Price as an operand (manufacturing COPY copies Quantity), so this clause is expected to apply to zero cells; the count is reported to prove it.
- A zero operand counts as displayed only if the delivered record has a column for it showing zero (or blank). If no delivered record has a column for the component, the component is "not displayed". This matters only for ARITHMETIC cells in the degenerate case (all four non-gross components zero), which carry the `ARITHMETIC_DEGENERATE` tag and are outside the family bar.

## 3. Operand display check (CR-03)

A declared operand counts as displayed only if a delivered-file record found by its key shows the world operand value under the numeric rule. The key is the invoice number or the SKU. World joins on the private side may locate the record; the value is always read from the delivered workbook cell and compared with the world value.

| Industry | Family | Target (masked) | Declared operands and where they are displayed |
|---|---|---|---|
| manufacturing | COPY | invoice-register Quantity | the shipment, delivery or acceptance evidence row whose Invoice link equals the invoice number: its Quantity equals the world line quantity |
| manufacturing | AGGREGATE | rollforward Gross inventory for a SKU | every detailed-inventory-listing row of the SKU (2 to 6): the multiset of their Total cells equals the multiset of the world lot extended costs, and the row count equals the world lot count |
| manufacturing | ARITHMETIC | invoice-register Total | target-row cells Discounts, Freight, Taxes (displayed on the target row), plus Gross and Rebate from the complete-annual-revenue-detail row of the same invoice; each equals its world component |
| staffing | COPY | invoice-register Bill rate | the first approved-assignment-time row of the invoice (in sheet order): its Bill Rate equals the world line unit price |
| staffing | AGGREGATE | invoice-register Hours | every approved-assignment-time row of the invoice (2 to 6): the multiset of their Billable Hours equals the multiset of the world time-entry billable hours, and the row count equals the world count |
| staffing | ARITHMETIC | invoice-register Total | the complete-annual-revenue-detail row of the invoice: its gross-and-net amount equals the world gross; the other components are not displayed anywhere (tag `ARITHMETIC_DEGENERATE`) |

## 4. What a pack shows (CR-01, CR-02)

- The task text names the target by its identifier cells only (invoice or SKU number, customer, date, description, period) and never contains a number from the target row.
- The target row is not a pack record for COPY and AGGREGATE. For ARITHMETIC it is a record that shows its identifier cells and its declared operand cells; Total, Quantity or Hours, and Price or Bill rate are masked.
- A record that shares the target's key shows only identifier cells and its declared operand cells; all other columns are omitted. Distractor records use the same column set as the true record of the same document, so the column set does not reveal which records are true.
- Distractors never share the target's key; they are the lexically closest other rows of the same document (token overlap of identifier text; fixed tie-break seed). Record order is shuffled with the same seed.
- Shortcut rate (CR-02, a finding, not a repair): the share of kept cells for which some other delivered record with the same key shows the gold value exactly in a numeric cell. Reported per family and industry, excluding the target row and excluding the declared operand records, and separately including them.

## 5. Family bar and outcome label

Families count toward the PASS bar (at least 30 kept cells) only with cells that are not `BUILDER_UNMAPPED`, not `ARITHMETIC_DEGENERATE`, and in the `match` class. If a result falls between labels, the lower label is reported.
