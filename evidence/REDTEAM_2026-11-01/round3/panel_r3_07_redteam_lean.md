# Panel R3-07: red team of the lean plan (v3-lean candidate)

Tags: V = verified (disk, or arithmetic I ran), R = reported (docs, web, other panels), I = inference. Grades use the panels' /10 convention. This panel is one model family, so treat it as 1–2 independent opinions.

## 1. Verdict
The spine is right. K1, K2, K7 and a block-level Study 2 with no Docker are what two non-coders can finish, and R2-13 and R2-16 named block-level CEI the best single addition (V: round2 13 §6c, 16 §3). But taken literally, the K-table scores about **7.4 (6.9–7.9)** against about **8.1** for v2 executed (I). Only about 0.25 of the gap comes from real cuts. About 0.5 comes from two things:
- **Silence.** The K-table never mentions the $0 items that carry the accounting, RegTech and chair points: claims contract, audit-native endpoints and severity codebook, Verifier Validation Pack with a known-bad-verifier test, evidence-reliability tier, primary-source manifest, witnessed rerun, arXiv #1.
- **Starvation.** CEI, the CPAs and the repaired-block count are funded below the point where they give a defensible result.

Ranked flaws: (1) unpinned cheap models; (2) a vacuous certificate; (3) two volunteer CPAs; (4) silent omissions; (5) CEI ceiling and "toy" risk; (6) RQ4-VN power; (7) one-family adjudicators; (8) the student hours do not fall. Lean saves dollars, not hours: about 290 h each is needed against 240–290 available to 4/15 (I).

New facts:
- V: the stock generator CLI deletes `sampled_world/` after every successful run (`synthetic_binders/fsm.py` L110–113), so "gold from the hidden world" needs a patched, hash-registered generator. PREREG-G must name the patch.
- V: only two business types are supported (`models.py` L7).

## 2. Optimal plan at three caps
| Cap | Content | Hours SV1/SV2/builder | Grade |
|---|---|---|---|
| **$0** | K1, K2, K3 on T0 data, **K4-D** (deterministic exact-gold stress test of the checker, see (d)), K5 at retrieval level with no LLM answers, 2 volunteer CPAs, K7–K9, all $0 add-ins | 250 / 260 / 6 wk | 7.3 (6.8–7.8) |
| **~$50** | + CEI-min on one pinned paid family plus a 2nd family on 30% of blocks ($16); RQ4-VN LLM layer ($8); judge-2 on BROKEN and semantic items ($6); one paid CPA adjudicator ($20) | 265 / 280 / 8 wk | 7.7 (7.2–8.2) |
| **~$145** | CEI 2 families, 300 blocks, pilot and drift probe $45; 3 CPAs at token honoraria $75; RQ4-VN 100 templated items $12; FAB RQ2-lite with a 2nd family $8; judge-2 $5 | 270 / 285 / 10 wk | 7.95 (7.4–8.5) |

Dates: PREREG 11/13; spike 11/16–11/22; RQ4 corpus freeze 11/30; KC1 12/15; CPA round A 12/20; RQ4 run 12/16–12/22; CEI run January; writing freeze 4/15.

## 3. Score per dollar and per hour
Δ is on the mean-of-lenses grade, relative to the literal K-table (I).

| Rank | Item | $ | Hours | Δ |
|---|---|---|---|---|
| 1 | Authorship K1 (a failure costs about −1.5) | 0 | 35 each | protects |
| 2 | Claims contract, scope wording, audit endpoints, FA co-primary | 0 | 15 SV2 | +0.15 |
| 3 | Cassette store plus provider pin | ≤5 | 4 builder-days | +0.08 |
| 4 | Validation Pack with known-bad verifiers | 0–10 | 30 SV2 | +0.08 |
| 5 | CEI to 2 families | +30 | 1 builder-wk | +0.12 |
| 6 | 3rd CPA, canaries, token honoraria | 75 | 15 each | +0.10 |
| 7 | Witnessed rerun, third-party rebuild | 0–10 | 8 | +0.04 |
| 8 | RQ4-VN templating | 5 | 15 SV2 | +0.04 |
| 9 | Judge-2 and RQ2-lite | 13 | 6 | +0.06 |
| 10 | Demo beyond a log viewer; K11 | 0 | 40+ | ≈0 |

## 5. Persona deliverable

### (a) Grade points lost against v2, by lens
| Lens | v2 | Lean as written | Lean repaired | Why |
|---|---|---|---|---|
| Chair | 8.0 | 7.6 | 8.0 | Fewer announced-but-unfinished claims, but the CPA check is thin and the hours are unchanged |
| NLP | 8.6 | 7.7 | 8.3 | CEI is starved, one family, no 2-family judge, no VI subset, models unpinned |
| Accounting | 8.0 | 6.9 | 7.7 | No severity codebook, no 3-auditor panel, no CPA-written regime items |
| SE | 8.2 | 8.0 | 8.2 | K7 is v2 §5.7; third-party rerun missing |
| Trustworthy AI | 8.5 | 7.6 | 8.2 | No FAB RQ2-lite; a thin certificate; no judge-error propagation listed |
| RegTech | 8.0 | 6.8 | 7.6 | No Validation Pack, no legal check, no practitioner read |
| Methodologist | 8.0 | 7.2 | 7.8 | No 150-cell gold audit, no re-splits, 2 raters |
| Admissions | 7.9 | 7.4 | 7.7 | No arXiv #1 listed; weaker external signal |
| **Mean** | **8.15** | **7.35** | **7.94** | |

### (b) FATAL and MAJOR weaknesses that cheapness creates
| # | Sev | Weakness and evidence | Minimum fix |
|---|---|---|---|
| 1 | MAJOR (FATAL for NLP/SE) | **Unpinnable models.** R: free OpenRouter models are capped at 20 rpm and 50/day (1,000/day after $10 of credits). V: on 9/28 four free models were removed from the list, others 429'd or 403'd (memory note). R: providers vary in quantization and fall back silently by default. At 7,200 calls the free tier takes 7–144 days (I). | Paid dated snapshots only for headline arms; `provider.order` plus `allow_fallbacks:false` plus quantization (R: OpenRouter docs); content-addressed request/response store (V: R2-15 item 6); a 100-prompt drift probe at the end. **≤$5, 4 builder-days.** |
| 2 | MAJOR | **Vacuous certificate.** V (computed, δ=0.10, 0 harms): 12 repairs give UCL 17%; 20 give 10.9%; 45 give 5.0%; 60 give 3.8%. R: R2-08 needs 52 repairs at 2.5% true harm, 128 at 5%. K4 at ~100–150 blocks and a 20% error rate yields ~12–18 repairs (I). | 300–400 blocks, binder-capped, plus an injected-error supplement used only for certificate size. Say "bound for generator-distributed blocks of 2 industries". **+$5–8, 1 builder-wk.** |
| 3 | MAJOR | **Volunteer CPAs.** No-shows (Jan–Apr busy season, Tet 2/6) and deference to the professor's contacts (I). Two raters give no majority. V (computed): κ with 50 items at 90% agreement is 0.80 (90% CI 0.66–0.94). | 3 raters; blind to student and judge labels; 10 canaries from hidden-world gold; recruit by 11/08; round A before 12/20. **$75 tokens, or $0 with a 30–50% attrition risk.** |
| 4 | MAJOR | **Silent omissions** (see Verdict). | Add the list to the K-table. **$0–10, ~60 h SV2.** |
| 5 | MAJOR | **CEI "toy" and ceiling.** A 2-choice task with evidence given will sit near 100% accuracy in the supports-A/B cells, so a null there is uninformative (I). Single-cell fills are not agent workpapers, and the construct check against FAB is cut. Needs consistent re-render of edited evidence (spike pass ~65%, R: v2). | Pre-registered headroom gate on a 20-block pilot (**$1**); harder strata (decoy density, full-D on 20% of blocks); "component-level result" framing (R2-13 does this); error-taxonomy comparison against the 34 FAB errors; text-level fallback plus a redundancy grep. **≤$3, 3 days.** |
| 6 | MAJOR | **RQ4-VN power.** V (computed exact McNemar): n=48 gives power 0.68 for a 25%/5% discordant split, 0.18 for 10%/2% (the +0.02–0.03 effects of R2-13), and ≥0.99 for 40%/2%. Only the version-aware contrast is detectable, and it is partly tautological. | Register one primary large-effect contrast; template the stale-regime items from the status graph to ≥100 (n=72 gives 0.87, R2-03); the rest descriptive. **+$5, 15 h SV2.** |
| 7 | MAJOR | **One-family adjudicators and judges.** The family factor is untestable; Pombal self-preference (R: R2-13). Study 2 gold is exact, so its judge bias is nil, but luna judges luna in Study 1. | 2 adjudicator families (≈$0.25 per 64-cell block at luna prices, I); judge-2 on BROKEN and semantic items. **+$15–25 inside K4, $5 for judge-2.** |
| 8 | MAJOR | **Reliance on Study 1 replay.** Headline n=23 tasks, 3 binders, ~34 errors; KR power 0.18–0.37 at KR 5% (R2-08). If G2 is INCONCLUSIVE (likely), only K4 remains. | Luna B1-NEW plus the R-AUDIT anchor as headline; 10-model table to appendix with a 50% fidelity drop rule; K4 exact-gold KR as a second KR measure. **$0, 8 h.** |
| 9 | MINOR | "Linux container locally" on Windows with fragile Docker (V: failures at resumes 8 and 11). | A free Linux CI runner (R, check quota) or a $5 VM. |

### (c) Must-keep and safe-to-cut
**Must keep:**
- K1, K2, K7 ($0).
- K3 at $8.
- K4 rebuilt at $45–55.
- K5 at $12.
- K6 at $75.
- The $0 add-ins of item 4.
- Cassette store.

**Safe to cut:**
- K11 entirely: write a one-page master's proposal instead. Saves 40+ h.
- K8 beyond a static log viewer; the animatic. Saves 25 h.
- K9 beyond 4 pages.
- The VI-rendered CEI subset.
- Provenance-cue paraphrases 3 → 1.
- The 10-model table as a headline.
- Pre-funding of E3/E4 ($70–120): release money only if G2 = GO and the power rule passes.
- Mutation target 85% → 70%.

### (d) The one alternative design: "Lean-R"
Make Study 2 two layers.
- **Layer D (deterministic, $0, reproducible, pin-free).** On exact-gold blocks with four evidence states, measure the checker's false-support and false-reject rates with Clopper–Pearson bounds. Add known-bad-verifier tests (rubber-stamp, citation-faker, always-repair) and mutation analysis via gold twins. This is the certificate-soundness class of R2-16 §6.1 and the Validation Pack of R2-17. It also survives any model retirement.
- **Layer L (CEI-min, ≤$45).** Two pinned families, 300 blocks, fractional design (24–32 cells per block, evidence before cue so prompt caching helps), headroom gate.

Keep RQ4-VN: dropping it costs about 0.8 on RegTech and loses topic fit with the professor's own topic text (R2-03). Dropping Study 2 for a second FAB family costs about 0.9 on NLP and ties the thesis to G2 (about 25–35% GO, R: v2). Grade for Lean-R: **7.95 (7.4–8.5)**, at ~$145.

### (e) Final estimate
| Plan | Grade | P(≥8.5) | P(≥9) |
|---|---|---|---|
| Lean as written | 7.4 (6.9–7.9) | 9% | 2% |
| Lean-R | 7.95 (7.4–8.5) | 22% | 5% |
| v2 nominal / risk-adjusted | 8.1 / 7.7 | 35% / 20% | 8% / 6% |

On a risk-adjusted basis, Lean-R roughly matches v2, because v2's extra points assume full execution by two non-coders at 10 h per week (I). The dominant swing is not money: a failed authorship defence costs about −1.5 at $0, and a clean witnessed rerun gains about +0.3. Local committees may grade 0.5–1.0 higher (R: R2-15), but the gaps between plans are what matter.

## 6. Sources
- V: local `synthetic_binders/fsm.py` L110–113 and `models.py` L7; `plans/02_PROPOSAL_v2.md`; `round2/panel_r2_01, 03, 07, 08, 09, 10, 12–17`; `HANDOFF.md` (luna $0.20/$1.20, R); `memory/openrouter-free-quota-facts.md`.
- Computed (pure arithmetic): CP bounds, exact McNemar power, κ intervals.
- R: https://openrouter.ai/docs/guides/routing/provider-selection ; https://pinggy.io/blog/openrouter_production_provider_routing_pitfalls/ ; https://fast.io/resources/openrouter-rate-limit/ ; https://www.openrouter.ai/docs/guides/routing/model-variants/free.md
