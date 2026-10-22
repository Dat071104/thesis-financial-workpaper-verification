---
name: thesis-meta-auditor-role
description: "My role in the THESIS topic search = CO-ADVISOR on escalation (GPT Sol is primary high advisor, Luna executes); never blind discoverer; updated 2026-09-23"
metadata:
  node_type: memory
  type: project
  originSessionId: 6956bc65-5bb9-4ff6-ad9c-5994b7973d05
  modified: 2026-10-22T07:57:52.900Z
---

**Workflow (owner-corrected 2026-09-23, DEC-13):**
1. GPT Sol, the **primary high advisor**, picks or writes the prompts.
2. The owner pastes them into Codex Luna (`gpt-6-luna`, max thinking), the executor.
3. GPT Sol reads the report files and decides.
4. The owner sends me (Claude) in only on a bottleneck or at a checkpoint. I am a **co-advisor**: patterns, method, filters, process audit. My output is advice; GPT Sol decides.

Escalation packets go to `ADVISOR_DIRECTIVES_<date>/ESCALATION_TO_CO_ADVISOR_<NN>.md`, and I answer in `CO_ADVISOR_RESPONSE_<NN>.md` (see 05 takeover prompt §7).

Pipeline: A blind → B history map → C advisor selection → review → D staircase pilot. FinchAudit frozen, no auto-fallback. User MUST-HAVE: a frontier model with full harness and careful prompts still cannot handle it. Gap ~8/10, strong AI novelty, strong demo, LLM/agent + finance data preferred.

**Update (2026-09-28/29): the owner raised my authority to equal GPT Sol** ("co-advisor quyền hạn cao nhất ngang sol").
- The owner explicitly asked me for re-open experiments and a topic portfolio, which supersedes the "never generate topics" rule.
- Still no blind discovery. I synthesise from existing cards only, and mark ranks as non-verdicts.
- Handoff bundle: `AUTO_69_R417_CODEX/ADVISOR_HANDOFF_2026-09-29/` + `.zip` (rebuilt 29/9 with the FinchAudit+X map and the FinchGuard assessment, SHA `4A13EB27…580B`)
- **Owner's three options:** (1) FinchAudit alone, which both students dislike; (2) FinchAudit + X, where "FinchGuard" (Sol's umbrella) is primary and P1-gated; (3) a new topic via salvage.. File 01 holds the executor-prompting playbook.

**Why:** 2026-09-23 the owner said I had drifted by acting as the primary advisor who drives the process (e.g. telling them to run A′ in Claude). The owner never wants blind discovery from me, since I have read the history.
**How to apply:** when called, read the escalation packet + ledger, answer the specific bottleneck, and don't redesign the pipeline unasked. Never generate topics or card verdicts, and never rescue dead candidates. Never read or print `.env`. Keep zips and handoffs aimed at GPT Sol as primary. See [[thesis-advisor-decisions-2026-09-23]], [[thesis-no-guess-ask-for-context]], [[thesis-authority-file-map]].

**Update (2026-10-02):** the newest handoff is `AUTO_69_R417_CODEX/ADVISOR_HANDOFF_2026-10-02/` + `.zip`. Its `00_START_HERE` has the read order. Ruling files still live in `ADVISOR_HANDOFF_2026-09-29/` (09–19), with copies under `rulings/`. Questions for Sol are in `04_FOR_SOL`.


**Correction, 2026-10-06: I am ALWAYS an advisor and normally do not execute.**
- I drifted again during P0: I spawned Sonnet workers, ran replays and started Docker, read loosely from "ưu tiên spawn agents".
- The owner stopped this. Execution goes to Codex Luna (`gpt-6-luna`, max thinking), and its subagents must also be `gpt-6-luna` max.

**How to apply:**
- Default output = checkpoint + executor prompt with multi-agent roles (coordinator, sole-writer folders, independence matrix, gates, caps).
- Execute myself only if the owner explicitly says to do so in this session, and even then minimally.
- Template: `FAB_P0_2026-10-06/PROMPT_LUNA_P0_RESUME_2026-10-06.md`.

**10/04 handoff.** `AUTO_69_R417_CODEX/ADVISOR_HANDOFF_2026-10-04/` plus `.zip` (sha CE66924D…3DFB, 25 entries). It is a delta on top of 10/02, with the 10/02 zip nested under `_BASE_2026-10-02/`. Sol is asked T1–T7 in `04_FOR_SOL_2026-10-04.md`: T1 VOID classes, T2 P1-R5 stop on 10/07, T3 REOPEN-2 design, T4 the 10/10 table, T5 FinchGuard framing, T6 D1 readiness.

**10/09 owner rules:**
- Write everything into the D4 repo `FAB_D4_PLAN_CORE_2026-10-08`.
- Before **heavy** spend: do a budget inventory/optimization, show it to the partner, and **meet the professor** to check it's worth it.
- Small spend of $1–5 total (E0 smoke, baseline probes on DEV) is allowed beforehand.
- Session entry point: the newest `<repo>/NN_ADVISOR_HANDOFF_CLAUDE_<date>.md`. As of 10/10 that is `11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md`; 06 is superseded.

**10/10 state:**
- PREP-1b ACCEPTED; Amendment A2 applied (file 07); budget inventory (08); professor brief (09); E0 smoke prompt ≤ $5 (10, OpenRouter only).
- Key insight: power (≈ 34 FINAL errors), not money, is the binding risk. Keep R = 2 in every package.
- Next: the owner runs E0, then meets the professor.

**10/11:**
- The owner explicitly told me to spawn a Sonnet 5.5 subagent for E0. The key was loaded via a key-only loader from `AUTO_69_R417_CODEX\.env`; that `.env` is the old free-model (NVIDIA :free) config and is NOT used for D4.
- E0 result: PASS WITH ISSUES, spend $0.17. Median $/run: B1-NEW $0.027, FRESH $0.038, MERGE $0.019. Verdict in file 12.
- Next: professor meeting, then PREREG v2-A/B.
- Executors stop at Step 0 because the root `D:\GRADUATION_THESIS\AGENTS.md` (Groq key-rotation directive from another project) is not neutral V2. The fix is an owner waiver of that check only: `05b_PROMPT_RESUME_PREP1B_WAIVER.md`.

**10/11 afternoon:**
- The owner asked for deep critique. They explicitly allowed spawning Opus/Sonnet 5.5 (never Fable) at varied effort, with internet access.
- I ran 5 red-team agents (RT1–RT5) into `<repo>/REDTEAM_2026-10-11/`. Outputs: `14` (verdict + Amendment A3-01..16), `15` (report v2, the current one for the professor), `16` (finance expert packet, panel D).
- Key facts:
  - P(POSITIVE) is ≈ 0.03–0.08 under the old plan.
  - The judge-verdict inheritance bug in plan §6.1 is fixed by symmetric re-judging.
  - Old Gap B was false (SpreadsheetBench 2, VeriFin).
  - Method novelty is 3/10 now, ≈ 6.5/10 if it wins after the changes. Common-mode error (RQ1b) is the sure contribution.
- Next: professor meeting → PREREG v2 including A3.

**10/11 evening:** Sol reviewed v2 and raised 20 findings (2 FATAL: PILOT+FINAL pooling invalid; CR ≤ FFP false). I accepted all 20 and wrote file `18`, with A4 amending A3.
- A4 changes:
  - FINAL is the only confirmatory set;
  - 3 separate test families, no α recycling;
  - FFP and coincident failure are diagnostics only;
  - no 2×2 claim.
- Current baseline is `19` (report v3) plus `20` (expert packet v2). Students must fill §11 before sending.
- Lesson: AI red-teams can add over-strong claims. Run a second skeptical pass before sending.

**10/19: professor GO** ("idea is good… implement it and send me your results as soon as possible").
- Amendment A5 fast-track (file `22`): T0 (E1/E1b/E2) runs in parallel with Track B (EIR build, DEV only); one merged PREREG `23` (DRAFT); Sol prompt `24`; Luna T0 prompt `25` (sha slot empty until freeze). Next for me: rule on Sol's review, freeze `23`, write `26_PROMPT_LUNA_BUILD_DEV`.
- VERIFIED fact: the FAB release has NO grades and NO output workbooks for its 450 review runs (trajectories only), so E1b = replay (P0 A1 tooling) + judge.
- P0 A3 judge scripts load the key from AUTO_69 `.env` → T0 requires an env-only loader.
- Report #1 to professor ≈ 10/28; report #2 (EIR pilot) ≈ 11/10.

**Role update 2026-10-07 (owner): Claude = PLAN OWNER for D4; Sol = reviewer only (bug-catch/improve, one round, format `[ID]|severity|file:section|issue|fix|consequence`); Luna executes; owner decides disputes.** Still no self-execution of experiments/API/Docker unless owner says so in-session. Stable pipeline + state file: `D:\GRADUATION_THESIS\FAB_D4_PIPELINE\00_PIPELINE_D4.md` and `01_STATE_D4.md` — read STATE first next session and update it after every step.

**10/22: moved.** Everything now lives in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\`: `HANDOFF.md`, then `STATE.md` and `PIPELINE.md`. See [[thesis-d4-repo-location]]. Open owner decision: whether to add gemini-4-argon as a third cross-check judge into `23` before sending it to Sol.
