# T0-R38: post-T0 close-out, and how the addendum P1 and 38b work runs (2026-11-16)

> **Written by:** Claude (plan owner), 2026-11-16, on the owner's instruction in chat.
> **Scope:**
> - closes the open T0 items listed in `HANDOFF.md` §0b ("Open T0 decisions");
> - sets how the P1 evidence-parity check (`38` §3.4) and the 38b break-confirmation packet (`38b`) are run.
>
> **Executor:** a fresh Codex session, with prompt `42` (`docs/prompts/42_PROMPT_CODEX_P1_PARITY_AND_38B.md`).
> **What stays unchanged:** no gate, threshold, sample, seed, judge, cap or registered analysis changes. G1 PASS and G2 GO stand.
> **Plan-owner exposure:** unchanged since `38` §1 (per-stratum G2 item counts seen on 11 Nov), plus the T0 aggregates in `T0_REPORT.md`, read on 13 Nov after `T0_DONE`. The plan owner has seen no 38b flag or control identity, and never will.

## 1. Facts (verified on disk by the plan owner on 13 Nov; `HANDOFF.md` §0b)

**Package:**
- T0 finished at resume 28 (12 Nov, 15:50 UTC).
- Zip `runs/FAB_D4_T0_2026-10-29/_handoff/FAB_D4_T0_2026-10-29.zip`: sha256 `74f206c6…`, 430 entries.
- `T0_REPORT.md`: sha256 `60ca45be…`, the same in the zip and on disk.

**Money:**
- The ledger recomputes: S = 27.305626420.
- The 15 `SETTLED_CEILING` rows sum to 10.6701975; real settled cost 16.63542892; key usage 16.67445055; residual 0.03902163.
- 0 open reservations.

**Gates and results:**
- G1 PASS: (a) 14/45 and 14/44; (b) 87.41; (c) 29/30, LB80 0.9035.
- G2 GO (census): H_CR 12/26, G_R 13/26.
- RQ1a, k = 3:

| Condition | CR | KR |
|---|---|---|
| B1-NEW | 12/33 | 2/234 |
| FRESH | 24/33 | 10/234 |
| B0-REJUDGE (run late, T0-R36 §3) | 1/33 | 0/234 |

**10-model RQ1a (gated, k = 1):**
- Only 2 of 10 models pass the 50% `REPLAY_OK_FULL` cut.
- On G (10 tasks, 17 error criteria): CR 0.118–0.176, KR 0.000.
- `gpt-5.6-terra` was not graded: it has no DEV `REPLAY_OK_FULL` workbook, so no DEV mean for the T0-R33 §1 cost projection. It is LOW_FIDELITY in any case.

**Open issue:** `T0-R20-UNREADABLE` (`T0_STATE/ISSUES.md`). 23 PRE-1 report workbooks and 22 `SEALED_FINAL` workbooks returned Windows error 5 at hashing (size only recorded). The cause is unknown; ACLs were left unchanged during T0.

## 2. Rulings on the open T0 items

### 2.1 RQ1a headline (issue T0-RQ1A-LABEL, MAJOR)
1. PREREG `23` §4.1 L221 drops the range only if tasks < 8 **and** error criteria < 40. G has 10 tasks, so **the main table and the range are registered and are reported**.
2. **Headline wording:** "On G (10 tasks, 17 error criteria), 2 of 10 models met the replay-fidelity cut. Their gated (k = 1) CR was 0.118–0.176 and KR 0.000. The table is descriptive; the confidence intervals overlap and no ranking is made."
3. R-EVAL's "per-model tables only" was never a registered rule. It is not used.
4. **Before the thesis uses table 4.3 and the range line:** a fresh R-VERIFY recomputes both offline from the stored outputs ($0). This is prompt `42` Part D. Until it reports `VERIFIED`, the thesis marks them `PENDING RECOMPUTE`.

### 2.2 Cost residual of $0.039
- Accepted as **UNVERIFIED (residual 0.03902163 USD between key usage and settled cost)**.
- Disclosed in the thesis cost table. No further lookup is required.

### 2.3 CHECKPOINT S8
- S8 is stale. The executor sets it to `DONE (T0-R38)` with a receipt `CHECKPOINT_S8_CLOSED_R38` (prompt `42` Part E).
- No other checkpoint field is changed.

### 2.4 `gpt-5.6-terra` not graded
- **Ratified.** T0-R33 did not cover a model with no DEV mean. Skipping only that model and continuing was the conservative choice.
- No effect on any table: terra is LOW_FIDELITY and would be excluded by the 50% cut in any case.
- One deviation line: `MINOR | terra not graded: no DEV mean for the T0-R33 §1 projection; ratified by T0-R38 §2.4`.

### 2.5 Report errata (recorded here; `T0_REPORT.md` is not edited)
1. **§4 deviation count.** The true count is:
   - 2 MAJOR: T0-S1-002 uv cache, accepted by T0-R1; the late B0R run, T0-R36;
   - 1 BLOCKER, resolved;
   - 1 FINDING;
   - about 36 MINOR lines.

   The report says 1 MAJOR and 21 MINOR. The thesis uses the true count and cites this errata.
2. **Receipt `T0_REPORT_WRITTEN`** holds hash `266735c5…`, taken before the last edit. The final report hash is `60ca45be…` (zip and CHECKPOINT); that is the hash of record.
3. **B0R block in CHECKPOINT:** some fields are stale. The B0R numbers of record are those in `T0_REPORT.md` and the ledger.
4. **Same-family disclosure:** it also covers R-EVAL and R-VERIFY. Both ran as Sonnet 5.5, the same family as JUDGE-2.

### 2.6 Human-session tooling
- **The GRADER `minutes` column is dropped** for 38b and every later human session (owner, 16 Nov).
  - Grading time is self-reported in the weekly hours log only.
  - `38b` §3 allows this ("timer fixed, or `minutes` dropped"), so no amendment to `38b` is needed.
- The round-2 `minutes` stay unchanged in the locked files and are never reported (`T0_STATE/DEVIATIONS.md`, 12 Nov).

### 2.7 Codex configuration
- `config.toml` was hardened for T0: memories off; MCPs `claude_code_consult` and `antigravity_worker` disabled.
- **It stays hardened until prompt `42` is complete**, because P1 and 38b work inside the T0 firewall.
- Afterwards, the owner restores it from `config.toml.pre-T0-20261110`. This replaces the earlier "restore after T0".

### 2.8 T0-R20-UNREADABLE
- Prompt `42` Part E collects **read-only ACL and attribute metadata** (`icacls`, `Get-Item` attributes, owner) for the 45 files.
- It never reads their content, never hashes `SEALED_FINAL\` content again, and never changes an ACL.
- The plan owner writes the explanation in ruling `35`.

### 2.9 Ruling 35
The plan owner writes ruling `35` (G1/G2 record) after prompt `42` Parts A and E. It records:
- the gates;
- SV2's written confirmation of the `38` §1 row: received before wave 2a, reported by the owner on 12 Nov, channel not recorded;
- each analyst's first-exposure date (`38` §4 item 7);
- the timer deviation;
- the T0-R20 explanation.

## 3. Amendment 1 to `38` §3.4: who writes the P1 script

**Original text:** the P1 script is "written by the plan owner and tested on synthetic data".

**Amendment:**
1. The script is **written by the executor (prompt `42` Part A), from the §3.4 text only**, and tested on synthetic data.
2. Before it runs on real data, **the plan owner reviews the code** and the synthetic-test log (gate `P1-CODE`).
3. The plan owner does not see real outputs beyond the count tables that §3.4 already makes public.

**Why:**
- Writing the script needs the on-disk layout of the T0 judge records. Those files store requests next to responses.
- If the plan owner wrote the script, the plan owner would have to open them, and could see verdicts.
- The executor can be held to a code-level guarantee instead: request fields only, never `passed`, `reason`, `response`, `verdicts`, votes or scores. That guarantee is checked at the gate.

**What does not change:** the definitions, classes, matching rules, outputs, the counts-only printing, and running before any join of labels with verdicts.

## 4. How 38b runs (inside `38b`; no amendment)

1. **Roles in Codex.** Codex has no `sonnet-gate-xhigh` subagent type, so:
   - **R-EVAL** is the prompt-`42` session itself, started fresh with the hardened config;
   - **R-VERIFY** is a separate, fresh Codex session, started later from prompt `42` Part D.
2. **Firewall toward the owner.** The owner operates the Codex session and is grader SV1. Therefore:
   - nothing printed in chat, written outside `_sealed/`, or put in a receipt may identify a flag or a control: no item id paired with its role, no task, criterion, binder or condition per role;
   - only these may be printed: the total number of flags per condition, the total number of controls per condition, and pass/fail check names.
3. **Frame.** As in `38b` §2.
   - If the flag counts differ from the expected B1-NEW 2 and FRESH 10, the executor **does not stop and does not adjust**: it uses the census as found and reports the counts.
   - Controls: per condition and per binder, as many as there are flags in that binder; seed 20261113.
   - If a binder has too few eligible controls, fill from the other binders of the same condition in seed order, and record the shortfall as a count.
4. **Packet.**
   - Built by a new file `EVAL/packet_38b.py` that imports `packet_v2.py`'s display functions **without editing `packet_v2.py`**.
   - Each item shows the criterion and two versions, "Version A" and "Version B", each rendered with the same evidence logic as packet v2.
   - The A/B order is random per item (seed 20261113) and sealed.
   - Item ids are `B38-01…`, in a random order, with no stratum.
   - No shown path, file name, sheet title or text may reveal the condition or which version is W0.
5. **Release.** Only after:
   - P1 has run (receipt `P1_PARITY_DONE`);
   - the packet acceptance checks pass;
   - the plan owner's structural audit, gate `38B-PACKET`.
6. **Labels.** The two-wave procedure of T0-R35, with:
   - a copy of the reconcile script, `T0_STATE/b38_reconcile.py`;
   - columns `item_id, grader_id, vA_label, vB_label, note`;
   - no `minutes`.

   Target: labels done by 10 Dec.
7. **Scoring.** Only after `finalize`. R-EVAL unseals the order key and the frame and computes `38b` §5. R-VERIFY recomputes. The report is counts-first; the claim wording is fixed in `38b` §5.

## 5. Order of work

| Step | Who | Output, receipt |
|---|---|---|
| 1 | Codex, prompt `42` Part A | `p1_parity.py` plus synthetic tests → STOP for gate `P1-CODE` |
| 2 | Plan owner | Review the code → "P1-CODE PASSED" |
| 3 | Codex | P1 real run → `EVAL/addendum/PARITY_FLAGS.csv`, receipt `P1_PARITY_DONE`, count tables |
| 4 | Codex, Part B | 38b frame (sealed) and packet, tool changes, sandbox tests → STOP for gate `38B-PACKET` |
| 5 | Plan owner | Structural audit → "38B-PACKET PASSED" → owner releases the zips |
| 6 | SV1, SV2 | Labels, then lock, reconcile, finalize (`b38_reconcile.py`) |
| 7 | Codex, Part C | Score → `EVAL/addendum/38B/REPORT_38B.md` |
| 8 | Fresh Codex, Part D | R-VERIFY: 38b recompute; RQ1a table 4.3 and range line |
| 9 | Codex, Part E (any time) | S8 close; T0-R20 metadata |

Everything is $0: no model call, no Docker, no network.
