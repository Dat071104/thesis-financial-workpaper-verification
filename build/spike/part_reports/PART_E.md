# Part E — capacity and prepared trial

**Result: complete for the no-cost preparation.** The paid two-preparer pilot has not run and still needs the owner's separate GO.

The original DEV generation record averages **36.5 seconds per manufacturing binder** and **23.7 seconds per staffing binder**. A later warm-cache rerun averaged 16.0 and 12.0 seconds; the two protocols are reported separately. The PRIMARY selection yielded 117 usable nondegenerate solved cells over ten manufacturing binders (11.7 each) and 60 over ten staffing binders (6.0 each). Every observed primary binder had at least six such cells. [Capacity detail](../PART_E_CAPACITY.md) and [per-binder table](../PART_E_PER_BINDER.csv) contain the timing and family breakdowns.

With 30 TEST binders per industry, the combined observed generation success of 31/33 per industry gives an estimate of **32 generation attempts per industry**, 64 total, to obtain 60 eligible binders. With 1,000 training cells per industry, the mean primary usable-cell yields imply **86 manufacturing and 167 staffing successful binders**, or about **92 and 178 generation attempts** after the same observed failure adjustment. These are planning estimates from small samples, not sample-size guarantees. The secondary CR-06 yield is tabulated separately and does not change the primary NARROW label.

The [100-pack trial package](../trial/README.md) fixes a reproducible primary-only selection, prompt, two-model runner with a `$3.00` code-side spend gate, and exact-value/citation scorer. It proposes a DeepSeek model and a Google model from current OpenRouter listings; availability and prices must be rechecked before any paid run. Answers stay under ignored `private/`. The offline fake-model run completed **200/200 slots** with no network or API call. Its 200 abstentions verify plumbing and are not a preparer-error estimate.

Verification: six focused Part E tests and Ruff pass. Rebuilding the capacity and trial package twice produced identical hashes for all six checked output files. The recorded Part D checker and assay hashes still match their freeze receipt. No real model call was made.
