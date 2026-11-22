# C2 plan: re-drawn 150-item human solvability audit (Step 3, Q6)

**Written:** 17 Nov 2026, by Claude (plan owner) for Dat, **before** any C2 binder, pack or packet exists.
**Governs:** decision C2 and checklist item Q6 of [`DECISIONS_IN_FORCE.md`](DECISIONS_IN_FORCE.md). Where they differ, `DECISIONS_IN_FORCE.md` wins.
**Fixed once committed.** Any later change is a dated amendment at the end of this file, made before the packet is built (gate R3), and recorded in `DEVIATIONS.md`.

## 1. Why C2 exists

The Phase C solver says a pack is SOLVED_MATCH when a separate program can derive the gold value from the eight displayed records. C2 checks the same claim with people: **can a human, given only the task text and the pack, derive the exact answer?**

The first audit set (`spike_out/HUMAN_AUDIT_150`, built by `src/d4s2/human_audit.py`) is **void and is never released**. Its answers are readable in the branch history (commits `c69090e`, `e8f5f1a`; D-27, to be recorded as D-32), so a blind audit on it is impossible. C2 draws a new sample from binders that have never been generated.

## 2. Population

- **Selection rule: CR-06** (fiscal-year scope), primary under decision A2. The Part B formulas, the K = 8 pack builder (C1), the display check (CR-03), the degenerate-ARITHMETIC tag (CR-04) and the frozen displayed-pack solver (`src/d4s2/solver_displayed.py`) are used **unchanged**.
- **Eligible items:** cells whose pack is SOLVED_MATCH and not tagged `ARITHMETIC_DEGENERATE`.
- **Five strata, 30 items each (150 in total):**

| Stratum | Industry | Family |
|---|---|---|
| S1 | manufacturing | COPY |
| S2 | manufacturing | AGGREGATE |
| S3 | manufacturing | ARITHMETIC |
| S4 | staffing_services | COPY |
| S5 | staffing_services | AGGREGATE |

  Staffing ARITHMETIC is excluded: every in-scope cell is degenerate (CONFIRM pool, 0 of 3,465).
- **Tags (sealed key only):** `PRIMARY` if the same cell is also in the original Part B selection; `CR06_ONLY` otherwise. Tags never appear in the packet.

## 3. Seeds

**Seeds already generated in the DEV range** (manifests, `GENERATION_LOG.csv` and tag `spike-p-gen-1-run1`, checked 17 Nov): 7,100,000–7,100,003; 7,100,010–7,100,030; 7,100,100–7,100,102. 7,100,199 is referenced in code only.

**Reserved for C2: 7,100,040–7,100,079.** No other Step 3 work may generate a seed in this block. It is added to the seed table in `DECISIONS_IN_FORCE.md` §4.

- **Initial pool:** seeds 7,100,040–7,100,049, for both industries (20 binders), generated with `src/d4s2/gen_keep.py` under the seed guard.
- **Generation failures (CR-07):** a failed seed is logged with its reason in `GENERATION_LOG.csv` (pool `C2`) and replaced by the next unused seed in the block. It is never retried with other settings.
- **Top-up rule (fixed now):** if a stratum has fewer than 30 eligible items after the initial pool, generate the next seed of the block for **both** industries (the same seed number for each), one seed at a time, and recount. Stop as soon as every stratum has ≥ 30. If the block runs out first, that stratum is reported with the items it has and marked `SHORT` in `C2_REPORT.md`. The block is never extended without an amendment.
- **Expected yield:** the CONFIRM pool (10 binders per industry) kept 38–60 CR-06 cells per stratum. Manufacturing AGGREGATE is the thinnest (mean 7.3 eligible per binder, minimum 1), so a top-up there is possible.

## 4. Sampling (fixed now)

- `SEED_C2 = 20261117`.
- Within each stratum, rank the eligible items by `sha256("SEED_C2|stratum|pack_id")` and take the first 30.
- The order of the 150 items in the packet is by `sha256("SEED_C2|order|pack_id")`. Items are numbered 1–150 in that order. Neither the item number nor anything else in the packet reveals the stratum, tag, seed or pack id.
- The draw uses only the item list and the hashes, never the gold values or the solver answers.

## 5. What the labelers see and record

**Packet** (one zip, built on Dat's machine, the same for both labelers):
- `ITEMS.html`: for each item, the task text and the eight records (document, sheet, field labels and values). It contains no gold, solver answer, family name, tag, seed, pack id, file path or record role.
- `GRADER.html` (C2 version), `CODEBOOK.md`, `LABELS_C2_TEMPLATE.csv`, `INSTRUCTIONS.md`.
- **No `minutes` column** anywhere (Dat, 16 Nov). Time goes in `HOURS_LOG.md` only.

**Label file** `LABELS_C2_SV<n>.csv`, one row per item:

| Column | Content |
|---|---|
| `item` | 1–150 |
| `status` | `ANSWERED` or `UNSURE` |
| `answer` | the derived figure, as shown in the records (empty if UNSURE) |
| `records_used` | record ids used, space-separated (empty if UNSURE) |
| `note` | free text; on UNSURE it starts with a code |

**Note codes on UNSURE** (as in T0-R35 §3.5): `NOT_SHOWN` (a needed record is not in the pack), `AMBIGUOUS` (the task fits more than one figure), `CONFLICT` (the records contradict each other), `PACKET_PROBLEM` (broken or unreadable item), `OTHER`.

**Rules for labelers:** `ITEMS.html` only. No binder, no FAB repository, no file in `private/`, no AI of any kind. Sittings of at most about 90 minutes. Each labeler works alone and does not discuss any item before the lock.

## 6. Scoring (fixed now, before any label exists)

- **Answer match:** a reconciled answer matches when it equals the sealed gold value as an exact decimal, after removing currency symbols, thousands separators and surrounding spaces. A count must match as an integer. There is no tolerance.
- **An item is CONFIRMED** if its reconciled status is `ANSWERED` and its reconciled answer matches the gold value. `UNSURE`, `UNRESOLVED` or a non-matching answer means **not confirmed**.
- **Stratum rule:** a stratum **passes** if **≥ 27 of its 30 items are CONFIRMED** (one-sided 95% lower bound on 27/30 ≈ 0.76; reported with every result).
- **Reported for each stratum:** confirmed / 30, pass or fail, the Clopper–Pearson 95% interval, and the counts of UNSURE by code and of wrong answers.
- **Split:** the same table is reported separately for `PRIMARY` and `CR06_ONLY` items (descriptive; the pass rule applies to the full stratum).
- **Records used** are compared with the sealed true-record ids, as a descriptive table only. They never change CONFIRMED.
- **Agreement before reconciliation** (from the locked independent files): raw agreement on status, and on the answer among items both answered; Cohen's κ on status; Gwet's AC1 and PABAK as robustness measures. Descriptive only.
- **What a failing stratum means:** it is reported as a failure of the "pack is sufficient for a human" claim for that family and industry. Whether that stratum may still enter Study 2 is decided at gate R4 and in PREREG-G, not by the C2 scripts.

## 7. Two-wave hand-in and reconciliation (as T0-R35)

1. **Wave a, independent:** each labeler hands in `LABELS_C2_SV<n>.csv`. The C2 lock script checks the schema, records sha256, size and time of both files, computes the agreement in §6, writes `C2_LOCK_RECEIPT.json` and the disagreement worksheet. A lock is never redone.
2. **Wave b, reconciled:** only rows where the two labels differ (status, or answer value) are discussed, through the worksheet, with `ITEMS.html` open. Speaking first alternates, starting with SV2. A change needs a specific displayed record. Without one, the result is `UNRESOLVED`. Both `UNSURE` stays `UNRESOLVED`. Only `final_status`, `final_answer` and `reason` may be edited.
3. **Scoring:** only after the reconciled file is written does the scorer open the sealed key. It writes `C2_REPORT.md` with aggregates only.
4. **Claude never labels.** Dat sends Claude the locked label files and the reconciled file for checking.

## 8. Building the packet: who and how

- **Who:** a separate AI agent session on Dat's machine (Codex), started from a prompt written by Claude. This is not the session Dat talks to for anything else.
- **Isolation:** the session must not print, summarize or quote any gold value, solver answer, tag or record role, for any item. Its output to Dat is counts only: binders generated, failures, eligible items per stratum, items drawn per stratum, hashes. Dat never opens `private/`.
- **Sealed key:** `private/C2_KEY.csv` (item, pack_id, stratum, tag, seed, key, gold value, solver answer, true record ids). Its sha256 is committed in `build/spike/C2_KEY.sha256`. The file itself is never committed.
- **Tests (must pass before gate R3):**
  - no file under `private/` is tracked by git;
  - `ITEMS.html` and every packet file contain no gold value string, pack id, seed, family name, tag or path from `private/`;
  - each stratum has exactly 30 items, or is marked `SHORT`;
  - the draw is reproducible: building twice gives the same item list and the same `ITEMS.html` sha256;
  - the label template, GRADER and lock script accept a valid file and reject a file with a `minutes` column, a missing item or a bad status.
- **Code changes:**
  - a new module for C2 (for example `src/d4s2/c2_audit.py`). `human_audit.py` is kept unchanged for history.
  - `rebuild_spike.py` no longer builds the old `HUMAN_AUDIT_150` set. This file is restored from the run-1 tag in Pai's P-0, so this change comes after that restore commit.
- **Committed outputs:** `C2_PLAN.md` (this file), `WORLD_MANIFEST_C2.csv`, `GENERATION_LOG.csv` rows, `C2_DRAW.json` (counts and the sha256 of each drawn pack, no answers), `C2_KEY.sha256`, the packet zip's sha256, test logs (UTF-8).

## 9. Gate R3 (Claude checks before the packet is sent to Pai)

- This plan was committed before the first C2 seed was generated (commit order).
- Seeds are inside 7,100,040–7,100,079, failures are logged, and any top-up followed §3.
- Five strata with 30 items each, or `SHORT` explained.
- The packet contains no answer (tests above, plus a spot check of `ITEMS.html` structure, not its values).
- The key is sealed: not tracked, sha256 committed.
- No `minutes` column; the tools were tested.

## 10. Timeline

| When | What |
|---|---|
| 17–18 Nov | This plan committed and pushed; packet-builder prompt written |
| after Pai's P-0 restore commit | Packet built (separate session), tests pass |
| ~20–22 Nov | Gate R3 → zip sent to Pai |
| 24 Nov–6 Dec | Independent labeling (about 3–4 h each), lock, reconciliation (about 1 h), scoring, `C2_REPORT.md` |

## Amendments

**A-1 · 22 Nov 2026 · Packet leak test (§8) (decided by Dat, at gate R3, before any label exists).**
- §8 asks for a test that "no packet file contains a gold value string". That cannot hold:
  - for COPY, the answer is a figure displayed in a record by design;
  - other displayed figures can equal a gold value by chance.
- The test is replaced by three checks, which together are stricter:
  1. `ITEMS.html` equals the renderer output from the frozen packs;
  2. no key metadata (pack id, seed, family, tag, role, run id, path) appears in any packet file;
  3. no gold value appears in any task text.
- Later human packets (38b, the auditor packets, Study 3) use the same three checks.

**A-2 · 22 Nov 2026 · The tag follows the family (§2, §6) (decided by Dat, at gate R3, before any label exists).**
- In the built draw, S2 and S5 (AGGREGATE) are all `PRIMARY`, and S1, S3 and S4 (COPY, ARITHMETIC) are all `CR06_ONLY`.
- This is a property of the rules, not a bug:
  - for AGGREGATE, CR-06 scope is decided per register, so an in-scope register gives the same cells under both rules;
  - for COPY, the original rule's first six cells fall outside the audited year;
  - ARITHMETIC and staffing COPY exist only under CR-06.
- Consequences:
  - The PRIMARY/CR06_ONLY split in §6 equals the family split. `C2_REPORT.md` still prints it, labelled "same as the family split (A-2)", and draws no conclusion from it.
  - Erratum E-3 (`DECISIONS_IN_FORCE.md` §9) retires the A1 fallback, so no stratum is added for original-rule COPY cells.
  - Strata, draw, pass rule and packet are unchanged.
