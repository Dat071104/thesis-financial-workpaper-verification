Generated: 2026-11-22T00:23:01+07:00
Author: AI session B (Codex, GPT-6, model variant and effort undisclosed)
Files produced:
- `src/d4s2/case_builder_r2.py` sha256=`9a8403d5fa3355ea20b4aa872483c2a8d15b10932a30ff6846101142eccbca30`
- `src/d4s2/case_dev_inputs_r2.py` sha256=`19496463d0d329005782f044e7b85206a1b2f81f10978a3484c060959b1e2c3d`
- `src/d4s2/case_score_r2.py` sha256=`4477ea28d42cca6cfc14d39fcd8f3651086626abfeb5a181be2cf8c80526f619`
- `src/d4s2/case_dev_r2.py` sha256=`8cf54b767bc46a5d32fea896ff7685e8b2f3d8573a4fcd4544f043aab78e2cfe`
- `tests/spike/test_case_builder_r2.py` sha256=`315c974965f41126a3de148e32951221cbb949fb77dd22f09712d7dfbe34fcc1`
- `build/spike/CASE_BUILDER_PROVENANCE.md` sha256=`202fae2d7db98f168a57737a7a81f644bf8d9b49e91b36258290e04a74d5ec16`
- `build/spike/handwritten_cases/README.md` sha256=`9590c107b08c4274f03085b93e72fbb0a519848eddb45f94fe1e336de819b734`
- `build/spike/part_d_dev_r2/MANIFEST.sha256` sha256=`6547faf717eb240a7c7c3d865e33daa922990b1ceb75b28fad689fbd417f2cbe`

# Part D run 2 lock

**Status:** revised for Dat's R1-1 to R1-7 review of 22 Nov. The held-out script and its DEV rehearsal must be reviewed before R1 can pass. The protocol below governs the once-only run after R1 and freeze.

## Selection and eligibility

- **Primary:** CR-06, first six structurally eligible cells per family and binder by invoice number or SKU, inside the audited fiscal-year scope. **Sensitivity:** original Part B selection, the same first-six cap and ordering without the fiscal-year filter. Use the same binders for both. Retain both labels for intersecting packs and report each selection separately. The Phase C label remains NARROW under the Step 3 decision.
- Keep the first six before testing mappability and do not replace excluded cells. Apply the existing pack builder and masking checks. Report unmapped cells by reason.
- Run the unchanged solver on every built pack. For held-out, apply the frozen SOLVABILITY_RULES.md value and citation checks with the pack builder's reference supplied in memory to `audited_cases`. A solver ANSWER by itself does not qualify. Record every audit class. Generate cases only for SOLVED_MATCH. Report ARITHMETIC_DEGENERATE separately and exclude it from case generation.
- A pack-builder exception is `BUILDER_EXCLUDED`; a masking violation is `MASKING_EXCLUDED`. Record each as a funnel row with its reason and continue with the other packs. Do not replace the selected cell. This applies in the DEV rehearsal and the once-only held-out run.
- Each claim records the requested field. For COMPUTED AGGREGATE, preserve the target field and the checker-facing operand column as distinct fields. Supply the requested field to the actual v1 call in both the decision and the candidate payload. Use the frozen checks and exclude scoring labels from checker inputs.

## Cases per eligible cell

| Case | COPY | AGGREGATE | ARITHMETIC | Specification |
| --- | --- | --- | --- | --- |
| `real_support` | VALUE | COMPUTED | COMPUTED | True claim with all displayed operands. AGGREGATE sums each operand exactly once. ARITHMETIC binds Gross, Discounts, Freight, Rebate and Taxes and computes Gross − Discounts + Freight − Rebate + Taxes. |
| `real_operand` | — | VALUE | VALUE | True isolated claim about the first displayed operand, with that operand's field requested. |
| `wrong_account` | VALUE | COMPUTED | COMPUTED | Claim identifies a different same-format key, with the source evidence unchanged. |
| `wrong_period` | VALUE | COMPUTED | COMPUTED | Claim moves the fiscal-year label forward one year and the source period stays fixed. |
| `wrong_column` | VALUE | COMPUTED | COMPUTED | Substitute the first citation with a different equal-valued column on the same row. Prefer an existing equal-valued numeric column outside the operand set, otherwise insert a synthetic Control amount cell. The requested field and numeric claim stay fixed. Record the cell origin. |
| `nearby_number` | VALUE | COMPUTED | COMPUTED | Put the first operand plus one in an adjacent fixture column. Keep the citation address on the original column and quote the adjacent value. Adjust the claim's numeric value accordingly. |
| `far_label` | VALUE | COMPUTED | COMPUTED | Cite the first displayed distractor row with the operand's column, place the target key in title context, and recompute from the substituted evidence. |
| `single_input` | — | COMPUTED | COMPUTED | Cite a single displayed input as the computation. |
| `sibling_account` | VALUE | COMPUTED | COMPUTED | Attach a conflicting explicit Account label to the first cited row's structured header while keeping the claim's account fixed. This is an interface-conformance check, not independent FAB evidence. |
| **Cases per cell per selection** | **7** | **9** | **9** | No sampling of generated cases once a cell qualifies. |

The synthetic fixtures are applied after the clean pack receives its solver classification. Real FAB packs have no displayed account label; `sibling_account` uses the optional header/account interface described by session A, which session B knew from its report. Keep this case in the raw family table, but exclude it from the primary matrix and every headline aggregate. The 20 handwritten slots are independent diagnostics with pre-recorded truth and are outside the generated table denominators. See `handwritten_cases/README.md`.

## Tables and denominator rules

1. Pack funnel by selection, industry, family, and solver class. Show builder-unmapped, `BUILDER_EXCLUDED`, `MASKING_EXCLUDED`, and ARITHMETIC_DEGENERATE separately, with reasons for exclusions.
2. The **primary result** is the checker × case type × VALUE/COMPUTED × selection matrix: cases, accepted, rejected, errors and error rate. Repeat it by family and show empty cells. Errors are false accepts for decoys and false rejects for genuine cases. Use supported cases in each group as the denominator. `sibling_account` appears only in the raw family table as an interface-conformance diagnostic.
3. Apply one capability rule in every headline row: v1.5 × COMPUTED, v2 × ARITHMETIC × COMPUTED, and v2.1 × VALUE × ARITHMETIC are **not supported**, with no error rate and no contribution to headline denominators. Keep their raw decisions and counts in the family table. In particular, isolated Gross VALUE claims under an ARITHMETIC Total task are not v2.1 headline false rejects, and full ARITHMETIC formulas are not v2 headline false rejects.
4. Summarize false accepts per false case and false rejects per true case by checker, selection and evidence type, excluding `sibling_account` and unsupported cells from the headline aggregates. Show a separate, clearly labeled diagnostic aggregate **with and without** `sibling_account`; the inclusive value is not a headline result. All aggregate rates are mix-dependent: changing the constructed case-type proportions changes the rate even if the checker is unchanged.
5. Explain each case type beside the matrix. `real_support` tests complete genuine support; `real_operand` tests a visible isolated operand; `wrong_account` and `wrong_period` change the claim rather than the evidence and test claim-task agreement, not citation binding; `wrong_column` tests cited-field binding; `nearby_number` tests quote/value binding; `far_label` tests row identity against title context; `single_input` tests operand completeness; `sibling_account` tests the optional account/header interface.
6. Show **up to ten** observed counterexamples per checker, taking the first error per case type, selection and family in deterministic case order, then filling from remaining errors in that order. If none exist, write **"none observed"**. Give stable case IDs, truth, decisions, requested fields and citations. The held-out report is descriptive, with no pass threshold.
7. Document seed attempts and replacements, code and data receipts, and limitations. Rates describe constructed synthetic cases. The two selections can share cells, and original scope can retain prior-year invoices that fiscal-period binding rejects. The two columns in the wrong-column control are separately addressable, even when a synthetic fixture supplies the equal-valued alternative. These rates do not estimate errors on external audit work. Preserve the committed DEV assay and raw tables as reviewed; these revised presentation rules govern the run-2 report.

## R1, freeze and once-only execution

- Before re-requesting R1, write and commit the held-out execution script. It must enforce the seed range in its own code; log every generation attempt durably before advancing; keep binders and results outside `spike_out/dev/`; refuse an existing output folder; continue after individual pack exclusions; and use the same case, scoring and table functions as DEV. Its held-out mode refuses to start unless `GATES.md` contains a line **beginning** `GATE R1 PASSED` and every hash in `CHECKER_FREEZE_R2.json` matches. Its `--rehearsal-dev` mode needs no pass or freeze: it regenerates no seed, rebuilds packs from the 20 registered DEV binders, and uses pack-builder references in memory. The rehearsal must reproduce the committed `pack_funnel.csv`, `checker_table.csv` and `checker_table_by_family.csv` byte for byte, plus the same 3,707 case IDs with identical case and decision records (order-insensitive). Commit only the rehearsal counts and hashes as its receipt.
- Before any held-out seed, Claude's written R1 pass must appear in `GATES.md`. After approval, Pai freezes the already committed, reviewed execution code without changing its logic. The freeze commit adds `-text` entries to `.gitattributes` for `src/d4s2/checker_v21.py`, `src/d4s2/case_builder_r2.py`, `src/d4s2/case_score_r2.py`, `src/d4s2/case_dev_inputs_r2.py`, and the held-out script. Then `CHECKER_FREEZE_R2.json` records that commit, the exact lock SHA-256 and hashes of the **committed LF bytes** of every frozen file. Cover the four checker entry points, the held-out script, the case builder and scoring projection, the frozen solver, and all pack, reference, DEV table and execution code used for the run. Verify the freeze before the first attempt.
- Run 2 uses **one shared counter** for seeds 7,100,230–7,100,259. Start at 7,100,230 and generate manufacturing until five binders succeed. Then generate staffing-services from the next unused seed until five succeed. Every attempt, including a generation failure, consumes that seed; never reuse or replace it silently. Stop if the counter passes 7,100,259. Log each industry, seed, failure or success and its reason or receipt, flushing before the next attempt. Any partial execution and its receipts must be preserved for review before any further attempt.
- Score v1, v1.5, v2 and v2.1 on the single held-out execution, with the v1.5 support rule above. Preserve exact case and decision bytes, zip the retained artifacts, commit the zip SHA-256 and hand the zip to Dat. Make no code or protocol change in response to held-out results.
- Future AI-assisted commits include a `Co-Authored-By` trailer. Keep all earlier commits unchanged; do not rewrite history.

## D-36 and run 1

Run 1 is superseded. It remains available on `spike-p-gen-1-run1` at `1576a8c`, with its own seeds and results. Run 2 addresses the missing pre-run lock, the original wrong-column projection, solver eligibility, supported-type denominators, and case-builder independence. Never regenerate run-1 held-out seeds 7,100,200–7,100,211. Show the run-1 counts for historical context only and keep them out of run-2 denominators. This records the Q1 protocol for D-36. Dat owns the Q7 deviation register entry.

## Q1 checklist at R1

| Item | Status | Evidence |
| --- | --- | --- |
| Independent builder, frozen solver, field binding, same-value wrong-column control, labels and ARITHMETIC | Complete for DEV | `src/d4s2/case_builder_r2.py`, `case_dev_inputs_r2.py`, `case_score_r2.py`, `tests/spike/test_case_builder_r2.py` |
| Exact session-B inputs and independence declaration | Complete with R1-2 disclosure | `CASE_BUILDER_PROVENANCE.md` |
| DEV counts and rates, up to ten counterexamples per checker, handwritten slots | Raw DEV evidence accepted; revised headline rules above apply to run 2 | `part_d_dev_r2/DEV_REPORT.md`, `part_d_dev_r2/checker_table.csv`, `part_d_dev_r2/counterexamples.csv`, `handwritten_cases/README.md` |
| Lock, held-out script and DEV rehearsal, R1 request | Revised lock; script and rehearsal pending | `PART_D_LOCK.md`, `GATES.md` |
| Freeze, one held-out run, zip and report | Pending R1 | Review sequence above |
