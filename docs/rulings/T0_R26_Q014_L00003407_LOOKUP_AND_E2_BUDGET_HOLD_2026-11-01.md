# T0-R26: Answer to Q014. Keep looking up the one missing id; the E2 agent budget question goes to the owner (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 18:05, via the T0-R23 answer channel. **Answers:** `Q014_20261101T105442Z`. No change to PREREG `23`, prompt `25`, gates, caps, the ledger or `spend_ledger.py`.
> **State checked (17:58):** S = 3.16130604, F = 1.540554, H = 21.30750446. E2_AGENT hold 1.31638099. L00003407 RESERVED at 1.50: 102 of 103 ids priced at 0.1176599; 1 id (`gen-1793527966-niTlMOhyAAaFa7HWj7eC`) has returned HTTP 408 on lookup since 10:18Z.

## 1. L00003407: Option 1 with a bounded window

1. **Keep looking up that one id.** Look it up every 10 minutes until **2026-11-01T17:00Z** (about 6 hours from now). Lookups are GET only and cost nothing. This extends the T0-R23 §1.1 30-minute limit for this id only.
2. **If it is found, the provider is OpenAI and the model is `gpt-6-luna`:**
   - settle with `settle_agent` on all 103 receipts, as long as their sum is at most 1.50;
   - append a VALID end event to `SLOTS.jsonl`;
   - log it in `DECISIONS.jsonl`.

   **A wrong provider or model** → STOP `ROUTE_PIN_FAILED`.
3. **If it is still 408 or 404 at the deadline:** settle the whole row at the ceiling, following T0-R15 §2.3 (lookup treated as `NOT_FOUND` / missing id; ceiling 1.50), with a DEVIATIONS note. That is the registered conservative rule. The difference against the known sum (about $1.38) is recorded in `AUDIT\L00003407_HTTP_408.md` for the owner.
4. Earlier 408s were PRE-2 vote calls; this one is an agent-run lookup. Counting it as the "third 408 event" of T0-R15 §4.2 was correct, and so was asking.

## 2. S5 stays paused: the E2 agent budget is the owner's decision

1. **Measured cost.** The two finished slots cost $0.172 and at least $0.118. About $0.145 per slot means roughly **$10 for 69 slots**, before any second attempts.
2. **Registered hold.** PREREG `23` §7.2 registered the E2 agent hold at **$3.5**, about $0.05 per slot. That estimate was about 3× too low.
3. **What is left.** After the controller-collision ceiling (L00003103, $1.50 for a call that never happened), only about 7 to 9 more slots fit even if L00003407 settles at its actual cost.
4. **Why the executor cannot fix this.** Changing the hold, borrowing from other holds, lowering the number of slots, or raising the key limit are all §2 money and science items (T0-R23 §2.1, §2.4).
5. **Ruling: hold, owner decides.** S5 does not reserve another slot until a ruling on the E2 agent budget. EVAL (PRE-2) and the remaining registered work in other lanes continue.
6. **For the owner's decision**, R0 writes `HUMAN\OUT\E2_BUDGET_FACTS.md` with:
   - per-slot cost for each finished slot, with call counts;
   - the current S/F/H and key usage;
   - the hold and admission figures;
   - the L00003103 zero-call evidence.

   Facts only, no recommendation.
