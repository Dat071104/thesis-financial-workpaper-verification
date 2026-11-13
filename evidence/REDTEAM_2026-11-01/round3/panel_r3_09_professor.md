# Panel R3-09 (supervising professor, author of topic #4): role review of the lean plan

Tags: V = verified on disk or computed by me; R = reported; I = inference. No web calls. Grades: supervisor lens (topic fit, rigor, publishability), /10.

## 1. Formal assessment

**Strengths.** K3 and K2 are what I asked for on 10/19: a measured fix/break study, a validated grader, a hashed preregistration (V, ruling 22: "implement it and send me your results as soon as possible"). K5 plus the scope guard touches the half of my topic text not about workpapers. K1 repairs authorship.

**Weaknesses.**
- **FATAL (to my name):** authorship is unrepaired: Pai's consent "relayed by SV1", 41 of 43 commits carry a Claude trailer (R, v2 §4.5). I cannot supervise what I cannot attribute.
- **MAJOR:** no status note since 10/19; Report #1 was promised for 10/28 (V, ruling 22 A5-04; R2-03). My open questions (novelty, thresholds, negative results) lack a written answer.
- **MAJOR:** topic fit. Agentic-RAG, misread regulations and unsuitable advice live only in K5, which is "40-60 questions" with no key audit. Its primary contrast is underpowered. My exact-McNemar computation (V): 16 trap items give power 0.56 at 40%/2% discordance and 0.25 at 30%/3%; 24 give 0.86 and 0.55; 48 give 1.00 and 0.93.
- **MAJOR:** thin base: about 23 tasks, 3 binders, about 34 errors (R, v2). K10 is a 25-35% bet.
- **MAJOR:** K4 is committed at $40 and about 65 h each, but its certificate is vacuous below about 45 repairs (R3-07, V: 12 repairs give an upper bound of 17%; 45 give 5%).
- **MAJOR:** external validation is two volunteer CPAs, no adjudicator, no sampling rule (R3-06).
- **MINOR:** G1 agreement is against the authors only; single-family cheap models; "certified" wording; K7 is invisible to a generalist committee.

**Questions I would ask.**
1. Report #1 was due 10/28. Where is it?
2. On paper, in 10 minutes: CR, KR, false assurance; break-even KR at 3% error density.
3. Who wrote the code, chose each threshold, graded? Show one Tier-1 memo in your words.
4. Your judge and system share a vendor. Where is κ with a CI against a credentialed rater?
5. If G2 is NO-GO or EIR NEGATIVE, what is the contribution, in one sentence?
6. Show a misread regulation plain RAG gets wrong and your gate catches.
7. Where is "unsuitable advice" in your thesis, and what do you claim?
8. Which numbers can you regenerate on a clean laptop in 30 minutes?

**Provisional grade:** (i) lean as written **7.2**; (ii) v2 **8.0** nominal, 7.6 risk-adjusted (two non-coders at about 10 h per week will not finish it); (iii) lean plus my fixes **7.9**, or 8.3 if C1-C8 hold and the CPAs deliver. Earlier: R1 5.5, R2 6.5.

## 2. Where the lean plan under-performs (by grade impact)
1. Topic fit is silent in title, abstract and matrix (-0.4).
2. K5 is a sketch (-0.3): small trap stratum, no key audit, no self-verification arm.
3. External validation is fragile (-0.3).
4. K4 is committed, not gated; its bound is vacuous at planned size (-0.2).
5. No supervisor loop (-0.2); my advisor score counts double in UIT-style formulas (R, R3-03).

## 3. Low-cost boosters
| # | Change | $ | h SV1/SV2/builder | Date | Gain |
|---|---|---|---|---|---|
| 1 | Claim card: table mapping each topic-#4 item to its measured quantity and chapter; scope sentence | 0 | 3/4/0 | 11/05 | +0.3 |
| 2 | Report #1 now, even Tier B; then a Friday one-page status | 0 | 1/1/0 | 11/08 | protects |
| 3 | K5 hardening (5d) | ≤5 | 5/50/3 wk | freeze 12/12, run 12/16-22 | +0.5 |
| 4 | Scope guard: 36 prompts, labels frozen before any run, regex plus human check of all 72 responses | ≤2 | 2/8/1 | 12/22 | +0.2 |
| 5 | CPA route: I send the faculty letter within 48 h of the claim card; 3 raters, 40 items sampled about 50/50, severity tags on criterion text | 0-40 | 3/6/0 | ask 11/06; round A 12/20 | +0.4 |
| 6 | Witnessed rerun (me plus one outsider), closed laptops | 0 | 4/4/1 | before 12/05 | +0.3 |
| 7 | Gate K4: $10 spike, KC1 12/15; if passed, report a coverage-soundness map | 10, then ≤30 | 25/10/3 wk | 11/22, 12/15 | +0.2 |

## 4. Must-not-cut
K1, K2 ($0); K3 core with the human BROKEN census (≤$5); K5 hardened (≤$10) plus the guard ($2); K6 with 3 raters ($0-40); Friday status; witnessed rerun; K7-lite ($0). K4 beyond the spike stays gated; K10 only if G2 = GO; K11 is one paragraph.

## 5. Persona deliverable

### (a) Would I sign?
Yes as supervisor; as co-author only if C1-C8 hold at 1/15.
- **C1** Signed AI-use and roles agreement plus Pai's own confirmation by 11/05, approved by me; Tier-1 decisions as student memos; no "designed/built" wording the ledger cannot prove.
- **C2** PREREG-L and PREREG-G hashed, OSF-timestamped, emailed to me by 11/14; later confirmatory claims are exploratory.
- **C3** "T0 finished" = S1-S9 per frozen protocol, G1 with human labels, G2 decided or dated "pending", no GO/NO-GO from judge-only numbers. My answers: INCONCLUSIVE is acceptable if power is disclosed; measurement plus a controlled comparison suffices if the grader is validated.
- **C4** Scope sentence: reperformable cells of synthetic workpapers; no real-audit, legal or advice-quality claim.
- **C5** RQ4-VN protocol and questions frozen before the first answer; run once, nulls accepted.
- **C6** Report #1 by 11/08; Friday status.
- **C7** Witnessed rerun before 12/05; each student derives CR/KR and κ by hand.
- **C8** My name comes off on: an unregistered confirmatory claim, a number I cannot regenerate, FINAL or hidden material touched, undisclosed AI-written text.

### (b) Topic-fit matrix (S strong, W weak, - none; * = only if G2 = GO)
| Topic #4 item | K3 | K4 | K5 | K7 | K8 | K10 | Net |
|---|---|---|---|---|---|---|---|
| Citation-aware generation | - | W | S | W | W | S* | S |
| Fact-checking vs sources | W | S | S | - | W | S* | S |
| Self-verification | - | W | - | - | - | W* | **none** |
| Critique-and-revise | S | W | - | - | - | S* | S |
| Numeric consistency | W | S | W | S | W | S* | S |
| Independent evaluator agent | W | S | W | - | - | S* | S |
| Agentic-RAG | - | - | W | - | W | - | **weak** |
| Result: evaluation framework | S | S | W | W | - | S* | S |
| Result: less false information | W | S | S | - | - | S* | S |
| Result: fewer misread regulations | - | - | W | - | - | - | **weak** |
| Result: fewer unsuitable-advice outputs | - | - | W | - | - | - | **weak** |

Cheapest route to "weak-but-measured", all inside K5:
- **Self-verification:** arm A2b, the same model critiques its own cited answer for one round (≤$1). In K4, register one cell where preparer and adjudicator share a family (free).
- **Agentic-RAG:** define A3 as bounded agentic RAG (at most 2 retrievals, one calculator tool, abstain). Log loop counts, re-retrieval success, abstention precision/recall; report A3 vs A2. Say "bounded loop" ($0-2).
- **Misread regulations:** add 8 near-miss items beyond stale-regime ones (right instrument, wrong clause or threshold; retained Circular 200 clauses; Circular 133 for SMEs), with a RegRAG-VN-style error taxonomy ($0).
- **Unsuitable advice:** the scope guard (booster 4). Claim "control tested" only.

### (c) What I need to see
| When | Must see |
|---|---|
| Midterm 11/19 | Claim card and matrix; T0 tier A/B/C with CIs, labelled "G1 agreement vs authors only", noise floor; PREREG hashes; RQ4-VN protocol and manifest; K1 receipts, ledger, $ ledger; both derive CR/KR and κ on paper |
| 1/15 | T0 closed: Report #1, G2 by rule; CPA κ with CI on 40+ items; RQ4-VN run once, first results, 15 of 15 keys audited; KC1 record or dated "not run"; I pick a table row, they regenerate it in 30 minutes |
| 3/15 | RQ4-VN all arms, CIs, nulls; K4 map with stated n of repairs, or the gate record; FINAL plan only if G2 = GO; chapters 1-4 in their words; CRediT table; first mock defence |
| 5/5 | Every outcome labelled; deviation log; release (hashes, manifest, one-command rerun); I regenerate the headline numbers on a clean machine; 15-minute deck; venue: workshop or arXiv unless 2+ families and CPA labels |

### (d) Lean RQ4-VN vs my round-2 design
I accept the lean version. My round-2 design (V, R2-03 §6b) was 72 questions, 7 arms, $15-40. Drop Part C filings, A0, A5/A6, BGE-M3. Power lives in the trap stratum, not total n; English twins add no independent power, so keep 6.

**Minimum that counts as a result (else it is a demo):**
1. **At least 24 stale-regime items** (12 stems × 2 as-of dates, templated from the status graph). 16 is too few (V).
2. At least 8 near-miss, 6 unanswerable, 8 stable controls (to measure corruption): about 46 distinct items.
3. Arms A1, A2, A2b, A3, A4.
4. **One registered primary:** stale-regime error, A3 vs A1, exact McNemar; all else descriptive.
5. Corpus and questions frozen and hashed before any answer; double-keyed, 15 keys audited by a lecturer.
6. Run once, nulls reported, ≤$10.

Headroom check first (12 items); if A1 exceeds 90% correct, add a smaller model.

## 6. Sources
- V local (all under F): `plans\02_PROPOSAL_v2.md`; `round1\panel_03_professor.md`; `round2\panel_r2_03_professor.md`; `round3\panel_r3_03`, `_05`, `_06`, `_07`.
- V local, repo: `docs\rulings\22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md`; `deliverables\partner\29_PARTNER_THESIS_ROADMAP_2026-10-22.md`.
- V computed: exact McNemar power (arithmetic only).
- R via R2-03: Circular 99 https://static3.luatvietnam.vn/uploaded/others/2025/10/30/tt99_3010133637.pdf ; RegRAG-VN https://github.com/alitonia/regrag-vn .
