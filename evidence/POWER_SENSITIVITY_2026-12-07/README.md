# Study 2 power: sensitivity to reviewer noise and reviewer dependence (7 Dec 2026)

**Status:** exploratory planning evidence (label I). $0: no model, provider or API call; no pilot, Part D, T0 or gold data are read. Run by Claude on Dat's instruction, after an advisory review asked whether the "82%" in plan 08 PC-9 holds beyond its assumptions.

## What was run

- `study2_power_sensitivity.py` extends the committed planning simulation `d4-spike/build/spike/trial/study2_power_sim.py` (seed 20261205) **with the same model** and two extra knobs:
  - `c`: P(visible correct | hidden wrong) on wrong-draft targets. The committed sim fixes it at 0.05. A larger `c` means more answers that change between hidden and visible in both directions (discordance) at the same net H.
  - `rho`: the probability that reviewer 2 repeats reviewer 1's hidden/visible pair on a target (reviewer dependence). The committed sim has `rho = 0`.
  - `conc`: the Beta concentration of binder difficulty (4 in the committed sim; 1.5 = more heterogeneous binders).
- 4,000 simulations per cell, seed 20261207. The t critical value uses a Cornish–Fisher approximation for N − 1 degrees of freedom; the committed sim uses 1.984 for every N.
- Command: `python -I study2_power_sensitivity.py > SENSITIVITY_OUTPUT.txt` (Windows; line endings then normalised to LF). Python 3.14.4, numpy 2.5.4.
- SHA-256:
  - `study2_power_sensitivity.py`: `4271d833cb757c798470efa1e86a3b0e14781cacc09a367e5ba35dd2bf0bc566`
  - `SENSITIVITY_OUTPUT.txt`: `2093c16fcba8a96073408e18b62653d5e9b3c164b2833ca546edd58a5a1a51f4`

## Result

The baseline reproduces the committed figures within Monte Carlo error: 0.48 and 0.81 at N = 60 and 117 for H = 5 points, against 0.50 and 0.82.

Power for H (probability that the two-sided 95% interval excludes 0), `conc = 4`:

| Scenario | Discordance at H = 5 | N = 117, H = 5 | N = 150, H = 5 | N = 117, H = 8 |
|---|---:|---:|---:|---:|
| c = 0.05, independent reviewers (plan 08 assumption) | 0.08 | 0.80 | 0.90 | 0.98 |
| c = 0.05, rho = 0.5 | 0.08 | 0.63 | 0.75 | 0.89 |
| c = 0.15, independent | 0.14 | 0.54 | 0.64 | 0.86 |
| c = 0.15, rho = 0.5 | 0.14 | 0.39 | 0.48 | 0.68 |
| c = 0.30, independent | 0.23 | 0.34 | 0.43 | 0.66 |
| c = 0.30, rho = 0.5 | 0.23 | 0.25 | 0.32 | 0.47 |

## Reading

1. The 82% of plan 08 PC-9 is the most favourable corner of this grid. Under noisier or more alike reviewers, power for a 5-point H at about 117 binders is about 0.25–0.65.
2. The larger pool (PC-9) is better than 60 binders in every scenario. The case for it stands; the single number does not.
3. Binder heterogeneity (`conc`) barely matters, as expected for a paired design. Reviewer noise and reviewer dependence decide power, and neither has been measured: the pilot made preparer calls only.
4. A repeat of the hidden condition measures run-to-run noise only, so power stays a conditional range even after DEV (PREREG-G §6.7 and §8.6).
   - **Corrected 8 Dec (PREREG-G r2.2).** The first version called that noise a lower bound on hidden–visible discordance. It is not one. A draft can make a reviewer more consistent, for example when the reviewer copies it, so discordance can be lower than the repeat flip rate. Example: a reviewer that is right 30% of the time without the draft disagrees with itself on 42% of repeats; if it always copies a wrong draft, hidden and visible disagree on only 30%.

## Use

PREREG-G r2 §8.6 cites this folder. The registered power table is built before the freeze (§17.2) with the exact t quantile and committed with the analysis code. This folder is planning evidence only.
