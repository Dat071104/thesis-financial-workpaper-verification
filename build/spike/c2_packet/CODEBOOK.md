# C2 codebook

For each item, use only `ITEMS.html` and record the result in the grading page.

## Status

- `ANSWERED`: you can derive one exact answer from the displayed records. Enter the figure as it appears or computes from those records, and select every record you used.
- `UNSURE`: the displayed records do not let you give one exact answer. Leave the answer and records used blank, choose one reason code, and add a short note if it helps.

## UNSURE reason codes

- `NOT_SHOWN`: a needed record or figure is missing.
- `AMBIGUOUS`: more than one figure fits the task.
- `CONFLICT`: displayed records contradict one another.
- `PACKET_PROBLEM`: an item is unreadable or broken.
- `OTHER`: another reason.

The note must begin with the selected code, followed by a colon if you add an explanation. Example: `NOT_SHOWN: no time record is displayed`.

## Answers and records

- Enter a number, not a sentence. Keep enough decimal places to show the exact figure supported by the records.
- Select the record IDs you relied on. IDs appear in each record caption as `r1` through `r8`.
- Do not guess or use outside information. If you cannot derive one exact answer, choose `UNSURE`.
- The grader exports exactly these columns: `item,status,answer,records_used,note`.
