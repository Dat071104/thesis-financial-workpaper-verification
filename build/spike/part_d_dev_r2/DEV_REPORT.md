Generated: 2026-11-22T00:22:01+07:00
Author: AI session B (Codex, GPT-6, model variant and effort undisclosed)
Files produced:
- `checker_table.csv` sha256=`c5dc21e5913e3ac81cc18a9342f0f386e18e268bbde6c646a9966170db8bbd78`
- `checker_table_by_family.csv` sha256=`fc52e18143a7196a8ab6e4a55773871ba7c8660717c14ccdb56c06be32c7039a`
- `counterexamples.csv` sha256=`2bacd5f271172ab1c0a4266457c909198da14ea7d92785790a8f2a2fa9a3b270`
- `dev_case_receipts.csv` sha256=`fe2534a4e83b888490d8fd83420914285444be716c73320cce22e89b0c84a1ff`
- `pack_funnel.csv` sha256=`21e1ba712204c6b9c30a4837dbf0a9251ae10fe30687872ba742192e78fc8bc0`
- `summary.json` sha256=`8a2b645b92317ae7b3b116df346eb863ee07ea9add83a35b09a9c0d47a24b653`
- `verification.txt` sha256=`47d14a0dcad0b41adf023d68125b683b7c8be36da9a257b90a4af70f9022b6f7`

# Part D run 2 DEV assay

**V.** The frozen solver ran on all 594 registered selection-tagged packs. CR-06 is primary. The original selection is a sensitivity analysis. The two selections share 117 payloads and retain separate denominators.

| Selection | Kept cells | Built packs | SOLVED_MATCH | Ambiguous | Degenerate SOLVED_MATCH | Eligible packs | DEV cases |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CR-06 | 357 | 357 | 344 | 13 | 72 | 272 | 2,234 |
| Original | 357 | 237 | 237 | 0 | 60 | 177 | 1,473 |

The 120 original-selection unmapped cells were manufacturing ARITHMETIC and staffing COPY (60 in each family). Counts are from the published pack funnel and solvability audit. Each DEV payload matched its registered hash. The checkout had 357 CR-06 payloads. Session B reused 117 of those payloads byte for byte for the original selection and recovered its remaining 120 payloads from delivered workbooks. The published per-pack audit class and fresh frozen-solver output determine eligibility. Cases were generated from 167 COPY, 234 AGGREGATE and 48 ARITHMETIC selection-tagged packs after excluding ambiguous and degenerate packs.

## Checker results

| Checker | Selection | Claim type | False accepts / false cases | False rejects / true cases |
| --- | --- | --- | --- | --- |
| v1 | cr06 | VALUE | 321 / 642 (50.0%) | 0 / 272 (0.0%) |
| v1 | cr06 | COMPUTED | 660 / 1155 (57.1%) | 0 / 165 (0.0%) |
| v1 | original | VALUE | 180 / 360 (50.0%) | 0 / 177 (0.0%) |
| v1 | original | COMPUTED | 468 / 819 (57.1%) | 0 / 117 (0.0%) |
| v1.5 | cr06 | VALUE | 107 / 642 (16.7%) | 0 / 272 (0.0%) |
| v1.5 | cr06 | COMPUTED | not supported | not supported |
| v1.5 | original | VALUE | 0 / 360 (0.0%) | 60 / 177 (33.9%) |
| v1.5 | original | COMPUTED | not supported | not supported |
| v2 | cr06 | VALUE | 107 / 642 (16.7%) | 0 / 272 (0.0%) |
| v2 | cr06 | COMPUTED | 117 / 1155 (10.1%) | 48 / 165 (29.1%) |
| v2 | original | VALUE | 0 / 360 (0.0%) | 60 / 177 (33.9%) |
| v2 | original | COMPUTED | 117 / 819 (14.3%) | 0 / 117 (0.0%) |
| v2.1 | cr06 | VALUE | 0 / 642 (0.0%) | 48 / 272 (17.6%) |
| v2.1 | cr06 | COMPUTED | 0 / 1155 (0.0%) | 0 / 165 (0.0%) |
| v2.1 | original | VALUE | 0 / 360 (0.0%) | 60 / 177 (33.9%) |
| v2.1 | original | COMPUTED | 0 / 819 (0.0%) | 0 / 117 (0.0%) |

The full [checker × case type × claim type × selection table](checker_table.csv) and the [family breakdown](checker_table_by_family.csv) give counts and error percentages for each group. The [counterexamples](counterexamples.csv) identify ten observed discrepancies per checker. The [pack funnel](pack_funnel.csv) retains the per-family and industry counts, and the [summary JSON](summary.json) records the aggregate denominators.

- **Equal-value wrong columns.** All 449 controls used a synthetic, separately addressable **Control amount** cell holding the same value as the first genuine operand. v1 received the requested field and accepted 449/449 controls. v1.5 rejected all 167 supported VALUE controls. v2 and v2.1 rejected all 449.
- **Full formula and isolated operand.** v2 rejected the 48 genuine ARITHMETIC computations, which require the v2.1 formula contract. v2.1 accepted all 48 and rejected the 48 isolated Gross VALUE claims under ARITHMETIC task context. Those VALUE claims assert only the displayed operand and are a distinct diagnostic.
- **Original scope.** v1.5, v2 and v2.1 each rejected the 60 true manufacturing COPY cases selected outside the fiscal-year scope by the original rule. This is the observed effect of scoring original-selection evidence with fiscal-period binding.
- **Sibling account.** v2.1 rejected all 449 structured sibling-account controls. Q1 uses constructed wrong-citation cases, including synthetic columns and header context. These rates describe this assay.

## Reproduce and verify

From the repository root with the registered delivered DEV binders, CR-06 payloads and pinned FAB Python available:

```powershell
$env:PYTHONPATH='src'
$env:PYTHONUTF8='1'
& '_upstream/fab/.venv/Scripts/python.exe' -B -m d4s2.case_dev_r2 --local-output '_handoff/part_d_dev_r2'
```

The checkout denied writes under `spike_out`. This run wrote the 38 full case shards and the decision shard to ignored `_handoff/part_d_dev_r2/`. [DEV receipts](dev_case_receipts.csv) identify every shard by row count and SHA-256. [Verification](verification.txt) records 32 passing focused tests, a clean Ruff check and independent checks of the published artifacts. No new binder seed was generated. The 20 handwritten slots are described in [the format and slot README](../handwritten_cases/README.md).
