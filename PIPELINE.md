# PIPELINE D4: the standing process for thesis direction #4

**In force:** since 2026-10-07, by the owner's instruction. Only the owner edits this file, or Claude when the owner explicitly asks (English translation made on owner request, 2026-10-23).
**Scope:** all work on the thesis "Evidence-grounded verification and risk-controlled repair of LLM-generated financial work products" (FAB).
**Current status:** see `STATE.md` (before 10/22: `01_STATE_D4.md`), updated after every step.

---

## 1. Roles

| Role | Who | Does | Does not |
|---|---|---|---|
| **Owner** | The two students (SV1 coordinates) | Decides money, keys, what goes to the professor, final gate sign-off. Relays files between parties. | — |
| **Plan owner** | Claude | Writes plans, PREREGs, registry, executor prompts, messages. Rules on gates from the reports. Updates `STATE.md`. | Does not run experiments, API calls or Docker unless the owner says so explicitly in that session |
| **Reviewer** | Sol (GPT) | Finds errors, challenges and suggests improvements on Claude's drafts, **one round per artifact**, in the format of §5 | Does not rewrite a plan from scratch; is never the main author of an artifact |
| **Builder** | Sol, in a separate session (prompt `28`) | Builds the method code on DEV only, on branch `build/sol-dev` | Never sees PILOT/FINAL, rubrics or scores |
| **Executor** | Luna (`gpt-6-luna`, effort max; subagents the same) | Runs the prompt exactly, records receipts and hashes, stops at gates | Does not propose or choose methods; does not edit frozen files |
| **Partner (SV2)** | Student 2 | Independent tests, milestone review, demo, blind human grading (`29`, `31`) | Does not author method code, prompts or parameters after the snapshot |
| **Graders** | SV1 + SV2 (an outside expert only for optional UNRESOLVED DEV/PILOT items) | Human validation by codebook, blind | — |

Disagreements between Claude and Sol:
- Claude states accept or reject for each point, with reasons.
- Anything still disputed after one round is **decided by the owner**.

---

## 2. Standard cycle (each phase)

```
Claude: draft plan / PREREG + Luna prompt + note for Sol
   → [owner relays] → Sol review (format §5, one round)
   → Claude revises, records accept/reject table → both sign → FREEZE (sha256)
   → owner: approves that tier's money + sets the key (environment variable, never pasted)
   → Luna runs → report + zip + hashes → STOPS at the gate
   → Claude rules on the gate (Sol checks if needed) → updates STATE.md → next phase
```

---

## 3. Phases and gates

Current form (roadmap `31`): P2 verify build → P3 T0 (E1 [G1], E1b, E2 [G2]) → P4 G2 decision → P5 B1 on DEV → P6 freeze v2-C → P7 E3 PILOT [G3] → P8 power check → P9 E4 FINAL → P10 thesis and demo.

**Pre-defined failure branches:**
- **F-DET:** the judge is unusable.
- **F-PRES:** no repair headroom but significant corruption. Needs a mini-PREREG.
- **F-FLOOR:** characterization + evaluation framework.

No new branch may be created after seeing results.

---

## 4. Invariant rules

1. **Firewall.** Rubrics, gold answers and anything derived from rubrics (the A2 map) never enter M, the baselines or the demo.
2. **Freeze.** Every gate, threshold, prompt, seed and split is frozen by sha256 **before** the relevant data exists. Changes after a freeze need an amendment. Never change anything on FINAL.
3. **Sealed FINAL.**
   - Per-task FINAL results stay in `SEALED_FINAL/` until v2-C.
   - The session building M sees only aggregate PILOT numbers.
4. **Money:**
   - one `COST_LEDGER.csv` (in T0: `SPEND_LEDGER.csv`);
   - cap per phase = estimate × 1.25; stop at 80% to report;
   - one key with a hard limit per tier;
   - cut extra W0 first, never a mandatory condition;
   - re-estimate after DEV;
   - money follows evidence: a failed gate is never rescued by extra spending.
5. **Safety:**
   - never read or print `.env`;
   - replay only inside containers;
   - never restart the Docker daemon;
   - a new run's sandbox must not expose rubric, gold or trajectories.
6. **Honesty:**
   - labels VERIFIED / REPORTED / INFERENCE;
   - provider errors are not outputs;
   - negative or INCONCLUSIVE results are reported; the method is never "rescued".
7. **Names:** "Sol" is the reviewer/builder; the model is "gpt-5.6-sol" or "gpt-6.1-sol".
8. **Language:** every repository file in English.

---

## 5. Sol review format (mandatory, to keep rounds short)

One line per point:

`[ID] | BLOCKER / MAJOR / MINOR | file:section | problem | concrete fix | consequence if not fixed`

- End with: **APPROVE / APPROVE WITH CHANGES / REJECT**.
- Do not attach a rewritten plan.

---

## 6. Folder conventions

Since 2026-10-22 everything D4 is in one repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (private GitHub `Dat071104/thesis-financial-workpaper-verification`). Old → new paths: `PATH_MAP.md`.

| Folder (in the repo) | Content | Writer |
|---|---|---|
| `PIPELINE.md`, `STATE.md`, `HANDOFF.md`, `README.md` | Process, status, entry point, index | Claude |
| `docs\plan\` | Plans, registry, budget, PREREGs (frozen with a `.sha256` next to the file), roadmap | Claude; Sol signs |
| `docs\rulings\`, `docs\prompts\`, `docs\handoffs\` | Rulings, prompts for Sol/Luna, old handoffs | Claude |
| `docs\reviews\` | Sol reviews | Sol |
| `docs\receipts\` | Signed receipts (e.g. `SV2_PREGRADE_SNAPSHOT_<date>.md`) | Owner + partner |
| `deliverables\{advisor,partner,expert,slides}\` | Documents for the professor / partner / experts, slides | Claude + team |
| `evidence\` | Accepted outputs of PREP-1, PREP-1b, red team | Luna/agents (read-only once accepted) |
| `runs\FAB_D4_<PHASE>_<date>\` | Luna outputs per phase (git-ignored; only accepted packages move to `evidence\`) | Luna (one writer per subfolder) |
| `_handoff\` | Zips for Sol/professor (git-ignored) | Claude |
| Branch `build/sol-dev` | Method code (`src/d4/`), builder reports, partner tests on `test/sv2` | Sol builder; partner in `tests/independent/`, `reviews/`, `src/d4/demo/` |

`runs\FAB_GATE_M1_*`, `runs\FAB_P0_*`, `runs\FAB_D4_E0_*` and everything in `history\` are READ-ONLY, for evidence lookup only. Old paths such as `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05` still work through junctions.
