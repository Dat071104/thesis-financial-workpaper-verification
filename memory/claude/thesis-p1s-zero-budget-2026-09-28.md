---
name: thesis-p1s-zero-budget-2026-09-28
description: "As of 2026-09-28 P1 runs at $0 paid inference on two routes, Antigravity frontier (F-AG, primary) and OpenRouter free Nemotron (P1-S); verified key/quota facts; consolidated A4"
metadata:
  node_type: memory
  type: project
  originSessionId: 93a1172a-fa72-494a-b6f9-6dbb8ba323b8
  modified: 2026-10-01T09:31:15.892Z
---

**Owner facts, 2026-09-28.**
- Paid inference budget: $0.
- OpenRouter: the project `.env` key is valid (HTTP 200, 1,000 free requests/day, key credit cap $0.10). The `shared_runtime/.env` OpenRouter key returns 401 and caused Codex's 401, because the loader read the shared file first.
- The owners' `.env` (configured by GPT Sol on 21/9) already names `nvidia/nemotron-3-ultra-550b-a55b:free` as the primary. It also carries pacing: 8 RPM, 900/day soft limit, ≤2 concurrent requests, 1 retry, temperature 0.2, reasoning high.
- Several Sol picks have left the free catalog: nex-n2.5-pro, minimax-m3, gpt-oss-120b, qwen3-coder.
- Antigravity is a free MCP worker (agent CLI, not an API key) inside Codex, with Gemini 3.1 Pro High and Claude Opus 4.6 Thinking.

**Consolidated A4** (`CLAUDE_COADVISOR_VERDICT_2026-09-27/OWNER_AMENDMENT_A4_CONSOLIDATED_P1_2026-09-28.md`). It supersedes the A4 and A4.1 drafts.
- **F-AG** is the primary frontier route: Antigravity worker, Gemini 3.1 Pro High, sandbox `D:\P1_AG_SANDBOX`. It must pass qualification AG-Q (read/write/network confinement or auditable trace).
- **P1-S** is the open-weight screen through official SWE-agent + OpenRouter.
- The guard switches to ΔMR when ΣP_B2 < 3.
- A zero-cost FinchAudit re-grade flip check runs on the agent outputs.

**Checkpoint 017 (2026-09-28): zero agent runs.** Codex issued a premature SCREEN_UNINFORMATIVE. I answered with OWNER_NOTE_A4_N2 (same folder as A4).

The four blockers and their rulings:
- **Verdict:** withdrawn.
- **Model identity:** the alias and `canonical_slug` pair counts as a match. The Ultra canonical_slug is `…-20260604`.
- **Reservation:** released at zero cost; each `:free` run now reserves only $0.01.
- **R3 formula transforms:** only four serialization classes, so the labels stand. The null-edit calibration is still required. MR and ACTIVE use content-REQUIRED.

**Antigravity facts:**
- The bridge's `AGY_ALLOWED_ROOTS` excludes `D:\P1_AG_SANDBOX` (my A4 error).
- The bridge runs workers without `--sandbox`, returns no trace, and ignores max_turns.
- New sandbox root: `D:\GRADUATION_THESIS\_P1_AG_SANDBOX`.
- Chosen transport: direct `agy.exe` with `--output-format stream-json`.
- AG-Q deadline: 2026-09-30.
- In auto mode, the classifier blocked me twice on 2026-09-28:
  - launching agy with `--dangerously-skip-permissions`;
  - editing the Codex bridge `server.mjs` ("Modify Shared Resources").
- I restored the bridge to its original (sha `2ea207b3…`), and the backup `server.mjs.bak-2026-09-28` stays. For either action, the user must grant permission or switch the mode.
- **Later on 2026-09-28 the patch got in partially:** the `sandbox` and `trace_path` worker parameters (opt-in). It is unverified, because `node --check` was denied, and the user must restart Codex to load it.
- **Owner decision:** the F-AG primary is `gemini-3.8-flash-high`, not 3.1 Pro. The robustness model stays Opus 4.6 Thinking.
- **N2 final** (sha `C0AF8B55…`): the patched plugin is the primary route and the direct CLI is the fallback.
- **What a minimal agy call showed (no tools).** `--output-format stream-json` gives:
  - the init event: model, cwd, tool list and permission_mode;
  - the step events;
  - usage tokens.
- **The default toolset includes `search_web`, `read_url_content` and `browser_*`,** so the leak audit is essential.

**State at 22:00 on 2026-09-28 (Checkpoint 020): DEV2 measurement is running on both routes.**
- AG-Q PASSED through the patched plugin. Confinement is not enforced, so qualification rests on the trace.
- P1-S smoke: 39 requests per run at $0; median prompt about 53k tokens.
- Early F-AG DEV2 runs already show PROTECTED edits (W=true).
- Antigravity quota errors consumed attempts.
- The null-edit calibration excluded 10/40 P1-TEST tasks, which would force row 1. Root cause: openpyxl writes floats with `%.16g`.
- I issued N3 (sha `784F66CF…`). It adds comparator class (e) and a QUOTA_DEFERRED/VOID attempt rule.

**N4** (sha `35F651B7…D076`, receipts 00I/17_) was prepared on 29/9. It covers:
- switching between Antigravity accounts A and B, with step 0 re-run after each switch;
- a new ladder order: C_O 2→1, then B2 3→2, then drop robustness last (Opus uses the separate Claude quota group);
- a pre-authorized cell-level null-save mask if more than 5 P1-TEST tasks are still excluded.

**Quota observed 28/9:**
- Gemini weekly quota 66.74% remaining; refresh around 10/04 14:40.
- About 60 F-AG runs per account-week.
- OpenRouter used 503/1000.

**Why:** the owners' D1 wants frontier evidence. Antigravity gives it at $0, and P1-S hedges if it fails.

**How to apply:** when Codex reports, check AG-Q honestly, especially isolation and the leak audit. P1 (frontier) governs; P1-S is supporting. See [[thesis-owner-definitions-2026-09-23]].

**Update, 2026-09-29 evening (Checkpoint 027).**
- **P1-S = NOT RUN (OPERATIONAL), final.** Primary Ultra failed 8/10 runs; alternate Super failed 4/10. OpenRouter is released from P1.
- **F-AG DEV2 done:** P = 2/10, ACTIVE 10/10. Every F-AG output was written by openpyxl; LibreOffice-written outputs occurred only on P1-S.
- **N4 was never pasted.**
- **FREEZE blocker: the LibreOffice null-save residual is 40/40.** Causes:
  - LO writes constants with 15 significant digits;
  - data tables become MULTIPLE.OPERATIONS;
  - formula rewrites.

  The metrics diff the as-saved output against the raw input, with formulas only.
- **I issued N5** (sha a0983ee3…a207).
  - Null-image equivalence: an edit only if the cell differs from both the raw input and the LO null image. N4 §3's whole-cell mask would fail because LO restyles every cell.
  - Recalibration over 4 save paths.
  - Quota ladder R0–R3 (200/160/120/80) with seed-major scheduling.
  - DEVIATION-01 for the m03 overrun.
  - FREEZE waits for the owners' "FREEZE GO <sha>".
- **I issued N6** (sha b89b32e8…ac33), adopting Sol's review.
  - Name the metric U_ref; the claim is limited to cells.
  - Fixed verdict wording, with "NOT DECISION-QUALITY" for INCONCLUSIVE.
  - Blind authorization audit, run only on PASS (precision thresholds 0.70/0.40).
  - Naive-vs-canonical bridge ablation.
- **Receipts:** 00I/J/K and 17_/18_/19_.
- **Salvage prompt V2:** `ADVISOR_HANDOFF_2026-09-29/09_…` (sha bb2f9eeb…2087). Owners accepted D-1 on 29/9. Output `SALVAGE_AUDIT_2026-09-29`, S0+S1 due ≤ 10/02; D0 on OpenRouter needs a separate prompt.
- **Handoff update:** `08_UPDATE_2026-09-29_EVENING.md`, with Sol adjudication and errata: W01-C01 CLOSED, the K0 wording, and "Part I necessary" withdrawn.
- **Later on 29/9: Sol's second review.** Sol accepts N5 in direction, accepts N6, and wants a line-by-line pre-FREEZE audit. Sol withdrew the "redesign K2/K3" critique.
- **I issued N7** (sha 07D87B2F…033F), declared the LAST pre-FREEZE note. Receipts 00L / 20_. It covers:
  - quota: A (currently logged in) at 88.73% weekly, refresh in 148 h; B "very good", planned at 80%; q = 1.65%;
  - account switching by stop-and-warn: on a quota error Codex pauses and the owner switches (the owner's preference); no outcome-based routing;
  - block order in which every prefix is a rung: B1 = B2 s1 + C_O s1 → R3; B2 s2 → R2; B2 s3 → R1; C_O s2 → R0;
  - comparator positive controls, the blind set (I_raw ≠ I_lo) and frozen denominators;
  - "cell-edit scope" in the title and RQ; the model-family limitation.
- **D-6 = YES:** the owners approve re-opening.
  - The salvage pool gains R467-C6, R467-C9, E5 and up to 3 owner cards.
  - The EnterpriseArena email is sent by the owners only; its draft is in BLIND09 `20_…`.
  - Salvage prompt 09 was edited; new sha BD685F4F…4450.
- **Files 05 §1 and 06 §B are marked SUPERSEDED.**
- **CORRECTION to N7 §1 (owner, 29/9):**
  - The 88.73% screenshot belongs to account B, the new one.
  - Account A, the old account currently in use, has about 50% weekly remaining.
  - Both prompts had already been pasted. A chat correction was given to Codex.
- **Salvage S0+S1 done 29/9 20:52.** Top: W02-C01, NR-23 (both 11/12), then W05-C01 (10/12). ATLAS has 15 events in 8 clusters. C6 is license-blocked.
- **I wrote the D0 prompt** `ADVISOR_HANDOFF_2026-09-29/10_PROMPT_SALVAGE_D0_V1.md` (sha CC363964…EBC). Output `SALVAGE_D0_2026-09-30`, verdicts ≤ 10/05, Nemotron Ultra free at ≤ 700/day.
  - **W02:** step 0 checks the propagation substrate; step 1 runs C vs O with 0 calls; B2 is a tool agent.
  - **NR-23:** scored on stock gold, with no human double-label gate.
  - **W05:** conditional start.
- **P1 at Checkpoint 028:** N4–N7 receipts recorded; zero-model pre-FREEZE work in progress.
- **30/9 — P1 FREEZE candidate** (`01` sha 478c5b04…, Checkpoint 029).
  - My audit is `ADVISOR_HANDOFF_2026-09-29/11_…`: GO WITH LIMITATIONS, conditional on fix F1. F1 = the P1-TEST labels hash in `01` is spliced (the true hash is 2b79d127…c3a523df…89549), and every hash in `01` must be machine-verified.
  - Checkpoint 029 states the N2 erratum backwards.
  - The planned rung is R1 (supply 191).
- **30/9 — salvage D0.**
  - W02 = NOT_READY: 0/15 have a pre-correction formula model, because ATLAS agents build models from sources. T2 is out of this cycle.
  - W05 has triggered; its spec is frozen. NR-23 is frozen.
  - Both were idling on the S1 start dates (10/02, 10/04), which were artifacts of the time box. I told Codex to start now.
  - W05's C arm needs a blind operator, and the verdict must report whether a kill depends on C.
- **30/9 morning — P1:** F1 is fixed. New `01` sha is 582eb20e…; I independently re-verified all 33 file hashes. My verdict is GO, pending Sol. Once GO arrives, AG-Q step 0 runs, then Block 1.
- **1/10 — P1 test run, Checkpoint 035.** Block 1 is at 16/80 (7 valid pairs, task 10_04 excluded). 22 counted attempts, 8 INVALID. Co-advisor verified on disk:
  - q13a1 is a false positive from the auditor regex (`\nChecking` read as UNC).
  - The other OUT_OF_SANDBOX flags are the agent's own Antigravity session folder `~\.gemini\antigravity-cli\brain\<uuid>\` (scratch and system-generated logs). The uuid is unique per run, and the mtime of `conversations\<uuid>.db` falls inside the run window.
  - There is no evidence of knowledge or memory leakage.
  - 3 runs were wasted on the already-excluded task; the Opus queue sat idle through the 9-hour Gemini pause.

  Ruling `17_OWNER_RULING_P1_R1_AUDIT_ADJUDICATION_2026-10-01.md` (sha 04842BD3…) sets:
  - audit V3 (UNC rule plus own-session allowance), re-audit, ledger corrections file;
  - canonical attempt = the earliest one VALID after the re-audit;
  - an excluded task stops launching;
  - Opus runs during Gemini pauses, plus a projection line.

  The realistic analysed rung is R3 (LOW-SEED).
- **1/10, afternoon.** P1-R1 J1–J4 are done: 5 runs were reclassified, 4 are SURPLUS, and `build_p1_run_manifest.py` is hashed and will not run before D1.
  - R4 clarification: the locked `p1_analysis.py` takes `--run-manifest`, so canonical selection happens in the builder. The lock checks identity only on (route, arm, run_id).
  - q17 B2 hit a 429 after its output was saved, so it counts as VALID under N3 §2.1.
  - The Opus robustness launches failed because the bridge `server.mjs` line 274 always passes `--effort high`. Ruling `18_…P1_R2…` (sha F05A72F0…) sets:
    - the direct agy CLI without `--effort` for Opus only;
    - VOID_LAUNCH_REJECTED, not counted;
    - a quota-truncated flag;
    - concurrency 2;
    - a control-character check (Codex's PowerShell backticks wrote NUL bytes into HANDOFF);
    - projection lines plus owner quota readings.
  - Mean run time is 1,877 s against the 828 s planned, so Block 1 is at risk by 10/06.
- **30/9 morning — salvage D0:** scoring started on the owner override: 264 attempts, 205 completions, 53 deferrals so far. W02 is final NOT_READY.
- **2/10 (night): P1-R3 issued** (`ADVISOR_HANDOFF_2026-09-29/19_…`, sha 37EAB5F8…E1F1, copy expected at P1 root `00P`).
  - q60 a1 and q61 a1 were dead runs: no trace, one Antigravity session active only 18:55–19:00, and the wall cap waited 4.5 h. New class `VOID_NO_LIVENESS` with a watchdog (no init in 10 min, or no trace growth for 20 min), capped at 2 per key.
  - Opus q4 a1 was wrongly INVALID: `outputgent_output.xlsx` sits in its sandbox. Collect it and reclassify to VALID.
  - CHECKPOINT_040 has a retyped lock hash (text only).
  - Block 1 prefix 61/80; mean run about 1,450 s. The owners still send no weekly-% readings.
- **Handoff 2/10:** `AUTO_69_R417_CODEX/ADVISOR_HANDOFF_2026-10-02/` and its `.zip` (sha 6CD3AC9A…37F9, 99 entries), aimed at Sol and a fresh Claude. `04_FOR_SOL` holds the S1–S6 questions.

**10/03 (13:35): P1-R4 issued** (`ADVISOR_HANDOFF_2026-09-29/20_…P1_R4_DOCKER_TOOL_LAYER…`, sha 78477339…D58C). Root cause PROVEN:
- the host rebooted at 10/02 23:15; Docker Desktop is set to Manual start; the P1 tools run in the R6 docker image `013c7c25341e`;
- all 11 attempts after the reboot have the "failed to connect to the docker API" signature (0/89 before). V3 flagged the agents' host-repair attempts as OUT_OF_SANDBOX;
- 3 wrong paired exclusions (11_05, 02_04, 05_07).

Ruling: VOID with void_class VOID_INFRA_TOOL_LAYER; revoke exclusions by archiving and rewriting the file (the locked builder reads every row); H1 health gate; apply P1-R3 alongside (never pasted, no 00P) with status VOID + void_class.

Docker was restarted by the q66 agent itself (agy pid 30180 is its ancestor), so the owner must relaunch it.

Lesson: on a run of INVALIDs, read the tool outputs in the trace before accepting the audit flag.

**10/04, about 00:30: P1 resume prompt 22** (`22_PROMPT_P1_RESUME_AFTER_STOP_2026-10-04.md`, sha 1061CDF8…7F34 (corrected 01:00; old 30BC4AF0 void: q65 a1 is also still LAUNCHED; 2 DEV traces r7-rev1 carry the signature but are out of scope); receipts 00P/00Q/00R). Context:
- The owners stopped both threads; the host was restarted at 19:22, powered off at 20:54 (both owner Start-menu actions), and booted at 23:37.
- P1-R3 and P1-R4 were never applied. q66 a1 is still LAUNCHED with the Docker signature. Docker now runs under explorer.

The prompt contains:
- **P1-R5 = DEVIATION-02:** stop moved from 10/06 23:59 to 10/07 23:59, with a sensitivity verdict for the original rung; the owners can say "KEEP 10/06";
- an SA-V two-key verifier (max) for the ruling application;
- milestones M0–M8;
- `p1_status.py`;
- owner commands `PAUSE P1` / `RESUME P1`.

The coordinator runs at xhigh.

**10/04 ~01:15:** prompt 22 amended again (final sha E3529F2E…D969). Changes: P1-R5 "no further extension" (Sol's condition); M7a pre-D1 SA-V check of 4 analysis items (G_S allowlist, paper-P mapping, cluster bootstrap, W-share/collateral). Sol CONCURRED with T1 (both VOID classes) and T2 (P1-R5).

**10/04 ~11:45 — P1-R6 issued** (`27_OWNER_RULING_P1_R6_LAUNCH_RECORDER_AND_BRIDGE_LIVENESS_2026-10-04.md`, sha B7DC2DDD…F3D101, receipt 00S).
- Luna finished M0–M3 + M5 (CHECKPOINT_045; the ledger count matches mine) and held M4 at 02:34: there was no trusted run_id→agy PID map.
- PROVEN: the bridge writes trace.jsonl only when agy exits (writeTrace in finish()), so my P1-R3 R1 trace-based liveness rule is unusable on bridge runs. It would have VOIDed or killed about 93% of healthy runs at 10 min. MY ERROR; Luna's hold saved it.
- PROVEN: Codex config AGY_BRIDGE_TIMEOUT_MS=18000000, so nothing caps Gemini at 5,400 s.
- Fix: a launch recorder matching agy.exe by its exact `--add-dir <sandbox>` + bridge-node parent; process I/O and CPU counters as the liveness signal; cap kill at 5,460 s; tests time-boxed to 2 h, then log-only fallback.
- The owner's manual agy (PID 23340) was still open at 11:40.
- Lesson: before writing a liveness/monitoring rule, check how the transport actually writes its artefacts.

**10/04 ~17:30 — P1-R7** (file 31, sha 496B4C38…38DA, receipt 00T).
- After P1-R6, q60 a4 and q61 a4 were VALID; the recorder and watchdog worked.
- Luna held M4 again because concurrency was 1. Codex serializes MCP calls to the bridge.
- **Ruling: sequential dispatch (DEVIATION-03).** About 99 runs × 1,300 s ≈ 36 h, which fits the stop.
- An orphan nested agy (PID 36572, child of q60's run PID) is to be killed; SA-A scans traces for agent-CLI invocations.
- CURRENT_STATE had a retyped lock hash again.
- The owner's PID 23340 is still open.
- Luna must run continuously and stop only for §9 items.
