---
name: thesis-salvage-d0-state-2026-09-30
description: "Salvage D0 CLOSED 2/10 (W02 NOT_READY, W05 KILL, NR-23 KILL Rule 1, re-score verified); earlier: 30/9 harness failure found (0 valid outputs), ruling D0-R1 issued; P1 FREEZE GO concurred by Sol"
metadata:
  node_type: memory
  type: project
  originSessionId: 1595f29a-56b2-4b3e-8e7b-e4c872f88c42
  modified: 2026-10-01T04:50:51.529Z
---

**30/9 (morning).** Sol returned GO WITH LIMITATIONS on P1 `01` 582eb20e. Co-advisor checks on disk: hash still 582eb20e; 0 files changed in the P1 root after Checkpoint 030. The owners can paste FREEZE GO.

**The salvage picture Sol had was stale.**
- T2 (W02-C01 ATLAS) is final NOT_READY.
- The live D0 tracks are T3 = W05-C01 (FinFIRST evidence graph) and T4 = NR-23 (FinBalance provenance).
- D0 runs in parallel with P1, not after a P1 kill.

**D0 instrument failure, PROVEN.**
- W05 had 54 item-arms with 0 valid outputs. Causes:
  - the output schema was never put in the prompts;
  - `answer_fields` came back as an object instead of a list;
  - `max_tokens` 2048 with reasoning high truncated the output;
  - deferral-limit no-outputs were counted as failures.
- NR-23 calls `api.parse_final_json`, which does not exist. The error was swallowed as MALFORMED, although 4/5 B2 outputs were valid.
- Codex kept running for hours. Unsealing gold would have produced a false KILL (M-lite = 0).

**Ruling.** Co-advisor ruling `12_OWNER_RULING_D0_R1_INSTRUMENT_REPAIR_2026-09-30.md` (sha 8F2F1AD8…):
- stop; void the affected outputs; spec V2 (schema block, 16384 tokens, fence strip, one format-repair turn, park-then-exclude for deferrals);
- offline tests; smoke gate; an instrument-health gate of ≥90% valid per arm before gold is unsealed;
- two parallel processes; daily cap 900.

**D0 close-out (30/9, 12:15).** Codex applied D0-R1: void done, V2 specs (W05 D93D4D13…, NR-23 B2D7B2C8…), offline tests PASS, NR-23 V2 null calibration PASS. It had opened W05 gold and scored before the stop; that is disclosed and voided.
- The smoke processes died at 12:09 with 0 requests, leaving RUNNING stubs and locks behind.
- A validator bug remained: W05 `formula = null` was rejected.
- New thread prompt: `14_PROMPT_D0_RESTART_EXECUTOR_2026-09-30.md` (sha DE6D81A2…). It uses milestones M0–M5, a RE-ANCHOR routine, bounded run chunks with a heartbeat, blind grading for W05, and needs the old scheduled task deleted.

**P1 restart (30/9, around 11:30).** The owners stopped the old P1 thread because it was lagging and its quality was dropping. FREEZE GO had not been recorded: no P1 file changed after 02:01.
- New restart prompt: `13_PROMPT_P1_RESTART_EXECUTOR_2026-09-30.md` (sha B0F36604…). It is restart-safe and carries the FREEZE GO.
- It archives the stale 91 KB `CURRENT_STATE`.
- The queue stops at R1, with no Block 4.
- The analysis code must be locked before any P1-TEST output is graded, with a DEV2 parity test.
- The C_O payload rule was fixed: REQUIRED coordinates only.

**M1 smoke review, D0-R2 (30/9, about 20:30).** Codex stopped the whole campaign at M1.2. The co-advisor verified on disk:
- W05 actually passed: R02 was valid in all 3 arms, and R01 was parked by harness interruptions.
- The 8 interruptions were harness-caused; there was a Windows PID-liveness bug.
- NR-23 B2 and M-lite were `MISSING`, not invalid.
- NR-23 ablation R21/R22 failed on instrument grounds:
  - truncation at 16384 (reasoning about 10.5k tokens; R22 is the largest packet at 40 KB);
  - an ambiguous contract: the model added an entry `id` and used the key `exact_field_name`, while the frozen gate uses the 1-based `E<k>` and `field_name`.

The ruling `15_OWNER_RULING_D0_R2_SMOKE_REVIEW_2026-09-30.md` (sha D40C059E…) decides:
- W05 goes straight to the full run;
- the harness-caused parks are reset;
- NR-23 spec V3 = V2 + amendment A2 (output skeleton, `max_tokens` 49152 with fallback 32768, flagging of truncated outputs);
- the gate is per track, and `MISSING` is not invalid;
- futility stop at 3/4/2 invalid outputs;
- throughput rules (per-track chunks, slot sharing, no idle).

Lesson: my wording in prompt 14 ("an arm 0/2 → stop") was ambiguous. Specify the gate scope (per track) and the difference between finished-invalid and missing.

**D0 close-out review, D0-R3 (10/1).** Codex reported C1 complete: W05 KILL (headroom), NR-23 INSTRUMENT_FAILURE. The co-advisor verified on disk.

- **W05 KILL is robust.**
  - On 9 items with rubric conflicts, every arm and O scored 0.
  - On the other 11, B2 = M-lite = 10/11, so the maximum possible gain was +5 pp. KILL is final.
- **NR-23's INSTRUMENT_FAILURE was misapplied.** Ablation R21 got `finish_reason` "error" with null content twice, and R22 got an undecodable HTTP body. These are provider errors, not outputs.
- **A real defect also surfaced: gate vocabulary.**
  - `field_group` accepts credit-side support only from labels such as "credit account".
  - No document prints such a label, yet my A2 said to use the printed label.
  - So M-lite was 100% emptied (credit unsupported in 27/27 entries).
- **The gate code is stricter than the spec:** it empties the whole submission where the spec withholds only the posting.

Ruling `16_OWNER_RULING_D0_R3_CLOSEOUT_REVIEW_2026-10-01.md` (sha 34AAA995…) decides:
- spec V4, with A3: typed `field_name` (Amount, Debit Account, Credit Account, Posting Date, Tax, Allocation, Adjustment), a validator rule, and gate V4 that withholds at posting level;
- a PROVIDER_ERROR class;
- a final attempt with no A4.

Lessons:
- When amending a contract, check the grader/gate vocabulary against the corpus, not only the key names.
- Rulings must define provider errors as non-outputs.
- Run an oracle witness check of gold against evidence before any arm runs (W05 had 45% defective items).

**Why it matters / how to apply:** Codex reports "malformed" failures as if they were results. On any executor LLM-arm run, check the valid-output rate and the raw outputs before trusting an arm's score. Related: [[thesis-p1s-zero-budget-2026-09-28]], [[openrouter-free-quota-facts]].

**D0 final (2/10 18:22): NR-23 KILL (Rule 1); D0 CLOSED.** B2 3/20 strict, gated M-lite 0/20; ref errors 389 vs 500. Co-advisor re-scored independently with the pinned scorer (script in `ADVISOR_HANDOFF_2026-10-02/diagnostics/`) and reproduced it exactly.
- Mechanism: the gate withheld 284/291 positive postings, because Debit and Credit Account support spans do not exist (accounts are inferred, not printed).
- The pre-gate output also fails Rule 1 (551 ref errors). B2 abstained on 7/20 large positives.
- All 3 salvage D0 tracks are dead. Recommendation: close the salvage cycle, no new D0 (file `03` of the 10/02 handoff); awaiting Sol and the owners.
- Lesson: gate/abstention methods need a pre-registered pass-through check at smoke (100% withholding was visible at Q6 smoke).

**Re-check 10/03 (owner asked again, citing the new $4 OpenRouter limit):** nothing new on disk. None of the 3 verdicts is quota- or model-strength-bound:
- W05 has no headroom on its clean items;
- NR-23's gate is mismatched by structure;
- W02 has no substrate.

The $4 does not justify reopening. The only optional use: a frontier headroom probe on FinBalance, and only if the owners extend past 10/10.

**SALVAGE-2 (10/03).** Prompt `ADVISOR_HANDOFF_2026-09-29/21_PROMPT_SALVAGE2_HEADROOM_SCREEN_2026-10-03.md` (sha 4D1E0F5D…1739). Output root `SALVAGE2_SCREEN_2026-10-03`. Tracks: NR-02 (primary; Finch + MBABench only) and NR-20 (secondary; WorkSurface-Bench, to download).
- **Tier 0** (readiness, 0 calls) ≤ 10/04 18:00.
- **Tier 1** (headroom witness) ≤ 10/06 12:00. Arms: O, K, B2, plus an optional paid frontier B2-F capped at $1.50 per track and $3.50 total. Rule: H = S(O) − max(S(B2), S(K)) < 20 pp → KILL_NO_HEADROOM. FRONTIER_SOLVES is a label (cost-frontier claim), not a kill.
- **Tier 2** (M-lite) only after my "T2 GO"; verdict ≤ 10/09.

Constraints:
- SB2 is banned for this phase: P1 uses 18/20 Financial_Model projects, and the rest is the FinchGuard confirmation reserve.
- No Docker and no P1 access.
- No LibreOffice on the host.

Lesson: I retyped an abbreviated hash wrong while drafting. Always paste full hashes and machine-verify every hash in a prompt before handing it over.

**REOPEN-2 (10/04, supersedes SALVAGE-2/file 21, which never ran).** File `23_PROMPT_REOPEN2_FINCHAUDIT_PLUS_X_2026-10-04.md` (sha 6C1294CB…0ADB), root `REOPEN2_SCREEN_2026-10-04`, coordinator Luna max + 5 subagents (SA-VA verifier and SA-RT red team at max).
- Tracks: **A = NR-02**, adding a pass@5 / maj@5 diagnostic and a "K fails" eligibility filter. **F = Finch-native verified editing**: 97 single-xlsx calc/model/valid workflows; a deterministic region scorer with a scorer-validity check; reference-free defect classes (RFD) measured on the released GPT-5.1 Pro / Sonnet 4.5 / Opus 4.5 outputs. **C** = at most 4 benchmark-first cards, 0 calls. NR-20 dropped.
- Deadlines: T0 10/05 18:00; T1 10/07 18:00; professor one-pagers 10/08 12:00; T2 after my "T2 GO" by 10/10 12:00.
- Rationale in file 24 (sha 0B288367…5B9E).

**10/04 ~01:15, after Sol's review: two equal paths.** Prompts amended before any paste.
- **REOPEN-2 V2** (file 23, sha 0D05A97C…5F8B): Tracks A and F only.
  - Mechanism-specific headroom gate `H_M` (A: `H_sel` = pass@5 − max(B2, K); F: `H_det` = (1 − S) × RFD_recall, valid only with ≤ 15% false alarms and act ≥ 2 net fixed cases). Bands: ≥ 10 pp CONFIRMED; 5–10 pp BORDERLINE; < 5 pp KILL.
  - T2 bands: G ≥ +10 PASS; 5–10 BORDERLINE (the owners decide); < 5 KILL.
  - F's T2 X must be algorithmic (localize → repair state → N candidates → verifier select).
  - Quota 500/day; paid USD 2.00.
- **Track R, standalone** (file 25, sha 0D595BC8…7369): a third thread, root `TRACK_R_STANDALONE_2026-10-04`.
  - Sol's Revised Ideal Thesis Bar: R-M1–R-M11, including the professor's six items.
  - At most 8 cards; at most 2 go to D0. `O_M` oracle-component headroom; 350 req/day; USD 1.50.
  - Exit: `TRACK_R_EMPTY` if nothing is D0-ready by 10/07 12:00. D0 verdict by 10/13. Decision planned for 10/14 (owners to confirm).
- **Substrates verified (abstracts):** BankerToolBench, CFAgentBench (only 40–54 executable oracle tasks), BigFinanceBench (CC BY, 928 items, best 58.8%, strongest on paper), FrontierFinance, Business Bench (revision track only 20 unscored tasks), FinFIRST.
- Note file 26 (sha C69FF607…45CC5).
- Update zip `ADVISOR_HANDOFF_2026-10-04B.zip` (sha 78895895…D1B1).
- **Lesson:** Python `write_text` on Windows writes CRLF. Write bytes instead.

**10/04 ~14:00 — Tier-0 results and my rulings.**
- **REOPEN-2 Tier 0:**
  - F: n=52; frontier strict 0/52, 0/52, 1/52; hand-check 12/15 true failures. NOT_READY only because RFD false alarm on references is 16/52, driven by classes (vi) and (i), which were my F-T0.4 design error. The FinchAudit class (ii) had 0 hits.
  - A: only ID131 (4 capped); MBABench rights unresolved.
  - Ruling file 28 (sha AD16AB9B…4E3E):
    - A becomes Finch-only, with a final count screen by 10/05 18:00;
    - F gets a one-shot detector V2/V2b (delta-to-source for (i′), dependency-aware (vi′)) and an SA-VA re-implementation;
    - a graded region-accuracy metric is descriptive only, plus the label HEADROOM_GRADED_ONLY;
    - F runs before A.
- **Track R:** R-1 and R-5 closed (data facts). File 29 (sha 3B34B463…2AC0) is the owner's `R EXTEND R-6` as V2: O_M becomes pass@N, a numeric final-answer scorer, and gates G-O/N/T/W/V by 10/06 18:00, else EMPTY at once.
- **Lead track = F:** frontier-resistant, CC BY data; binding risk is the floor effect on `act`.

**10/04 15:13 — TRACK_R_EMPTY (G-N 32 < 40).**
- Root cause: my ruling 29 allowed a default tolerance without defining it, and SA-RT rejected it.
- My aggregate rerun gives 60 permissive candidates without the tolerance condition.
- File 30 (sha B40E8A5B…2958) is the ONLY reopen. It suspends EMPTY, puts G-T first (SearXNG trackr container + a shared cache across arms) by 10/05 18:00, then G-N with a fully specified TOL-1 and semantic adjudication (≥40) by 10/06 12:00, then G-V by 10/06 18:00. Track R yields to REOPEN-2 on usage limits.
- Lesson: every default I permit in a ruling must be fully specified.
- **10/04 16:48 Track R EMPTY FINAL (G-T).** Luna read "never touch Docker Desktop" as "no Docker at all", so the SearXNG `trackr=1` container path that ruling 30 permits was never tried. The OpenRouter search tool needs a model call.
- I offered the owners a re-execution of ruling 30 as written (a clarification only, odds ~10–20%), lowest priority.
- Lesson: on Windows, say "Docker engine via the docker CLI for your own labelled containers = allowed; the Docker Desktop app/service lifecycle = forbidden".
- **10/04 18:07 Track R EMPTY FINAL on the merits.** I accept it.
  - The first SearXNG smoke used DDG only and passed 3/5 (one query 0 results, one fetch 403).
  - The default profile passed but uses Google CSE, whose terms are unresolved.
  - So no free search tool is both reliable and terms-clean.
  - Lesson: any live-web substrate needs a licensed search API budget.
- The standalone path is now empty. The 10/14 decision rests on P1 (verdict 10/08) + REOPEN-2 F (Tier 1 by 10/07–08).
- F is effectively standalone, since the FinchAudit class contributed 0 hits.
- Asked the owners to pre-commit the fallback if F dies.
- **10/04 ~19:00 — owners chose Q1(b): a new fast search, FinchAudit at the centre + an LLM/agent X.**
  - I wrote prompt 32 FX-SCOUT (sha 45C1135E…9A1B), root `FX_SCOUT_2026-10-05`.
  - Format: one wave, ≤6 cards, zero-call gates Z1 count after caps → Z2 scorer (defaults fully specified) → Z3 headroom witness and signal FA ≤15% → Z4 FinchAudit role COMPONENT/MEASUREMENT_LAYER (ranking only) → Z5 SA-RT → Z6 SA-VA re-implementation.
  - Deadlines: H_READY by 10/06 20:00 else FX_EMPTY; H by 10/08; one-pager 10/09 12:00; D0 after M GO by 10/13.
  - Out of scope: F's mechanism, A, FinchGuard, Track R cards and old closed families. No live web, no SSB2, no P1 outputs. 350 free/day, $1.50 paid.
- **10/04 ~20:00 — Sol's FinchAudit+X note.**
  - Sol's main points: X is the main contribution; FinchAudit is the measurement foundation (Part I 25–35%, Part II 65–75%); one load-bearing X; a humiliating baseline; "necessary" only if the bridge shows it; stop market-shopping after a D0 survivor; ranks X-A as the strongest CS.
  - Sol's note was stale on facts: A was already closed by count (diversity); F's FinchAudit class had 0 hits and V2b recall is 11%.
  - Adopted as amendment 33 FX-A1 (sha 8C4E5FFF…E4EB), read right after prompt 32 (not yet pasted at 20:00): A1 one-X rule, A2 humiliating baseline in H_M, A3 one slot for X-A's mechanism on a non-Finch substrate (≥40 items from ≥10 lineages), A4 FinchAudit wording, A5 one-pager shape, A6 ranking.
  - For the REOPEN-2 F T2 GO: add generic self-review at the same turns and a raw error-dump baseline.
- **10/04 ~20:30 — FX-1 from Luna: FX_EMPTY at 19:34 (0 cards; 1 USABLE).**
  - Premature: the exit deadline is 10/06 20:00; the scouts pre-applied the Z gates; NC licences were wrongly blocked.
  - The owner asked me to finish with Sonnet subagents while I stay advisor. File 34 (FX-R1) suspends FX_EMPTY; Luna's FX thread stops; writes go to `FX_SCOUT_2026-10-05\CW\`.
  - Stage 1 launched in the background: SA-S1 (licence re-audit, download, post-cap counts) and SA-S2 (≤6 one-X cards).
  - Next: Stage 2 = separate SA-RT (Z5) + SA-VA (Z1–Z4 re-implementation); then H for the top 2; P; M only after my M GO.
- **10/05 early: FX closed (file 35). FX_EMPTY FINAL.**
  - Claude subagents wrote 6 cards. 4 were killed at Z5 and FX-1 was BLOCKED (WTM licence). FX-6b (metamorphic selection on Spreadsheet-RL Domain-Spreadsheet) was KILLED: recall on wrong-column/wrong-condition 2.8%; Z2 had six unspecified defaults; X-M3 unmet; FinchAudit is MEASUREMENT_LAYER with 0 verdict changes.
  - By-products:
    - Domain-Spreadsheet (CC BY-SA 4.0, 1,120 finance tasks, 0 hash overlap with P1) serves as the RQ5 generalization substrate;
    - FinchAudit has a coverage gap: an empty `<v/>` is labelled UNRESOLVED, and STRICT_ABSENT_VALUE never fired.
  - The topic now rests on P1 (verdict 10/08) and F Tier 1. I build the 10/10 table.

**10/05 morning: REOPEN-2 closed EMPTY (ruling 36, sha 746045D9…DE9B5).**
- F Tier 1 hit INSTRUMENT_FAILURE: B2 43/49 and RFDo 42/49, both below 90%. It cannot be cured: retrying the 3 parked cases gives at most 88.5%.
- The mechanism is inert:
  - V2b fired on only 5 of 43 B2 outputs, and those 5 gave 0 fixes (act = 0);
  - graded accuracy fell 2.2 pp;
  - strict exactness is the binding barrier: region accuracy of 97–99.9% still fails strictly.
- Measurement-chapter by-product: region accuracy 60.8% against strict 1/49.
- The topic now rests on P1 alone (verdict about 10/08). If P1 fails, no candidate is ready for 10/10, and the owners must decide.
- File 34's sha is EB1DAD99…416A.
