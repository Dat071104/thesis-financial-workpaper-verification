---
name: "d4-coordinator-verify"
description: "How the D4 controller (Sol, gpt-6.1-sol) splits a phase into gpt-6-luna worker tasks, picks reasoning effort, writes worker briefs, independently verifies each output, retries once and writes findings in the fixed review format. Use when you are the coordinator of a D4 phase, not when you are a worker."
---

# D4 coordinator: dispatch and verify

## Dispatch

1. Read the phase prompt and the skill `d4-workspace-rules`.
2. Split the work into tasks with **disjoint output folders**: one worker per folder.
3. Workers are always `gpt-6-luna`. Pick effort per task:

   | Task type | Effort |
   |---|---|
   | Hashing, listing, file inventories, copying tables | low / medium |
   | Rosters, deterministic scripts, price parsing, split draws | medium / high |
   | Reading and explaining code paths with file:line | high |
   | Literature collision audit, verifying claims against primary papers | xhigh / max |

4. Write a **worker brief** for each task. It contains only:
   - the task text;
   - input paths;
   - output folder;
   - the skills to load (always `d4-workspace-rules`, plus any task-specific skill);
   - hard caps;
   - the required output files.

   Never pass the full phase prompt, advisor discussion or plan rationale. Workers must not learn expected outcomes they are supposed to check.
5. Concurrency: at most what the prompt allows (default 4). No recursive spawning.

## Verify (before accepting any output)

Do the checks yourself, not by asking the same worker.

| Output type | Check |
|---|---|
| Literature | Re-open the primary source of every SAME-OBJECT, SAME-METHOD or KILL row, plus a random sample of others |
| Quotes | Find each quoted passage yourself |
| Hashes / tables | Recompute a random sample (≥ 5 rows) |
| Deterministic scripts (split, counts) | Re-run them and diff the output |
| Code answers | Open every cited file:line |
| Prices | Re-fetch at least 2 models |
| Rules | Check that there was no API call, no `.env` access, no write outside the allowed folders, and no rubric content printed |

- Record each check as PASS or FAIL in a table.
- FAIL → return the task to its worker **once**, with the exact defect. Fails again → mark it `UNVERIFIED`, report it, and do not patch it silently yourself.

## Findings format (fixed)

One line per finding:

`[ID] | BLOCKER/MAJOR/MINOR | file:section | issue | concrete fix | consequence if not fixed`

- **BLOCKER:** the next phase would be invalid without the fix.
- **MAJOR:** it changes a claim, a number or a gate input.
- **MINOR:** everything else.

End with a verdict: `PASS` / `PASS WITH ISSUES` / `FAIL`.

## Final reply discipline

- Keep it short (the prompt gives the word cap): zip path, sha256, verdict, blockers, then the items the prompt asks for.
- Then STOP. Never start the next phase on your own.
