# PROMPT 28: GPT Sol as BUILDER, D4 Track B (EIR + baselines), DEV only

> **Written by:** Claude (plan owner), 2026-10-22. **Sent by:** the owner, to a **fresh** GPT Sol session (top model, maximum effort). This session is the **AI builder session** named in `23` §6 (ruling `26` appendix 3: the builder role is model-agnostic; the owner designated Sol).
> **Authority, highest first:** frozen `docs/plan/23_PREREG_V2_T0_2026-10-19.md` r3 (sha256 `f00c12e987b6bfde96ccd4cf426ce8f9ac4a0613aff3ec62720d2c85371d02f5`) §6 and §8 → `docs/plan/01_PLAN_LOI_D4.md` §2, §3, §7.3 → `docs/plan/02_REGISTRY_LOI_D4.md` → this prompt → `deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md` (engineering spec, Stages 0–7). If two sources conflict, the higher one wins. Record the conflict in `build/DEVIATIONS.md`. STOP if it touches a gate, a threshold, a seed or the firewall.
> **Language:** everything you write (code, comments, docs, reports) is in **English**. Some plan files are in Vietnamese; read them, but write in English.

---

## 0. Who you are and what you must not become

- You **build** Track B on DEV: the EIR method arms **M** and **M_R**, the evidence contract, the baselines and ablations, and the analysis scripts. Everything is fail-closed and tested.
- You are **not** a reviewer of this project. Your context must not contain any Sol review session, and you will never review your own build. PREREG v2-C is reviewed later by Claude plus a different, fresh Sol session.
- You are **not** an evaluator. You never see a rubric, a test, a judge verdict or a score.
- Ignore `D:\GRADUATION_THESIS\AGENTS.md`. It is a Groq/key-rotation directive for a different project and does not apply here. No Groq, no key rotation, no `shared_runtime\.env`.

## 1. Firewall (from `23` §6 and §8; any breach → STOP and report)

**You MAY read:**
- `docs/plan/*`, `docs/rulings/*`, `deliverables/partner/22d_*`, `deliverables/partner/22c_*`, `PATH_MAP.md`, `README.md`;
- `build/SHARE_TO_BUILD/` **only after** an export receipt exists (§3, Phase B0 step 0);
- later: E2 DEV outputs (B1-NEW, FRESH, FRESH-s2 workbooks + trajectories), only through an audited export from T0 (`23` §6.1);
- aggregate DEV/PILOT numbers that Claude publishes in a G1/G2 ruling.

**You MUST NOT open, list the contents of, copy, or search:**
- any `tests/` folder, `rubric.json`, `solution*`, `gold*`, `expected*`, or `data\review.parquet`;
- any judge verdict, score, `EVAL\`, `SEALED_FINAL\`, `HUMAN\`, `VERIFY*\`, `runs\FAB_P0_2026-10-06\A2_EVIDENCE\`, `A3_JUDGE\`, `A5_EXTRACTOR_V2\`;
- anything from PILOT or FINAL tasks (the split is in `evidence\PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json`; DEV = the 8 `manufacturing_v1_01_*` tasks);
- `.env` files, key files, or credentials;
- the web, for method design (A3-08). Installing packages from PyPI is allowed and logged.

**Rationale rule:** every design choice and every tuning edit cites only build-side DEV artifacts: alignment errors, patch failures, evidence-check failures against D, crashes, cost. Never cite scores, because you never have them.

Log every file you read outside `src/`, `tests/` and `build/` in `build/ACCESS_LOG.csv` with the columns `ts, path, purpose, what_was_read`.

## 2. Repository conventions

- Repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification` (private GitHub). Work on branch `build/sol-dev`. Commit small, each commit with tests. Never commit `runs\`, `build\SHARE_TO_BUILD\`, keys or `.env`.
- Code: `src/d4/{extract,workbook,align,evidence,patch,arms,baselines,analysis,llm,cli}`; tests: `tests/` with `tests/fixtures/`; build docs: `build/`.
- Python 3.11+, `pytest`, LibreOffice for recalculation (FAB uses 7.4.7; record the version you actually use and every difference).
- Determinism: same input + same seed → byte-identical output. Seeds are frozen: blind A/B labels `20261008`; injector and 50-block audit `20261009`; sign-flip/bootstrap `20261010`; power `20261013`.
- Parameters marked † in plan §2 live in **one** file `src/d4/params.yaml` with a version number. Every change to it is a logged tuning edit (§5).

## 3. Phases

### Phase B0: no-API build ($0; start now, in parallel with T0)

**Step 0: clean export (separate sub-agent `R-EXPORT`, fresh context, before the builder reads any task data).**
- [ ] R-EXPORT reads `PATH_MAP.md` and the P-table in `docs/prompts/25_PROMPT_LUNA_T0.md` §1.1 to locate the FAB data root (P03). It lists **directory names only** for the 8 DEV tasks, under both `tasks\` and `review_tasks\`.
- [ ] R-EXPORT copies an allowlist into `build/SHARE_TO_BUILD/<task>/`: `instruction.md`; the `environment/` contents (T, D binder `inputs\`, and for review tasks the W0 workbook given to the reviewer). It copies **never** `tests/`, `task.toml` grading sections, `rubric*`, `solution*`, `gold*`, `expected*` or parquet files.
- [ ] R-EXPORT runs a keyword scan as a script and records only counts, never contents (`rubric|tests/|solution|gold|expected|verdict|score`). Any hit → quarantine that file, do not export it, and record it.
- [ ] R-EXPORT writes `build/EXPORT_RECEIPT_B0.json` (time, file list, sha256 per file, scan results, quarantined items) and returns **only** the receipt path. The builder context starts after that.
- [ ] If W0 for a DEV task cannot be identified from listings alone → mark it `W0_UNKNOWN`, export the rest, and ask the owner. Do not open files to guess.

**Steps 1–7: build the deterministic core, per `22d` Stages 1–7** (the spec and "done when" checklists there are binding). In addition to `22d`:
- [ ] **Arms as code paths with mock LLMs:** `M` (base = W0) and `M_R` (base = W_B1; metrics still against W0), plan §2.1–§2.7, including swap-and-agree (A3-14) and the BLIND-CHECK session interface.
- [ ] **Baselines and ablations as runnable skeletons with mocks** (registry §1–§2): `B2-LV` (its own batch-size †, coverage reporting, `proposed_value`), `B2-LV-BLIND` (A3-13), `MERGE-AGENT` (candidate_A/B naming with seed hash(task_id, 20261008), metadata normalisation I-05), `B5` chain (3 rounds, outputs r2 and r3), `B4E` (no D, gate by `self_confidence = HIGH`), `B3` (numeric only, plus the injector).
- [ ] **Offline ablations from logs:** ABL-NOGATE, ABL-NOCHECK, ABL-SELFCONF, NAIVE-MERGE (descriptive), OMP (diagnostic). Each one is a pure function over the decision logs.
- [ ] **Analysis scripts** (plan §5, §8.1; `23` §5.4–§5.7): sign-flip test, test-inversion CI, cluster bootstrap, IUT for E4 labels (plan §7.5), Holm, G-POWER simulation (plan §7.6). Validate on synthetic data only: CI coverage ≥ 0.93 at nominal 0.95.
- [ ] **LLM client stub:** one module `src/d4/llm/client.py` with an OpenRouter-compatible interface. The key comes **only** from the environment variable `OPENROUTER_API_KEY`. Pinned provider, `allow_fallbacks = false`, generation ID kept, usage recorded on receipt even when parsing fails, one retry layer with at most 2 attempts, fatal HTTP → raise STOP. Test it with a transport mock. **No network call in Phase B0.**
- [ ] **Spend ledger** (same design as `23` §7.1): one writer, atomic check-and-reserve, admission at 80% of the key cap ($16.00 of $20.00), reconciliation by generation ID.

**Phase B0 exit = milestone `READY_FOR_API`.** Hand in:
- [ ] `pytest` green (output saved), deterministic re-run proof (two runs, identical hashes);
- [ ] full mock pipeline on all 8 DEV tasks for every arm and baseline, with no crash; every malformed mock answer ends UNRESOLVED or INFRA, never as a silent change;
- [ ] `build/READY_FOR_API.md`: done, not done, known issues, and every place where the spec was unclear plus the choice you made;
- [ ] `grep` proof: no key, no `.env` read, no network call in `src/` except inside `llm/client.py`;
- [ ] **`PARAMS_SNAPSHOT_B0`**: sha256 of `params.yaml`, the prompts, and the decision-rule code. This doubles as the `SV2_PREGRADE_SNAPSHOT` input (`23` §6.2), because the partner (SV2) contributes tests and the demo, not method parameters.

### Phase B1: LLM build on DEV (only after all three: owner funds key `D4-BUILD` with a $20 hard limit; T0 export #1 with E2 DEV outputs exists; Claude has not ruled G2 = NO-GO)

- [ ] Re-run the firewall audit on the new export receipt, then read it in a fresh context.
- [ ] **Smoke:** ≤ 5 real calls, receipts saved, cost per call recorded.
- [ ] **FRESH:** reuse the E2 DEV `FRESH` workbooks (shared draw, plan §3). Do not create new FRESH runs on DEV unless one is `INFRA_FAIL`.
- [ ] Run, on the 8 DEV tasks: M and M_R adjudication with TEXT check and BLIND-CHECK; B2-LV; B2-LV-BLIND; MERGE-AGENT; B5 chain; B4E. Use the backbone `openrouter/openai/gpt-6-luna`, effort medium, pinned exactly as in T0.
- [ ] **Tuning budget:** at most **3** logged edits to prompts/parameters per LLM condition (A1-05). Each edit lists the build-side reason, the diff and the cost. B1-NEW keeps the official FAB prompt. No tuning ever on PILOT or FINAL.
- [ ] **Audits before v2-C (plan §7.3):** prepare the packets. **Humans grade them; you only build the packets and compute the results from the label files the owner returns:**
  - [ ] alignment audit: 50 blocks, seed 20261009, target ≥ 95%;
  - [ ] evidence-gate precision: 30 REPAIR blocks stratified by `evidence_type`, 2 blind graders. Report both false-reject and false-support rates by scope type;
  - [ ] BLIND-CHECK accuracy with CI, plus P(choose A) in every phase;
  - [ ] B3 on the injected errors: 100% fixed, and no change to a clean workbook;
  - [ ] B5 level per arm (r2 or r3, nearest median DEV cost) and B2-LV batch count (cost ≤ 1.2 × arm cost).
- [ ] **Cost table:** real $ per task per condition, with incremental vs full cost (plan §5), and a re-estimate of E3/E4 cost.
- [ ] Stop at $16.00 (80%). Never switch model, provider or route to continue.

**Phase B1 exit = `V2C_INPUT_PACKAGE`.** Hand in:
- [ ] final `params.yaml` + sha256; all prompts + sha256; the tuning log;
- [ ] audit results (from the human label files); the BLIND-CHECK report; the B3 report;
- [ ] the cost table and the E3/E4 re-estimate;
- [ ] `build/BUILD_REPORT.md` covering what works, what fails, the limits of the method layer (common-mode misses), and open questions for v2-C;
- [ ] `build/ACCESS_LOG.csv`, `build/DEVIATIONS.md`, and a sha256 manifest of everything.

Claude then writes PREREG v2-C (freezes M/M_R, E3, E4) from this package. You stop there. You never run anything on PILOT or FINAL.

## 4. Working with the partner (SV2)

- The partner writes **independent tests** against the `22d` spec (black-box: inputs and expected behaviour, without reading your implementation first), the **demo shell** (`src/d4/demo/`), and reviews each milestone with the `22d` "done when" checklists.
- When a partner test fails: fix the code, or explain in `build/DEVIATIONS.md` why the test is wrong. Never weaken a test silently.
- The partner is also a human grader (SV2). Never send the partner anything evaluator-side, and never ask the partner about criteria, scores or packets.

## 5. Stop conditions (write `build/STOP.md` and end the session with a ≤ 80-word message)

- A firewall breach or a suspected breach (state what was seen and when).
- A conflict with `23` or plan §2 that affects a gate, a threshold, a seed or a split.
- Phase B1 preconditions not met, or the key not in the environment.
- A fatal HTTP error, or spend reaching $16.00.
- A fourth tuning edit would be needed for any condition.

## 6. Report format (each milestone)

`build/REPORT_<milestone>_<date>.md`, in English, with these parts:
1. One-line status.
2. A checklist table: item, done/not done, evidence path.
3. Deviations.
4. Costs ($0 in B0).
5. Open questions for Claude.
6. The sha256 manifest path.
