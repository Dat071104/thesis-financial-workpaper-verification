# Part D — frozen checker comparison

**Result: complete for the specified checker assay.** The v1, v1.5, and v2 checkers were compared once on 752 held-out cases from ten successful binders after the code and hashes were frozen.

| Checker | Wrong claims accepted | Genuine claims rejected |
|---|---:|---:|
| v1 | 376 / 594 | 0 / 158 |
| v1.5 | 0 / 594 | 49 / 158 |
| v2 | 0 / 594 | 0 / 158 |

All v1.5 rejections were computed claims, which are outside its copied-value contract. The v2 gain over v1.5 on this suite is confined to computed support. The constructed synthetic cases do not estimate a live-audit error rate, and ARITHMETIC is outside this assay. There is no declared pass threshold.

See the [detailed Part D report](../CHECKER_PART_D_REPORT.md), [results by case type](../CHECKER_HELDOUT.md), and [freeze receipt](../CHECKER_FREEZE.json). The Part D tests and freeze verification passed; the broader suite had four failures caused by missing ignored Part C artifacts in this checkout.
