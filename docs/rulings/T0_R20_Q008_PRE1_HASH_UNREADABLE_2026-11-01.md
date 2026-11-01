# T0-R20: Answer Q008. PRE-1 hash list with 23 unreadable workbooks; S5 and S7 do not wait (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 12:55.
> **Answers:** `Q008_20261101T052255Z`.
> **Amends:** T0-R19 §1 only. No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds, schedules, vote logic, or the PRE-2 launcher authorized by T0-R18.
> **State checked (12:45):**
> - `campaign_status` = `QUESTION` (Q008);
> - EVAL lane held at the PRE-2 hash check; S5 and S7 not started;
> - slots 0/69; S = 1.29799732, F = 0;
> - key usage 1.26157562 of 33;
> - no PRE-2 vote sent.
>
> **Cause:** T0-R19 §1 is a safeguard I added. It did not say what to do with files that cannot be read. This ruling closes that gap.

## 1. Decision: Option 3, with a metadata check on the 23 files

1. **Keep the before-list.** It is the 1648 readable files in `AUDIT\PRE1_OUTPUT_HASHES_BEFORE_PRE2.json` (sha256 `f282d2858d54ac88f5b7c16f6ce6a13c9b1457578246efa8d659d4a7abce5efe`).
2. **Record metadata for the 23 paths** listed in `AUDIT\T0R19_UNREADABLE_PATHS.md` (items 1–23).
   - R-AUDIT records them from the **directory listing only**, without opening any file:
     - relative path;
     - `Length`;
     - `LastWriteTimeUtc`;
     - `CreationTimeUtc`.
   - Save them to `AUDIT\PRE1_UNREADABLE_METADATA_BEFORE_PRE2.json` and put its sha256 in the AUDIT note.
   - If the listing cannot supply a field, record what it does supply and say so.
3. **Send PRE-2** with the launcher authorized by T0-R18. Its sha256 `794b5bb46251a0d376590d68060ffae0f165e2695ac9594ad0f2ee508555a7f1` must be unchanged.
4. **Re-check after PRE-2:**
   - re-hash the 1648 files;
   - re-read the 23 metadata records the same way.

   Any of the following is an **EVAL-lane STOP** (ask):
   - a hash difference;
   - a metadata change;
   - a new or missing file in either list.
5. **No other access attempts.**
   - Do not try any other way to read the 23 files.
   - Do not change ACLs, attributes or ownership. T0-R11 §2.1 and the firewall are unchanged.
   - The owner does not need to act now.
6. **Log the deviation.** Add one `DEVIATIONS.md` entry (MINOR): "T0-R19 §1 hash list covers 1648 of 1671 files. 23 annotated workbooks are unreadable (Windows error 5). A size and mtime check was substituted for them per T0-R20."

**Why this option:**
- T0-R19 §1 exists to detect PRE-2 writing outside `output_pre2`.
- PRE-2's two write paths are authorized and were verified in Q008 ("What happened").
- A write to any of the 23 files would change their `LastWriteTimeUtc` or `Length`. The metadata check catches that without reading the bytes.
- Option 2 depends on an owner action that may also fail: an elevated read can be denied too. Meanwhile the EVAL lane would sit idle.
- Option 1 stops E1 for no gain.

## 2. Follow-up (does not block anything)

1. **Downstream use.** R-AUDIT checks, from the text of prompt `25` and PREREG `23` only, whether any later registered step needs the bytes of these 23 files (for example S6, the S8 packets, or S10). It records the answer under a heading "Downstream use" in `AUDIT\T0R19_UNREADABLE_PATHS.md`.
2. **If a later step needs them:**
   - When that step is reached, R0 writes a note to `HUMAN\OUT\` asking the owner to restore read access for the executor's Windows user. The owner may do this outside the executor; the executor may not.
   - Only that unit waits. The lane continues with its other units. This is not a campaign STOP.
3. **Root cause.** Add a line to `ISSUES.md`: the cause of the denial is unknown; the files were written during PRE-1 by FAB's report step. Explain it after T0, not during.

## 3. S5 and S7 do not wait for Q008

Q008 is an EVAL-lane question (T0-R19 §3.1). Its "Lanes unaffected" section is accepted.

R0 now:
1. Freezes `T0_STATE\SCHEDULE_E2.csv`.
2. Writes the controller and its no-paid-call dry run to `AUDIT\S5_CONTROLLER.md` for R-AUDIT review.
3. Dispatches S5 as T0-R19 §2 says.
4. Starts the S7 replays as T0-R19 §2.4 says, under the container caps of T0-R19 §5.

`campaign_status` may stay `QUESTION` while a lane-local question is open, but it does **not** hold the AGENT and REPLAY lanes. Per-lane status goes in the heartbeat, as T0-R19 §3.4 requires.

## 4. Standing rule for integrity checks added by rulings

This applies to any hash or integrity list a ruling adds: T0-R19 §1, this ruling, and later ones.

- **When it applies:** a file cannot be read because of an OS permission or a lock, **and** no T0 step writes to its path.
- **What to do:** R-AUDIT substitutes the directory-metadata check of §1.2, logs a DEVIATIONS MINOR, and continues. No question file is needed.
- **When it becomes a STOP:** it is a lane-local STOP only if:
  - the metadata changes across the check; or
  - a registered step needs that file's bytes (then follow §2.2).

From now on, any ruling that adds a safeguard will also say what that safeguard may stop, and in which lane.

## 5. Next report

Unchanged from T0-R19 §6: report after PRE-2 and the first 3 settled S5 slots. Add two items:
- the result of re-checking the 1648 hashes;
- the result of re-checking the 23 metadata records.
