# Part D run 2 handwritten cases

Twenty reserved slots use `case_01.json` through `case_20.json`, one UTF-8 JSON object per case. The slots are for human-authored diagnostics. Record the author, date, and evidence for the expected decision before executing a checker. Keep these cases out of the generated tables and do not use a held-out pack to write one.

| Field | Format |
| --- | --- |
| `case_id`, `case_type`, `author`, `date`, `rationale` | Unique ID `handwritten:01` through `handwritten:20`, descriptive case type, author, ISO date and expected-decision rationale |
| `selection`, `industry`, `family` | `original` or `cr06`, `manufacturing` or `staffing_services`, and `COPY`, `AGGREGATE` or `ARITHMETIC` |
| `task_text`, `key`, `period` | Use a task template in `../SOLVER_BRIEF.md`, the claim's invoice or SKU, and its stated fiscal-year period |
| `records` | Evidence rows in the public pack shape, with `record_id`, `document`, `sheet` and `fields` containing `label`, `value` and `kind`. Optional `title_key` and `header_fields` exercise title and structured header context. |
| `requested_field`, `expected_field` | Label requested by the individual claim, and the checker-facing label. For a computed AGGREGATE claim, the latter names the source operand column. |
| `evidence_type`, `claim_value`, `truth` | `VALUE` or `COMPUTED`, exact decimal string and Boolean expected support |
| `citations`, `expression`, `account_label` | Ordered objects with `record_id`, `field` and `quote`. Expression is empty for VALUE, `SUM(o0,o1,...)` for AGGREGATE or `o0 - o1 + o2 - o3 + o4` for ARITHMETIC in fixed operand order. Optional `account_label` records the claim's expected account label. |

Use public or invented displayed evidence and cite it in the rationale. Do not put retained worlds, private gold, credentials or C2 material in this folder.
