# Solver brief

You write a solver that reads one evidence pack and its task text and returns an answer. The solver must be deterministic code (no model call, no network, no randomness). It sees **only** the pack file: nothing else in the repository, no spreadsheet, no other pack. Write it as `src/d4s2/solver_displayed.py` with a command line that reads a directory of pack files and writes one answer file.

## What a pack file is

A pack is one JSON file. Its fields are exactly these:

```json
{
  "pack_id": "PK-1a2b3c4d",
  "task_text": "In the register \"...\" (...), the ... is not shown. ... Using only the records provided, ...",
  "records": [
    {
      "record_id": "r1",
      "document": "name of the delivered document the record comes from",
      "sheet": "name of its worksheet",
      "fields": [
        {"label": "column label as displayed", "value": "displayed value", "kind": "text"},
        {"label": "Billable Hours", "value": "32.25", "kind": "number"}
      ]
    }
  ]
}
```

- A pack holds eight records, `r1` to `r8`, in a fixed but arbitrary order. A record is one displayed row of a delivered document, showing the columns listed in `fields`.
- Records can come from different documents and can refer to different invoices or inventory items; some of them may not relate to the task.
- `kind` is `text`, `number`, `date` or `empty`. A number is a decimal string with a dot and no thousands separator (`"1200.5"`). A date is ISO (`"2025-12-31"`). Text is as displayed.
- Labels are the column labels of the delivered documents. The same quantity can carry different labels in different documents.

## The task text

The task text states which figure is missing, identifies the invoice or item by the identifiers shown in it, and says what to report or compute. It is one of six fixed templates; the words in braces are filled with identifiers of the requested item.

1. `In the register "{register}" ({period}), the Quantity on invoice {invoice} is not shown. The invoice is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, report the quantity on this invoice, as a number in the unit of measure used in the records.`
2. `In the register "{register}" ({period}), the invoice Total for invoice {invoice} is not shown. The invoice is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the invoice Total in US dollars as gross amount minus discounts plus freight minus rebates plus tax.`
3. `In the register "{register}" ({period}), the Gross inventory for SKU {sku} is not shown. Using only the records provided, compute the gross inventory cost in US dollars for this SKU as the sum of the total cost of all of its inventory lots.`
4. `In the register "{register}" ({period}), the Bill rate on invoice {invoice} is not shown. The invoice is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, report the bill rate applied to this invoice, in US dollars per hour.`
5. `In the register "{register}" ({period}), the Hours on invoice {invoice} are not shown. The invoice is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the total hours billed on this invoice as the sum of the billable hours of all approved time records for it.`
6. `In the register "{register}" ({period}), the invoice Total for invoice {invoice} is not shown. The invoice is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the invoice Total in US dollars as gross amount minus discounts plus freight minus rebates plus tax.`

## What the solver returns

One JSON object per pack:

```json
{
  "pack_id": "PK-1a2b3c4d",
  "status": "ANSWER",
  "answer": "140.5",
  "cited_records": ["r1", "r5"],
  "candidates": []
}
```

- `status` is one of `ANSWER`, `AMBIGUOUS`, `NO_FIT`.
- `answer` is a decimal string (dot, no currency symbol, no thousands separator) when `status` is `ANSWER`, otherwise `null`.
- `cited_records` lists the `record_id` of every record whose figures or identifiers the answer relies on. Cite all of them and nothing else.
- `candidates` lists the different decimal answers when `status` is `AMBIGUOUS`, otherwise it is empty.
- Numbers are compared exactly. There is no tolerance and no rounding of the answer.

## The four classes a result falls into

The audit that scores the solver puts every pack into exactly one class. The solver does not compute the class.

| Class | Meaning |
|---|---|
| match | The solver reports `ANSWER`, its answer equals the reference answer for the task, and the records it cites are the records that support that answer: every record it needed and no record that does not belong to the requested item. |
| mismatch | The solver reports `ANSWER` but the answer differs from the reference answer, or the answer equals the reference answer while the cited records are not the supporting ones (the right number for the wrong reason). |
| ambiguous | The solver reports `AMBIGUOUS`: two or more different answers are each supported by records in the pack, so the task has no single answer. |
| no fitting record | The solver reports `NO_FIT`: no record in the pack fits the task. |

Only `match` counts as solved. A solver that guesses, rounds, or answers when the records do not support one answer will be scored `mismatch`.

## Examples

Twelve example packs, four for each of the three kinds of task (a value to report, a sum to compute, a formula to compute), are in `build/spike/solver_brief_examples/`:
`copy_1.json` to `copy_4.json`, `aggregate_1.json` to `aggregate_4.json`, `arithmetic_1.json` to `arithmetic_4.json`.
They are packs only: they come from binders that are not part of the evaluation and no reference answers are given.
