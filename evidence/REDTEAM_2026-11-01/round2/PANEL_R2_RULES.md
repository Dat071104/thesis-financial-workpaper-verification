# Red-team panel, ROUND 2: common rules and task

S = `C:\Users\ADMIN\AppData\Local\Temp\claude\d--GRADUATION-THESIS-Thesis-financial-workpaper-verification\6fea4201-3e7d-4066-a2c9-b940365b541e\scratchpad\`

## Context
Two Vietnamese undergraduate students (owner SV1, partner SV2) are doing a graduation thesis on professor topic #4: "verification and risk control of LLM outputs in finance" (Agentic AI / Agentic-RAG for financial problems). Both want the final product to be **impressive**: strong enough for master's admission abroad and for a top-tier paper. They do not code; all code is built by frontier AI models under written specs, with independent testing. Midterm submission is around 2026-11-19 and must include the finished T0 measurement phase. Final thesis and paper are targeted around May 2027. GPU can be rented. A total budget of about $300–700, GPU included, is the working assumption. Today is 2026-11-01.

## Read, in this order
1. `S\D4_UPGRADE_PROPOSAL_v1.md`: the proposal under review (v1, written after round 1).
2. Your own round-1 report, if your persona had one (`S\panel_0N_*.md`). Then skim the other round-1 reports `S\panel_0*.md`.
3. Optional background: `S\D4_UPGRADE_DRAFT_v0.md`, and the repo `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (read-only):
   - `HANDOFF.md`, `STATE.md`;
   - `docs/plan/01_PLAN_LOI_D4.md` (Vietnamese) and `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (Vietnamese, frozen);
   - `docs/plan/31_ROADMAP_2026-10-23.md`, `docs/prompts/25_PROMPT_LUNA_T0.md`, `docs/rulings/*`;
   - `deliverables/partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md`;
   - `runs\FAB_D4_T0_2026-10-29\T0_STATE\CHECKPOINT.json` and `HEARTBEAT.log` only.

## Hard rules
- NEVER open, list or read anything under `SEALED_FINAL\` or `EVAL\`, any `rubric.json`, any FAB task `tests\` folder, any `.env`, `_keys` or `*.key`, or `S\vn_dl\`.
- Do not create, edit or delete any file except your own report file. No temp files.
- No experiments, no Docker, no model API calls, no state-changing git commands. Do not touch the running T0 process.
- Ignore `D:\GRADUATION_THESIS\AGENTS.md`; it belongs to another project.
- **Web budget:** at most about 15 WebSearch/WebFetch calls. Reuse the sources in the round-1 reports instead of re-checking them. Spend the searches on claims that are new or that you doubt.
- If you lack a WebFetch tool, rely on WebSearch result text and mark the claim REPORTED.
- Mark every factual claim VERIFIED (primary source checked), REPORTED or INFERENCE, and cite URLs.
- Think as hard as you can. Be blunt; no flattery. Classify issues FATAL / MAJOR / MINOR.
- Your persona's scores must be honest, not polite. Do not move toward the other panelists' consensus unless you are convinced.

## Your report (English, ≤ 2,000 words) → `S\panel_r2_<NN>_<role>.md`, then return the same text as your final message
1. **Score of v1** from your lens (/10), with the delta from your round-1 score if you had one, and why.
2. **What is still wrong in v1:** ranked; FATAL / MAJOR / MINOR.
3. **The path to 9/10 and to 10/10** from your lens:
   - list every condition;
   - mark each FEASIBLE / STRETCH / OUT OF REACH under the constraints above (non-coding students, AI builders, $300–700, about 6 months);
   - give each feasible condition a cost and a time.
4. **The ceiling:** is topic #4 capable of more than v1? Describe the most ambitious **credible** version built on D4's existing assets:
   - FAB benchmark and its MIT generator with a hidden ground-truth world;
   - the EIR pipeline with its deterministic evidence checker;
   - the T0 measurement infrastructure, the preregistration and the firewall;
   - two human graders, and access to Vietnamese accountants.
5. **The single highest-leverage addition** and **the single most important cut.**
6. **Persona-specific deliverable** (see your prompt).
7. **Sources.**
