# Independent solver: provenance

**Recorded by:** coordinator (Claude Opus 5.5), 2026-11-12, before any solvability audit run.

- **Author:** a fresh subagent (Sonnet 5.5, effort high) with no prior context from this spike.
- **Given only:** `build/spike/SOLVER_BRIEF.md` (at commit 1a8a9ac) and the 12 packs in `build/spike/solver_brief_examples/`. It was explicitly forbidden to open `src/`, `private/`, `spike_out/`, `_upstream/`, other `build/` files, other tests, `docs/`, `handoff_spike/`, git history, or any `.env`.
- **Self-reported files opened:** the brief, the 12 example packs, the two files it wrote, and its own CLI output in a scratch directory. It did not use git.
- **Tests:** only `tests/spike/test_solver_displayed.py` was run (29 passed).
- **The coordinator verified these sha256 values on disk before the commit:**
  - `src/d4s2/solver_displayed.py`: `dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86`
  - `tests/spike/test_solver_displayed.py`: `781f158dcfeef06ec403ec48bf1ce1190d9005e92014db00817301498d65294c`
- **Ambiguities the author resolved** (from its report; the audit applies `SOLVABILITY_RULES.md` unchanged regardless):
  1. For staffing invoice Totals it cites the sales-invoice row (identifiers only) as well as the revenue row.
  2. It treats the staffing "gross and net amount" as the Total when no other charge column is shown.
  3. Exact duplicate entries count once. Several shipments for one invoice with different quantities give AMBIGUOUS, not a sum.
- **Same-family disclosure:** every author is a Claude model. The solver writer is Claude Sonnet 5.5. The pack builder, which also wrote the brief and has read the Part B template code, is Claude Sonnet 5.5. The coordinator, Claude Opus 5.5, has also read the template code. The solver's independence therefore rests on what it was shown, not on a different model or human author. The 150-cell human audit packet is the non-AI check on this.
- **Brief content check (coordinator):** the brief holds the payload schema, the six task-text templates (they are part of every payload, so the formula wording in templates 2, 3, 5 and 6 is task text the solver will see anyway), the solver's output format (ANSWER / AMBIGUOUS / NO_FIT) and a description of the audit classes. The harness, not the solver, assigns SOLVED_MATCH / SOLVED_MISMATCH / AMBIGUOUS / UNMAPPED. The brief has no gold values, no example answers, no world or lineage field names, no template code, no selection rule, and no hint of which records are operands.
- **Freeze rule:** the solver is frozen from this commit. It is not edited after the audit has seen DEV results. A defect found later is reported, not fixed.
