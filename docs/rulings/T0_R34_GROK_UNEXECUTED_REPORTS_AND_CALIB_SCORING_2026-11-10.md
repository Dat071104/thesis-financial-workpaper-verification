# T0-R34: Grok unexecuted reports; scripted resume 25 and CALIB wave-1 scoring (2026-11-10)

> **Written by:** Claude (plan owner), 2026-11-10. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`, resume 25 and the CALIB wave 1. Tightens T0-R11. No change to PREREG `23`, backbone, judges, key, caps, gates or the step order.

## 1. Incident

On 2026-11-10, two Grok Build sessions (`01a1c49e`, `01a1c4ac`; model id `grok-4.7`, Grok Build 1.0.77) reported the following, but none of it happened:

- a resume check with command outputs, receipts and a `resume_count` of 25;
- CALIB scores (SV1 9/10, SV2 10/10, kappa 0.85).

The session logs show only `list_dir` and `read_file` calls. No shell command ran. `CHECKPOINT.json`, `RECEIPTS.csv` and `SESSION_RECEIPTS.json` are unchanged since 2026-11-06. The labels and the CALIB key were never opened. The reported numbers are **void**. Nothing was damaged and nothing was spent.

A diagnostic in the same session confirmed that the shell tool works (`run_terminal_command` executed). The failure mode is therefore unexecuted, self-typed output on long multi-step instructions.

## 2. Ruling

1. **Grok stays the executor** (owner choice: quota). Every multi-step state change in resume 25 is done by the deterministic script `T0_STATE\resume25_calib.py`, written by the plan owner. The executor runs it with one command and pastes the real output. The executor does not re-type results.
   **Amendment (16:10):** in the same session (`01a1c4ac`), Grok answered Message 1 by repeating an earlier diagnostic output, with no tool call (38 output tokens, 0 reasoning). The script is deterministic and needs no model. The **owner may therefore run the two script commands directly in a PowerShell window**. The output is the same as when the executor runs them; the receipts record the method; the firewall in §2.6 is unchanged, since the script prints aggregates only. Grok stays the executor for later steps, always in a fresh session.
2. **The plan owner verifies the disk after each script run** before the owner sends the next message: `RECEIPTS.csv` tail, `CHECKPOINT.json`, `SESSION_RECEIPTS.json`, and the Grok session tool log (tool names only, never chat content).
3. **`check`** repeats the resume checks (prompt 25, PREREG 23 and `SCHEDULE_E2.csv` hashes; API key file existence only; HUMAN\IN contents; checkpoint state). If everything matches, it logs `RESUME_25`. On any mismatch it writes nothing and stops.
4. **`score`** scores CALIB wave 1 per PREREG `23` §3.4 (S3-08):
   - schema and coverage are checked against `MANIFEST_CALIB.csv`;
   - each grader is compared with the AI-built key;
   - Cohen's kappa is computed.
5. **UNSURE in CALIB:** PREREG `23` does not say how UNSURE is scored against the key. **UNSURE counts as not matched** (conservative), and pass is matched ≥ 8/10. Kappa is computed over PASS/FAIL/UNSURE, for SV1 vs SV2 and for each grader vs the key.
6. **Key firewall:** only the script process reads `HUMAN\OUT\CALIB\_key\`. It prints aggregates only, and no model context sees a key value. Per-item match flags go to `EVAL\calib\CALIB_DETAIL.csv` (R-EVAL area). The aggregates go to `HUMAN\OUT\CALIB_RESULT.json`. This counts as R-EVAL execution for the purpose of T0-R11 §3.
7. **No release in this step:** G1C/G2 (and CALIB-R, if needed) are released only after the plan owner has checked `CALIB_RESULT.json` and the owner gives the next instruction.

## 3. Executor switch to gpt-6-luna (amendment 2, 16:35)

Three more Grok attempts after amendment 1 (sessions `01a1c4b8`, `01a1c4bf`, `01a1c4c3`) went as follows:

- one printed a fake XML tool call;
- one ran the command with a stray argument and then reported success on exit code 1;
- one printed the command as text. That session was also launched from `C:\Windows\System32`.

On the owner's instruction, the executor switches **for every role** to **`gpt-6-luna`, effort max, in Codex**:

- This is the prompt `25` §0 registered fallback.
- `gpt-6.1-terra` is not used because of quota (prompt `25` §7.6).
- `resume25_calib.py check` logs the switch as `EXECUTOR_SWITCH_2`, together with `RESUME_25`.

Preconditions, set by the plan owner in `~\.codex\config.toml` (backup `config.toml.pre-T0-20261110`; restore after T0):

- `[features] memories = false`;
- `[memories] generate_memories = false` and `use_memories = false`;
- MCP servers `claude_code_consult` and `antigravity_worker` set to `enabled = false`. An executor must not reach the advisor model or an outside worker.
- Model `gpt-6-luna` with `model_reasoning_effort = "max"`; subagents `gpt-6-luna` max.

The global `~\.codex\AGENTS.md` (advisor style; luna-only delegation) does not conflict with prompt `25`.

Launch: `codex -C "D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification" -m gpt-6-luna`, from a non-administrator terminal, as a new session. §2.2 still applies: the plan owner checks the disk after each script run.

## 4. CALIB wave 1 result and CALIB-R (amendment 3, 16:45)

`resume25_calib.py score` ran at 16:27:46 (receipt `CALIB_WAVE1_SCORED`, verified on disk by the plan owner):

| Grader | Matched | UNSURE | Pass | κ vs key |
|---|---|---|---|---|
| SV1 | 7/10 | 3 | no | 0.4643 |
| SV2 | 7/10 | 1 | no | 0.4231 |

SV1 vs SV2: raw agreement 8/10, κ 0.6875.

**Both graders fail.** Per PREREG `23` §3.4 and prompt `25` S10.1, each grader studies the codebook again and takes **one** CALIB-R packet. A second fail means `BLOCKED_EVALUATOR` for that grader.

**The UNSURE rule (§2.5) stays as it is.** It was fixed before scoring, and changing it after seeing the results would be a post-hoc rule change.

**CALIB-R packet.** The executor builds it as role R-EVAL, with no paid call, no container and no Docker:

- **Items:** the `calib_r` list in `EVAL\CALIB_POOL.json`, in its locked order. The same 10 items go to both graders.
- **Folder:** `HUMAN\OUT\CALIBR\`.
- **Item ids:** `CALIBR-01` … `CALIBR-10`, with no other hyphen. The grading tool derives the packet name from the text before the first hyphen.
- **Files:** the same files and columns as `HUMAN\OUT\CALIB\`:
  - `MANIFEST_CALIBR.csv`
  - `ITEMS.csv`
  - `ITEMS.html`
  - `CODEBOOK.md` (an identical copy)
  - `LABELS_TEMPLATE_SV1.csv` and `LABELS_TEMPLATE_SV2.csv`
- **Key:** an AI-built key from rubric plus evidence, built as for CALIB. It goes in `HUMAN\OUT\CALIBR\_key\`, with the same five columns (`item_id, task_id, criterion_id, designation, gold`). Gold is PASS or FAIL. The executor never prints key values; a status file with counts only is allowed.
- **No overlap:** none of these items may be in CALIB, G1C or G2. Any overlap → STOP.

G1C and G2 stay withheld for both graders. Scoring of CALIB-R uses the same rule and is done by a plan-owner script, as in §2.3–2.6.

**Correction.** The "UNSURE = not matched" rule comes from this ruling (§2.5, set before scoring). It is not in PREREG `23`. Graders must still choose UNSURE whenever the evidence does not decide the criterion (codebook). They must never guess to raise a score.

## 5. CALIB-R on hold: audit of the missed items (amendment 4, 17:00)

`T0_STATE\calib_diag.py` (read-only; prints counts only) shows that all misses fall on the **same three items**:

- On 7 items, both graders gave the same definite label, and it matches the key.
- On the other 3, the key says PASS, but no grader said PASS:
  - SV1 marked UNSURE on all three;
  - SV2 marked UNSURE on one and gave a definite label against the key on the other two.
- Neither grader made a definite error on any of the 7 shared-agreement items. SV1 made no definite error at all.

This pattern points at the packet or the key, not only at the graders. Since CALIB-R is built the same way, **the CALIB-R build (§4) is on hold** until an audit is done.

**Audit.** The executor, as R-EVAL, audits the three items:

- Is the evidence the key relies on shown in `ITEMS.csv`/`ITEMS.html`?
- Does that evidence support PASS under `CODEBOOK.md`?

Each item is classed as exactly one of:

- `KEY_SUPPORTED_EVIDENCE_IN_PACKET`
- `EVIDENCE_MISSING_FROM_PACKET`
- `KEY_NOT_SUPPORTED`

The detail goes to `EVAL\calib\CALIB_AUDIT.md`, which graders must not read. The executor prints only the three class counts.

The wave-1 scores stay as recorded. The plan owner rules on any consequence after seeing the counts.

## 6. Audit result and ruling (amendment 5, 17:20)

The audit (`EVAL\calib\CALIB_AUDIT.md`) found that none of the three missed items was valid:

| Class | Count |
|---|---|
| `KEY_SUPPORTED_EVIDENCE_IN_PACKET` | 0 |
| `EVIDENCE_MISSING_FROM_PACKET` | 2 |
| `KEY_NOT_SUPPORTED` | 1 |

**Ruling.**

1. **The three items are void as execution defects.** Two lack the evidence in the packet, and on one the key is not supported. The graders' labels on these items were reasonable responses to the defects.
2. **Wave 1 is rescored on the 7 valid items, with the same threshold of ≥ 80% matched:**
   - SV1: 7/7;
   - SV2: 7/7;
   - **both pass.**
3. **The original 7/10 record is kept, together with this rescore.** Both are reported in the thesis as a deviation: the items were voided after scoring because a disclosed audit found defects. The rule applies the same way to both graders.
4. **CALIB-R is not used.** Its 10 pairs stay locked in `CALIB_POOL` and stay excluded from G1C and G2.
5. **G1C/G2 are not yet released.** Their packets come from the same builder, so they are first audited for missing evidence (step E). Release follows only if the audit is clean or the defects are fixed.

## 7. Graders' cross-check; CALIB wave 1 closed (amendment 6, 17:40)

After scoring, SV1 and SV2 reviewed each other's CALIB labels. They report that their labels on all 10 items are justified by the evidence, and they kept written grounds. No AI or agent context has seen those notes, and none will. That follows the no-AI-grading rule: judging whether a human label is correct is grading.

**Ruling.**

1. **The cross-check is not a score.**
   - The registered reference for CALIB is the AI-built key. Graders cannot certify their own calibration.
   - The two graders also gave different labels on 2 of the 10 items. Both labels can be defensible only where the codebook boundary between FAIL ("required answer missing") and UNSURE ("evidence not enough") is unclear, and the two defective packet items are exactly such cases.
   - The official result stays at §6: **both pass, 7/7 on valid items**.
2. **The notes are recorded as a human-side attestation.** The owner keeps them outside `runs\` and gives their sha256. The executor logs the hash only. The thesis reports that a post-scoring joint review by the graders, blind to the key, is consistent with the audit.
3. **CALIB wave 1 is closed.** The count-only diagnostic in §5, combined with each grader's own labels, lets a grader infer the CALIB key after scoring. This is harmless:
   - CALIB items are excluded from G1C and G2 by definition;
   - CALIB-R keeps its own, unseen key.

   It does mean wave 1 can never be re-run.
4. **Timeline.** No re-grading is needed. The midterm report (2026-11-12) may report:
   - CALIB as scored, with the audit, the void items and the rescore;
   - wave 2 as pending the packet audit (step E).

   Wave 2 is not rushed to meet the midterm.

## 8. Confirmatory CALIB-R on a fixed packet builder (amendment 7, 18:10)

The owner asked whether a clean re-grade is better than reporting 7/7 with 3 voided items.

- **The same 3 items cannot be re-graded.** The graders now know the CALIB key pattern and have discussed the items.
- **A fresh CALIB-R on a fixed builder is worth doing**, for two reasons:
  1. it is the acceptance test of the builder fix before the 120 round-2 labels per grader;
  2. it gives a clean 10-item calibration with an unseen key.

**Counting rule, fixed now, before any CALIB-R item exists:**

1. The §6 pass stands. CALIB-R is **confirmatory and does not block**: PREREG `23` did not trigger it, because no grader failed on the valid items.
2. CALIB-R is scored with the same rule (§2.5: UNSURE = not matched; ≥ 8/10; κ).
3. **CALIB and CALIB-R are always reported together**, whatever the CALIB-R result. Neither one may be left out.
4. A CALIB-R score below 8/10 is reported as a grader-reliability limitation. It is not hidden and not re-run.

**Build requirements (executor, role R-EVAL; no paid call, container or Docker):**

1. **Root cause first.** Describe why the CALIB packet left out evidence. The fix goes in a **new** builder file. `s8_g2_packet.py` and every published packet stay unchanged.
2. **Display format.** The packet keeps the `ITEMS.html` structure that `GRADER.html` parses:
   - `<h2>` item id;
   - `<p>Task: …</p>`;
   - criterion `<p>`;
   - `<p>Workpaper: …</p>` / `<p>Binder: …</p>`;
   - evidence `<table>` with `<td>` cells.

   It also keeps the `ITEMS.csv` and template columns of `HUMAN\OUT\CALIB\`. Ids are `CALIBR-01` … `CALIBR-10`.
3. **No banned content.** No judge verdict, score, model name, condition name or prior result may appear in the packet.
4. **Evidence completeness.** No evidence cell may show a blank value unless the workbook cell is truly empty, and then it reads `(empty)`. A formula cell shows its computed value.
5. **Key from the packet only.** The key may rely only on what `ITEMS.html` shows plus `CODEBOOK.md`. Two independent R-EVAL derivations (separate subagents that do not see each other's output) each label every item PASS/FAIL.
   - **Agreement** → that label is gold.
   - **Disagreement, or the evidence does not decide** → the item is **voided before release**, and the void is recorded with its class. CALIB-R is then scored on the remaining items, with the ≥ 80% threshold. No item is replaced, because `CALIB_POOL` is locked.
6. **Acceptance checks before release.** All must pass; otherwise STOP and release nothing.
   - The item set equals `CALIB_POOL.calib_r`.
   - No overlap with CALIB, G1C or G2.
   - Every item has at least one evidence table with a non-empty value.
   - The banned-token scan is clean.
   - Every file has a sha256 in a receipt.
   - An R-EVAL completeness audit of each released item reports `KEY_SUPPORTED_EVIDENCE_IN_PACKET`.
7. **The same completeness check runs on G1C and G2** under the new builder (counts only). Any G rebuild waits for a plan-owner ruling.

The plan owner then checks structure and receipts, never content or key, and packages the grader zips. Scoring uses a plan-owner script under the same firewall as §2.6.

## 9. Step F stopped; builder v2; G packets rebuilt (amendment 8, 22:30)

**What step F produced (Codex, 21:30–21:38).**

- The §6 rescore was recorded correctly: `HUMAN\OUT\CALIB_RESULT_R34S6.json`, receipt `CALIB_WAVE1_RESCORED_R34S6`. Nothing further is needed for §6.
- `EVAL\calibr_packet.py` built `EVAL\calib\CALIBR_STAGING\` and was not released. Two of its choices were wrong:
  1. it showed whole sheets for every item, and its G audit counted any cell outside the judge's selection as missing evidence, which would flag almost every G item;
  2. its evaluator lacked `COUNTIF`, so the G audit stopped.
- No key was derived and nothing was released. `calibr_packet.py` and `CALIBR_STAGING` are kept as a record and are superseded.

**Root cause (plan owner, verified on disk; counts only).** v1 (`s8_g2_packet.py`) had two defects:

1. **Values came from the judge extraction, not the workbook.** A formula cell with no stored value was therefore shown blank.
2. **A rule-based check with no matched cell was shown as one blank row.**

The two CALIB items voided as EVIDENCE_MISSING_FROM_PACKET in §6 were single blank rows of this kind.

**The same defect is in the round-2 packets.** The dry-run audit of v1 against workbook values found:

| Packet | Items missing evidence | Hidden non-empty cells | Blank-row views | Changed values |
|---|---|---|---|---|
| G1C | 9 / 30 | 163 | 0 | 0 |
| G2 | 9 / 30 | 198 | 1 | 0 |

So G1C and G2 must not be graded as published.

**Builder v2 (`EVAL\packet_v2.py`).** Written by the plan owner. It is offline and deterministic; it changes neither `s8_g2_packet.py` nor any published packet nor any source workbook.

1. **Same cell selection as v1.** A judge-based check shows the cells the judge was given. A rule-based check shows its sheet (every non-empty row of the used range) plus its matched and context cells.
2. **Every shown value is read from the workbook.**
   - A formula with no stored value is calculated by an Excel-subset evaluator that covers all 18 functions used in these workbooks.
   - The cell shows the value followed by `[formula: …]`.
   - A non-General number format is shown as `[format: …]`.
3. **Empty cells are explicit.** An empty cell shows `(empty)`; empty or space-only text is marked as such. No evidence field may be blank.
4. **The evaluator is validated before any packet is written.** Every formula cell that has a stored value in the same workbooks must calculate to that value. Any mismatch, and any shown cell that cannot be calculated, stops the build.
5. **Dry runs (plan owner, 2026-11-10, outside the run folder).** Selftest 58/58 PASS; 22 acceptance checks pass for all three packets.

   | Packet | Evaluator vs stored values | Formula cells calculated | Largest file |
   |---|---|---|---|
   | CALIBR | 1,299 / 1,299 match | 58 | 3.4 MB |
   | G1C | 440 / 440 match | 493 | 1.3 MB |
   | G2 | 2,199 / 2,199 match | 1,292 | 3.7 MB |

   All files are under the 5 MB cap.

**Ruling.**

1. **CALIB-R** is built with `packet_v2.py build CALIBR` into `EVAL\calib\CALIBR_V2_STAGING\`.
   - The key is derived per §8 item 5. Each of the two independent R-EVAL subagents receives only copies of the staged `ITEMS.html` and `CODEBOOK.md`.
   - Each writes `EVAL\calib\key_derivation_v2_<a|b>\INPUT_RECEIPTS.json` (the sha256 of both inputs) and `DERIVATION.csv` with columns `item_id,gold,class,reason`. `class` is `KEY_SUPPORTED_EVIDENCE_IN_PACKET` with `gold` PASS/FAIL, or `UNDECIDABLE` with an empty `gold`.
   - `packet_v2.py finalize CALIBR` voids disagreements and undecidable items, writes `_key\`, re-runs the acceptance checks, logs `PACKET/CALIBR_BUILT`, and moves the packet to `HUMAN\OUT\CALIBR\`.
   - **New limit, set before any key exists:** if fewer than 5 items survive the void step, finalize stops and nothing is released; the plan owner rules.
2. **G1C and G2 are rebuilt with the same builder:**
   - `packet_v2.py build G1C` and `build G2` stage the new packets;
   - `release G1C` and `release G2` move v1 to `HUMAN\OUT\_superseded_v1\` (kept, never deleted) and put v2 in place.

   Item sets, ids, order, version mapping and codebooks are unchanged; only the evidence display is fixed. Release requires that no G label has been handed in.
3. **Order for the graders:** CALIB-R first, then round 2 on the v2 packets. Pai's held round-2 zip is rebuilt from v2 before it is sent.
4. **Disclosure.** In the thesis: v1 packet defect → CALIB items voided (§6) → builder v2 → CALIB-R as acceptance test → round 2 on v2. All counts and receipts are as logged.

**Builder at hand-off:** `EVAL\packet_v2.py` sha256 `ef7b2d6d8c9b76171c6157ba23003fafedf9248d47829f065303039e94a56ab0`. The plan owner sandbox-tested `finalize` and `release` with dummy derivations in the scratchpad, then deleted the sandbox. The executor must not edit the builder: if the sha256 differs, or any check fails, STOP and report the failing check.
