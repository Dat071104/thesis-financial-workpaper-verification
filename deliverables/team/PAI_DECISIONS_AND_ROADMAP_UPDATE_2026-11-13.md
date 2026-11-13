# Decisions and roadmap update, 13 Nov 2026

**For:** Pai (SV2).
**From:** Dat (SV1), with Claude (plan owner).
**Why you are getting this:** the spike (`spike/p-gen-1`, Parts D, E and W6) is yours. This note tells you what we decided after T0 finished and after Phase C, and what that means for your remaining parts. When your work is ready, tell Dat before anything is merged.

## 1. Study 1 / T0 is done

T0 finished on 12 Nov. Claude checked the result package on disk. All numbers below are DEV/PILOT.

**Gates:**
- **G1 PASS.** The judge agrees with our two-grader labels on 29/30 criteria, and the strict-pass and partial-credit checks are inside the registered range.
- **G2 GO.** Our labels confirm real repair headroom: 12/26 and 13/26 on the two routes, with both lower bounds above 0.

**Fix and break** (judge-based, 33 error criteria and 234 correct criteria):

| Condition | Fixes | Breaks |
|---|---|---|
| Review (B1-NEW) | 12/33 | 2/234 |
| Redo from scratch (FRESH) | 24/33 | 10/234 |
| Judge-noise floor (re-judging unchanged drafts) | 1/33 | 0/234 |

**10-model replay:** only 2 of 10 models passed the replay-fidelity cut. We report that table as descriptive only, with no ranking.

**What we can claim:** the break rate is judge-based, not human-confirmed. To make it human-backed, we decided to run addendum **38b** (section 3).

## 2. Decisions on the spike (owner, 13 Nov)

- **A2: CR-06 becomes the eligibility rule for Studies 2, 2b and 3.**
  - Your spike label stays **NARROW (provisional)**, because it comes from your original selection rule.
  - Do not relabel the 13 and 21 AMBIGUOUS packs.
  - Dat presents CR-06 to the supervisor. If the supervisor rejects it, we fall back to the original rule (A1): Study 2/2b on COPY + AGGREGATE, and no held-out-template test in Study 3.
  - Wording for CR-06: it selects "the in-period transaction population that a re-performance test of the audited year targets". Do not write "auditors only test in-period transactions", because cut-off tests look at both sides of the period end.
- **B1: Git history stays as it is.**
  - No rewrite and no force-push.
  - Credit wording in the thesis: Parts A and B by you; the rest by Dat and you, with AI assistance disclosed in the AI-use appendix.
  - From now on, commit under your own Git identity. If an AI tool helped with a change, add a `Co-Authored-By` line.
- **C2: the 150-item human audit is re-drawn.**
  - The solver answers are still readable in the branch history: added in `c69090e`, deleted in `e8f5f1a`. The old packet is therefore not blind any more.
  - The repository is private, and nothing shows anyone opened those files. Record this as the next `D-` entry in `build/spike/DEVIATIONS.md`.

## 3. What this means for your remaining parts (due 22 Nov)

### Part D: lock before the held-out range exists

You can keep developing on the DEV suite. Before you generate or open seeds 7,100,200–7,100,299, commit a `build/spike/PART_D_LOCK.md` together with the checker freeze, and put its sha256 into `CHECKER_FREEZE.json`. The lock states:
- **Primary selection rule:** CR-06. Tag every case `original` or `cr06`, according to whether your original rule would also select its target.
- **VALUE or COMPUTED:**
  - COPY targets are VALUE claims;
  - AGGREGATE targets (multi-operand sums) are COMPUTED claims;
  - ARITHMETIC targets are COMPUTED claims with mixed operations.
- **Decoys:** how each decoy kind is made, and how many cases go into each cell.
- **Report tables:** checker × suite × decoy kind × VALUE/COMPUTED × rule tag, giving false support and false reject as counts and rates.
- **v1.5 handles VALUE only.** On COMPUTED, report it as "not supported", not as a loss. Compare v1, v1.5 and v2 on VALUE, and v1 and v2 on COMPUTED.

Then run the held-out suite **once**.

### Part E: prepare the preparer pilot, but do not run it

Build the pilot package from prompt 37 W5 without calling any model:
- 100 stratified DEV payloads (CR-06);
- the runner, with a blank config, a spend cap, and the key read only from an environment variable;
- the scorer;
- a mock run that proves the whole path works.

Add **`build/spike/PILOT_ESTIMATE.md`**:
- tokens per call (mean, p95, max);
- for 2–3 cheap models: the cost of 100 × 2 calls plus a 20% retry allowance, using public prices with their date;
- a comparison with the Study 2 budget: first tranche $8, stop at $32, ceiling $40. We expect about $1–3.

Dat decides GO before any call. Please also measure yield on the **uncapped** eligible pool, not only on the six-per-family selection.

### C2: re-draw the human audit

1. Write the plan first: five family × industry strata, 30 items each, with the PRIMARY / CR06_ONLY split. Use fresh, logged DEV-range seeds.
2. Keep the key and every solver output in `private/` only, and add a test that fails if any of them is tracked.
3. Dat and you label independently. Lock both label files before comparing (same procedure as T0-R35), then reconcile.
4. Report PRIMARY and CR06_ONLY separately.

### W6 and the spike report

Do W6 as in prompt 37: a rebuild run twice with equal hashes, then `SPIKE_P_GEN_1_REPORT.md`.

### Records

- Add your environment receipt to `build/spike/ENV_RECEIPT_PAI.json`.
- Add two dated confirmations, kept separate: (a) authorship of the Part A/B code; (b) the T0 human labels and the exposure row.

## 4. Other work that involves you

| What | When | Your part |
|---|---|---|
| **Addendum 38b:** human check of the about 12 judge-flagged breaks, mixed with blinded controls | Draft now; labels by about 10 Dec | About 2–3 h of labelling, same two-wave procedure as round 2 |
| **RQ4-VN** (Vietnamese regulations) | Corpus freeze 30 Nov; question freeze 12 Dec | You lead the answer keys |
| **Hours rule for the Study 2 gate** (15 Dec) | Measured 2 Nov–13 Dec | Log your hours weekly (≥ 11 h/week). Write your share of ≥ 25 pages of our own draft (background and methods) in a tracked folder |
| **Study 2 / 2b GO or STOP** | 15 Dec | Needs your spike report, the pilot result, and the hours rule |

Full details are in `docs/plan/39_DECISIONS_AND_NEXT_STEPS_2026-11-13.md` on `main`.
