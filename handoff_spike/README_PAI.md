# README_PAI — run 2 (from 16 Nov 2026)

**The only spec for Step 3 from Part D on is [`build/spike/DECISIONS_IN_FORCE.md`](../build/spike/DECISIONS_IN_FORCE.md).** This file only tells you how to start. It is deliberately **not** a summary: run 1 failed because the spec was summarized (DECISIONS_IN_FORCE §2, root cause 1). Where this file and the spec differ, the spec wins.

- Every person and every AI agent reads the spec **in full** before any action. For an AI agent, paste the whole file; never a summary.
- Split of work: **Pai Q1–Q4** (in the order P-0 → Q3 → Q4 → Q2 → Q1); **Dat Q5–Q11**; C2 labels by both; Claude does the review gates R1–R4.
- The run-1 brief is kept unchanged as [`README_PAI_RUN1.md`](README_PAI_RUN1.md), for history only.
- Run 1 (Parts D/E/W6, commit `1576a8c`) is on branch `spike/p-gen-1`, tag `spike-p-gen-1-run1`. Nothing is deleted.

## 1. Start in three steps

1. **Clone** (you need `git` and [`uv`](https://docs.astral.sh/uv/); FAB needs Python 3.12):
   ```
   git clone --branch spike/p-gen-1-r2 https://github.com/Dat071104/thesis-financial-workpaper-verification.git d4-spike
   cd d4-spike
   ```
   Keep this folder separate from any grading folder. Do not put a `.env` or API key in it; nothing in P-0 to Q2 needs one.
2. **Open your AI coding agent in `d4-spike/`** and paste the kickoff prompt from §2, **followed by the whole of `build/spike/DECISIONS_IN_FORCE.md`**, word for word. To copy the file:
   - Windows PowerShell: `Get-Content build/spike/DECISIONS_IN_FORCE.md -Raw | Set-Clipboard`
   - macOS: `pbcopy < build/spike/DECISIONS_IN_FORCE.md`
3. **Read the briefing the agent gives you** (format in §2), check it against the spec, then work through P-0 together with the agent.

## 2. Kickoff prompt (paste as is, then paste the full spec below it)

```text
You are helping Pai with Step 3, run 2, of the P-GEN-1 spike, in this repository (branch spike/p-gen-1-r2).

The full spec, build/spike/DECISIONS_IN_FORCE.md, is pasted verbatim below this prompt. It is the only spec and overrides every other file. Do not summarize it for yourself and work from the summary; work from the spec.

Your task in this first session is to READ and BRIEF, not to change anything. Do not edit, commit, generate seeds or make paid calls in this session.

1. Read, in this order:
   a. build/spike/DECISIONS_IN_FORCE.md (pasted below; also open the file and confirm it matches)
   b. handoff_spike/README_PAI.md
   c. build/spike/GATES.md
   d. build/spike/DEVIATIONS.md (coordinator rulings CR-01..CR-07, especially CR-06; deviations D-xx)
   e. build/spike/CONFIRM_POOL_CR06.md, build/spike/PHASE_C_REPORT.md, build/spike/SOLVER_BRIEF.md, build/spike/SOLVABILITY_RULES.md
   f. handoff_spike/README_PAI_RUN1.md (background only; loses on any conflict)
   g. Run-1 code and reports on tag spike-p-gen-1-run1, read with `git fetch origin --tags` and `git show spike-p-gen-1-run1:<path>`:
      src/d4s2/part_e_trial.py, part_e_runner.py, part_e_scorer.py, part_e_capacity.py,
      checker_part_d.py, checker_cases.py, checker_assay.py, rebuild_spike.py,
      tests/spike/test_part_e.py, tests/spike/test_checker_part_d.py,
      build/spike/CHECKER_PART_D_REPORT.md, build/spike/trial/README.md
   Do NOT read: anything in private/ (Pai is a C2 labeler), any .env or key file, the root HANDOFF.md / STATE.md / PIPELINE.md / docs/ / history/ / deliverables/ (they belong to other work and other roles).

2. Then give Pai a briefing in English, in this format:
   - Spec check: the commit of DECISIONS_IN_FORCE.md you read (`git log -1 --format=%h -- build/spike/DECISIONS_IN_FORCE.md`) and its line count.
   - Pai's scope in one paragraph: what P-0, Q3, Q4, Q2 and Q1 are for, and which run-1 issue (P1..P11) each one fixes.
   - For each of P-0, Q3, Q4, Q2, Q1: every checklist item copied word for word from the spec, and next to each one what already exists in the repo or on the run-1 tag, and what is still missing. Do not shorten or merge items.
   - The hard stops: gates R1 and R2 (what Pai must submit in GATES.md, and what is blocked until PASSED), the seed ranges, and the forbidden list from §0.
   - The session rule: Q2 (checker v2.1) is AI session A; the Q1 case builder is AI session B, a NEW session that never sees checker code. Say which session you are and what you must therefore not do.
   - The next three concrete actions for Pai, starting with P-0.
   - Anything unclear or contradictory, as questions for Dat. Do not guess; when in doubt take the stricter reading.

3. Stop after the briefing and wait for Pai.

Standing rules for every later session: tick a checklist item only with a path to its evidence; if an item cannot be done, record it in build/spike/DEVIATIONS.md and mark it PARTIAL; small commits under Pai's name with a Co-Authored-By line for the AI; git pull before work; never force-push; never edit src/d4/; never change the bytes of the frozen v1/v1.5/v2 checkers.

--- FULL SPEC FOLLOWS (build/spike/DECISIONS_IN_FORCE.md) ---
```

## 3. Later sessions

- Start each new agent session the same way: kickoff prompt + full spec. Then say which item you are on, for example "Continue with Q4."
- **Q2 and Q1 need different sessions.** Q2 (checker v2.1) is session A. The Q1 case builder must be written by session B, a fresh session that has never seen any checker code; in session B, do not let the agent open `src/d4s2/checker_*` or `src/d4/evidence/checker.py`. Record what session B was given in `build/spike/CASE_BUILDER_PROVENANCE.md`.
- At a gate (R2 after Q4, R1 before the held-out run), add the request block to `build/spike/GATES.md`, push, and tell Dat. Wait for `GATE Rn PASSED`.
- If your machine fails again: everything that matters must already be pushed, and the held-out zip's sha256 must already be in git (Q1).
