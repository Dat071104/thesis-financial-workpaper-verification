# PROMPT 41: Midterm progress report (LaTeX skeleton plus sourced draft), written by a Sonnet subagent

> **Written by:** Claude (plan owner), 2026-11-12, for the owner (SV1 Dat) and Pai (SV2). **Writer:** a subagent. The plan owner reviews the result. **Language:** the report is in English, and the Vietnamese registered topic name appears on the cover.
> **Deliverable:**
> - the folder `deliverables/report/midterm_2026-11/`;
> - a zip of that folder at `deliverables/report/MIDTERM_REPORT_2026-11-12.zip`;
> - a short final summary of at most 350 words.
>
> The owner uploads the zip and compiles it online (Overleaf, pdfLaTeX + BibTeX). **Never run pdflatex, latexmk, bibtex or any TeX compiler.**

`REPO` = `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`

## 0. Rules you must follow

1. **Writing standard.** Follow `REPO\deliverables\report\WRITING_SKILL_academic-originality-coach_v5.md`:
   - claim → evidence → interpretation → boundary → citation;
   - no generic prose;
   - no fabricated data, results or citations;
   - no detector-evasion tricks.
2. **Draft markers.** The students will rewrite the prose in their own voice.
   - Start every section with the comment `% DRAFT (AI-assisted, to be rewritten by the authors)`.
   - Follow it with `% SOURCES: <repo paths or git refs used>`. This is the provenance trail.
3. **Status words.** Use these words exactly: `Completed`, `Completed (DEV scope)`, `In progress`, `Pending`, `Planned`, `Gated`, `Future work`.
   - Anything not finished must say so visibly in the PDF, through `\inprocess{...}` (§3). The owner wants **no empty places**: every unfinished place shows a status text.
4. **Information firewall (hard rules).** You must **not** open, list or read any of these:
   - `REPO\runs\` (any file);
   - `REPO\_handoff\`;
   - `REPO\docs\rulings\T0_R*` files;
   - `REPO\deliverables\team\grading_tool\`;
   - any `_key` folder, `.env` or `*.key` file;
   - `C:\Users\ADMIN\.claude\`.

   Study 1 numbers come **only** from §2 of this prompt. Study 1 judge results, gate results (G1, G2) and fix/break numbers do not exist yet. Their places are `PENDING` frames (§3).
5. **Read only these sources.**
   - `REPO\main.tex`, the old IT-project report. Use **only** its form: cover pages, logo, front-matter order, geometry and styling. Take no content from it.
   - `REPO\tdtu_logo.png`.
   - The plan documents:
     - `REPO\evidence\REDTEAM_2026-11-01\D4_MASTER_PLAN_v4.2.html` (or `.pdf`);
     - `REPO\deliverables\team\THESIS_ROADMAP_2026-11-08.pdf`;
     - `REPO\evidence\REDTEAM_2026-11-01\plans\04_ADVANCED_PLAN_v4.1_FINAL.md`, `05_PLAN_v4.2_DELTA.md`, `06_PROTOCOL_CLARIFICATIONS_PC4-PC7_2026-11-10.md`, `07_STUDY3_DESIGN_NOTE_2026-11-10.md`;
     - `00_START_HERE.md`, `01_DECISIONS_REGISTER.md`, `03_PANEL_INDEX.md` in the same folder.
   - Research-process history: `REPO\evidence\REDTEAM_2026-10-11\` (the README and RT files, for the novelty checks), `REPO\STATE.md`, `REPO\PIPELINE.md`, `REPO\README.md`, and `REPO\deliverables\advisor\*` (only for background on how the direction was chosen).
   - Design only, no results: PREREG `REPO\docs\plan\23_PREREG_V2_T0_2026-10-19.md` (in Vietnamese) and `REPO\docs\plan\38_STUDY1_ADDENDUM.md`.
   - Citations:
     - `REPO\evidence\REDTEAM_2026-10-11\RT3_SOURCE_VERIFY.md`;
     - `REPO\evidence\REDTEAM_2026-11-01\cross_review_sol\PRIMARY_SOURCE_CHECKS.md`;
     - `REPO\evidence\PREP1\VERIFY\VERIFY.md`;
     - the reference lists inside the plan documents.
   - Git branches, read-only through `git show` and `git log` (never check out, commit or push):
     - `origin/spike/p-gen-1`: `build/spike/PART_A_RESULT.md`, `build/spike/COVERAGE.md`, `build/spike/WORLD_MANIFEST_DEV.csv`, `handoff_spike/README_PAI.md`, and `docs/prompts/37_PROMPT_OPUS_SPIKE_P_GEN_1.md` (on main);
     - `origin/build/sol-dev`: `build/READY_FOR_API.md`, `build/REPORT_READY_FOR_API_2026-10-22.md`, `build/RUNBOOK_B0.md`;
     - `origin/test/Pai_baseline`: commit log only, plus file names.
6. **Citations.**
   - Cite only sources whose existence and bibliographic data appear in the files above. You may also verify a source on the web if you have a web tool.
   - Every `.bib` entry gets a `% verified-in: <file or URL>` comment line above it.
   - A source you cannot verify is not cited. Write `\inprocess{citation to be added}` instead.
   - **FinancialAuditBench** is built from **synthetic** audit engagements based on real statistics and audit expertise. Call it "realistic synthetic audit binders" and never "real client workpapers". Check its wording and arXiv id (the files point to `2609.32835`) against the verification files.
7. **Do not compile.** Do the static checks in §5 instead.

## 1. Cover and administrative facts (from the owner, 2026-11-12)

- **Covers:** the same two cover pages as `main.tex`, using the old form: VIETNAM GENERAL CONFEDERATION OF LABOUR / TON DUC THANG UNIVERSITY / FACULTY OF INFORMATION TECHNOLOGY, then the logo.
- **Students:** Nguyen Thanh Dat --- 722I0004, and Pai Hein Kyaw --- 523K0078.
- **Title:** "Fix or Break? Measuring When LLM Review Repairs or Corrupts Financial Workpapers".
- **Registered topic** (code **LV040**). Show it in Vietnamese with diacritics, with an English rendering under it:
  - "Nghiên cứu các kỹ thuật LLM và Agentic-RAG để phát triển các hệ thống Agentic AI cho các bài toán Tài chính";
  - "Research on LLM and Agentic-RAG techniques for developing agentic AI systems for financial problems".
- **Label:** GRADUATION THESIS --- MIDTERM PROGRESS REPORT.
- **Major:** Computer Science. **Course code:** 503113. **Topic code:** LV040.
- **Supervisor:** Dr Le Anh Cuong.
- **Place and year:** HO CHI MINH CITY, 2026.
- **Midterm date:** `\inprocess{midterm date to be confirmed (planned around 19 November 2026)}`.
- **Defence date:** `\inprocess{to be confirmed with the supervisor}`.
- **Vietnamese on pdfLaTeX.** Load `\usepackage[vietnamese,english]{babel}` (English stays the main language) and wrap Vietnamese text in `\foreignlanguage{vietnamese}{...}`. Overleaf has vntex. Keep `[T1]{fontenc}` as `[T5,T1]{fontenc}`.
- **Step status, per the owner:**
  - Step 1 (plan adopted, supervisor accepted the scope, faculty AI rule checked): `Completed`.
  - Step 4 (Vietnamese regulation study): `Planned`. It has not started; the planned corpus freeze is 30 Nov.
  - Study 3 (trained verifier) and the teacher–student work: `Future work / planned`.
  - Studies 2 and 2b: `Gated`. They depend on the P-GEN-1 outcome.
- **Contribution log** (as in the roadmap):
  - **Dat (SV1):** plan adoption and coordination of the executor runs; checking executor reports; SV1 grading.
  - **Pai (SV2):** SV2 grading; the P-GEN-1 spike (Part A and Part B committed 12 Nov; Part C pending); `test/Pai_baseline` branch work; lead on the Vietnamese answer keys (planned).
  - **Both:** writing the report.
  - **AI assistance:** Claude acted as plan owner and advisor. AI coding agents ran the machine work (executor). The red-team review panels were AI-simulated. Disclose all of this (§4, Appendix D).

## 2. Verified numbers you may use (and only these for Study 1)

### 2.1 FinancialAuditBench (FAB)

- **Size:** 45 review tasks, 6 binders, 533 criteria. MIT licence.
- **T0 split:** 8 DEV, 15 PILOT, 22 sealed FINAL.
- **Agent backbone:** `openai/gpt-6-luna`, through OpenRouter.
- **Official FAB judge:** `openai/gpt-5.6-luna`.
- **Sensitivity judge (judge-2):** `anthropic/claude-sonnet-5.5`.
- **Replay:** outputs of 10 published leaderboard models were re-graded.
- **Contrast:** standard Review against FRESH re-derivation (the first step of EIR), producing Version 1 and Version 2 of each draft W0.

### 2.2 T0 spend by stage

These figures are settled and reconciled, as of 2026-11-12 16:00 +07:00.

| stage | requests | settled_usd |
|---|---:|---:|
| E1 (judge diagnostics) | 1552 | 1.86110432 |
| E1B (early measurement / replay) | 698 | 2.26296312 |
| E2_AGENT (review and FRESH agent runs) | 79 | 5.623368130 |
| E2_JUDGE | 1606 | 4.08016876 |
| JUDGE2 | 59 | 2.206898 |
| PROBE | 5 | 0.0013645 |

- Total key usage at that time was $16.18, which includes $0.18 for the late B0-REJUDGE pass, still running.
- Caps: hard cap $33.00; report-and-stop at $26.40.
- Make `data/t0_spend_by_stage.dat` from this table, and caption it "snapshot, final numbers after T0_DONE".

### 2.3 Human validation (two independent blind graders)

- **Calibration wave 1:**
  - each grader scored 7/10;
  - 3 items were then voided after a disclosed audit found them defective;
  - each grader was rescored at 7/7, a pass (threshold 80%).
- **Confirmatory calibration retake (CALIB-R):** SV1 9/9, SV2 8/9.
- **Round 2, before reconciliation:**
  - Packet A (G1C): 30 items, 28/30 agreement, Cohen's κ = 0.865;
  - Packet B (G2): 30 items × 3 views = 90 labels, 86/90 agreement, κ = 0.910. Per view: draft W0 30/30 (κ = 1.000); Version 1 29/30 (κ = 0.918); Version 2 27/30 (κ = 0.800). These are the values in the hash-locked file. Chart the five bars: G1C, G2-W0, G2-V1, G2-V2 and G2-all, as agreement % with the κ written on each bar;
  - 0 UNSURE labels;
  - two-wave protocol: the independent labels were hash-locked first, then only the 6 disagreements were reconciled, with all 6 resolved and 0 unresolved.
- **Self-reported grading time:** about 4 h for SV1 and about 5 h for SV2, for Packets A + B. The tool timer was defective; disclose this.
- **G1 definition:** G1(c) passes if the judge agrees with the reconciled human label on ≥ 24/30 items **and** the one-sided 80% Clopper–Pearson lower bound is ≥ 0.70. G2 is the headroom gate of PREREG §5.6–5.7.

### 2.4 Protocol facts worth one table ("integrity log")

- PREREG frozen 2026-10-22.
- The Study 1 analysis addendum was frozen before the round-2 labels were handed in, on 2026-11-11, with an exposure statement.
- Executor switches were logged.
- One registered descriptive component (B0-REJUDGE, the judge noise floor) was missed at S6 and is being run late, before the gates. It does not affect any gate.
- The grading timer was defective, so self-reported times are used.

### 2.5 P-GEN-1 (Step 3; read the branch files yourself)

- **Part A: PASS.**
  - Stock versus wrapper equivalence held for 3 seeds × 2 industries, with 7 tests passed in 461.43 s.
  - Repeatability held: the same seed gave the same `sampled_world.json` SHA-256.
  - 20 DEV binders were generated, 10 per industry.
  - Generation time: manufacturing mean 36.464 s (range 25.964–58.823); staffing mean 23.693 s (range 17.561–30.625).
  - Per-binder seconds are in `WORLD_MANIFEST_DEV.csv`. Extract `seed,industry,seconds,artifact_count` into `data/pgen1_partA_times.dat`. Do not copy the hashes.
- **Part B: all selected targets exact, 0 mismatches.**
  - The counts per industry and family (COPY, AGGREGATE, ARITHMETIC) are in `COVERAGE.md`.
  - Put structurally eligible vs kept-and-exact counts into `data/pgen1_partB_coverage.dat`.
- **Part C** (displayed-pack solvability): `Pending`.
- **Overall P-GEN-1 outcome** (PASS / NARROW / other, as defined in plans/06): `Pending`. The report is due by 22 Nov.
- **Never** mention or use private answer values.

## 3. LaTeX layout (Overleaf, pdfLaTeX + BibTeX)

```
midterm_2026-11/
  main.tex            % preamble + \input of the parts below; packages: geometry (as old main.tex), graphicx, booktabs, tabularx, longtable, array, xcolor, hyperref, caption, subcaption, float, placeins, enumitem, amsmath, amssymb, natbib, tikz (libs positioning, arrows.meta, shapes.geometric, fit, calc, backgrounds), pgfplots (\pgfplotsset{compat=1.18}), babel[vietnamese,english]
  macros.tex          % \inprocess{..} = red bold box "IN PROCESS: ..."; \pending{..}; \todoauthor{..} (blue, switch \showauthortodostrue/false); status colour macros; \file{..}
  frontmatter/cover.tex, acknowledgements.tex, declaration.tex (incl. AI-use disclosure DRAFT), abstract.tex, abbreviations.tex
  chapters/ch1_introduction.tex ... ch7_conclusion.tex
  appendices/appA_artifacts.tex, appB_status_matrix.tex, appC_claim_ledger.tex, appD_contribution_ai_use.tex, appE_integrity_log.tex
  figures/*.tex       % one TikZ/pgfplots figure per file, \input from chapters
  data/*.dat          % whitespace-separated, header row; every number comes from §2 or the branch files
  references.bib
  tdtu_logo.png
  README_COMPILE.md   % Overleaf: upload zip, compiler pdfLaTeX, main document main.tex, run twice (BibTeX); list of IN PROCESS places to fill after T0_DONE
```

The main body is **15–25 pages**. Appendices come extra.

### Chapter plan (midterm scope)

1. **Introduction** (about 3 p).
   - Open with a concrete motivating case: a correct draft cell changed to a wrong value by an AI reviewer, and an error the reviewer misses. Mark it as a constructed illustration.
   - Problem statement: input W0 + evidence D + procedure P → output W1 + findings + per-item decision. The reviewer never sees the marking scheme.
   - Objectives.
   - An RQ table (RQ1–RQ5 plus the checker question) with Study, method and status.
   - Contributions, with a "what we do not claim" box.
   - Scope, and the report organization.
2. **Background and related work** (about 3–4 p).
   - Audit workpaper review and reperformance.
   - LLM self-correction and its limits.
   - LLM-as-a-judge reliability.
   - Independent re-derivation and verification.
   - Financial and agentic benchmarks (FAB).
   - Agentic-RAG context, because of the registered topic: one paragraph linking evidence retrieval and grounding to EIR.
   - A **closest-work comparison table**: what exists, what we reuse and cite, what is our delta.
   - Gap statement. Distinguish verification, self-review, evidence-grounded repair and model-based evaluation.
3. **Research process and problem formulation** (about 3–4 p).
   - **How the RQs were found**, with a TikZ timeline figure. Sources: `STATE.md`, the evidence READMEs and the decision register.
   - Professor topic list → direction "verification blind spots" on FAB → feasibility gate → proposals → novelty "kill" checks (RT1–RT5) → red-team panel rounds (round 1: 8 panels, round 2: 17, round 3: per `03_PANEL_INDEX.md`) → master plan v4.2 frozen on 1 Nov → PREREG frozen on 22 Oct for Study 1. Verify dates from the files; fix the order if the files say otherwise.
   - Formal definitions: W0, D, P, W1, the cell outcome classes (fix, break, keep, miss, unresolved), CR and KR, and the planned utility U(π) = πCR − (1−π)KR.
   - Hypotheses with falsification conditions.
   - Information hygiene and preregistration (firewall, sealed FINAL split).
   - Clustering note: cells inside one binder are not independent.
4. **Proposed method: EIR** (about 2–3 p).
   - The four steps (derive first, compare, blind A/B adjudication in both orders plus an evidence checker, repair only with proof), in a TikZ pipeline figure.
   - Baselines: Review, FRESH, EIR without the checker, Always-Accept.
   - Implementation status from `build/sol-dev` (READY_FOR_API, test count, mocked pipelines). Check against the branch files.
   - Mark what is implemented versus planned.
5. **Study 1: fix/break measurement on FAB** (about 4–5 p).
   - Dataset and split; models; T0 pipeline figure (TikZ).
   - Gates G1 and G2, defined.
   - Human validation protocol: blind graders, calibration, two-wave lock then reconcile.
   - **Real charts:** (a) grading agreement (§2.3); (b) T0 spend by stage with cap lines (§2.2).
   - **PENDING frames:** (c) judge–human agreement for G1; (d) fix vs break rate for Review vs FRESH. Each frame is an empty pgfplots axis with a centred `PENDING --- filled after T0_DONE` node, and the caption says so.
   - Status table.
   - Integrity log (§2.4), short here, in full in Appendix E.
6. **Step 3: exact-answer environment, P-GEN-1** (about 2–3 p).
   - Why it is needed (judge-free evaluation; unlimited fresh data).
   - Design: retained world; COPY / AGGREGATE / ARITHMETIC families; exact `Decimal` equality.
   - Gates and the four outcomes, from plans/06.
   - **Real charts:** (e) Part A generation time per binder by industry; (f) Part B eligible vs kept-and-exact per family and industry (log axis if needed).
   - Part C and the overall outcome are `\inprocess`.
7. **Remaining work, timeline and risks** (about 2 p).
   - A TikZ Gantt chart of Steps 1–7 with the roadmap dates (May-defence track). Label it "planned; defence date to be confirmed".
   - Risk register table: risk, consequence, mitigation.
   - The cut order.
   - Studies 2, 2b and 3 as gated or future work.
8. **Conclusion of the midterm** (about 1 p). What is established, what is pending, what the supervisor is asked to confirm.

### Appendices

- **A. Artifact and reproducibility index.** Branches and their latest commit SHA (from `git log -1 --format=%h`), key file paths, and how to re-generate each chart from `data/`.
- **B. Experiment status matrix.** Columns: VERIFIED / IN PROGRESS / GATED / PLANNED, for every study and component.
- **C. Claim ledger** for the report's core claims (skill format).
- **D. Contribution log and AI-use disclosure.** A DRAFT statement for the authors to confirm.
- **E. Integrity and deviation log.**

### Figures

Use about 8–10, each `[H]` or `[htbp]`, with a caption that states n, units and the data source.

- TikZ: F1 research framework / study map, colour-coded completed, in progress, gated or planned; F2 RQ discovery timeline; F3 EIR pipeline; F4 T0 pipeline; F5 Gantt.
- pgfplots, real data: F6 agreement; F7 spend; F8 P-GEN-1 times; F9 P-GEN-1 coverage.
- Pending frames: F10a and F10b.

Use one colour-blind-safe palette defined in `macros.tex`.

## 4. Front matter content

- **Acknowledgements:** short and specific, about the supervisor.
- **Declaration:** in the style of the old file, adapted to research. Include a DRAFT AI-use paragraph:
  - AI tools assisted with planning, red-team review simulation, executor automation and drafting this report;
  - all human labels were produced by the two students without AI;
  - the authors verify all claims and citations.
- **Abstract:** about 250 words, specific, with the status stated honestly.
- **Abbreviations:** FAB, EIR, CR, KR, W0, LLM, RAG, PREREG, DEV/PILOT/FINAL, SV1/SV2, κ, CP, and so on.

## 5. Static checks (instead of compiling)

Write a small Python script `tools/latex_static_check.py` outside the report folder, in the scratchpad or `deliverables/report/_tools/`. It must check:

- `\begin{X}` and `\end{X}` match per file;
- braces are balanced per file, ignoring `\{` and `\}`;
- every `\input` and `\includegraphics` target exists;
- every `\ref`/`\autoref` has a matching `\label`;
- every `\cite*{key}` exists in `references.bib`;
- no duplicate labels or bib keys;
- every `\addplot table` file exists and its columns match the header;
- no non-ASCII characters outside `\foreignlanguage{vietnamese}` blocks and comments. Escape `%`, `&`, `_`, `$`, `#` in text.

Run the script, fix everything it finds, and report the output. Then make the zip. The zip root must contain `main.tex` directly, not a nested folder.

## 6. Final summary (≤ 350 words)

- The file list.
- Page estimate.
- Figures: real or pending.
- Every `\inprocess` place.
- Citations used, and any you dropped.
- Static-check output.
- Any fact in this prompt that you found contradicted by the files. Report it, and do not silently change it.
