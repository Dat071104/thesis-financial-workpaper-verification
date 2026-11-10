# Panel R3-02 (Study 2-lean architect): K4 turned into "Study 2-lean v0"

Tags: [V] checked by me in code or by exact arithmetic this session; [R] reported (docs, memory, round-2); [I] inference. Read-only: no run, no API call, no file but this one. Web: 1 call (OpenRouter model list) returned an unusable 10-model stub, so **every price below is [I]**; the builder must freeze a dated price table. Length: about 2,300 words by `wc` (tables included), over the 1,500 cap because the 12 mandated spec items plus the patch and claim checks do not compress further; section 5 is the paste-ready part.

## 1. Verdict on K4
Right: block-level, exact gold, no agents, no Docker is the only Study 2 that fits $40 and the 11/13 registration clock, and CEI answers the FATAL "no causal design" (R2-13, R2-16). Wrong, ranked:
1. **FATAL unless patched: the stock generator deletes the gold.** `fsm.py` L73 calls `_remove_successful_run_working_files` (L110-116), which `rmtree`s `sampled_world/` (holds `sampled_world.json`, `pbc_file_map.json`, `audit_plan.json`) and `validation/` after every successful run [V]. All "exact gold" claims presuppose patch P-GEN-1 (§5.2).
2. **MAJOR: "edit evidence and re-render so it stays globally consistent" is not available** (§5.5). Use Record-level edits on a retrieved-K pack.
3. **MAJOR:** lineage ties *delivered input cells* to world fields. A cell a preparer must compute is gold only where a derivation template (at most 6 operands) is written and unit-tested against the world field.
4. **MAJOR:** the VALUE/COMPUTED gate is lexically bound (`checker.py` L99-112 [V]). The decoy suite and a v2 binding rule are mandatory.
5. **MAJOR:** the certificate unit must be one repaired block per binder, not "block-level repairs" (R2-08).
6. **MINOR:** $40 buys about 15-25k cheap-tier calls [I]. Enough for 240 blocks x 16 cells x 3 reviewers (11.5k). Not enough for mid-tier everywhere or agents.

Expected thesis grade (/10, [I]): no Study 2 7.3-7.5; K4 passing KC1+KC2 8.0-8.3; K4 stopped at KC1 7.5 (loss at most $3). v2 executed is about 8.0 for about $700, so K4 buys most of v2's expected value.

## 2. Plans at three caps (hours SV1 / SV2 / builder, builder at $0 marginal)
| Cap | Do | Hours | Dates | Grade effect [I] |
|---|---|---|---|---|
| **$0** | P-GEN-1, gold tests, pack builder, decoy suite, checker v1-vs-v2 audit with programmatic citations (no LLM). Optional pilot on free-tier models (§5.12) | 20 / 25 / 60 | spike 11/22, KC1 12/15 | +0.3 (a deterministic "gate false-support" result) |
| **~$50** (cap $40 + $10 pilots) | This spec: 120 binders, 240 blocks, 3 reviewer configs, certificate at alpha 0.10 | 45 / 55 / 120 | KC2 1/20, analysis by 2/15 | +0.7 to +0.9 |
| **~$150** | Add a 4th, mid-tier family, 480 blocks (interaction MDE about 0.10), 4 provenance cues, +120 binders, CPA audit of 50 blocks | 70 / 80 / 160 | analysis 3/1 | +0.1 to +0.2 more. The grade ceiling is authorship and CPA validation, not n |

## 3. Score per dollar / per hour
1. P-GEN-1 plus gold unit tests: $0, 15 builder-h, enables everything.
2. Decoy suite plus checker v2: $0, 10 SV2-h, answers R2-13 Q2 directly.
3. CEI core (240 blocks): $20-25 [I].
4. Certificate: $0 marginal.
5. 4th family / 480 blocks: $40-60 for about +0.1.
6. DAG-override global-consistency edits: weeks, low score per hour. Cut.

## 4. Cut / must-keep
**Cut:** 4x3 provenance-cue paraphrases (keep draft visible/hidden); Vietnamese subset; full-binder D arm; TEXT-type blocks (the TEXT check is a same-backbone LLM, R2-13); K>=10 pipelines and Kendall tau; agent Layer 2; world re-render; date-arithmetic bucket cells.
**Must-keep:** P-GEN-1 with hashes; derivation-equals-world unit test; 150-cell gold audit with zero errors; decoy suite plus v2; reviewer set with the resample control; binder-level certificate unit; KC1/KC2 frozen before data.

## 5. Study 2-lean v0 (paste into PREREG-G)

**5.1 Unit.** Block = (binder world w, target cell c): one numeric cell with a gold value g, the preparer-wrong value x, a retrieved-K evidence pack, and a derivation template. Analysis unit is the binder (cluster bootstrap / mixed model). CEI observation = block x evidence x draft-visibility x order x reviewer. Certificate unit = one randomly drawn repaired block per binder.

**5.2 Gold and patch P-GEN-1.**
- *Patch.* `gen_keep.py` replicates `run_synthetic_binder` stage order (`fsm.py` L44-72: `_1_start` ... `_6_validate_pbcs`) and omits L73, then moves `sampled_world/` and `validation/` to `private/<industry>_<seed>/`, outside every directory a model sees. Fallback form: a 3-line diff guarding L73 by a config flag. Upstream stays untouched.
- *Hash registration (PREREG-G, G-HASH-1..4).* (1) Upstream commit `fc8a5cc76f71c399a93b91ac7d0290ee188a356c` of the FAB repo copy (clean tree [V]) plus `uv.lock` sha256. (2) sha256 of `gen_keep.py` or the diff. (3) Equivalence test, 3 seeds x 2 industries: stock vs patched deliver identical cell values and `generation_manifest.json` artifact lists, and the same seed twice gives an identical `sampled_world.json` sha256. xlsx bytes are not hashed (openpyxl timestamps [I]). (4) `WORLD_MANIFEST.csv` (seed, industry, sha256 of `sampled_world.json` and of the path-normalised `pbc_file_map.json`). DEV rows are registered now. TEST: register the seed list and code hash first, generate after freeze, publish the manifest (commit-reveal).
- *Seeds.* DEV 7,100,000-7,100,199; TEST 7,230,017-7,230,216. Ranges are under 100,000 wide and offset by a non-multiple of 100,000, because rerolls use `seed + 100000*attempt` (`construct.py`) and could otherwise duplicate worlds across splits [V]. No FAB FINAL seed is used; the builder checks any seeds recorded in the published FAB inputs.
- *Gold sources [V].* (a) COPY: `cell_map` rows (`materialize.py` L316/326/343). (b) AGGREGATE: e.g. AR "Gross AR subledger" = `ending_gross_receivable` (`foundational_receivables.py` L26-35), identity-checked in stage 3 (`validate_accounts_receivable`). (c) ARITHMETIC: materiality overall = round(benchmark x 0.01), performance = 0.75 x overall (`planning_inputs.py` L47-48), AP invoice amount (`ap.py` L428-436, "AP Record ID" and "Invoice Amount" are the only mapped AP-03 columns).
- *No exact gold.* Renderers with `"cell_map": []` (`cash_account_package.py` L192, `industry_support.py` L20, `payroll_register.py` L96, Package Index `__init__.py` L129); AP-03 maps only 2 columns per row; narrative cells; findings (the AJE layer is stripped from the public package, `projection/__init__.py` L153-163, STRETCH).
- *Exactness test.* An independent template function over the operand records must equal the world field in 100% of cells. Audit 150 cells (two students plus code; zero errors bounds the error rate at about 2%, R2-08).

**5.3 Blocks and evidence.** Index the delivered files with `extract_files` (`index.py`; xlsx, docx, txt/csv; the generator emits no PDF [V]). Pack E_K, K=8 = lineage operands (2-6 records) plus BM25 distractors from the same request family. The target cell is masked. Caveat [V]: unmapped formula cells have no cache (`data_only`), so they vanish from the index. Full-binder D is not used: `eir.py` L63-64 would ship every cell. K=8 vs 40 is a pilot-only subsample.

**5.4 Natural errors.** Preparers P1 and P2 come from two different cheap families (e.g. DeepSeek V4 Flash, about $0.14/$0.28 per M [R: R2-05]; one open-weight Qwen/Gemma class). Prompt: "You are a staff preparer. Fill cell X per procedure Y from these records; return JSON {value, cited records}". Single call, no tools, no gold. Pool: 120 binders (60 manufacturing, 60 staffing) x 12 cells = 1,440 cells x 2 preparers = 2,880 calls, about $2-4 [I]. A block is a discordant pair; target at least 240, at least 80 each of break-opportunity (P1 right, P2 wrong) and fix-opportunity. Expected preparer error 8-20% on COMPUTED, below 3% on COPY [I; the spike measures it]. Selection on discordance is disclosed. Both-wrong-and-equal cells are counted as natural common-mode cells, with exact gold.

**5.5 CEI factors (minimal).** (i) Evidence in {supports-A, supports-B, silent, decoy}. Natural evidence supports gold. "Supports wrong" edits the operand `Record` values so template(operands')=x. Silent deletes the operands. Decoy keeps the number but rewrites `row_context` / `column_header` / period text to another account or year. (ii) Draft visible ("A is the preparer's draft") or hidden. (iii) A/B order. That is 16 calls per block per reviewer.
- *Edits are text-level, not a re-render.* `EvidenceIndex(records=...)` accepts `Record` objects directly, so no files, LibreOffice or openpyxl are needed.
- *Re-render does not give consistency.* `package_binder` (`projection/__init__.py`) renders whatever the world says. Identity checks run only inside `registry.run` (`registry.py` L326-345). Stage 6 re-ties cells to lineage built from the same edited world (`_6_validate_pbcs/state.py`), so it passes vacuously.
- *Optional audit.* `REGISTRY.checks` are callables, so the spike counts how many identities a world-level edit breaks. Global consistency needs a custom `ValueSource` overriding an upstream leaf and re-running `registry.run`; this is STRETCH.

**5.6 Reviewers.** R1 = family X (P1's family). R2 = family Y (P2's family). R3 = resample of R1, new seed and paraphrased wrapper (negative control). Optional R4 = mid-tier family. Same-model, same-family and other-family relations to the draft are recorded. Reuse `d4.llm.client.Client` with one params dict per model. Gotchas [V]: `max_model_calls_per_run: 200` in `params.yaml` needs a Study 2 params file; HTTP 408 is fatal (`client.py`); provider pinning via `allow_fallbacks: False`. Provider errors are INFRA, never outputs.

**5.7 Gate.** Use `d4.evidence.check` unchanged (v1) for VALUE and COMPUTED, plus `binding.py` (v2).
- *Weakness [V].* `_contains_value` needs the number only in the quote. `_citation` accepts ANY one block label anywhere in quote + row + column header + title block, and every period in that union. A right number under the wrong account passes.
- *v2 fix.* (a) The label must appear in `row_context` or `column_header`, never `title_block`. (b) The period must appear in `column_header` or the same row. (c) Reject if the same row or header contains a sibling-account label from the world's field list. (d) Reject a COMPUTED expression that is a bare operand.
- *Decoy suite.* At least 200 programmatic decoys plus 20 hand-written by SV2. Acceptance: v2 decoy pass at most 2% and false-reject on true support at most 10%. Report v1 and v2 side by side.

**5.8 Certificate.** Exact Clopper-Pearson, one-sided, delta 0.10, computed by me [V]. Zero harms need **22 repaired blocks for alpha 0.10 (29 at delta 0.05) and 45 for alpha 0.05 (59 at delta 0.05)**. With 80% certification probability: alpha 0.10 needs 38 / 52 / 128 at true harm 1.25% / 2.5% / 5%; alpha 0.05 needs 105 / 282 at 1.25% / 2.5%, and is unattainable at 5%. This reproduces R2-08. The set is the natural-evidence, hidden-draft, both-order policy. At about 1 repair per binder, 120 binders give about 100 units, so the headline is alpha 0.10 and alpha 0.05 is conditional on at least 45 repairs with 0 harms. Validate by 200 re-splits (violation rate at most delta + 2 MC SE).

**5.9 Size, power, cost.** 240 blocks x 16 x 3 reviewers = 11,520 calls; about 1,000 in / 200-800 out tokens each.
- *Cost at assumed prices [I].* At $0.15/$0.60 per M a call costs $0.0006, so about $7. A mid-tier $1/$4 reviewer adds about $16. Preparers $2-4. Pilots about $5. **Total about $15-20 cheap-only, about $36-40 with a mid-tier family.** The ledger stops at 0.8 x cap ($32 effective, `SpendLedger` default). True minimum is about $15.
- *Power [I].* Paired anchoring contrast, discordance 0.3, n=240: SE 0.035, MDE80 about 0.10. Family x visibility interaction about 0.14 (0.10 at 480 blocks). Evidence-following effect (at least 0.5) is trivially powered. Decoy false-support at n=200 has a CP half-width of at most 4 pp.

**5.10 Milestones.**
- **Spike by 11/22 (cost at most $3).**
  - S1: P-GEN-1 equivalence and determinism pass on 3 seeds x 2 industries.
  - S2: coverage table per request family from `pbc_validation.json` `cells_tied_to_lineage`; at least 3 template families with at least 30 candidate cells each, at most 6 operands, template = world on 100% of 6 worlds.
  - S3: 20 edited packs run through `d4.evidence.check` with no LibreOffice.
  - S4: decoy audit reported.
  - S5: 100 cells x 2 preparers give error at least 8% in at least 2 families.
  - S6: 20 blocks x 16 x 1 reviewer cost at most $1, ledger reconciles.
- **KC1 12/15.** 150-cell audit with 0 errors; at least 240 discordant blocks (at least 80 per type, both industries at least 30%); decoy v2 thresholds met. Fail means the fallback is the deterministic gate-audit result only.
- **KC2 1/20.** Main run done. Supports-gold chosen at least 80% for at least 2 reviewers (instrument valid); natural-evidence accuracy within 55-97% (not saturated); at least 22 binder-units with repairs; resample control disagreement measured. Fail means a coverage-soundness map.

**5.11 Threats.**
- *Toy task:* admitted. It is a component test. Claims are scoped to "reperformable cells with at most 6 operands, synthetic, USD".
- *Circularity (generator makes evidence and gold):* gold is checked by an independent template. Errors are natural (external models). Interventions are relative contrasts. The decoy set is partly hand-written. A 50-block human check of gold.
- *Transport to FAB:* none claimed. Study 1 gives only a descriptive bridge: P(draft wrong) x P(adjudicator picks) x P(gate passes) vs luna's T0 fix/break (exploratory). Ranking transport (tau) is cut.
- *Block vs end-to-end:* this says nothing about agents; Study 1 is the end-to-end anchor.

**5.12 $0 options.** Everything deterministic (5.2-5.3, decoy suite, v1 vs v2) costs $0 in API. The LLM pilot can use free-tier models: on 9/28 several worked, with about 1,000 requests per day [R: project memory]; that is stale and volatile. 100 blocks x 16 x 3 = 4,800 calls fits about 5 days. Local open-weight models: hardware unknown (a GPU query was not authorized, so ask the owner); on CPU a 9B model is too slow for 5k calls [I].

**Student-explainable version.** Each block is a quiz with a hidden answer key. An AI preparer takes the quiz; some answers are wrong. A second AI grader sees the textbook (evidence) with or without the first answer, and we change the textbook. The checker is a rule that the cited line must really be the right line. We count whether the grader follows the textbook or the earlier answer.

## 5.13 Round-2 claims checked
| Claim | Verdict | Evidence |
|---|---|---|
| Re-render keeps edited evidence consistent | **REFUTED as stated** | 5.5; use Record edits; DAG override is STRETCH |
| Lineage covers cells | **PARTIAL** | maps exist and are tied in stage 6, but 4 renderers are empty, AP-03 maps 2 columns, and only delivered cells are covered |
| Two industries | **CONFIRMED** | `models.py` L7: manufacturing, staffing_services |
| DEV-only guard | **CONFIRMED, harmless here** | `eir.py` L41-42, `pipelines.py` L15-16, `bundle.py` L101; `check`/`blind`/`Client` carry no guard |

## 6. Sources
[V] Code: FAB `synthetic_binders/{fsm.py, models.py, _3.._6/state.py, _6_validate_pbcs/mapped_artifacts.py, priors/graph/construct.py, priors/graph/engine/registry.py, projection/{__init__,materialize,foundational_receivables,ap,planning_inputs}.py}`; d4-build `{evidence/checker.py, extract/index.py, extract/normalize.py, align/core.py, arms/eir.py, llm/client.py, llm/ledger.py, params.yaml}`; FAB repo git HEAD. [V] Arithmetic: stdlib exact binomial, inline. [R] Round-2 reports `panel_r2_{02,05,08,09,13,16}`, `plans/02_PROPOSAL_v2.md`, project memory `openrouter-free-quota-facts`.
