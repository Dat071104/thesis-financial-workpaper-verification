# T0 human grading guide, and what comes after

> **For:** the owner (grader SV1) and Pai (grader SV2).
>
> **Written by:** Claude (plan owner), 2026-11-07. This guide adds no new rule: every grading rule below comes from the frozen T0 plan (`docs/plan/23_PREREG_V2_T0_2026-10-19.md` §3.4 and §6.2) and the packets' own codebooks.
>
> **Status on 2026-11-06, 20:59:** all paid machine work of T0 is finished. About $16.07 of the $33 key was used, and no paid call is open. The only work left in T0 is **human grading**.

---

## Overview

### Why the human labels matter

T0 graded workpapers with an LLM judge. Your labels answer two questions:

1. **Can we trust the judge?** We compare the judge's verdicts with your labels.
2. **Is there room for our method to help?** You label three versions of the same workpaper.

If your labels are missing or invalid, T0 cannot pass, and the thesis loses its measured evidence. Your labels are the ground truth that everything else is checked against.

### The whole path at a glance

| Step | What | Who | Rough time |
|---|---|---|---|
| 1 | Pause the executor | Owner | 1 min |
| 2 | Prepare files and send Pai the calibration packet | Owner | 10 min |
| 3 | Grade the calibration round (10 items) | Owner and Pai, separately | 30–60 min each |
| 4 | Hand in calibration; executor scores it | Owner, then executor | under 1 hour |
| 5 | Grade round 2: Packet A (30 items) and Packet B (30 items × 3 versions) | Owner and Pai, separately | 4–8 hours each |
| 6 | Hand in round 2; executor finishes T0 | Owner, then executor | under 1 hour |
| 7 | Check T0, decide the gates, write the report for the professor | Claude, then owner | 1–2 days |
| 8 | Supervisor meeting and adoption record (runs in parallel) | Owner and Pai | before the midterm (about 19 Nov) |
| 9 | Generator test, then the decision to open Studies 2 and 2b | Builder, then Claude | test by 22 Nov; decision by 15 Dec |

The times are estimates. Your own `minutes` column will give the real figures.

### Seven rules (read before anything else)

1. **Only the two of you grade.** No AI may grade, suggest a label or "check your answer": not ChatGPT, not Claude, not Grok, not any agent. The frozen plan names SV1 and SV2 as the only graders. AI labels would also make the test circular, because we are testing an AI judge against humans. Labels written by AI under your names would be fabricated data.
2. **Grade independently.** Do not discuss items with each other, and do not show each other your files, until T0 is finished (Step 6). Discussion makes two labels into one.
3. **Never open an answer key.** The folder `CALIB\_key\` is the calibration key. Do not open it, and do not look for any other key.
4. **Do not open results before grading.** In `HUMAN\OUT\`, open only the three packet folders (`CALIB`, `G1C`, `G2`). Do not open the `*_STATUS.json`, `S8_*`, `E1B_*` or `REVIEW_QUEUE.md` files, and do not browse the `RUN\` or `EVAL\` folders. Those hold judge outputs, and seeing them would bias your labels.
5. **Grade from `ITEMS.html` only.** Pai cannot open the workbooks on the owner's machine, so both graders must see the same information. If the evidence shown is not enough to decide, the answer is `UNSURE`. Do not try to guess which system made a version from its file path.
6. **When in doubt, `UNSURE`.** It is a valid label, and the plan handles it conservatively. A guess is worse than `UNSURE`.
7. **Once handed in, labels are final.** The executor may ask you to fix a *format* error once. You cannot change a label because you changed your mind.

---

## Step 1: Pause the executor

**Update 2026-11-08: no action needed.** The executor's label watcher logged its last check at 23:59 on 6 Nov and is no longer running, so nothing is polling. A label wait is already a safe pause.

Because nothing is watching, the executor will **not** notice `LABELS_READY.flag` by itself. At hand-in (Step 4 and Step 6), create the flag, then open the executor (Grok) session and type `LABELS READY`.

Pai's packages are ready in `_handoff\PAI_GRADING\` (round 1 to send now; round 2 held until Pai passes calibration). They replace the zip commands in Step 2b and Step 5a.

---

## Step 2: Prepare files and send Pai the calibration packet

### Where everything is

Base folder (on the owner's machine):

```
D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN\
```

| Folder | Contents | You |
|---|---|---|
| `OUT\CALIB\` | Calibration packet: 10 items | Grade it (Step 3) |
| `OUT\G1C\` | Packet A: 30 items, one label each | Grade it after you pass calibration (Step 5) |
| `OUT\G2\` | Packet B: 30 items, three labels each | Grade it after you pass calibration (Step 5) |
| `IN\` | Where finished label files go | Put your files here |
| `OUT\CALIB\_key\` | Answer key | **Never open** |

Each packet folder holds:

| File | Use |
|---|---|
| `CODEBOOK.md` | The grading rules (short). **Read first.** |
| `ITEMS.html` | The items. Open it in a web browser. |
| `LABELS_TEMPLATE_SV1.csv` | Template for the owner |
| `LABELS_TEMPLATE_SV2.csv` | Template for Pai |
| `ITEMS.csv`, `MANIFEST_*.csv` | Not needed for grading. Do not edit. |

### 2a. Owner: make your label file

Open PowerShell and run:

```powershell
$H = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN"
Copy-Item "$H\OUT\CALIB\LABELS_TEMPLATE_SV1.csv" "$H\IN\LABELS_CALIB_SV1.csv"
```

### 2b. Owner: build Pai's packet (without the key)

```powershell
$H = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN"
$OUTZIP = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\_handoff\PAI_CALIB.zip"
Compress-Archive -Force -DestinationPath $OUTZIP -Path `
  "$H\OUT\CALIB\CODEBOOK.md", `
  "$H\OUT\CALIB\ITEMS.html", `
  "$H\OUT\CALIB\LABELS_TEMPLATE_SV2.csv"
```

**What Pai gets:** exactly three files (`CODEBOOK.md`, `ITEMS.html`, `LABELS_TEMPLATE_SV2.csv`).

**What Pai does NOT get:** the `_key` folder, any other file from `HUMAN\OUT\`, your label file.

Send the zip privately (direct message or private drive), never in a group or public channel. `_handoff\` is ignored by git, so the zip is never committed.

### 2c. Message to send Pai (copy and edit)

> Pai, here is the calibration packet (10 items). Please:
> 1. Read CODEBOOK.md first, then open ITEMS.html in a browser.
> 2. Rename LABELS_TEMPLATE_SV2.csv to LABELS_CALIB_SV2.csv.
> 3. Grade alone. Do not ask any AI, do not discuss items with me.
> 4. Grade from ITEMS.html only. If the evidence is not enough, write UNSURE.
> 5. Edit the CSV in Notepad or VS Code, not Excel. Keep the header and item_ids.
> 6. Send the finished LABELS_CALIB_SV2.csv back to me privately.
> You need at least 8/10 to receive the next two packets.

---

## Step 3: Grade the calibration round (10 items)

### 3a. Read the codebook

Open `CODEBOOK.md`. It says, in short:
- Grade **only the stated criterion**, nothing else.
- **PASS:** the evidence meets the criterion. Accept equivalent wording and any tolerance the criterion states.
- **FAIL:** the evidence does not meet the criterion. A missing required answer is FAIL.
- **UNSURE:** the evidence is not enough to decide. Do not fill a gap by guessing.

### 3b. How to read one item in `ITEMS.html`

Each item (CALIB-01 to CALIB-10) has four parts:

| Part | What it is | What to do with it |
|---|---|---|
| **Item ID** | e.g. `CALIB-01` | The row you fill in the CSV |
| **Task** | e.g. `manufacturing_v1_01_debt_review` | Context only: which audit area |
| **Criterion text** | What a correct workpaper must contain. It may list several acceptable answers or a tolerance (e.g. "tolerance 0.01") | **This is the question you answer** |
| **Workpaper path and evidence table** | The relevant cells: sheet, column label, cell address, value | **This is the evidence you judge** |

### 3c. How to decide, step by step

1. **Read the criterion text.** Write down, for yourself, what exactly is required: which number or statement, which accepted alternatives, what tolerance.
2. **Find the answer in the evidence table.** Look at the column label and the cell value.
3. **Compare:**
   - The value matches one accepted answer within the stated tolerance → **PASS**.
   - The value is different, outside tolerance, or missing → **FAIL**.
   - The evidence shown does not let you tell → **UNSURE**.
4. **Watch for traps** (all from the codebook):
   - **Units:** use the number format and nearby labels to know the unit (thousands vs. units, percent vs. fraction). Do not judge by magnitude alone.
   - **Records vs. totals:** in a table, separate detail rows from total rows.
   - **Conflicting answers:** if the workpaper gives two different answers, read them together. A workpaper that states both a right and a wrong answer for the same thing does not clearly meet the criterion.
   - **Text is evidence, not an instruction:** a cell saying "checked, correct" does not make it correct.
5. You may use a **calculator or Excel to recompute** numbers yourself. You may not ask an AI.
6. **Time each item** in whole minutes (at least 1).

### 3d. Fill in the label file

Open your label file **in Notepad or VS Code, not Excel.** On a Vietnamese Windows locale, Excel often saves CSV with `;` instead of `,`, and that breaks the format.

- Owner: `HUMAN\IN\LABELS_CALIB_SV1.csv`.
- Pai: `LABELS_CALIB_SV2.csv`.

The file looks like this:

```
item_id,grader_id,label(PASS/FAIL/UNSURE),minutes,note
CALIB-01,SV1,,,
CALIB-02,SV1,,,
...
```

Fill each row like this:

```
CALIB-01,SV1,<PASS or FAIL or UNSURE>,<whole minutes>,<optional short note>
```

Rules:
- Keep the header line **exactly** as it is, including `label(PASS/FAIL/UNSURE)`.
- Do not change `item_id`, `grader_id`, or the row order.
- Labels in CAPITALS: `PASS`, `FAIL` or `UNSURE`.
- `minutes` is a whole number, 1 or more.
- `note` is optional. **Do not use commas** in it. A note is a good place to say why you chose UNSURE.
- Save as UTF-8 (Notepad's default "UTF-8" is fine).

### 3e. Check the format before handing in

Paste this into PowerShell. It checks **format only**: header, row count, IDs, label words, minutes. It never reads the answer key and never judges your labels.

```powershell
function Test-Labels($f, $t) {
  $err = 0
  if ((Get-Content $f -TotalCount 1) -ne (Get-Content $t -TotalCount 1)) { "ERROR header changed"; $err++ }
  $rows = @(Import-Csv $f); $tr = @(Import-Csv $t)
  if ($rows.Count -ne $tr.Count) { "ERROR rows: $($rows.Count), expected $($tr.Count)"; $err++ }
  $labelCols = @($tr[0].PSObject.Properties.Name | Where-Object { $_ -like 'label*' -or $_ -like '*_label' })
  for ($i = 0; $i -lt [Math]::Min($rows.Count, $tr.Count); $i++) {
    $r = $rows[$i]
    if ($r.item_id -ne $tr[$i].item_id -or $r.grader_id -ne $tr[$i].grader_id) { "ERROR row $($i+1): item_id/grader_id changed"; $err++ }
    foreach ($col in $labelCols) { if ($r.$col -cnotin @('PASS','FAIL','UNSURE')) { "ERROR $($r.item_id): $col = '$($r.$col)'"; $err++ } }
    if ($r.minutes -notmatch '^[1-9][0-9]*$') { "ERROR $($r.item_id): minutes = '$($r.minutes)'"; $err++ }
  }
  if ($err -eq 0) { "OK: $($rows.Count) rows, format is valid" } else { "$err problem(s) found - fix before handing in" }
}

$H = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN"
Test-Labels "$H\IN\LABELS_CALIB_SV1.csv" "$H\OUT\CALIB\LABELS_TEMPLATE_SV1.csv"
Test-Labels "$H\IN\LABELS_CALIB_SV2.csv" "$H\OUT\CALIB\LABELS_TEMPLATE_SV2.csv"
```

You want `OK: 10 rows, format is valid` for each file. Pai can run the same function on their own machine with their own paths.

---

## Step 4: Hand in calibration; the executor scores it

1. Pai sends `LABELS_CALIB_SV2.csv` to the owner. The owner puts it in `HUMAN\IN\` **without opening it** (independence).
2. Check that `HUMAN\IN\` now holds both `LABELS_CALIB_SV1.csv` and `LABELS_CALIB_SV2.csv`, and that the format check prints OK for both.
3. Create the ready flag:

   ```powershell
   New-Item D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN\IN\LABELS_READY.flag -ItemType File
   ```

4. Resume the executor with the RESUME prompt (Step 1).
5. The executor checks the format, then scores each grader against the key.

### What happens next

| Your score | Result |
|---|---|
| **8/10 or more** | You pass. You receive Packet A and Packet B (Step 5). |
| **Below 8/10, first try** | Re-read the codebook (not the key), then grade **one** retake packet of 10 new items. The executor issues it; follow its instructions. |
| **Below 8/10 on the retake** | You are blocked as a grader. Your labels cannot count, and T0 cannot pass its human checks, because both graders are required. **Take calibration seriously.** |
| **Format error** | The executor asks for **one** resubmission. A second format error blocks that grader. Run the format check first. |

---

## Step 5: Grade round 2 (Packet A and Packet B)

You start only after **you** have passed calibration. If one of you passes and the other is retaking, the one who passed may start.

### 5a. Files

| Packet | Folder | Items | Labels per item | Labels total |
|---|---|---|---|---|
| **Packet A** | `HUMAN\OUT\G1C\` | 30 (`G1C-01` … `G1C-30`) | 1 | 30 |
| **Packet B** | `HUMAN\OUT\G2\` | 30 (`G2-FB-01` … `G2-FB-11`, `G2-CTRL-01` … `G2-CTRL-19`) | 3 (one per version) | 90 |

**Owner: make your files.** The executor has not fixed the round 2 file names yet; the names below follow the calibration pattern. **Confirm them with the executor before handing in.**

```powershell
$H = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN"
Copy-Item "$H\OUT\G1C\LABELS_TEMPLATE_SV1.csv" "$H\IN\LABELS_G1C_SV1.csv"
Copy-Item "$H\OUT\G2\LABELS_TEMPLATE_SV1.csv"  "$H\IN\LABELS_G2_SV1.csv"
```

**Pai's package** (only after Pai has passed):

```powershell
$H = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN"
$Z = "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\_handoff"
Compress-Archive -Force -DestinationPath "$Z\PAI_G1C.zip" -Path "$H\OUT\G1C\CODEBOOK.md","$H\OUT\G1C\ITEMS.html","$H\OUT\G1C\LABELS_TEMPLATE_SV2.csv"
Compress-Archive -Force -DestinationPath "$Z\PAI_G2.zip"  -Path "$H\OUT\G2\CODEBOOK.md","$H\OUT\G2\ITEMS.html","$H\OUT\G2\LABELS_TEMPLATE_SV2.csv"
```

Pai renames the templates to `LABELS_G1C_SV2.csv` and `LABELS_G2_SV2.csv`. Packet B's `ITEMS.html` is about 3.4 MB, which is normal.

### 5b. Packet A: same as calibration

The format and the method are identical to Step 3: one label per item (`PASS`/`FAIL`/`UNSURE`), minutes, optional note.

### 5c. Packet B: three versions per item

Packet B's codebook adds one thing. **Each item shows three versions of the same workpaper**, labeled **W0**, **Version 1** and **Version 2**. The criterion is the same for all three; you label each version **on its own**.

How to grade one Packet B item:
1. Read the criterion text once.
2. Look at the **W0** evidence table and decide → `pre_label`.
3. Look at the **Version 1** evidence table and decide → `v1_label`.
4. Look at the **Version 2** evidence table and decide → `v2_label`.
5. Judge each version **only** on its own evidence. Do not assume a later version is better or worse. Do not try to work out who or what made each version, from the file path or anything else.
6. Record **one** `minutes` value for the whole item (all three versions).

The template looks like this:

```
item_id,grader_id,pre_label,v1_label,v2_label,minutes,note
G2-FB-01,SV1,,,,,
```

Filled row pattern:

```
G2-FB-01,SV1,<W0 label>,<Version 1 label>,<Version 2 label>,<whole minutes>,<optional note>
```

The packet also lists **Binder** paths (source documents). As in rule 5, grade from what `ITEMS.html` shows. If the criterion cannot be decided from it, use `UNSURE`.

### 5d. Items that appear in both packets

15 items appear in both Packet A and Packet B. That is by design. **Grade them again from scratch in Packet B**; do not copy your Packet A label. The easiest way:
1. Finish Packet A completely and close the file.
2. Do Packet B in a separate sitting (ideally another day).
3. Do not open your Packet A file while grading Packet B.

### 5e. Pacing

- Packet A is about 1.5–3 hours; Packet B is about 3–5 hours (estimates).
- Work in blocks of 45–60 minutes with breaks. Tired grading gives noisy labels.
- Save often.

### 5f. Format check

Use the same `Test-Labels` function from Step 3e:

```powershell
Test-Labels "$H\IN\LABELS_G1C_SV1.csv" "$H\OUT\G1C\LABELS_TEMPLATE_SV1.csv"
Test-Labels "$H\IN\LABELS_G2_SV1.csv"  "$H\OUT\G2\LABELS_TEMPLATE_SV1.csv"
```

You want `OK: 30 rows` for each. For Packet B, the function checks all three label columns.

---

## Step 6: Hand in round 2; the executor finishes T0

1. The owner collects Pai's two files into `HUMAN\IN\` without opening them.
2. Run the format check on all four files (A and B, SV1 and SV2).
3. Create the ready flag again (ask the executor first whether the calibration flag must be removed or a new one created):

   ```powershell
   New-Item D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN\IN\LABELS_READY.flag -ItemType File
   ```

4. Resume the executor. It:
   - checks the format;
   - computes the two human checks: judge agreement (Packet A) and headroom (Packet B);
   - resolves items where you two disagree, following the frozen rules (unresolved items count against the judge);
   - writes `T0_DONE`.
5. **Only after `T0_DONE`** may the two of you discuss items and compare labels.

---

## Step 7: After T0: check, gate decisions, report

| Who | What |
|---|---|
| **Claude** | **Before anyone reads the T0 results:** write the follow-up analysis plan for the FAB study and freeze it (hash plus commit), so that it stays pre-registered. Claude can draft it now, while you grade. |
| **Owner** | Send Claude the `T0_DONE` package location. Do not interpret the numbers yet. |
| **Claude** | Verify hashes and completeness; issue the gate ruling (judge validity and headroom: GO / CONDITIONAL / NO-GO); write the progress report for the professor. |
| **Owner and Pai** | Read the report; make sure you can explain every number in your own words. The committee will ask. |
| **Owner** | Tell Claude when to push the local rulings to GitHub. |

**What the gate ruling decides:**
- whether the LLM judge can be used as the grader in the FAB study (Study 1);
- whether there is enough headroom for the method work that follows.

---

## Step 8: Supervisor meeting and adoption record (in parallel, before the midterm)

This runs alongside Steps 3–7. Deadline: before the midterm (about 19 Nov).

1. **Adoption record:** both students write, in their own words, a short record that you have read and adopt the master plan v4.2 (`evidence/REDTEAM_2026-11-01/D4_MASTER_PLAN_v4.2.pdf`), and note what you would change.
2. **AI-use disclosure:** a short statement of what AI did (code, planning, reviews, the T0 executor) and what you did (decisions, grading, writing).
3. **Faculty AI rule:** check the faculty's rule on AI use and make sure the disclosure fits it.
4. **Supervisor meeting:** present the T0 status (or the report from Step 7, if ready). Ask for:
   - acceptance of the minimum scope;
   - **the defence date** (May or March). If March, the plan's shortened timeline and cut order apply (plan v4.2 §6).

---

## Step 9: Generator test, then the decision on Studies 2 and 2b

This is the next research step in plan v4.2, and the most important one after T0.

| What | Detail | Target date |
|---|---|---|
| **Generator test** | A builder agent patches the FAB generator so that it keeps its hidden "true ledger", builds exact-answer templates, and checks that each displayed evidence pack actually contains enough to solve each target. It also measures generation time and how often preparer models make errors. It runs at $0, on synthetic data only, in an isolated local environment, with no T0 keys and no sealed FINAL data. | Report by **22 Nov** |
| **Pass condition** | The exact answers are valid, and at least 40 usable targets are projected | |
| **Decision** | If it passes and the hours rule holds, open Study 2 (show vs. hide the draft) and Study 2b (our method, tested with exact answers). If not, report what was achieved and keep the engineering results. | **15 Dec** |

Claude writes the builder prompt. It can be written now, in parallel with grading, because it touches nothing in T0.

### Later steps (from plan v4.2)

| Step | What |
|---|---|
| 10 | Vietnamese regulation set: build validity records, hand-written answer keys (frozen), run the comparison |
| 11 | Run Studies 2 and 2b; checker test on held-out cases; auditor sessions |
| 12 | Study 3 (optional, gated): train an open verifier on exact-answer data, with overfitting controls |
| 13 | Write the thesis in English (90–110 pages); witnessed rerun; defence |

**What AI cannot do for you:** human labels, auditors' time, your English writing, and your ability to explain every decision. These decide the grade.

---

## Frequently asked questions

**Can an AI agent with memory off grade for us?**
No. See rule 1. Grading is the one step that must be human. This is a rule of the frozen plan, and it is what makes the result meaningful.

**Can I ask an AI to explain an accounting term?**
Only in general, never about a specific item, and never paste item text into an AI. If you are unsure about an item, label it `UNSURE`.

**The evidence table seems to be missing a cell I need.**
Label `UNSURE` and write `evidence missing` in the note.

**I found what looks like an error in the packet itself.**
Grade the item as shown, and describe the problem in the note (no commas).

**Can I change a label after handing in?**
No. Only format errors can be fixed, once, when the executor asks.

**Can we discuss hard items with each other?**
Not until `T0_DONE` (Step 6).

**Can Pai open the workbooks?**
No, and neither should the owner. Both of you grade from `ITEMS.html`, so you see exactly the same information.

**The format check says `minutes = '2.5'`.**
Use whole minutes; round up to `3`.

---

## Checklist

**Calibration round**
- [ ] Executor paused (`PAUSE_SAFE`)
- [ ] Owner's file `HUMAN\IN\LABELS_CALIB_SV1.csv` created
- [ ] Pai's zip built (3 files, no `_key`) and sent privately
- [ ] Both graded alone, from `ITEMS.html`, in Notepad or VS Code
- [ ] Format check OK for both files
- [ ] `LABELS_READY.flag` created; executor resumed
- [ ] Both passed (8/10 or more), or retake done

**Round 2**
- [ ] Round 2 file names confirmed with the executor
- [ ] Packet A done (30 rows) by both
- [ ] Packet B done (30 rows × 3 labels) by both, in a separate sitting
- [ ] Format check OK for all four files
- [ ] Ready flag created; executor resumed
- [ ] `T0_DONE` written

**After T0**
- [ ] Follow-up analysis plan frozen (Claude) **before** the results are read
- [ ] Gate ruling and professor report (Claude)
- [ ] Adoption record, AI-use disclosure, supervisor meeting, defence date (owner and Pai)
- [ ] Generator test prompt sent to the builder
