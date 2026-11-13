# Panel R2-15 (new member): thesis reviewer, software engineering and information systems

Labels: V = verified (on disk, read-only git, a pure function run through stdin, or a primary page); R = reported; I = inference. I read `build/sol-dev` (199f7e6) and `origin/test/Pai_baseline` through read-only git and opened no hidden path. No round-1 report exists for this seat.

## 1. Score of v1: 6.0/10
v1 is a measurement thesis that barely mentions the system. The repository behind it is strong software work (fail-closed pipeline, hashed provenance, transactional spend ledger, an independent tester), but the assurance evidence is narrower than "288 tests, byte-identical reruns" suggests, the code producing the first numbers sits outside that net, and the demo is decorative. I cap the system chapter at 6 until conditions 1-6 of section 3 exist.

## 2. What is still wrong (M = MAJOR, m = MINOR)
**M1. Assurance is inverted relative to impact (FATAL if R-VERIFY reports a DISCREPANCY or G1(a) misses the paper's 28.89%).** The 288 tests protect `src/d4`, which is mock-only and yields results only if G2 is not NO-GO (25-35%, R: panel 08). Every number due by the midterm comes from the T0 toolchain (Harbor and repo patches, recorder, replay and judge toolchains, ledger service; V: CHECKPOINT `s1_progress`), patched live under T0-R16 and tested "on a synthetic or DEV journal" (V). I saw no independent tests of it (I). Credit: R-VERIFY recomputes gates blind (V: prompt 25 S11) and caught the T0-R2 tie hole.

**M2. "288 tests" overstates strength.** They are 49 + 49 test functions expanded by parametrisation (V: git grep; 140 in the pytest log; 148 R). No property-based, mutation, coverage, type or lint tool, and no CI or lockfile, on any branch (V). Zero independent failures shows conformance to written examples, not detection power (R: arXiv 2506.02954 reports suites with 100% coverage and a 4% mutation score). Independence is organisational, not epistemic: both suites import the same internal types and mirror the spec's case list, so both inherit its blind spots. Circularity: the independent coverage test calls the builder's `coverage_simulation`; B3's 460/460 uses the builder's injector (V). The headline CI coverage 0.955 is measured at n=8 (exact enumeration) under errors that satisfy the null by construction; FINAL has n=22, Monte-Carlo, checked for determinism only (V).

**M3. Silent locale misreads.** Running the builder's normaliser: `number("1,5")`=15, `number("1.234,5")`=1.2345, `number("1,234")`=1234, "05/06/2025" parses month-first, NFC and NFD Vietnamese text compare unequal (V). The number and date misreads fail open; the diacritic mismatch fails closed but rejects valid Vietnamese quotes. v1's locale arm would find this on day one, and both suites lock the US convention in (a fix needs a spec amendment). The gate's false-support rate on Vietnamese-formatted evidence is unknown (I).

**M4. The real-LLM path is untested and has latent defects (V: `client.py`).** HTTP 408 is a fatal stop, the policy that idled T0 for about 9 hours across two STOPs on 10/31 (T0-R15/16); B1 inherits it. Raw prompts and responses are never persisted (only usage and ids): no replay cassettes, no diagnosis of parse failures, and the demo cannot show real logs. Catch-alls in `run_eir` and `_fail_closed` turn programming errors into INFRA_FAIL/ESCALATE: fail-closed, but outcomes shift silently. `MockLLM` has no contract test and constant TEXT/BLIND doubles.

**M5. Reproducibility is auditable, not re-executable.** "Byte-identical" means one machine, LibreOffice results served from a hash-keyed cache, cold-cache determinism shown on one synthetic file (V). Windows LibreOffice 7.4.7.2 versus FAB's Linux 7.4.7 is untested (R30-03). Dependencies have lower bounds only; builder Python 3.14.4, tester 3.12.10; evidence sits in git-ignored `runs/`; the platform is a laptop with Docker Desktop (V: docker failures at resumes 8 and 11). Determinism is not correctness: for an AI-scientist artifact, re-execution "catches only tampering" while five generator-independent assertions caught all five defects (V: NeurIPS 2026 workshop paper, section 7).

**M6. Demo and diagram.** See (d). Diagram 22c mixes vision with as-built: source vault, search, versioning and role-based access have no code (V: module list); the demo's `--actor` is free text.

**m7.** `run_eir` is about 105 nested lines; the DEV-only guard is hard-coded in three places, so PILOT/FINAL need a code edit (breaking "frozen code") and tests and demo borrow DEV task names (F33-06). **m8.** Dense one-liner style and no ADRs: unreadable to non-coders. **m9.** No threat model: workbooks and PDFs are untrusted (prompt injection through D; LibreOffice executes formulas with no network or resource isolation) (I).

## 3. Path to 9/10 and 10/10

| # | Condition | Class | Cost / time |
|---|---|---|---|
| 1 | Claims-kernel assurance case: clause-to-code-to-test traceability; G1/G2/E4 decision tables written by a second party from the PREREG text; exhaustive tests | FEASIBLE | $0-5; 1-2 builder-weeks; 15 h per student |
| 2 | Hypothesis suite (lists Python 3.14, V): normaliser round-trip incl. a Vietnamese-locale relation; `safe_expression` vs a reference; `validate_decision` fuzz; alignment invariants; ledger state machine; sign-flip and CI vs brute force at n=22 | FEASIBLE | $0; 1-2 wks |
| 3 | Mutation audit (mutmut lists 3.14, V) on the ~650 lines that decide claims; target 85%+; each student triages ten survivors | FEASIBLE | $0-10 CPU; 3-5 d |
| 4 | N-version: a different vendor's model re-implements checker, inference and CR/KR from the spec alone; differential on 10^5+ generated cases; each disagreement becomes a logged B0 amendment | FEASIBLE | $5-20; 1-2 wks |
| 5 | Linux container with FAB's LibreOffice, hashed lockfile, CI where skip = fail, cold-cache determinism of the 8 DEV W0s on two OSes; Linux VM for E3/E4 | FEASIBLE | $0-30; 1 wk |
| 6 | Before funding D4-BUILD: content-addressed raw request/response store; one 408/timeout policy for T0 and B1; mock-vs-cassette contract tests; INFRA_FAIL as its own outcome | FEASIBLE | $0; 3-5 d |
| 7 | Metamorphic noise floor for the FAB judge: re-judge DEV/PILOT W0s under semantics-preserving perturbations (row order, formatting, equivalent formulas); the flip rate bounds replay-fidelity bias; register in PREREG-L | FEASIBLE | $3-10; 3 d |
| 8 | Chapter 6 as an assurance document (6c) | FEASIBLE | $0; 2 wks (SV2) |
| 9 | Demo as replay viewer with a live "break it" panel (6d) | FEASIBLE after E2/B1 logs | $0-5; 2-3 wks (SV2) |
| 10 | Each student owns one module guide, five property tests and one killed mutant, rerun live; a third party rebuilds one headline number in a clean container | FEASIBLE | $0; 30-40 h each; 1 d |
| 11 | Mutation analysis of the FAB judge and the gate with L4 exact-gold twins (one-cell fault, exactly one criterion flips) | STRETCH (needs L4) | $15-40 |
| 12 | Defect-removal efficiency by control (builder, independent, property, mutation, N-version, student review), using mutants as seeded faults | STRETCH | $0-20 |
| 13 | ACM "Artifacts Evaluated - Functional" or "Results Reproduced" (R), or an accepted artifact | STRETCH; not plannable | n/a |
| 14 | Formal verification of ledger and decision logic | OUT OF REACH | n/a |

9/10 = items 1-10; 10/10 adds 11-13 plus an outside decision. Items 1-4 may touch method files after the signed snapshot: run them before B1 and route every discrepancy as a logged amendment under ruling 30, never a silent patch. Run all of it off the T0 machine.

## 4. The ceiling
Higher than v1, for the system chapter: a case study of verifying AI-built research software from assets D4 already owns (the PREREG as executable specification, R-VERIFY's blind-recompute habit, the hidden-world generator as test oracle, the defect record in DEVIATIONS and rulings). Concretely: claims kernel N-versioned and mutation-scored; L4 twins as oracle for judge and gate; defect-removal efficiency by control; containerised one-command reproduction by a third party; and the design principles (preserve by default, evidence-gated mutation, hidden-origin re-derivation, escalate rather than guess) evaluated as Design Science Research (R: Gregor and Hevner 2013). Ceiling 8.5-9 for a bachelor's thesis; 10 needs external acceptance.

## 5. Highest-leverage addition; most important cut
- **Add:** the independent claims kernel (item 4, with 1-3). It applies the thesis's own principle, independent evidence, to its own code, costs under $30, and yields a mutation score and a defect list the students can defend.
- **Cut:** the demo's product-vision claims (ASK as Agentic-RAG, governance layer, role-based access); demote the demo to a replay viewer. Also demote the V-locale arm from research factor to a metamorphic test of the normaliser ($0).

## 6. Persona deliverables

### (a) Formal reviewer's assessment
**Strengths (V).** (1) Fail-closed by construction: all 32 malformed-mock runs end UNRESOLVED/INFRA with W0 bytes intact. (2) Per-block transactional patching with rollback, cell-preservation checks and hash-checked immutability. (3) An AST-whitelisted Decimal evaluator instead of `eval`. (4) A SQLite reservation ledger with idempotent settlement; network and key access confined to one module and checked statically. (5) Rare provenance habits: per-parameter source citations, SOURCE_FREEZE hashes, ACCESS_LOG, DEVIATIONS, candid `provenance_limit` notes, a snapshot receipt.
**Weaknesses.** M1-M5; T0 code outside the net; no real-LLM exercise yet; decorative demo.
**Questions to the students.**
1. Walk through `decide()`: why does REPAIR need swap agreement and STRONG after checking?
2. 148 independent tests found no defect. How do you know they could fail? Show a test that fails when I flip one operator. What does "byte-identical" prove and not prove?
3. What does the gate do with "1,5" in a Vietnamese workpaper?
4. Which code produced your midterm numbers, and who tested it?
5. Who wrote the code that decides whether to trust an LLM, and what independent evidence says it is right? Which control caught which defect?
6. State "W0 is never modified": where is it enforced, where tested, how could it fail?
**Provisional grade** (international rigour scale; Vietnamese committees usually grade 1-1.5 higher, which is not evidence): as planned 6.0; as upgraded (conditions 1-10) 8.0; 8.5 with a clean third-party rerun.

### (b) What my field counts as a genuine contribution
(1) A validated, released measurement instrument: grader agreement and fix/break rates. (2) A tested, reusable artifact (evidence checker, replay harness) shown by mutation score and badge-ready packaging, not test counts. (3) A verification technique for LLM graders and gates: metamorphic and mutation analysis against exact-gold twins; I found no prior use (I; weak negative search). (4) An experience report on AI-orchestrated, human-gated research with a defect ledger (see (e)). (5) In IS terms, Design Science Research with explicit design principles. (6) New data on whether non-programmers catch seeded faults in AI-built code; 2026 evidence is survey-based (R: arXiv 2605.24521). Not counted: passing-test counts, a demo, "an API called on a benchmark".

### (c) Top 3 changes, and Chapter 6
1. Claims-kernel assurance (items 1-4) summarised in a one-page assurance case: claim, evidence, residual risk.
2. Containerised, log-based reproducibility: Linux image, lockfile, CI, cassette store, third-party rerun.
3. The build and run process as measured data: a defect ledger naming the control that caught each defect; `Assisted-by` trailers.
**Chapter 6 outline:** (i) as-built context and component views with trust boundaries, separate from the vision diagram; (ii) invariants I1-I5 (W0 immutable; no REPAIR without checked STRONG evidence; fail-closed; network and keys only in `client.py`; same inputs, same bytes), each mapped to enforcement, tests, mutation score and residual risk; (iii) threat model; (iv) measured quality attributes: INFRA_FAIL rate, $ per workpaper, latency, gate false-support and false-reject with Clopper-Pearson bounds; (v) three real-log cases; (vi) defect ledger and lessons; (vii) reproduction recipe and an ML Test Score self-audit (R: Breck et al. 2017).

### (d) Demo
**Today (V).** CLI `ask`/`verify`/`review`. `FixtureSupportMock` is hard-wired to "Cash 15 / Total 35" and raises on anything else; ASK is a keyword scorer over fixture records (no retrieval model, no regulation corpus, no generation); the approval log is JSONL with a hash re-check but a free-text actor. It demonstrates a code path, not a capability.
**Convincing version: a viewer over real logs.**
1. Load real E2/B1 `decisions.json` and cassettes. Per block show W0 vs W_fresh, blind labels, both orders' answers, the citation at file/page/cell, each checker rule's verdict, evidence level before and after, the decision, and ledger cost and latency.
2. "Break it" panel: edit a citation (wrong cell, period, forged number) and the deterministic checker re-runs live; tamper with W0 and approval is refused.
3. The three mandated real cases: baseline also catches; EIR fails (a wrong repair passing the gate, or a common-mode miss); ESCALATE.
4. Ops pane: INFRA_FAIL rate, spend ledger, approval log as a hash chain. Footer on every screen: commit, params hash, checker and LibreOffice versions, run id.
5. The pipeline emits a versioned decision-card JSON; CLI and web are renderers.
ASK: shrink to "citation lookup over approved findings", each returned span re-validated by the checker at render time, or hide it until RQ5 supplies numbers. Rule: every pixel comes from a log or a live deterministic computation; the LLM step is shown only as recorded.

### (e) The AI-assisted way of working
**Verdict: disclose fully as methodology; claim a scoped, secondary contribution; never hide it, never make it the headline.** Hiding it is unsafe; the repo shows it anyway. As a headline it fails: n=1, no baseline, vendor and version confounds. As a secondary contribution it is timely: NeurIPS 2026 has a workshop on "Verification in the Age of AI Scientists" (V); a pre-registered audit of AI Scientist v2 found two code bugs firing in all 24 runs and 1.12 hallucinated citations per manuscript (V); Agents4Science reports hallucinated references and inflated claims from AI authors (R: arXiv 2511.15534). D4 already applies the mitigations such audits call for: preregistration, role-segregated firewall, blind recompute, spend ledger, deviation log. Missing is the data: a defect ledger (every deviation, ruling and incident with the control that caught it) and human-gate accounting (decisions, labels, sign-offs per student).
Present it as one figure, "role, permission, control, evidence", plus the ledger, and claim "an experience report from one preregistered AI-orchestrated study", not "a validated method". Provenance: `Assisted-by:` trailers with only the student adding `Signed-off-by` (Linux kernel convention, R) and per-stage AI-involvement categories (R: Agents4Science). Watch the common-mode risk the thesis itself studies: GPT builds the code and supplies backbone and judge; Claude writes the plan and the red teams. Add a different-vendor code reviewer, and require every reported bug to ship with a failing test (the kernel's reproducer rule, R).

## 7. Sources
Local (V): `PIPELINE.md`, `STATE.md`, `PATH_MAP.md`, partner files 22c, 22d, 29, `VERIFY_MODE` PDF, rulings 30, 33, T0-R2/R9/R15/R16, prompt 25, `T0_STATE` CHECKPOINT and HEARTBEAT, branches `build/sol-dev` and `origin/test/Pai_baseline` (read-only git). Two stdin probes of the pure normaliser wrote no files.
Web: https://pypi.org/project/mutmut/ (V); https://pypi.org/project/hypothesis/ (V); https://neurips.cc/virtual/2026/156477 (V); https://neurips.cc/virtual/2026/156512 (V); https://arxiv.org/abs/2506.02954 (R); https://arxiv.org/abs/2511.15534 (R); https://arxiv.org/abs/2605.24521 (R); https://docs.kernel.org/process/coding-assistants.html (R); https://icpe2026.spec.org/tracks-and-submissions/artifact-evaluation-track (R, ACM badge wording; acm.org returned 403). From memory (R): Gregor and Hevner, MIS Quarterly 37(2), 2013; Breck et al., "The ML Test Score", 2017.
