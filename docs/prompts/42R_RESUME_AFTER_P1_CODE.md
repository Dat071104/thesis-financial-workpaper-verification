# PROMPT 42R: resume prompt 42 in a new Codex session, after gate P1-CODE ($0)

> **Written by:** Claude (plan owner), 2026-11-17.
> **Why:** the first prompt-42 Codex session ran out of context after gate `P1-CODE`. This file hands the work to a **new** Codex session. That session is the same R-EVAL role (T0-R38 §4.1), continued.
> **Sent by:** the owner, who pastes this whole file into a new Codex session with the hardened config (memories off; MCPs `claude_code_consult` and `antigravity_worker` disabled). If either is not so → reply `BLOCKED_CONFIG` and stop.
> **Nothing changes:** prompt `42` and ruling T0-R38 stay the governing texts, word for word. This file only records where the work stands and what to check before resuming.

`REPO_ROOT` = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`
`RUN_ROOT` = `REPO_ROOT\runs\FAB_D4_T0_2026-10-29`

## 1. Read first (files beat this message)

1. `REPO_ROOT\docs\prompts\42_PROMPT_CODEX_P1_PARITY_AND_38B.md`, **all of it**. Every rule in its §0, §1 and §7 applies in this session unchanged: no network, no paid call, no Docker; the verdict firewall; the flag firewall toward the owner (grader SV1); receipts; STOP rules; gates.
2. `REPO_ROOT\docs\rulings\T0_R38_POST_T0_CLOSEOUT_AND_ADDENDUM_RUN_2026-11-16.md`, all of it.
3. Do the §0 sha256 checks of prompt `42` again (`38` and `38b` against their sidecars). On failure → `BLOCKED_HASH`.
4. Read the other §0 files of prompt `42` as needed for Part B.

## 2. State at hand-over (verified by the plan owner on 2026-11-17)

| Item | State |
|---|---|
| Part A1–A4 | Done. Script revised once at the gate (DEVIATIONS line, 17 Nov 15:09). |
| Gate `P1-CODE` | **PASSED** by the plan owner on 2026-11-17 (text in §3). |
| Last receipt | `P1_SCRIPT_READY_R2` in `T0_STATE\RECEIPTS.csv` |
| `EVAL\addendum\p1_parity.py` | sha256 `a14c7e127ef54f56b23589d423e54e375e21c7983cc145b58105745d5b07dfd1` |
| `EVAL\addendum\test_p1_parity.py` | sha256 `6ab9a66a6e53fd0c1fda5c398d4f050df3c6f9aa0bc21b6c7e70c873ab20b265` |
| `EVAL\addendum\P1_SYNTHETIC_TEST.log` | sha256 `e1d383ece840da15c560f2d672c47735ed6db115a041433c03f21f4b4592674a` (6 tests, OK) |
| Question `Q42_1` | Resolved (UTF-8 BOM); accepted by the plan owner, note 1 in §3 |
| A5 (real P1 run) | **Not run.** No `PARITY_FLAGS.csv`, no `P1_COUNTS.*` |
| Part B | Not started. No `EVAL\addendum\38B\` folder |
| Parts C, D, E | Not started |
| Interpreter | `C:\Python314\python.exe -I`, `PYTHONUTF8=1`; openpyxl 3.1.5 from that interpreter's user site (DEVIATIONS line, 17 Nov 14:27) |

## 3. The gate text the owner pasted (binding)

```
P1-CODE PASSED
Notes from the plan owner for A5:
1. Q42_1 (UTF-8 BOM in the regrade source) is accepted as resolved; it was a tooling bug, not a definitional question. Keep the record as is.
2. In the A5 reply, list the JUDGE_2 JUDGE_SKIPPED count separately and state that it may include the one S8 position recorded as MISSING (DEVIATIONS, 12 Nov, S10 item 3).
3. The A5 reply contains the count tables only, as specified. No per-item rows.
```

## 4. Resume checklist (tick each in your reply as done / failed)

**Before anything runs**
- [ ] R0.1 Config hardened (memories off; both MCPs `enabled = false`).
- [ ] R0.2 `38` and `38b` sha256 match their sidecars.
- [ ] R0.3 The three file hashes in §2 match on disk. **If any differs → STOP_QUESTION** (`Q42_<n>.md`): the gate passed only that code. Do not edit the script, test or log.
- [ ] R0.4 The last P1 receipt is `P1_SCRIPT_READY_R2`; no `P1_PARITY_DONE` exists; no `EVAL\addendum\38B\` exists. If not → STOP_QUESTION.
- [ ] R0.5 Log receipt `R42_SESSION_RESUMED` (category `P1`, details: this file's sha256, the reason "context limit"), and one DEVIATIONS line: `MINOR | prompt 42 continued in a new Codex session after gate P1-CODE (context limit); same R-EVAL role; no rule changed`.

**A5: real P1 run (prompt 42 §2 A5)**
- [ ] A5.1 Run `p1_parity.py` on the real root, unchanged.
- [ ] A5.2 Receipt `P1_PARITY_DONE` with the sha256 of `PARITY_FLAGS.csv` and `P1_COUNTS.json`.
- [ ] A5.3 Reply with the count tables only, plus gate note 2 (the JUDGE_2 JUDGE_SKIPPED count shown separately, with the MISSING caveat). If no component fails: "parity held on all N components", with N and the `PARITY_UNAVAILABLE` count.
- [ ] A5.4 Never open or print `PARITY_FLAGS.csv` rows in chat.

**Part B (prompt 42 §3), only after `P1_PARITY_DONE`**
- [ ] B1 Frame → `EVAL\addendum\38B\_sealed\FRAME.json`; receipt `38B_FRAME_FIXED` (totals per condition only).
- [ ] B2 `EVAL\packet_38b.py` (new file; imports `packet_v2.py`, never edits it); staging files; templates `item_id,grader_id,vA_label,vB_label,note`, **no `minutes`**; all acceptance checks.
- [ ] B3 `T0_STATE\b38_reconcile.py` with its sandbox test (≥ 6 cases, log saved); `SUBMIT_LABELS.ps1` round `38b`; `GRADER.html` time display hidden without a `minutes` column; each tested.
- [ ] B4 `HUMAN\OUT\B38\`, the two zips, `README_FIRST.txt`; receipt `38B_PACKET_BUILT`.
- [ ] B4.1 Reply `STOP_FOR_GATE 38B-PACKET` with: paths, acceptance check names and PASS/FAIL, totals per condition, zip hashes. **Nothing else.** End the turn.

**Never, in this session (flag firewall, prompt 42 §1.6)**
- [ ] No item id paired with flag/control; no task, criterion, binder or condition per role; no per-binder flag counts; no `_sealed\` content in chat, receipts, logs or any file outside `_sealed\`.

## 5. After the gate

- `38B-PACKET PASSED` from the owner → B5 (receipt `38B_RELEASED`), then stop.
- `PART C` and `PART E` → as prompt 42 §4 and §6.
- `PART D` is never run in this session: it needs its own fresh session (prompt 42 §5).

## 6. Reply format

As prompt 42 §7: at most 15 lines, plus the checklist ticks of §4. No item-level 38b information, ever.
