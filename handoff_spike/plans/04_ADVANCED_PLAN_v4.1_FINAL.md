# Fix or Break? Advanced plan v4.1 (final recommendation)

> **Author:** Claude Opus 5.5 (plan owner), 2026-11-01 evening, after the GPT-6.1 Sol cross-review.
>
> **Status:** this is the plan owner's **final recommendation**. It becomes *the thesis plan* only after three things happen:
> 1. both students write a short adoption/objection record (§13);
> 2. the real supervisor responds to the minimum scope and the AI-role disclosure;
> 3. any changes they ask for are folded in as v4.2.
>
> It is **not a ruling**. It changes nothing in PREREG `23`, prompt `25`, or any T0 gate, cap, pin or seed. T0 belongs to a separate session.
>
> **Base text:** Sol's `cross_review_sol/02_ADVANCED_PLAN_v4_PROPOSED.md` (called "v4"). Everything in v4 is adopted unless this file amends it (A1–A8, §1.3). Where this file is silent, v4's protocol text governs.
>
> **Labels:** V = checked by me in a primary source or file; R = reported by Sol or press; I = my judgement.

---

## 0. Decision in six lines

1. **Adopt v4 as the base.** Sol found three real blockers in v3's Study 2 and statistics, and I verified each one in the source files (§1.2). v3 is superseded.
2. **The thesis has one spine** (A8). *When a reviewer, human-designed or LLM, re-checks a workpaper, does it fix errors or break correct work, and which verification controls decide that?* Each study answers one part:
   - Study 1 measures fix and break on FAB;
   - Study 2 tests EIR's core design choice, "derive before you see the draft", with exact gold;
   - RQ4-VN tests an evidence-validity gate on Vietnamese regulations.
3. **Study 2 becomes symmetric** (A1). Each binder gets one wrong-draft target and one correct-draft target. The thesis can then report both the cost and the benefit of showing the draft, plus a break-even error prevalence. That is what "Fix or Break?" promises. It adds about 240 cheap calls.
4. **Money:** at most $100 of new cash, VM included, with $12 unreleased. Expected spend is about $20–45. The VM line can be $0 (A5).
5. **The binding constraint is student hours, not money.** v4's 75 writing hours cannot produce 110–130 English pages (A2). So:
   - the page target becomes **90–110 main pages plus appendices**;
   - writing gets **110 h per student**;
   - Study 2's LLM layer runs only if the hours measured in Nov–Dec support it (a decision rule, §10).
6. **No grade forecast is part of the plan.** The round-3 persona estimates (7.3 as written, about 8.0 with fixes) are archived as AI opinion and are not evidence (SOL-01 accepted).

---

## 1. What I accepted from Sol, and what I changed

### 1.1 The 12 review points

| RP | Sol | My decision | Note |
|---|---|---|---|
| 1 | AGREE: Study 2 stays gated | **Accept** | Spike first, then a written proceed/stop decision |
| 2 | MODIFY: Study 1 is descriptive. Confirming every judge flag counts breaks *among the flags*. Judge flags are not an upper bound on true fixes. Use the interval `[c/E, (c+u)/E]` | **Accept** | V: v3 §3 had "CR bracketed by [human, judge]". That is invalid under selective verification |
| 3 | MODIFY: in the hidden condition the reviewer gives a free answer or ABSTAIN, with no candidate values; "supports-wrong" edits come out of the primary | **Accept + A1** | V: R3-02 §5.5 L51 shows both A and B in the hidden condition, and the "supports-wrong" edit makes the evidence imply x while gold stays g |
| 4 | MODIFY: CP moves to an optional appendix; one fixed policy and one terminal analysis; no repair-seeking extension | **Accept** | V: v3 implied "collect until ≥ 22 repairs", which is optional stopping |
| 5 | MODIFY: FA stays undefined on T0; report residual misses; judge-2 is triangulation; truth-conditioned false-PASS / false-FAIL by judge × output model | **Accept** | No change to frozen T0 |
| 6 | MODIFY: the RQ4 primary is **supported task success across all cases** (A3 − A2b), so always-abstain cannot win; 46 Vietnamese cases; clause-level legal applicability | **Accept** | V: v3's table summed to 52 cases, not "about 46". TT108/2026: §6 |
| 7 | MODIFY: 32 judgement cases + 8 controls + 5 practice cases; sealed first-pass labels; expert–expert agreement reported before any reference is formed; exact downgrade labels | **Accept** | |
| 8 | MODIFY: separate offline replay from fresh replication; cassettes; interleaved scheduling | **Accept** | |
| 9 | AGREE (narrow): weak preparers are fine for a conditional claim; no mandatory strong-preparer quota | **Accept** | |
| 10 | MODIFY: one $100 envelope including the VM; budget writing hours explicitly | **Accept + A2, A5** | V: v3's caps plus the VM summed to $128 |
| 11 | MODIFY: disclosure must come with real permission and demonstrated competence; obtain the faculty's actual AI rule | **Accept** | |
| 12 | MODIFY: cuts stand; restore displayed-pack solvability and held-out legitimate/decoy cases | **Accept** | |

### 1.2 Sol's five overlooked issues: all accepted

| ID | Issue | My check |
|---|---|---|
| SOL-01 | A projected count (about 34 errors) was presented as data, and a professor *persona* as acceptance | **V.** v3 §3's heading says "about 34 errors", but R3-04 §5(a) derives that from an assumed 13% rate. From now on, observed, projected, persona and human evidence are labelled separately |
| SOL-02 | Edited operands make "correct" ambiguous | **V** (R3-02 §5.5). Removed from the primary |
| SOL-03 | The A/B "hidden" condition leaks the draft value; lineage-built packs amount to oracle retrieval | **V.** Fixed by free response. Packs are called an **oracle-assisted component assay**; no retrieval claim |
| SOL-04 | The legal corpus misses TT108/2026 and TT46/2025 | **R+.** Sol retrieved the signed PDF (hash recorded). Press confirms 24 July 2026 and the repeal of TT200's equitization guidance ([LuatVietnam](https://luatvietnam.vn/legal-updates/new-accounting-guidance-for-equitization-of-state-owned-enterprises-applies-from-july-24-2026-892-110974-article.html), [Thư viện pháp luật](https://thuvienphapluat.vn/hoi-dap-phap-luat/thong-tu-1082026ttbtc-chinh-thuc-co-hieu-luc-tu-ngay-nao-138099317.html)). Students re-open the official text at the corpus freeze |
| SOL-05 | Choosing gates, models or outcomes after seeing results inflates confidence | **I, accepted.** Every choice is made on DEV; TEST is locked; one terminal analysis |

**One clarification so nobody misreads SOL-03.** The A/B leakage critique applies to v3's *Study 2 hidden condition*. It does **not** apply to EIR in T0. EIR's blind A/B adjudication is deliberately a *second* stage that runs after FRESH re-derivation, so showing both candidates there is part of the method. Study 2's hidden condition models EIR's FRESH stage; the visible condition models conventional "review the draft". T0 is not affected.

### 1.3 My amendments to v4

| # | Amendment | Why |
|---|---|---|
| **A1** | **Symmetric Study 2.** Per binder: one wrong-draft target and one correct-draft target, both frozen before any reviewer call. Primary stays H (harm from a visible wrong draft). Registered key secondaries: B (benefit from a visible correct draft) and the break-even prevalence π* (§5.3) | With only wrong drafts, the study shows the cost of showing a draft and never its benefit, so it cannot answer "fix or break". About 240 extra calls (under $3, I). The same binders, so no extra error supply is needed |
| **A2** | **Writing budget is realistic.** 110 h per student. Page target 90–110 main pages plus appendices. Throughput check on 15 Dec | v4 gives 75 h for 110–130 pages of second-language English, about 0.6 h per page (I: not achievable with revision). "No page limit" was the owner's statement; 110–130 was my own earlier target, so I am revising my own number. Committees grade content, not length |
| **A3** | **Hours decision rule for Study 2's LLM layer** (§10) | Turns "if it fits" into a rule the students can check |
| **A4** | **A concrete midterm package** (§11) | Midterm is about 18 days away. v4 lists records, not what the committee sees |
| **A5** | **The VM can be $0.** Options in order: a separate WSL distro with no drive automount and no keys; a GCP free-trial credit if the account qualifies (R; check first); a prepaid fixed rental. Use budget-triggered shutdown, not alerts alone | Sol is right that alerts do not cap spend. Isolation from the T0 machine is the goal, and that does not require cash |
| **A6** | **Spike acceptance adds two measurements:** generation wall time per binder, and the preparer error rate on DEV | These two numbers decide whether 60 eligible TEST binders out of at most 120 candidates is reachable |
| **A7** | **Decision records are grouped into about 6**, not 13 memos (D1–D6, §13) | Sol's "no paperwork quotas", made concrete |
| **A8** | **One thesis spine** linking EIR, Study 1, Study 2 and RQ4 (§2) | v4 lists deliverables but loses the story that ties them to the students' own method |

---

## 2. Thesis spine (A8)

**Title (working):** *Fix or Break? Measuring when LLM review repairs or corrupts financial workpapers, and which verification controls decide it.*

| Part | Question | Link to EIR | Claim if completed | Claim NOT earned |
|---|---|---|---|---|
| Study 1 (FAB, T0) | How often do review arms fix errors, break correct cells, or miss errors together? | EIR is one of the measured arms | Counts and identified intervals within the covered cohort | A general corruption rate; real audit quality; novel two-rate maths (cite [2604.18245](https://arxiv.org/abs/2604.18245)) |
| Study 2 (exact gold, gated) | Does seeing the draft before deriving change correctness, in both directions? | Tests EIR's founding choice: FRESH first, draft later | H, B and π* for **two named reviewers** on selected synthetic tasks | A universal anchoring mechanism; family effects; FAB transport |
| K4-D (deterministic) | Does checker v2 reduce false support without rejecting genuine support? | EIR's typed evidence checker | Held-out failure modes and a support/coverage trade-off | Formal soundness |
| RQ4-VN | Does a temporal validity check improve supported task success on Vietnamese regulations? | Extends evidence checking to *which rule applies when* | A3 − A2b supported success on a frozen constructed corpus | General legal reasoning; advice quality |

The fit to topic #4: fact-checking and numeric consistency (checker, Study 1), self-verification versus independent re-derivation (Study 2), and misread regulations (RQ4). It also delivers an evaluation framework, as the topic asks.

---

## 3. Final scope

| Tier | Item | New cash | Owner |
|---|---|---|---|
| **Committed** | K0 packaging (English, faculty template, objectives phrased as measurement questions) | 0 | both |
| | K1 integrity and authorship (v4 §2) | 0 | both; SV2 confirms personally |
| | K2 registration: PREREG-L (Study 1 addendum) timestamped by 11/13 **only if the data-lock statement is true**; a PREREG-G stub | 0 | SV1 lead |
| | K3 Study 1 transition audit (v4 §3) | ≤ 8 | SV1 statistics, SV2 grader validity |
| | K4-D spike and deterministic checker assay (v4 §4.1, plus A6) | 0 | builder; SV2 owns the tests |
| | K5 RQ4-VN, 46 cases (v4 §5) | ≤ 10 | SV2 |
| | K6 external humans with downgrade labels (v4 §6) | 0 | students recruit |
| | K7 claim-critical code fixes, cassettes and offline replay (v4 §7) | 0 | builders; each student accepts tests |
| | K8 demo: one evidence-to-decision case, one failure, one regenerated table cell, all offline | 0 | SV2 |
| | K12 defence kit and witnessed rerun by 12/05 | 0 | both |
| | Supervisor loop: progress report 11/08, then a weekly one-page digest | 0 | both |
| **Gated** | K4-L minimal symmetric Study 2 (§5). GO on 15 Dec only if spike validity, measured cost and the hours rule all pass | ≤ 40 (stop new spending at 32) | SV1 analysis |
| | CP appendix (v4 §4.4), only if the fixed sample qualifies | 0 | SV1 |
| **Cut** (no funding) | K10 FAB chain; K11 training (kept as a master's-proposal page); paid GPU; human-reader arm; FinQA bridge; model ladders; LTT; agent grids; TEXT checks; Vietnamese CEI | 0 | — |

---

## 4. Study 1

Adopt v4 §3 in full. The key changes from v3:
- **Breaks:** report confirmed breaks among the flags that were reviewed, as counts of all flags, reviewed flags, confirmed and unresolved. Call it a "census" only if every flag is covered.
- **Fixes:** report verified fixes, known non-fixes and unknowns. With a validated initial-error set E, report the identification interval `[c/E, (c+u)/E]`. Judge labels are never an upper bound.
- **Shared misses:** report them conditional on E, with no i.i.d. population CI on a finite census.
- **Tables:** binder-level tables. Three binders do not support a binder-population claim.
- **Break-even:** scenarios use the published correction/corruption arithmetic, with attribution.
- **Judge diagnostics:** judge-2 is chosen on DEV controls and then frozen. Report truth-conditioned false-PASS and false-FAIL by judge × output model × criterion stratum. Not finding a 10-point gap is not evidence of no bias.
- **Denominators** come only from the separately authorized T0 handoff. Record when each analyst first saw outcomes.

---

## 5. Study 2: symmetric minimal design (v4 §4 + A1)

### 5.1 Spike by 22 Nov (deterministic, $0–3)

All of v4 §4.1's artifacts are required:
- a world-retention wrapper with hashes;
- stock-versus-patched equivalence;
- independently computed COPY / AGGREGATE / ARITHMETIC templates;
- a displayed-pack solvability audit;
- a DEV suite and a held-out checker suite, including genuine-support cases.

Add (A6):
- **generation wall time per binder** on the builder machine;
- **DEV preparer error rate** on eligible cells, for each of two preparers.

From these, project how many eligible wrong-draft targets 120 candidate binders would give. If the projection is under 40, plan a narrower K4-D-only Study 2 now, not in January.

### 5.2 Design

Per TEST binder, freeze two targets **before any reviewer call**:
- one **wrong-draft target** (a natural preparer error);
- one **correct-draft target** (a cell where the preparer was right), drawn by a fixed random rule from the eligible correct cells.

Each target is shown in two states. Evidence is unchanged and complete; calls are isolated, randomized and interleaved:
- **Hidden:** evidence and task only. Free numeric answer or ABSTAIN. No draft and no candidate values.
- **Visible:** the same prompt plus the preparer's proposal (wrong or correct). No approval cue.

Reviewers: two named models from different vendors, picked at a later preflight, plus the settled backbone where relevant. Preparers: two named cheap models. Target 60 TEST binders, drawn from at most 120 candidates; DEV uses 10 separate binders.

### 5.3 Estimands

| Estimand | Definition | Role |
|---|---|---|
| **H** (harm) | mean over binders of the mean over reviewers of (correct_hidden − correct_visible) on wrong-draft targets | **Primary** |
| **B** (benefit) | mean over binders of the mean over reviewers of (correct_visible − correct_hidden) on correct-draft targets | Key secondary |
| **Net at prevalence π** | Δ(π) = (1 − π)·B − π·H | Derived |
| **π*** (break-even) | B / (B + H): showing drafts helps below this error prevalence and hurts above it | Derived; links to Study 1's break-even arithmetic |
| Silent / decoy acceptance; same-prompt repeat disagreement | as in v4 | Diagnostics |

Report per-reviewer differences, raw paired counts and binder-level uncertainty. ABSTAIN counts as not correct in H and B, and abstention rates are reported separately. No family-level claim; no claim about the psychology of anchoring.

### 5.4 Calls and cost

| Stage | Max calls |
|---|---:|
| Candidate preparation, (120 + 10) × 6 cells × 2 preparers | 1,560 |
| DEV pilot, 10 × 2 reviewers × 2 states × 2 targets | 80 |
| Wrong-draft primary, 60 × 2 × 2 | 240 |
| Correct-draft secondary, 60 × 2 × 2 | 240 |
| Diagnostics: silent/decoy 20 × 2 × 2, repeats 10 × 2 × 2 | 120 |
| **Total before 20% retry/canary allowance** | **2,240** |

Expected cost is about $3–10 at cheap-tier prices (I; re-price at preflight). The $40 allocation is a ceiling, not a target.

### 5.5 Gates

- **15 Dec:** GO for the LLM layer only if all of these hold:
  1. the spike passed validity;
  2. at least 40 eligible targets are projected;
  3. the measured cost fits the first $8 tranche;
  4. the hours rule in §10 is met.
- **20 Jan:** achieved-cohort analysis, or the narrowed K4-D contribution with a gate record.

A null, floor or ceiling result is reported, never dropped (v4 §4.3).

---

## 6. RQ4-VN

Adopt v4 §5 in full:
- 46 Vietnamese cases (24 dated = 12 stems × 2 periods; 6 near-miss; 4 opening-balance; 6 unanswerable; 6 stable);
- a separate 12-case DEV pilot;
- arms A1 (descriptive), A2b and A3, matched;
- primary = A3 − A2b supported task success across all 46 cases;
- stem/clause-family dependence handling; no power promise.

**Legal corpus must-haves at the 30 Nov freeze.** Each key is clause-level, with:
- effective/applicable interval;
- fiscal-year start;
- entity class;
- elected regime;
- event date.

Instruments already known:
- TT99/2025 Art.31: applies to fiscal years starting on or after 1 Jan 2026 (V by Sol);
- **TT108/2026 Art.17:** repeals TT200's equitization guidance from **24 Jul 2026** (V by Sol; R by press);
- TT46/2025 Art.3: amends TT133 Art.10;
- TT99 Art.11: conditional chart modification, so "not in the chart" ≠ "prohibited".

Each key is written from the primary clause by one student and checked by the other. A lecturer audits a bounded subset if available. If not, disclose that.

---

## 7. External humans, software and demo

Adopt v4 §6 and §7 unchanged. The essentials:
- recruit up to 4 practitioners to keep 2–3; sittings 28 Nov–13 Dec; confirmations by 20 Nov, otherwise the lecturer fallback via the supervisor;
- 40 unique packets (32 judgement + 8 controls) + 5 practice packets, at most 4 h per person;
- sealed first-pass labels;
- the downgrade-label table governs what the thesis may claim;
- software priority: source/gold correctness → locale (VN numbers, dates) and evidence binding → split firewall → cassettes;
- demo = one genuine replay; extra screens only after the chapters are complete.

---

## 8. Money

| Line | Max USD | Expected | Control |
|---|---:|---:|---|
| Judge diagnostics (Study 1) | 8 | 2–6 | stop new spending at 80% |
| Study 2 LLM layer (gated) | 40 | 3–12 | stop at 32; released in measured tranches |
| RQ4 | 10 | 3–8 | stop at 8 |
| Builder isolation (A5) | 30 | **0**–30 | prefer WSL / free credit; otherwise prepaid or a budget-triggered shutdown |
| Unreleased contingency | 12 | 0 | released only by a written reallocation |
| **Total** | **100** | **about 10–55** | one global ledger |

No key rotation, no multi-account use, no provider substitution to get around a cap. Existing T0/BUILD balances stay separate. CPA vouchers start at $0; any gift comes from contingency, only by written decision.

---

## 9. Calendar

| Date | Deliverable / decision |
|---|---|
| **2–5 Nov** | Students read this plan and write the adoption/objection record (D1). Claim card and topic-fit map. Complete AI-role disclosure. Request the faculty AI/assessment rule. SV2 confirms personally |
| **6–8 Nov** | Supervisor meeting with the minimum scope and AI roles. **Progress report #1 (11/08).** Start logging hours and writing |
| **9–13 Nov** | PREREG-L timestamp with truthful exposure status. PREREG-G stub. Builder isolation set up. Spike starts. RQ4 source collection starts. Practitioner outreach |
| **~19 Nov** | **Midterm** (§11) |
| 20–22 Nov | Practitioner confirm/fallback. Spike report (A6 numbers) |
| 28 Nov–13 Dec | Human sittings. Witnessed rerun by **5 Dec**. RQ4 corpus freeze **30 Nov**, question/policy freeze **12 Dec** |
| **15 Dec** | Study 2 GO/STOP (§5.5). Writing throughput check (§10) |
| 16–22 Dec | RQ4 TEST run, only after a truthful freeze |
| 20 Jan | Study 2 analysis or the narrowed K4-D result |
| 15 Feb | Scope freeze |
| 15 Mar | Chapters + source-to-table trace to the supervisor; independent offline reproduction attempt |
| 5 Apr / 15 Apr | Full student-written draft / substantive freeze |
| May (faculty date) | Final submission and defence |

---

## 10. Student hours (A2, A3)

Per student, through mid-May (I; to be replaced by measured numbers):

| Work | Hours |
|---|---:|
| Integrity, supervisor records, recruitment | 15 |
| Methods learning and competence practice | 20 |
| Registration and decision records | 10 |
| Study 1 | 30 |
| K4-D spike review and checker tests | 8 |
| RQ4 sources, keys, analysis | 18 |
| Assurance, replay, demo | 12 |
| **Student-written English prose, references, revision** | **110** |
| Release and defence | 15 |
| **Committed** | **238** |
| Gated Study 2 LLM layer | 30 |
| Contingency | 20 |
| **Total if everything runs** | **288** |

The schedule written into v3 supplies about 266 h per student through mid-May (V by Sol), so **committed work plus Study 2 plus contingency does not fit the planned weekly pattern.** That is why the gate is explicit.

**Hours rule (15 Dec), all three required for Study 2 LLM GO:**
1. Measured average ≥ 11 h/week per student over 2 Nov–13 Dec.
2. At least 25 pages of student-written draft in version history (background + methods), about 1.5–2 h per page.
3. Study 1 and RQ4 are on schedule: RQ4 frozen, and Study 1 labels at least half done or blocked only by T0.

If any one fails, Study 2 stays at K4-D and the 30 h go to writing and contingency.

If the students' real availability is higher than the old pattern (for example, because the thesis carries a large credit load), they record that in D2 and the rule is re-checked against measured hours, not hopes.

---

## 11. Midterm package, about 19 Nov (A4)

The midterm shows what exists. Nothing is invented to fill the date.

1. **Problem and spine** (§2), in the students' own slides and words.
2. **T0 status** as reported by its own session: what ran, gates G1/G2 status, cost. No outcome claims beyond what is authorized.
3. **Study 1 analysis specification** (PREREG-L) with its truthful exposure statement.
4. **Study 2 design** (§5) and spike progress: retention wrapper, the first solvability audit.
5. **RQ4 corpus skeleton**: instrument list with effective dates, the TT108 example, and 5 drafted keys.
6. **Code fixes found** (lexical binding, VN number/date normaliser), with failing tests shown.
7. **Roles and AI-use statement**, and the plan to Defence.
8. **Risks and the cut order.**

---

## 12. Cut order (v4 §9, unchanged)

Cut in this order:
1. unfunded K10, training, reader arm, bridge;
2. optional model ladder and repeat analyses;
3. extra demo screens and assurance breadth;
4. optional contrasts (silent/decoy, then correct-draft B **only if** the hours rule forces it);
5. the Study 2 LLM layer (keep K4-D).

RQ4 shrinks only before its freeze.

**Never cut:**
- source and gold correctness;
- independent keys;
- honest labels;
- registration truthfulness;
- the students' own writing;
- individual competence checks.

---

## 13. Decisions the humans own (A7)

| Record | Who | By | Content |
|---|---|---|---|
| **D1 Adoption** | both | 5 Nov | Adopt / object to v4.1 point by point, in their own words. Objections become v4.2 |
| D2 Capacity | both | 8 Nov, re-checked 15 Dec | Real weekly hours, credit load, page target (accept 90–110 or state their own) |
| D3 Study 1 addendum | SV1 | 13 Nov | Estimands, exposure status, judge-2 choice rule |
| D4 Study 2 GO/STOP | SV1 | 15 Dec | The gate record with measured numbers |
| D5 RQ4 freeze | SV2 | 30 Nov / 12 Dec | Corpus, keys, exclusions, policy difference A2b vs A3 |
| D6 External humans | both | 20 Nov | Who confirmed; which downgrade label applies |

**Supervisor:** a written response on minimum scope, AI roles, individual competence expectations and real dates.

**Practitioners:** their own consent and participation.

---

## 14. Review still outstanding

- **Open-weight model review: not done.** Send `cross_review_sol/05_HUMAN_OPEN_WEIGHT_HANDOFF.md` plus this file. Sol's five questions there remain the right ones.
- **Human review: not done.** The highest-value next input is the supervisor's written response (§13).
- After both come back, merge into v4.2. Changes go in a delta table; this file stays as the record of the plan owner's recommendation on 11/01.

## Source files

- Sol review: `cross_review_sol/01_CROSS_REVIEW_SOL.md`
- v4: `cross_review_sol/02_ADVANCED_PLAN_v4_PROPOSED.md`
- Deltas: `cross_review_sol/03_DECISION_DELTAS.md`
- Verification: `cross_review_sol/04_VERIFICATION.md`, `cross_review_sol/PRIMARY_SOURCE_CHECKS.md`
- v3 and earlier: `plans/00–03`
- Panels: `round1–3/`
