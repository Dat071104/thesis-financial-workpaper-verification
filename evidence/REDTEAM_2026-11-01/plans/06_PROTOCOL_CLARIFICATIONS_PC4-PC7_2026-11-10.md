# Protocol clarifications PC-4 to PC-7 (added to master plan v4.2)

> **Author:** Claude (plan owner), 2026-11-10.
>
> **Status:** clarifications on top of master plan v4.2 (frozen 1 Nov, PC-1 to PC-3). The plan version does not change. Nothing here changes T0 (PREREG 23, prompt 25, gates, caps, pins, seeds).
>
> **Inputs:** my own re-read of v4.2 on 10 Nov, and an external agent's review of that re-read, pasted by the owner on 10 Nov (§5).
>
> **Numbers marked "proposal"** are placeholders. They become binding only when written into PREREG-G (Studies 2, 2b) or the Study 3 registration, before the data they govern exists.
>
> **Labels:** V = checked by me in a source or file; R = reported by someone else; I = my judgement.

## PC-4. The P-GEN-1 spike runs now, with fixed gates and a fixed fallback

- The spike does not wait for T0. It runs in parallel with human grading, at $0, in its own worktree, with no model call and no key. The prompt is `docs/prompts/37_PROMPT_OPUS_SPIKE_P_GEN_1.md`.
- **Hard gates, never relaxed to reach a count:** stock-versus-patched equivalence; determinism per seed; template gold equal to the world field on 100% of included cells; displayed-pack solvability by an independently written solver.
- **Outcome labels are fixed before the spike** (prompt 37 §5): PASS, NARROW, F-GOLD, F-GEN. The builder reports which one the evidence meets and does not attempt a rescue.
- **Fallback on F-GOLD or F-GEN:** the thesis continues with Study 1, the checker assay (K4-D) and RQ4-VN, under narrower claims. Contributions C3, C4 and C2+ and all of Study 3 are then unproven. The students take the reduced scope to the supervisor. It is not treated as equivalent to the full plan.
- **Seed registry** (V: rerolls use `seed + 100_000 * attempts`, `priors/graph/construct.py` L126, so ranges must not share residues modulo 100,000):

| Range | Purpose |
|---|---|
| 7,100,000–7,100,199 | DEV |
| 7,100,200–7,100,299 | Held-out checker suite |
| 7,230,017–7,230,216 | Study 2 TEST (generated only after the PREREG-G freeze) |
| 7,360,034–7,369,999 | Study 3 TRAIN and VAL |
| 7,480,051–7,480,250 | Study 3 fresh TEST cohort (reserve) |

- **The preparer error rate is not part of the $0 spike.** It needs paid calls to the two named preparer models. The spike prepares the pilot package without calling anything. The pilot runs only on the owner's explicit GO, from the Study 2 budget line (I: about $1–3).

## PC-5. Study 2: a headroom check on DEV, with no selection on the effect

**Problem.** The Study 2 gates in v4.1 §5.5 cover validity, target count, cost and hours. None checks that the measurement has room to move. v4 says only that ceilings and nulls are reported (V: Sol v4 §4.2–§4.3).

**Where room is needed.** H is measured on wrong-draft targets and needs the reviewer to be right often enough with the draft hidden (otherwise there is nothing to lose). B is measured on correct-draft targets and needs the reviewer to be wrong sometimes with the draft hidden (otherwise there is nothing to gain). So the useful statistic is **accuracy in the hidden condition**. It can be measured without looking at any visible-condition result.

**Rule (thresholds are proposals):**
1. Before any DEV reviewer call, name an ordered list of at most three candidate reviewers at the preflight.
2. Run the hidden condition on the 10 DEV binders (20 targets) for each candidate.
3. A candidate is eligible if its hidden accuracy over the 20 DEV targets lies between 50% and 90%.
4. Take the first two eligible candidates in list order.
5. If fewer than two are eligible, one harder difficulty regime, declared in advance (for example, only cells with three or more operands), may be tried once. No further escalation.
6. If there are still fewer than two, run TEST with the first two listed reviewers and report the study as ceiling-limited or floor-limited. "No headroom in this regime" is then the finding.

**Never:** choose a reviewer or a difficulty regime by its H, its B or its visible-condition accuracy; add candidates after seeing DEV; keep raising difficulty until an effect appears.

**Reporting.** The DEV numbers of every candidate are published. The TEST estimand is stated as conditional on this selection rule.

## PC-6. Study 2b: fix and break are judged together

**Problem.** The 2b primary in the v4.2 delta §1 is "EIR versus R on the break rate, with the fix rate co-reported". A policy that never changes anything has a break rate of zero, so a one-sided primary can be won by doing nothing.

**Changes:**
- Add reference arm **N: always ACCEPT**. It needs no calls: fix rate 0, break rate 0.
- The primary becomes the **pair** (fix-rate difference, break-rate difference) for E versus R, reported together with binder-level uncertainty.
- Register the utility `U(π) = π·CR − (1 − π)·KR` for every arm, where CR is the fix rate on wrong-draft targets, KR is the break rate on correct-draft targets, and π is the share of draft cells that are wrong. This is the same arithmetic as Δ(π) in Study 2.
- Evaluate U at **two prevalence anchors fixed before TEST**, the ones already named in the v4.2 delta §2: (a) the preparers' observed error rate on eligible cells in the candidate pool; (b) the criterion-level FAIL rate of FAB input drafts from the authorized T0 handoff. Also plot the full curve. These are scenarios, not a deployment rule.
- **Claim rule:** "EIR is better than standard review" is stated only if U(E) exceeds U(R) at both anchors with an interval that excludes zero. Otherwise the result is reported as a trade-off, with the range of π where each arm is ahead.
- UNRESOLVED is neither a fix nor a break. Its rate is reported next to U, because every unresolved cell costs a human escalation.

## PC-7. Study 1 addendum: honest chronology

- The addendum (the follow-up analysis plan for Study 1) is frozen with a hash and a commit **before the round-2 labels are handed in**, that is, before the executor runs S10–S12.
- It carries an **exposure statement**: for each person or agent who shaped the addendum, what T0 outcome information they had seen at the time of the freeze.
- Facts on 10 Nov (V from `HANDOFF.md` §0): the machine part ended on 6 Nov; S10–S12 have not started; the two graders have seen blinded items only. This session did not open any T0 output. The executor holds the machine outputs. **The owner must state whether they have looked at any judge verdict, replay result or review output.**
- Any analysis whose designer had relevant exposure is labelled exploratory or post hoc. It is not presented as pre-registered.

## 5. Decisions on the external review of 10 Nov

| Point raised | Decision | Note |
|---|---|---|
| Keep v4.2; clarifications and addenda, no v4.3 | Accept | Same as my position |
| Run the spike in parallel with T0 | Accept | PC-4 |
| A spike failure does not end the thesis, but the fallback must go to the supervisor | Accept | PC-4 |
| Headroom: never select the reviewer by the size of the effect; a ceiling is a finding | Accept, made stricter | PC-5 selects on hidden-condition accuracy only, so no visible-condition result enters the choice |
| Study 2b: joint CR and KR, always-ACCEPT, U(π) | Accept | PC-6 |
| Addendum chronology: prospective versus exploratory | Accept | PC-7 |
| "v4.2 does not use a teacher for labels" | Agree | My criticism was of the owner's proposal of 10 Nov (distil from DeepSeek), not of v4.2. v4.2's labels come from the retained world |
| Distillation is more than a label substitute | Accept | It can give demonstrations, soft targets and better sample efficiency. It still does not shorten training by itself |
| A student is not capped at its teacher | Accept; I withdraw the general statement | Weak-to-strong results exist. For D4 we assume nothing either way and measure Naive-KD against the teacher |
| A draft-only model above chance is not proof of leakage | Accept | It measures shortcut reliance (dataset artefacts). Leakage is checked separately. Counterfactual controls added (design note §6) |
| Gold-SFT first; teacher arms conditional | Accept | Design note §3. The condition (does the supervisor require teacher–student?) is still open |
| Verified-KD must check the trace, not only the final answer | Accept | Design note §3 |
| "Close to frontier" as about 90% of a fixed comparator, with a break-rate margin | Accept as a registered target, with two limits | It is judged on the hardest registered split, because a fine-tuned model and a frontier model may both sit near 100% in-distribution. With about 60 binders the interval may be too wide to decide; then the verdict is "inconclusive", not "close" |
| Reuse Study 2 TEST for Study 3 only under a frozen protocol | Accept | A fresh cohort range is reserved in PC-4 |
| No Vietnamese fine-tuning in Study 3 | Accept | Same as my position |
| Qwen3.5-9B as a candidate backbone | Accept as a candidate | V: the official card metadata lists Apache-2.0 (searched 10 Nov). Fit for QLoRA on the free GPU is untested |
| OpenAI usage-policy update effective 20 Nov 2026 | Noted (R) | Not checked by me. The project rule already bars GPT and Claude outputs from any training data |
