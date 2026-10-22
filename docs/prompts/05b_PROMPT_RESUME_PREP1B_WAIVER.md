# RESUME PREP-1b: owner waiver (paste into the same Sol thread, or prepend in a new thread)

> **Written by:** Claude (plan owner), 2026-10-09. Precedent: PREP-1 ran with the same waiver (`PREP1/SESSION_RECEIPTS.json`: "Waive only AGENTS neutral-V2 contract check").

---

**OWNER WAIVER FOR PREP-1b (applies to this phase only):**

1. **Step 0 check 1 (memory):** keep it. Persistent memory is OFF. Confirm again that no `memory_summary` is present.
2. **Step 0 check 2 ("auto-loaded AGENTS.md is the neutral V2 version"):** **waived for PREP-1b only.**
   - **Reason:** the workspace-root `D:\GRADUATION_THESIS\AGENTS.md` belongs to another project. Its multi-account/key-rotation directive is not authority for D4.
   - **Rule:** ignore that file entirely. Do not apply any part of it: no key rotation, no provider calls, no `.env` access.
   - The governing rules are: `05_PROMPT_SOL_PREP1B_ADDENDUM.md` §1, the executor contract (all other clauses), and the repo skills.
3. **Record the waiver** in `PREP1B\00_PREP1B_REPORT.md` and in your session receipts, worded as "Waive only AGENTS neutral-V2 contract check (owner, PREP-1b)".
4. **Everything else is unchanged:** $0, no API, no Docker, no outcomes, no W0, write only to `PREP1B\` and `_handoff\`.

Now restart PREP-1b from Step 0 and execute `05_PROMPT_SOL_PREP1B_ADDENDUM.md` in full.
