# Build deviations and authority conflicts

## B0-001: Gate thresholds differ across governing documents

Date: 2026-10-22. Status: resolved by ruling 28a.

Core plan section 7.2 specifies H_CR >= 0.10 for R-M and G_R >= 0.10 with LB80(G_R) >= 0.05 for R-MR. Frozen preregistration section 5.7 specifies point estimates >= 0.05 and LB80 > 0 for both routes. The frozen preregistration prevails under Prompt 28's authority hierarchy. Prompt 28 nevertheless requires STOP for a conflict touching a gate or threshold; the builder therefore stopped without implementing either gate or modifying either document.

INFO: Ruling 28a confirms that A3-05 superseded the old plan values and frozen section 5.7 is current. Explained amendments are not live conflicts. Resume Phase B0. G2 belongs to T0 and will not be implemented by this builder. Analysis thresholds are configuration values cited to their current authorities. This is not a tuning edit; no experiment result was consulted.

## B0-002: Engineering-guide instructions superseded by Prompt 28

Date: 2026-10-22. Status: documented; no method change.

- The guide's branch name is `build/no-api`; Prompt 28 specifies `build/sol-dev`, which was created.
- The guide defers API-client implementation; Prompt 28 explicitly requires a mocked OpenRouter-compatible client in B0. No client was implemented before STOP.
- The guide requests HANDOFF.md, which is outside Prompt 28's builder read allowlist. It was not read.

## B0-003: Export worker routing

Date: 2026-10-22. Status: worker interrupted at STOP.

The explicitly required fresh-context R-EXPORT was dispatched as GPT Sol at maximum effort rather than the general Luna preference, using the owner's designated builder model for the same-model route instead of making an unverified cross-model price comparison. No descendant workers were authorized. This records the routing choice; it does not certify the host's undisclosed parent-model identity or an unavailable runtime price table.

## B0-004: Dedicated worktree (resolved by ruling 28a)

INFO. The untracked build directory was moved aside, the main checkout was restored to `main`, and `build/sol-dev` was attached at `D:\GRADUATION_THESIS\d4-build`. The build directory was then moved into that worktree. Source data remain only in the original main checkout and reach the builder solely through the audited export. The interrupted first exporter is void.

## B0-005: Tooling and Windows file handling

INFO. Python 3.14.4 is used in a dedicated venv; the launcher inventory provided 3.14 and 3.13, with no 3.11/3.12. Initial ensurepip and default temporary-directory operations failed under the sandbox. Global pip with `--python .venv`, and TEMP/TMP inside build/, resolved the tooling failures. Exact package versions are in TOOLING_PROVENANCE.json.

The official TDF LibreOffice 7.4.7.2 MSI has a valid TDF Authenticode signature. Windows Installer returned 1601; reading the MSI database and expanding its signed embedded cabinet provided the same official binaries without a system installation. Observed version: `LibreOffice 7.4.7.2 723314e595e8007d3cf785c16538505a1c878ca5`. This is a Windows build; FAB uses its Linux/Docker 7.4.7 runtime. Recalculation tests carry the `recalc` marker for later execution in the FAB environment. No substitute stable release was used.

LibreOffice profiles are retained under the build cache because its extension registry can remain active briefly after the launcher exits. Streaming paired workbook readers also held XML handles on Windows; non-streaming immutable views fixed those locks. A calculated empty-string formula cache is distinguished from a missing cache using the XLSX XML. Opening a submitted workbook does not require a populated cache; value comparison always follows LibreOffice recalculation. These are infrastructure fixes, not method tuning.

## B0-006: Current amendment precedence in analysis

INFO. Rulings14/18 amend the old plan: current G3 is an early-stop rule, H2 follows significant H1 correction, Holm uses one-sided0.025, severe harm requires a positive lower bound, and A3-03 specifies R=3 for the main trio. Frozen23 controls the current G2 references. No G2 computation is implemented. Config values retain source citations and historical base references where useful. The initial parameter draft's R=2 was corrected to R=3 before any API call; PARAMETER_CHANGE_LOG.json records the authoring correction and centralization of previously stated audit/injector constants. No LLM condition was tuned against outputs or evaluator feedback.

## B0-007: Export policy and operational scope incident (ruling 28b)

INFO. The first strict content scan excluded13 XLSX files and could not certify W0. Ruling28b identified all eight W0 paths and made ordinary financial keyword matches informational. The replacement export includes the shared `inputs/manufacturing_v1_01` binder, mapped to all eight DEV tasks; no other binder is admitted. Root independently checks every admitted file hash and scans each unique content hash. `rubric` and `tests/` remain blocking terms; path exclusions remain absolute.

The28b export worker's section extractor displayed later governance/workflow sections of the required25 prompt in its own context, beyond the intended P-table. This operational scope deviation is explicitly recorded in its receipt. No task payload text, criterion, rubric, verdict, score, credential, PILOT artifact or FINAL artifact was reported as displayed in that context. Only the incident metadata reached the builder. It was classified as a governance-read scope error, without admission of a forbidden data artifact; export continued with no reread of25. Hashes alone cannot prove what a context did not read.

The receipt labels instruction.md as roleT. The builder resolves the actual template by its unique completion/environment/workspace XLSX path, as28b specifies; instruction.md supplies P. This is a role-label normalization, not a source-data substitution.

## B0-008: B3 arithmetic stability and injector verification

INFO. DEV arithmetic diagnostics exposed masking: simultaneous faults can cancel, so a single repair pass leaves a newly exposed fault after recalculation. B3 now iterates template-derived numeric repairs to stability, with a finite bound based on its scope. It never accepts an injector log as input. Algebraically different but numerically consistent formulas are preserved. Arithmetic formulas with blank guards remain within the arithmetic component; prose formulas are excluded from numeric repair.

The injector seed and error magnitudes did not change. Expected numeric values are recorded before planting from the template-defined arithmetic projection, not from a hidden answer key. The audit requires both formula restoration and numeric agreement within the displayed tolerance. Existing arithmetic errors in W0 can legitimately be corrected by B3; therefore an unmodified W0 is not assumed clean. The no-change checks use independently hand-constructed clean fixtures and a second pass on the arithmetic-clean output. Diagnostic failed runs are retained and are not relabeled as successful.

The final full run also exposed an unproductive repair loop when a formula was already canonical. Such formulas are not repeatedly rewritten; a repeated calculation state is reported as unresolved. The corrected build passes all460 planted faults and all eight clean second-pass checks. A regression test covers a recalculator that makes no progress.

## B0-009: Conservative engineering choices and limitations

- Header/key inference uses template labels and headers, with the initial top30-row search configuration. Binder header inference and row matching still require the prescribed DEV human audits. File readability does not establish semantic extraction completeness or correctness of inferred context.
- Duplicate-key order changes and unsupported formula dependencies are unresolved. Formula components include unchanged intermediate cells. Non-template or missing sheets cause escalation.
- Structural row insertion into occupied positions and row deletion fail closed; append-only new rows can be patched. This limitation is visible in patch failure logs.
- Bad quotation/file addresses are malformed evidence and remain unresolved even when the forced choice happens to retain the base. Strong evidence with no citation is schema-invalid. Failed TEXT sessions downgrade support per block. No fourth LLM tuning edit is permitted.
- Mock FRESH is a disclosed canned synthetic mutation of the DEV W0, shared across the mock arms. It is not an independent reconstruction, an E2 FRESH draw, or an accuracy experiment. No real FRESH run was created.
- B2-LV-BLIND removes original values from both triage and verification payloads. Its proposal interface retains the registry's verdict/proposed_value contract; the real prompt and budget must be checked in B1. No real LLM performance is inferred from mock abstentions.
- Middle row operations, unusual formats, source leakage through prose/style, common-mode errors, and missing discrepancies limit the method. ACCEPT_SCOPED never certifies workbook correctness.
- A repair-only audit sample cannot identify the false-reject rate. The reporting function accepts independently labeled supported/rejected examples by scope; a separate rejected-block sample is needed before claiming that rate. The required30-repair packet is not silently changed.
- OMP cannot be recovered from score-free decision logs. The registry section2 definition, max(z0,zF), is supplied as a pure analyst-side function and tested only on synthetic labels. This builder never computes it on real criterion outcomes. The other offline policies consume decision logs directly.
- Coverage reporting lives in build/extract_coverage_DEV.md under Prompt28's build-document convention rather than the older guide's reports/ location.

## B0-010: Deferred work belongs to B1 or v2-C

INFO. Actual alignment accuracy, evidence precision, BLIND-CHECK accuracy, real costs, B2 batch-budget calibration, B5 cost selection, E3/E4 forecasts and LLM efficacy are not established by B0. No human labels were consumed. G-POWER validation is synthetic and declares its assumptions; the later analyst must supply the permitted aggregate inputs and family-specific alternatives for final-design planning. The review-based baselines still need their official FAB harness adapter; the mocked skeleton does not replace or tune the official FAB review prompt. T0's exact generation/token settings must be pinned before B1. PhaseB1 has not been entered.
