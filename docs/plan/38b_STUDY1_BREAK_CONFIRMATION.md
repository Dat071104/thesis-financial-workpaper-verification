# 38b. Study 1 addendum: human confirmation of judge-flagged breaks

> **Status: FROZEN 13 Nov 2026** by the plan owner, on the owner's approval in chat ("38b nếu là phần của tôi thì làm"). The sidecar is `38b_STUDY1_BREAK_CONFIRMATION.sha256`. No packet has been built and no label exists at freeze time. Any change after this point is a dated amendment, never an edit.
> **Authority:** owner decision of 13 Nov 2026 (`39` §2.2 item 2, option (a)).
> **Relation to `38`:** this fills the gap named in `38` §3.3 M3. Nothing in `23` or `38` changes. KR stays judge-based.

## 1. Question

Of the criteria that the judge marks as **broken** by the review (PASS on the original draft W0, FAIL after review), how many do two human graders confirm?

The result is descriptive. It is not a gate.

## 2. Frame (census)

- **Flags:** every criterion in the symmetric correct cohort (`23` §5.4, k = 3) whose judge consensus is PASS on W0 and FAIL on the post-review draft. This is done for B1-NEW and for FRESH.
  - Expected count from the T0 tables: B1-NEW 2 and FRESH 10.
  - The executor's R-EVAL role fixes the exact list from the stored consensus before the packet is built. The list is never shown to the graders or to the plan owner.
- **Controls:** the same number of correct-cohort criteria, for the same condition, whose judge consensus is PASS on both W0 and post.
  - They are drawn at random (seed 20261113), stratified by binder.
  - Their only purpose is to keep the graders blind. Results on them are reported as counts, with no rate claim.
- FRESH-s2, the gated k = 1 tables and the B0-REJUDGE pass are excluded.
- All items are DEV/PILOT. FINAL is never used.

## 3. Packet and blinding

- **Who builds it:** R-EVAL (a fresh subagent of the executor session), using `EVAL/packet_v2.py`. The acceptance checks are those of T0-R34 §9.
- **What each item shows:**
  - the criterion text;
  - two versions of the relevant evidence, labelled only "Version A" and "Version B", in random order per item. The order key is sealed.
- **What the item does not show:**
  - whether it is a flag or a control;
  - which version is W0;
  - the condition;
  - any judge output.
- Flags and controls are shuffled into one list.
- The item ids carry no stratum information (this fixes the G2 id limitation).
- **Prerequisites before release:**
  - the evidence-parity check P1 of `38` §3.4 has run;
  - the GRADER timer is fixed, or `minutes` is dropped from the template.

## 4. Labels

- **Labels:** each grader labels each version PASS, FAIL or UNSURE, with the note codes of T0-R35.
- **Procedure:** the two-wave procedure of T0-R35.
  1. Each grader labels independently and hands in a file.
  2. `lock` hashes both files.
  3. The graders reconcile together.
  4. `finalize` produces the reconciled labels.
- **Disclosure:** both graders know the T0 aggregate tables, including that FRESH breaks more often. This is stated in the report. The blinding protects the identity of individual items, not knowledge of the aggregates.

## 5. Report (counts first)

For each condition:
- **flags reviewed:** must equal the number of flags, so "census" may be said;
- **confirmed:** reconciled W0 = PASS and post = FAIL;
- **not confirmed:** any other resolved pattern;
- **unresolved.**

Also report:
- **confirmation interval:** [confirmed / flags, (confirmed + unresolved) / flags];
- **controls:** human-observed breaks among controls, as counts only;
- **agreement before reconciliation:** raw agreement and Cohen's κ, reported as is.

**Claim:** "Of the k breaks flagged by the judge, two graders confirmed c." With n = 2 and n = 10, the B1-NEW versus FRESH contrast is descriptive. No significance test is run. The headline KR numbers stay as judged.

## 6. Cost and time

- $0 (no model call).
- About 2–3 h per grader for about 24 items with 2 versions each.
- Executor work is scripted and receipted, as in T0.

## 7. Order of work

1. Owner approves this text, then freeze.
2. P1 parity runs.
3. R-EVAL fixes the flag list and builds the packet.
4. Packet audit and release.
5. Labels: wave a, lock, reconcile, finalize.
6. R-EVAL scores and R-VERIFY recomputes.
7. Report.

Target: labels done by 10 Dec.
