# Advisory review of the 5 Dec revision and PREREG-G r1: disposition (7 Dec 2026)

**What this is.** Dat pasted two advisory reviews, called "Codex" by Dat, into the plan-owner Claude session on 7 Dec. The first was on the team note `deliverables/team/STUDY2_CHANGES_AND_PREREG_G_GUIDE_2026-12-07.pdf` and the master plan PDFs. The second answered Claude's checks. The reviewer did not see PREREG-G r1, the scripts or any data. This file records what was checked, what was accepted into PREREG-G r2, and what was not.

**Exposure.** The reviews used no pilot, Part D, T0, C2 or Study 2 data beyond what the team note reports. Claude's checks were $0: one public paper was read, and a planning simulation was run (`evidence/POWER_SENSITIVITY_2026-12-07/`).

**Outcome.** GO for plan 08 with bounded amendments. Step 3 is not reopened. There is no new study and no new review cycle; the amendments go into PREREG-G r2 and into prompts 45/46 (addenda of 7 Dec).

## Dispositions

| # | Point raised | Checked against | Disposition | Where |
|---|---|---|---|---|
| 1 | The 82% power for H = 5 points is assumption-bound | `study2_power_sim.py`: fixed reverse-flip rate 0.05, independent reviewers | **Accepted.** The baseline was reproduced; the sensitivity grid gives 0.25–0.80 at N = 117. Power is now reported as a conditional range | PREREG-G r2 §8.6, §6.7; evidence folder above |
| 1a | A hidden repeat measures noise, not hidden–visible discordance | — | **Accepted.** The DEV repeat is a lower bound and only marks a scenario. It never changes any choice | r2 §6.7 |
| 2 | "A reviewer near the ceiling makes H and B about 0" is wrong for H | Definitions in r1 §8.2 | **Accepted.** A ceiling removes B (and π\*), not H. The rationale for the band is restated; the team note is corrected | r2 §6.2; team note |
| 3 | Wrong-draft adoption rate and a hidden→visible transition table | r1 §8.9 has 2 × 2 counts, no adoption | **Accepted** ($0). Hidden adoption (coincidence) is also measured; visible minus hidden is the draft-attributable part. Read as behaviour only, never as a mechanism | r2 §8.12, §15 |
| 4 | arXiv 2612.04452 (Liu et al., 2 Dec 2026) may collide | Full text read on 7 Dec (arXiv HTML v1) | **Accepted as related work; the claim stands.** The draft is shown in every condition (the factors are reviewer-role wording and replay), the errors are planted, the data are partly SEC XBRL, and there is no trained verifier or adjudication. Reported: 2,071 of 2,074 clean values preserved; 375 of 380 "correct stated amount, wrong released amount" cases kept the draft | r2 §15 |
| 5 | Raise the priority of the frontier reference row | r1 §13.1, cut order item 4 | **Accepted.** It moves to T2, and 2W is cut before it. A ceiling limits B, not H, so its H is informative (descriptive, 40 binders) | r2 §13.1, §14 |
| 6 | Option B (error-focused cell mix) with conditions | r1 §4.2 proposal A | **Recommended in r2, still a student decision (decision 1).** Conditions: recompute the forecast without assuming independent cells; freeze before TEST; state results for the sampled population. COPY 0/80 bounds the rate below about 3.7%, so it does not show zero | r2 §4.2 |
| 7 | State the equivalence rule exactly (TOST) | r1 §8.5 | **Accepted.** It uses the 95% interval, which is stricter than a TOST at α = 0.05. A significant effect lying within ±5 is described as such | r2 §8.5 |
| 8 | Separate infrastructure failures from invalid outputs | r1 §4.5 maps an exhausted retry to INVALID_OUTPUT | **Accepted.** INVALID carries a cause (INFRA or MODEL); there is a sensitivity without INFRA pairs | r2 §4.5, §8.1 |
| 9 | Prevalence taken before target selection; family matching; abstentions separate; clustered bootstrap | r1 §8.7, §5.4, §8.1, §8.4 | **Already in r1.** No change | — |
| 10 | R+: a strong, compute-aware review baseline for 2b | r1 §9.1 | **Proposed in r2, student decision 8.** One correction to Claude's first sketch: at temperature 0, a second identical review is mostly a copy. R+ is therefore the visible review with a "derive first, then compare" instruction (one call). It runs only if the preflight estimate is at most $2. Calls, tokens and cost are reported, and "compute-matched" is used only if measured | r2 §9 |
| 11 | D: a deterministic recomputation baseline | Synthetic, template-generated binders | **Not adopted as an arm.** A solver that knows the generator's templates is not a fair comparison and says nothing about LLM reviewer behaviour. The scope is stated as a limitation | r2 §15, §16 points |
| 12 | Team note §6.4: "EIR from 2b is already a Study 3 reference row on the same targets" | Study 3 note 07, line 87 | **Accepted.** Reuse is valid only on shared Study 2 TEST targets under note 07's freeze rule. On the fresh cohort and on T2/T3, EIR is rerun | team note §6.4; r2 §3 |
| 13 | U1–U6 | Team note §6.3 | **Accepted.** U1–U4 are written into r2; U5 is in the build list; U6 was already in r1 §13.2 | r2 §3, §6, §7.7, §17 |
| 14 | Preservation-aware paired SFT (Study 3) | Study 3 note | **Deferred** (P2): considered only after Study 2b completes | — |
| 15 | Step 3 technically closed versus the R4 record complete | GATES.md condition 2 | **Accepted.** Pai's Part D SHA-256 check is still open. The team note now says so | team note §"In one minute" |
| 16 | A new "final high-advisor review" prompt | Prompts 45/46 exist | **Not adopted as a new cycle.** Its checks are added to 45/46 as addenda | prompts 45, 46 |
