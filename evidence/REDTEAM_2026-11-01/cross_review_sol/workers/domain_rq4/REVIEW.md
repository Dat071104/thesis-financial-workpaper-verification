Generated: 2026-11-01T13:36:07+07:00
Author: Independent domain/evaluation reviewer (gpt-6.1-sol, effort max)
Files produced:
- REVIEW.md: sha256 recorded in REVIEW.receipt.json and MANIFEST.sha256.
- REVIEW.receipt.json: sha256 recorded in MANIFEST.sha256.

# RP-6 / RP-7 independent review

Scope: proposed plan corrections only; no execution or protocol amendment. **V** = directly inspected source or arithmetic; **V-pdf** = inspected primary PDF; **R** = packet/persona report; **I** = inference/recommendation. Local references below are relative to `evidence/REDTEAM_2026-11-01/`. Required packet files and round-3 domain, professor and practitioner reports were read. No hidden evaluation material was read. Legal facts below serve evaluation design only.

## RP-6: MODIFY — confidence H

**I:** Keep RQ4 as a small, explicitly constructed regulatory QA study, but replace its primary and interpretation. A lower stale-answer rate is a meaningful engineering result when independent keys establish correctness and coverage is visible; it does not establish improved legal reasoning. If the evaluation labels simply repeat the gate's own status graph, or abstention counts as success on answerable questions, success is partly built into the measurement. A3 versus A1 also changes citations, retrieval loops, calculator access and gating together; even A3 versus A2b isolates the gate only after those other components are matched. Near-miss correctness and corruption are valuable secondary checks, not substitutes for a coherent primary denominator.

### Primary-source legal corrections, checked 2026-11-01

- **V-pdf:** Circular 99/2025, issued **2025-10-27**, Art. 31(1), applies to financial years beginning on/after **2026-01-01**. Art. 31(2) temporarily preserved enumerated Circular 200 equitization provisions. Arts. 29–30 address balance conversion and transition. An item's date alone cannot determine applicability. [Official gazette PDF, printed pp. 52–55](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/10/46529/59631-1-20251563-156499-2025-tt-btc.pdf).
- **V-pdf, material update:** Circular **108/2026/TT-BTC**, issued/effective **2026-07-24**, Art. 17(2), repeals those enumerated Circular 200 equitization provisions. I inspected the signed attachment's p. 26 through the official download. **I:** “Retained Circular 200” questions therefore need historical applicability windows; retention cannot be assumed current on November 1. [Vinh Long Department of Finance: official record and `108_27072026_170126.pdf`](https://stc.vinhlong.gov.vn/chi-tiet-van-ban/VB_ID%3D17223).
- **V-pdf:** Circular 99 Art. 11(2) permits conditional modification of account names/numbers and related contents. **I:** An account absent from Appendix II is not automatically forbidden in every enterprise ledger. Replace “may use account 611?” with an explicitly unmodified-standard-chart lookup, or supply the enterprise-policy facts. [Official PDF, printed p. 29](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/10/46529/59631-1-20251563-156499-2025-tt-btc.pdf).
- **V-pdf/V:** Circular 133 continues as an **amended, scope-limited SME regime**: Circular **46/2025**, issued **2025-06-20**, effective **2025-07-01**, Art. 3 rewrites its Art. 10; the Ministry's **2026-10-28** response still applies its Art. 2. Circular 99 Art. 31(3) allows SME election. Thus “still in force” must not mean unchanged or applicable to every small entity. [Official Circular 46, PDF pp. 3–4](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/46-btc.pdf), [Ministry response](https://nif.mof.gov.vn/hoidapcstc/home/cthoidap/167063).

**I:** Use clause-level validity intervals, entity eligibility/elected regime, financial-year start, event date and corpus-freeze date. The binary whole-instrument graph is insufficient. This was a targeted verification; complete amendment chains and current VSA enactments remain unverified for individual keys and require checking at corpus freeze.

**Access limits:** Direct national-database pages returned 403/502 or failed DNS; their indexed status snippets were not treated as full-text verification. The gazette's download stream failed, but its official CDN PDF was readable. The Circular 108 page failed in the web reader; its public HTML and attached signed PDF were retrieved without authentication and inspected in memory. No complete negative-repeal search is claimed.

### Minimal corrected design

**V, arithmetic:** §5's table totals **52**, not 46: 24 + 8 + 6 + 6 + 8. Six English twins make **58 views**. If retaining a 46-item cap, **I** propose this fixed allocation; alternatively label and budget the existing 52 honestly.

| Stratum | Fixed Vietnamese views | Dependence / purpose |
|---|---:|---|
| Dated regime cases | 24 | 12 stems × 2 applicable periods; one stem cluster |
| Near-miss / exception | 6 | Include SME eligibility and historical retention |
| Opening-balance conversion | 4 | Directly keyed conversion facts |
| Unanswerable | 6 | Explicit missing facts or corpus limits |
| Stable | 6 | Correct-answer preservation |
| Total | **46** | Optional 6 English twins: **52 views**, no added independent n |

**I, arms:** Minimal causal comparison: matched A2b versus A3, with the same model, corpus, initial retrieved pack, citation format, calculator, sampling protocol and maximum tool/token budget. A3 changes only the registered deterministic check/retry/abstain policy; both arms have the same retry allowance. Keep A1 as a descriptive system baseline; retain A2/A4 only as budgeted secondaries. A1–A3 can still estimate a bundled system contrast, explicitly labelled as such. Three arms × 52 views = **156 item-arm outputs**, plus bounded internal calls; the $10 cost is not independently priced here.

**I, one primary:** Difference in **supported task success** over the fixed 46 Vietnamese views: a substantive correct answer with an applicable, entailing citation; a justified abstention counts only on prelabelled unanswerable items. Abstention on an answerable item fails. Separately report answer coverage, wrong substantive answers/all answerable items, wrong/answered, unsupported citations, and correct-to-wrong / correct-to-abstain transitions. An always-abstaining system then cannot win by suppressing all useful answers. Reporting risk together with coverage follows the reject-option distinction in [Geifman & El-Yaniv, NeurIPS 2017](https://papers.neurips.cc/paper_files/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) (**V**).

**I, inference/freeze:** Twelve date-paired stems are not 24 independent Bernoulli pairs. The reported 0.86 McNemar power (**R**, R3-09) is inapplicable without a dependence-aware calculation. Report paired effects and raw transition tables, clustering by stem and any shared clause family; do not promise significance at this size. English twins and repeated model calls add robustness views, not independent legal scenarios. Reserve the 12-item headroom pilot from separate stem/clause families, choose any weaker model before evaluation, and prohibit response-dependent item/model expansion. Freeze corpus, graph, prompts, model choice, sampling, keys and exclusions before test responses. Key independently from primary clauses, never from gate verdicts or test-output errors; record every rejected ambiguous key before running.

## RP-7: MODIFY — confidence H on design; M on committee usefulness

**I:** Two qualified independent raters on a bounded, blinded packet can provide a credible external signal, but neither their number nor a high agreement percentage establishes audit quality or legal validity. The unresolved top flaw is **agreement with what**: §13's wording “agreed with the reconciled label” becomes circular if those auditors helped reconcile that label. Define expert–expert agreement before adjudication separately from system/judge–expert-reference agreement. A single lecturer fallback is useful documented review, but supports a narrower claim than practitioner validation; no evidence here establishes actual recruitment or supervisor acceptance.

**I, minimal meaningful protocol:**

1. Freeze **40 unique packets: 32 judgement cases + 8 objective controls**, with 50/50 sampling only for the declared judgement strata; report source/binder and all three decision categories. Include the procedure, assertion, materiality and relevant evidence needed for severity judgements. Keep five practice items outside n. Exact numeric gold controls arithmetic, not the truth of severity or evidence-sufficiency judgements.
2. Two credentialed raters work independently, blind to model, arm, judge, student labels and expected improvements. Hash-seal student labels and each rater's first-pass labels. The recruiting professor does not signal preferred answers. State credentials, recruitment route, relevant experience, conflicts and consent without implying employer endorsement.
3. Record **clear / raise note / cannot conclude**, evidence sufficiency and reasons. Form any expert reference only after first-pass agreement is locked, using a third independent adjudicator or a declared unresolved category. Never use the evaluated judge or students' preference to settle its own reference. Keep ambiguous cases and exclusions visible.
4. Report each rater's confusion table against the sealed author/system labels, expert–expert agreement on identical unique cases, and any post-adjudication system comparison separately. Show controls, severity tags, face-validity judgements and abstentions with their own denominators. Do not turn 40 cases × 3 raters into n = 120.
5. Overall CP intervals are not automatically exact for an artificially balanced, heterogeneous sample with repeated criteria/binders. Prefer transparent counts by stratum and rater; any inferential interval needs an explicit item-sampling model and binder dependence handling. Agreement is not truth: [Artstein & Poesio 2008, §2.1](https://aclanthology.org/J08-4004.pdf) explicitly distinguishes reliability and validity (**V**).

**I, workload/claim:** At the reported four minutes per case, 40 cases already take 160 minutes. Embed the 20 face-validity checks and severity tags within those packets; cap orientation/map review and adjudication so the promised four hours remains plausible. One fallback lecturer could review 20 unique judgement packets plus the claim map, with only that limited external-review claim. A defensible final statement names raters, sampled cases, first-pass k/n and disagreement types; it does not say “expert-validated.” Whether a particular committee accepts this signal is unknown.

## Material findings

| ID | Severity | File:section | Issue | Fix | Consequence |
|---|---|---|---|---|---|
| DR-01 | MAJOR | `plans/03_MASTER_PLAN_v3_LEAN.md`: §5; `02_REVIEW_POINTS.md`: RP-6 | **V/I:** Corpus/status assumptions omit Circulars 108/2026 and 46/2025, fiscal-year applicability and conditional chart modification. | Apply the primary-source corrections above; audit all affected keys. | A supposedly gold legal label or gate can be wrong. |
| DR-02 | MAJOR | `plans/03_MASTER_PLAN_v3_LEAN.md`: §5 Arms/Primary | **I:** Error reduction can reward abstention; A3 changes several components. | Supported task success plus coverage; matched causal arms. | A positive primary could demonstrate refusal or extra tools instead of useful verification. |
| DR-03 | MAJOR | `plans/03_MASTER_PLAN_v3_LEAN.md`: §5 Items/Headroom | **V/I:** 52 items are called 46; 12 stem pairs underpin an independence-based power claim; pilot reuse/adaptive expansion is unresolved. | Fixed manifest, stem-level analysis and disjoint pilot; no post-response expansion. | Budget, uncertainty and confirmatory interpretation become unreliable. |
| DR-04 | MAJOR | `plans/03_MASTER_PLAN_v3_LEAN.md`: §6; §13 Wording | **I:** Reference-label formation and agreement denominators are undefined or circular; controls do not gold-label judgements. | Separate first-pass agreement, independent reference and system comparison; unique-case denominators. | “External validation” can be inflated by construction. |
| DR-05 | MAJOR | `plans/03_MASTER_PLAN_v3_LEAN.md`: §5 opening sentence | **V/R:** “The professor accepts” cites an AI professor persona; the plan itself discloses all panelists are personas. | Say “professor persona recommended”; record real acceptance only with an actual human acknowledgement. | Simulated endorsement can be mistaken for a required outside signal. |

**I, next decision:** Adopt these corrections before the proposed December freeze. Benefit: interpretable, independently keyed results within a small study; cost: key auditing, fewer optional arms and honest uncertainty. Broader effectiveness or practitioner generalization would require new independent scenarios/raters, not more date twins or persona votes.
