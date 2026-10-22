# PROMPT: Sol (gpt-6.1-sol) as controller of D4 PREP-1b (addendum). $0. Workers are gpt-6-luna subagents.

> **Written by:** Claude (plan owner), 2026-10-09.
> **Sent by:** the owner (decision OD-3 in `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md`).
>
> **Why this exists:** Amendment A1 (plan v3) added B2-LV, MERGE-AGENT, the M_R arm, a typed evidence contract, and a pre-registered augmentation branch. PREREG v2 needs five facts that PREP-1 did not collect. PREP-1b collects them. It changes no method, gate or threshold.
>
> **Repo:** `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\`. Plan context (read-only): `01_PLAN_LOI_D4.md` v3, `02_REGISTRY_LOI_D4.md` v3, `04_…A1.md`.
>
> **Skills:** same as PREP-1, in `<repo>\.agents\skills\`: `d4-workspace-rules`, `d4-coordinator-verify`, `d4-receipts-manifest`, `d4-lit-collision-audit`, `d4-fab-harness-facts`.

---

## 0. Roles

Same as PREP-1 (`03_PROMPT_SOL_PREP1_COORDINATOR.md` §0):
- **You = Sol (`gpt-6.1-sol`)**: controller, verifier, and writer of the final report.
  - You never redesign the method, baselines or gates. Anything that looks wrong becomes a finding (§5).
- **Workers:** always `gpt-6-luna`; you choose each worker's effort.
  - No recursive spawning.
  - At most 4 workers run at the same time.
  - Each output folder has exactly one writer.
- **Session:** new thread; persistent memory OFF. Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`.

## 1. Hard rules (any breach → stop and report)

1. **$0.**
   - No LLM or provider API calls of any kind.
   - No Docker, no replay, no grading, no agent runs.
   - Web search and fetch are allowed only for T1b.
   - `pip install` of pure-Python readers (`pypdf`, `openpyxl`) is allowed, into a temporary venv **outside** the repo.
2. **Credentials.** Never read, print, copy or transmit `.env` or any credential.
3. **Read-only:** everything except the output folders in rule 4. Inside the repo, files `00_`–`05_`, `README.md`, `.gitignore`, `.agents\` and `PREP1\` are read-only.
4. **Output folders (the only writable places):**
   - `<repo>\PREP1B\`, with subfolders `LIT_ADD\`, `AUG\`, `EVID\`, `TEMPLATE\`, `SKILLFIX\`;
   - `<repo>\_handoff\`, for the zip only.

   Repo hygiene: text outputs only, each file ≤ 5 MB; never copy FAB data into the repo.
5. **No outcomes, no W0.**
   - Never open any W0 workbook (`review_tasks\*\environment\…`), any `tests\` folder, rubric, gold, judge output or score field.
   - In Parquet files, read the schema and non-outcome columns only. Any column whose name suggests score, pass, grade, reward, result or rubric is **not** read.
6. **Labels:** `V`, `V-pdf`, `U`, `NOT VERIFIED`, exactly as in PREP-1.
7. **Caps.**
   - Total wall time ≤ 3 h.
   - T1b ≤ 25 web queries and ≤ 40 fetches.

## 2. Inputs (read-only)

| What | Path |
|---|---|
| FAB data | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\` (`tasks\`, `inputs\`, `data\*.parquet`) |
| FAB code | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\` |
| Completion trajectories | `D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY\data_completion\` |
| P0 replay receipts | `D:\GRADUATION_THESIS\FAB_P0_2026-10-06\` (A1 replay reports only) |
| Split | `<repo>\PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json` |
| PREP-1 collision audit | `<repo>\PREP1\LIT\` |

## 3. Tasks

All task paths below are relative to `<repo>\PREP1B\`.

### T1b: collision addendum and component map → `LIT_ADD\`

**Must check (primary text).** Each title below is REPORTED by Claude from memory and must be verified:
- RARR (Gao et al., ACL 2023);
- CRITIC (Gou et al., ICLR 2024);
- Verify-and-Edit (Zhao et al., ACL 2023);
- "Large Language Models Cannot Self-Correct Reasoning Yet" (Huang et al., ICLR 2024);
- "When Can LLMs Actually Correct Their Own Mistakes?" (Kamoi et al., TACL 2024);
- ALCE (Gao et al., EMNLP 2023);
- LLM-Blender (Jiang et al., ACL 2023);
- Universal Self-Consistency (Chen et al., 2023);
- Cameron & Miller, "A Practitioner's Guide to Cluster-Robust Inference" (JHR 2015): only the few-clusters / wild-cluster-bootstrap recommendation.

**New query families (≥ 12 queries in total):**

| Family | Topics |
|---|---|
| (q9) Regenerate-and-diff | independent regeneration and diffing to detect errors in tables or spreadsheets |
| (q10) Evidence-gated editing | attribution-preserving revision; edit only when evidence supports it |
| (q11) Second-line verification | verifying an already-reviewed LLM artifact (review → independent check) |

**Outputs:**
1. `collision_addendum.csv`, with the same columns as PREP-1 `collision_table.csv`.
2. `COMPONENT_MAP.md`. For each method component, list:
   - the prior works that cover it;
   - which registry condition operationalizes it as a baseline;
   - the novelty statement it weakens.

   The components are:
   - C1 independent reconstruction;
   - C2 cell-discrepancy blocks;
   - C3 provenance-blinded A/B adjudication with evidence;
   - C4 typed evidence contract + deterministic citation check;
   - C5 preservation and escalation;
   - C6 applying the verifier to an already-reviewed artifact (M_R).

**Do not issue a KILL verdict from literature absence.** Under A1, the combination's value is decided empirically by H2 and the component contrasts. Report only:
- a SAME-METHOD hit for a full component chain, if one is found;
- otherwise, the component map.

### T8: augmentation feasibility (metadata only) → `AUG\`

For every **FINAL** task (22, from the split manifest):

1. **Run counts.** Count the published completion runs by model, effort and attempt, from metadata only.
2. **Where the workbook lives.** Is the final output workbook stored as a binary artifact anywhere in the released data or trajectories, or is it recoverable **only** by replaying commands? Give exact paths or field names. Do not open workbook contents.
3. **Replay fidelity precedent.** Summarize the replay-fidelity receipts already measured in P0 (A1): clean rate, failure classes, and the run types they cover. Quote file paths. Do not re-run anything.
4. **Draw the AUG rule.** Write the exact draw rule implementing FAB's rule ("randomly chosen model from the main experiments") with seed 20261014. Run it on metadata only, for K_aug ∈ {1, 2, 3}. Save the code with its sha256.
5. **Cost comparison** (INFERENCE):
   - (1) replay route: Docker hours, $0 agent;
   - (2) new completions by a non-luna model, using PREP-1 T7 medians.

**Outputs:** `AUG_FEASIBILITY.md`, `aug_counts.csv`, `AUG_DRAW.py`, `aug_draw_K123.json`.

### T9: evidence extractability (D only) → `EVID\`

1. **Inventory.** Per binder, list file-type counts. Cross-check Claude's count: 684 PDF, 336 xlsx, 3 csv, 5 txt, 1 docx (1,029 total).
2. **PDF sample.** Take 30 PDFs (seed 20261009, stratified by binder) and extract text with `pypdf`. Per file, report:
   - pages with non-empty text;
   - whether numbers survive extraction (e.g. `1,234.56`, `(1,234)`, `%`);
   - whether table rows stay on one line;
   - any garbling.
3. **xlsx sample.** Take 10 xlsx files (same seed). Per file, report:
   - sheet names;
   - header-row detection;
   - whether labels and periods sit in the same row as values. This is what the VALUE context check (plan §2.3) needs.
4. **Verdict.** Is a deterministic quote check + VALUE context check feasible on this D? List the failure modes it would hit.

**Outputs:** `EVID_REPORT.md`, `evid_sample.csv`, the script and its sha256.

### T10: template profile (T only) → `TEMPLATE\`

Use the 45 completion templates: `tasks\<base>\environment\workspace\<artifact>`. They are byte-identical to the review blank templates (PREP-1 T3).

Per template, report:
- sheets;
- count of blank input cells in the answer region;
- count of formula cells;
- count of label cells;
- candidate key columns (header and label heuristics);
- unit/scale declarations in headers ("in thousands", "000s");
- percent-formatted cells;
- duplicate label values within a key column.

This sizes the B2-LV check units and tests the alignment-key heuristics (plan §2.2).

**Outputs:** `TEMPLATE_PROFILE.csv`, `TEMPLATE_REPORT.md`, the script and its sha256.

### T11: skill and reference fixes (proposals only) → `SKILLFIX\`

1. **R11.** Write `SKILL_PATCH_R11.md`: a proposed unified diff for `.agents\skills\d4-fab-harness-facts\SKILL.md`, correcting the routing description (Claude-* goes through LiteLLM, not a direct Anthropic SDK). Cite `llms.py` line references. **Do not edit the skill.**
2. **R12.** Write `STALE_REFERENCES.md`: every place in `01`/`02`/`03`/`.agents\` that still uses pre-A1 names (B2, NAIVE-MERGE as competitor, ABL-PRES, ABL-ESC, ε_KR rule, percentile as primary). Give file:line for each.

## 4. Your verification duties (Sol)

| Task | Check |
|---|---|
| T1b | Re-open the primary source of every SAME-METHOD row, plus 3 random others |
| T8 | Recompute the counts for 3 random FINAL tasks; re-run `AUG_DRAW.py` and confirm identical output |
| T9 | Re-extract 5 of the sampled PDFs yourself |
| T10 | Re-profile 3 random templates |
| T11 | Open each cited `llms.py` line |
| Rules | Confirm no hard rule was broken |

A failed check sends the task back **once**. A second failure marks the task `UNVERIFIED`.

## 5. Deliverables (you write these)

1. **`PREP1B\00_PREP1B_REPORT.md`:** one section per task with its verdict, plus blockers.
2. **`PREP1B\01_SOL_FINDINGS.md`:** findings in `[ID] | BLOCKER/MAJOR/MINOR | file:section | issue | concrete fix | consequence`, then the verification table and a verdict **PREP-1b PASS / PASS WITH ISSUES / FAIL**.
3. **Packaging**, run from the repo root:
   `python .agents/skills/d4-receipts-manifest/scripts/make_manifest.py PREP1B --zip _handoff/FAB_D4_PREP1B_<YYYY-MM-DD>.zip`

**Final chat reply (≤ 200 words):**
- zip path and sha256;
- verdict;
- any SAME-METHOD full-chain hit;
- AUG source feasibility in one line;
- D extractability in one line;
- median B2-LV check units per template;
- blockers.

Then **STOP**. The owner relays the zip to Claude.
