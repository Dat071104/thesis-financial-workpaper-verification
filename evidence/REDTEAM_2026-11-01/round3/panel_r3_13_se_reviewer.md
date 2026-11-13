# Panel R3-13: software engineering / information systems reviewer-lecturer (round 3b)

Labels: V = verified (code read at `d4-build\src\d4\`, branch `build/sol-dev` 199f7e6, read-only git; pages fetched 11/01); R = reported; I = inference. Grades are Vietnamese /10, SE lens (system chapter, demo, defence). `file:line` refs are V.

## 1. Formal assessment

**Strengths (V).** Fail-closed pipeline; AST-whitelisted Decimal evaluator (`checker.py:49`); network and key confined to `client.py`; reservation ledger. K7 and K8 at $0 are the right bet.

**Weaknesses.**
- **FATAL if G1(a) or R-VERIFY disagrees:** the numbers due 11/19 come from the T0 toolchain, which has no test net (T0-R16 patched it live, tested on a "synthetic or DEV journal"). K7 does not touch it.
- **MAJOR:** the K-list has no row for the five code defects of v2 §5.7. All are still open (section (d)). K5 mis-reads Vietnamese numbers; K4's decoy arm measures a checker with weak binding; K4's cheap preparers cannot take the whole evidence index D.
- **MAJOR:** K7 is unranked. `mutmut` needs `fork`, "must run inside WSL" on Windows (V: pypi.org/project/mutmut). An N-version kernel from another LLM is not independence (same spec, correlated LLM errors, the thesis's own subject): claim "differential test".
- **MAJOR:** K8 has no log source. Raw responses are not persisted; `decisions.json` hard-codes `'mock':True` and no cost (`eir.py:131,138`). FAB-derived screens face the firewall: no rubric-derived text in the demo (V: PIPELINE §4.1), and the T0 package excludes workbooks (V: prompt 25 S12).
- **MINOR:** no threat model or ADRs.

**Questions.**
1. Which line decides STRONG? Build a workbook where a right number under the wrong account passes.
2. What does `number("1,5")` return, and what does that do to RQ4-VN?
3. Flip `!=` to `==` in `decide()`: which test fails? Show a mutation survivor you triaged.
4. Which code produced the midterm numbers, and who tested it?
5. What does B1 do on HTTP 408; how much money can it lose?
6. Your two implementations disagreed: spec gap or bug? Why is a second LLM not the same mistake?
7. What is retrieval recall at K; who chose K?

**Provisional grade (SE lens).** (i) lean as written **7.0**; (ii) v2 **7.5** (names the fixes, but breadth hurts delivery); (iii) lean plus my fixes **8.0**, 8.5 with an outsider's clean rerun.

## 2. Where lean under-performs (grade impact)
Code fixes missing from the K-list (-0.6); T0 toolchain outside the net (-0.4, FATAL tail); demo without log source or NO-GO fallback (-0.4); no proof of student control of AI-built code (-0.4); K7 unranked (-0.2).

## 3. Boosters (all $0)
| # | Change | h SV1/SV2/builder-days | By | Gain |
|---|---|---|---|---|
| 1 | Fixes (d), red test first | 4/4/6.5 | 12/04 | +0.6 |
| 2 | CI: ubuntu + windows, `skip = fail`, lockfile (GitHub Free: $12 compute a month, private repos, V) | 1/2/0.8 | 11/27 | +0.25 |
| 3 | Defence kit (c): 10 mutants, planted patch, failure stub | 10/10/1 | 12/11 | +0.4 |
| 4 | T0 toolchain statement: SV1's CR/KR script vs brute force, one-page honest scope | 6/2/1 | 11/17 | +0.3 |
| 5 | Viewer MVP (b) | 4/20/4 | 12/18 | +0.5 |
| 6 | One-page threat model, 5 ADRs | 1/4/0.3 | 12/11 | +0.1 |

## 4. Must-not-cut
The (d) fixes (6.5 builder-days, $0), property tests on the claim path, CI, the cassette store, the defence kit, the viewer MVP. **Cuttable:** the local Linux container; the N-version kernel shrunk to 3 functions.

## 5. Persona deliverables

### (a) Assurance at $0, by grade gain per builder-day (I)
| Rank | Item | Days | Gain | /day | Verdict |
|---|---|---|---|---|---|
| 1 | CI | 0.8 | +0.25 | 0.31 | Do. Linux run without local Docker; a `debian:bookworm` job has libreoffice-calc 7.4.7 (V: packages.debian.org; I: matches FAB). |
| 2 | Cassette store, with 408 and INFRA fixes | 2.0 | +0.50 | 0.25 | Do first: the demo's data and the replay basis. Keyed by request hash; test: no `Bearer` in any stored file. |
| 3 | Property tests (Hypothesis) | 2.5 | +0.50 | 0.20 | Do. Normaliser round-trip, `safe_expression` vs a Fraction reference, `validate_decision` fuzz, ledger state machine, CI vs brute force at n=22. Each student owns 5. |
| 4 | Mutation (mutmut), about 650 lines | 2.0 | +0.40 | 0.20 | After 3, in CI or WSL. Score before and after; each student triages 10 survivors. |
| 5 | N-version kernel | 4.0 | +0.50 | 0.12 | Narrow to about 350 lines: normaliser, `check`, `decide`, CR/KR, sign-flip/CP. Implementer from a different vendor than the GPT builder (Claude or Fable, $0). Each disagreement becomes a failing test and a logged B0 amendment. |
| 6 | Local Linux container | 1.5 | +0.10 | 0.07 | Cut. CI plus WSL cover it. |

About 11 builder-days, all off the T0 machine.

### (b) Demo: evidence viewer over real logs
Local Flask or Streamlit. One versioned decision-card JSON; CLI and web are renderers.

| Screen | Reads | Live or recorded |
|---|---|---|
| 1 Run board | `demo_run.json`, ledger CSV; footer: commit, params hash, LibreOffice version, run id | recorded |
| 2 Block detail | `decisions.json`, cassette, saved `EvidenceIndex`: W0 vs W_fresh, both blind orders, cited cell with row context, per-rule verdicts, decision, cost, latency | model output recorded; **checker recomputed live**, mismatch banner |
| 3 Break it | recorded index plus the real `check()` | all live, no LLM |
| 4 Case gallery | seeded draw with denominators: baseline catches, EIR fails, ESCALATE, wrong repair, false assurance, grader wrong | recorded |
| 5 Operating | INFRA rate, $ per workpaper, latency, coverage, CR/KR/FA with CI | recomputed from logs |
| 6 Audit trail | `approval_log.jsonl` hash chain; actor from git identity | chain verified live |

**Break it ($0).** Edit a citation (cell, quote, period, label) and `check()` reruns. A vi-VN number box. A checker v0/v1 toggle (git tag) on one decoy. A W0 byte flip: hash mismatch, approval refused. Replay: the cassette feeds the mock client; the output hash must equal the recorded one. Never live: any model call.

**If G2 = NO-GO,** use K4 logs. Screen 2 becomes a CEI trial: draft cell, evidence condition (A, B, silent, decoy), adjudicator answer, gate, gold from the hidden world (own gold, no firewall issue). Screen 5 becomes the certificate: risk-coverage curve, bound, 200 re-splits recomputed live. Study 1 shows only T0 package CSVs (votes, labels, `replay_fidelity.csv`), criterion IDs only, never FINAL.

### (c) Five live defence tasks (AI closed, examiner picks the input)
1. **Flip an operator.** Examiner mutates a claim-file line in a scratch clone. The student runs `make accept`, names the failing test or says "none", then writes the missing test in 20 minutes (fails on the mutant, passes on the original).
2. **Predict, then run.** Three examiner inputs (a vi-VN number, a decoy citation, an expression): predict verdict and reason code, then run.
3. **Failure drill.** Transport stub: 408 three times, then 402. Predict retries and outcome, read the ledger, state the money exposed.
4. **Review an AI patch.** 40 lines with a planted defect (swallowing `except`, literal `'DEV'`, unchecked quote); find it in 15 minutes.
5. **Clean-room rebuild.** One command rebuilds one headline cell offline from cassettes in a fresh clone; say what "identical" proves and does not.

Different inputs per student. Rehearse 12/11 and 4/19.

### (d) Fixes before any new paid run (B1, K4, K5)
Method: failing test, record the v0 number, fix, green; log each as an amendment under ruling 30. Gate: legacy settings keep the 8 DEV mock tasks byte-identical (415 artifacts).

1. **Normaliser locale** (`normalize.py:8,30,54`; tokenizer `checker.py:84`). Add `locale` in {en-US, vi-VN, auto-strict}, default en-US.
   - vi-VN: "1,5" = 1.5; "1.234,5" = 1234.5; "1.234" = 1234; "12,5%" = 0.125; dd/mm dates.
   - auto-strict returns None (UNRESOLVED) on ambiguous input ("1,234", "05/06/2025").
   - Properties: `parse(format(d, L), L) == d`; NFD text equals NFC text; the quote matcher finds "1.234.567,89".
   - Mutation score on the file >= 90%. 1.0 day.
2. **Checker binding** (`checker.py:92-111`: the label may sit anywhere in the row, title block or whole PDF page). Require the label to co-locate with the value, and the period in its column or row header.
   - Decoy suite, red first: wrong account, period, column and distant PDF label must REJECT with new reason codes.
   - Report v0 false-support, then v1; legitimate-citation pass rate on DEV mock logs drops <= 2 pp.
   - Mutation score on `_citation` >= 90%. 1.5 days.
3. **408 policy and INFRA** (`client.py:72`; `eir.py:31,82`). Mirror T0-R15/R16 (V): 408 is an attempt after sending, retried with the same body as a `retry` reservation; 401/402/403 and provider mismatch stop.
   - Tests: 408,408,200 returns the parse; 408 x attempts raises `INFRA:HTTP_408`, not `StopError`; reserved total <= attempts x ceiling; 402 stops. Add 408 to `test_retry_ceiling`.
   - `infra=true` is its own field; the frozen decision vocabulary stays.
   - Cassette round trip returns the same parse. 2.0 days (shared with (a) rank 2).
4. **DEV guard** (`eir.py:41`, `pipelines.py:14`, `bundle.py:11,43,48,72,100`; literal `'split':'DEV'` at `eir.py:126`, `tuning.py:24`). One `require_split()` reading a hashed manifest.
   - DEV output byte-identical; PILOT runs only if allowed; FINAL needs the v2-C hash plus a write-once `FINAL_OPENED` marker.
   - Source-scan test: no literal `manufacturing_v1_01_` outside the manifest. 0.5 day.
5. **Retrieved-K** (`eir.py:63-64` sends the whole D; `index.py:41` scans linearly). Deterministic `retrieve(block, K)` plus a dict index.
   - A/B swap cannot change the set; the checker still verifies against the full index; the prompt holds <= K records (asserted on the captured payload).
   - `at()` equals the old function on 10^4 random queries.
   - Recall@K >= 0.90 on 200 generated blocks, gold from `pbc_file_map`, never a rubric. 1.5 days.

Order: 3 and 4 by 11/19 (before B1); 1, 2, 5 by 12/04 (before K4 preparers and K5). Total 6.5 builder-days.

## 6. Sources
Local (V): `PIPELINE.md`, `STATE.md`; prompt `25` S5-S12; rulings `T0_R15`, `T0_R16`; `round2\panel_r2_15_se_reviewer.md`; `plans\02_PROPOSAL_v2.md` §5.7, §8; `round3\panel_r3_05_critical_path.md`; `d4-build\src\d4\` and `tests\test_client_ledger.py`; Pai branch `src/d4/demo/README.md`.
Web (V, 11/01): https://pypi.org/project/mutmut/ ; https://packages.debian.org/bookworm/libreoffice-calc ; https://docs.github.com/en/billing/managing-billing-for-your-products/about-billing-for-github-actions . From memory (R): Knight and Leveson 1986, correlated faults in N-version programs.
