# Prompt: build the C2 audit packet (Step 3, Q6)

**For:** a new Codex session on Dat's machine. It is used only for this task; Dat uses no other session for it.
**Repository:** `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2`.
**Written:** 22 Nov 2026, for Dat.

---

## 0. Read first, in full, before you do anything

1. `build/spike/DECISIONS_IN_FORCE.md`, the whole file, word for word. Its §0 rules bind you. Read Q6 in §6 closely.
2. `build/spike/C2_PLAN.md`, the whole file. This is your spec. Where it and this prompt differ, `C2_PLAN.md` wins, and `DECISIONS_IN_FORCE.md` wins over both.

Then `git pull` the branch. Do not summarize these files for yourself and then work from the summary. Run 1 of this spike was thrown away partly because a spec was summarized and requirements were lost.

## 1. The one rule that matters most: Dat must never see an answer

Dat is one of the two human labelers. Pai, the other labeler, will receive this packet. If either of them sees an answer, the audit is no longer blind and C2 is void, as the first audit set was (`C2_PLAN.md` §1).

So, for the whole session:
- **Never print, quote or summarize any of the following** for any item, in chat, in a terminal command's output, in a log or in a committed file:
  - a gold value or a solver answer;
  - a tag (`PRIMARY` / `CR06_ONLY`);
  - a record role or a true-record id;
  - which item belongs to which stratum, pack, seed or family.
- **Never run commands that show the contents of a file under `private/`:** no `cat`, `type`, `head`, `Get-Content`, `less`, and no `print()` of rows. Read those files only inside Python code that writes counts or hashes.
- Old answer files already sit in `private/` on this machine (for example `HUMAN_AUDIT_150_KEY.csv`, `PACK_GOLD_*.jsonl`). Do not open, list the contents of, copy or reuse any of them. They belong to other work.
- **Test output:** tests that touch the key must print pass or fail and counts only. A failing assertion must not echo a gold value. Write messages like `"item 17: packet contains a gold value string"`, never the value itself.
- **What you report to Dat:**
  - binders attempted, succeeded and failed (with the reason class);
  - eligible items per stratum;
  - items drawn per stratum;
  - file hashes;
  - test results.

  Nothing else about the content.
- You may open `ITEMS.html` to check its structure. The labelers will see it anyway.

## 2. What to build

All the details are in `C2_PLAN.md` §2–§8. In short:

### 2.1 Generation
- **Seeds:** 7,100,040–7,100,079 only. Initial pool: 7,100,040–7,100,049 for both industries, 20 binders. Generate with `src/d4s2/gen_keep.py` and the seed guard (`src/d4s2/seeds.py`), following the pattern in `src/d4s2/confirm_pool.py`.
- **Write to:** `spike_out/c2/` (binders) and `private/c2/` (anything with gold). Not to `spike_out/dev/`.
- **Before the first attempt:**
  - check that no seed in 7,100,040–7,100,079 appears in any `WORLD_MANIFEST_*.csv`, in `GENERATION_LOG.csv` or under `spike_out/`;
  - refuse to start if `spike_out/c2/` already exists.
- **Log every attempt** to `GENERATION_LOG.csv` (pool `C2`), flushed before the next attempt.
- **Stop and report to Dat (counts only) before generating any seed beyond 7,100,049**, if either:
  - a seed fails (CR-07), or
  - a stratum has fewer than 30 eligible items (top-up).

  The plan's wording on how a replacement seed and a top-up seed combine can be read more than one way. Dat will add a dated amendment to `C2_PLAN.md` first, and then you continue.

### 2.2 Packs and eligibility
- Use CR-06 selection and the existing pack builder, display check, degenerate tag and frozen solver **unchanged**:
  - `selection.select(..., scoped=True)`;
  - `packs.BinderContext` / `packs.build_one`;
  - `pack_checks.verify_pack`;
  - `src/d4s2/solver_displayed.py`, whose content sha256 must equal `dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86`.
- **Eligible items:** SOLVED_MATCH and not `ARITHMETIC_DEGENERATE`.
- **Five strata:** S1–S5 as in §2. Staffing ARITHMETIC is excluded.
- **Tag:** `PRIMARY` if the cell is also in the original selection (`scoped=False`), otherwise `CR06_ONLY`. The tag goes into the sealed key only.

### 2.3 Draw
- `SEED_C2 = 20261117`.
- In each stratum, rank by `sha256("SEED_C2|stratum|pack_id")` and take the first 30.
- Order the packet by `sha256("SEED_C2|order|pack_id")` and number the items 1–150.
- The draw reads only the item list and the hashes, never gold values or solver answers.

### 2.4 Packet
**Location:** source files are committed in `build/spike/c2_packet/`. The zip goes to `_handoff/C2_PACKET_<date>.zip`, which is gitignored, and its sha256 is committed.

**Contents:**
- **`ITEMS.html`:** task text and the eight records per item. Start from `human_audit.render_item`, but write a new module. No gold, solver answer, family, tag, seed, pack id, file path or record role. Record ids (`r1`–`r8`) are already in hash order in the pack builder; keep them as they are.
- **`GRADER.html`, C2 version:** an offline click-to-grade page. Base it on the T0 tool at `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\deliverables\team\grading_tool\GRADER.html`, which you only read and copy; do not edit anything in that repository. It exports exactly `LABELS_C2_SV<n>.csv` with the columns `item,status,answer,records_used,note`, and has **no `minutes` column**.
- **`CODEBOOK.md`:** what ANSWERED and UNSURE mean, the UNSURE note codes (`NOT_SHOWN`, `AMBIGUOUS`, `CONFLICT`, `PACKET_PROBLEM`, `OTHER`), and how to write an answer and the records used.
- **`LABELS_C2_TEMPLATE.csv`.**
- **`INSTRUCTIONS.md`:**
  - use `ITEMS.html` only;
  - no binder, FAB repo, `private/` or AI of any kind;
  - sittings of about 90 minutes at most;
  - work alone, with no discussion before the lock;
  - grading time goes in the hours log;
  - how to hand in the file.
- Write it all in plain English that a student can follow without help.

### 2.5 Sealed key
- `private/c2/C2_KEY.csv` with the columns: item, pack_id, stratum, tag, seed, key, gold value, solver answer, true record ids.
- Commit only `build/spike/C2_KEY.sha256`.

### 2.6 Scripts for after labeling
Write these now and test them only on synthetic data in `tmp_path`, never on the real key. Suggested entry point: `python -m d4s2.c2_audit {build,lock,reconcile,score}`.
- **`lock`:**
  - schema check (rejects a `minutes` column, a missing or duplicate item, or a bad status);
  - records the sha256, size and time of both label files;
  - computes agreement: raw agreement on status and on the answer, Cohen's κ, Gwet's AC1, PABAK;
  - writes `C2_LOCK_RECEIPT.json` and the disagreement worksheet;
  - refuses to lock twice.
- **`reconcile`:** reads the worksheet, where only `final_status`, `final_answer` and `reason` may be edited.
- **`score`:**
  - refuses to run before the reconciled file exists;
  - only then opens the sealed key;
  - applies the exact-decimal match of §6 and the ≥ 27/30 rule with a Clopper–Pearson 95% interval;
  - reports PRIMARY and CR06_ONLY separately;
  - writes `C2_REPORT.md` with aggregates only.

### 2.7 Old audit set
`rebuild_spike.py` must not build `HUMAN_AUDIT_150`. Check that this is already true (erratum E-1, item 4) and that `tests/spike/test_rebuild_no_old_audit.py` exists and passes. Leave `human_audit.py` unchanged.

## 3. Tests that must pass before you finish (`C2_PLAN.md` §8)

- No file under `private/` is tracked by git.
- No packet file contains:
  - a gold value string;
  - a pack id or a seed;
  - a family name or a tag;
  - a path under `private/`.

  Test against the sealed key inside the test, and print counts only on failure.
- Each stratum has exactly 30 items, or is marked `SHORT`.
- Building twice gives the same item list and the same `ITEMS.html` sha256.
- The template, GRADER export and `lock` accept a valid file and reject a file with a `minutes` column, a missing item or a bad status.
- Seed guard: the C2 build refuses any seed outside 7,100,040–7,100,079.
- The existing spike tests still pass, and `src/d4` is byte-identical to `199f7e6`.
- Save pytest logs as UTF-8 in `build/spike/` (for example `PYTEST_C2_PACKET.txt`).

## 4. Files you may and may not touch

- **Do not modify** the following (they are Pai's):
  - `src/d4/`;
  - `src/d4s2/checker_*`, `src/d4s2/case_*`, `src/d4s2/part_e_*`;
  - `src/d4s2/human_audit.py`, `src/d4s2/solver_displayed.py`;
  - `build/spike/PART_D_*`, `build/spike/CHECKER_*`, `build/spike/trial/`.
- **Add:**
  - `src/d4s2/c2_audit.py` (or similar) and `tests/spike/test_c2_packet.py`;
  - `build/spike/c2_packet/`;
  - `build/spike/WORLD_MANIFEST_C2.csv`;
  - `build/spike/C2_DRAW.json` (counts and the pack sha256 per drawn item, no answers);
  - `build/spike/C2_KEY.sha256`;
  - `build/spike/C2_PACKET.sha256`;
  - the `GENERATION_LOG.csv` rows.
- Do not edit `C2_PLAN.md`. Amendments are Dat's.
- Never read or print `.env` or any key.
- Never call a paid API. This task costs $0.

## 5. Git

- Make small commits, each with a clear message ending in a `Co-Authored-By:` line that names Codex (rule B1).
- Never force-push and never rewrite history.
- Pai is working on the same branch. Run `git pull` before each push. If there is a conflict, stop and tell Dat; do not resolve it in Pai's files.
- Push only when every test in §3 passes.

## 6. Finish

1. Append a gate R3 request to the end of `build/spike/GATES.md`, under a heading `## R3 request, <date>`, with the commit hash and the list of evidence paths.
   - Never write any line that begins with the words used for a gate pass. The pilot runner treats such a line as permission to spend money.
2. Report to Dat:
   - binders attempted, succeeded and failed;
   - eligible items and drawn items per stratum;
   - any `SHORT` stratum;
   - hashes of `ITEMS.html`, the zip and the key;
   - test counts;
   - the commit hash.

   Counts and hashes only.
3. Do **not** send the zip to anyone. Dat sends it after gate R3 passes.
