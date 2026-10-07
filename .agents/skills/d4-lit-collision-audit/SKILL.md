---
name: "d4-lit-collision-audit"
description: "Procedure for a targeted novelty/collision audit of a D4 method idea against prior work: query families, primary-source verification, the collision table schema, collision levels and the KILL-LEVEL rule. Use for literature collision or prior-work checks in the D4 thesis."
---

# D4 collision audit

## Procedure

1. Restate the **object to test** (given by the prompt) as numbered steps, plus its evaluation setup.
2. Run the query families the prompt lists across:
   - arXiv;
   - ACL Anthology;
   - OpenReview (ICLR/NeurIPS/ICML);
   - Semantic Scholar;
   - general web search.

   Log every query in `queries.csv` (query, engine, date, number of useful hits).
3. For each candidate work, **open the primary text** (abstract alone is not enough for SAME-OBJECT or SAME-METHOD). Extract what it actually does.
4. Classify the work:

   | Level | Meaning |
   |---|---|
   | SAME-OBJECT | Same artifact type + same pipeline goal + overlapping evaluation |
   | SAME-METHOD | Same mechanism, different artifact or domain |
   | PREMISE | Supports a premise (for example, anchoring exists) |
   | BASELINE-SOURCE | Provides a baseline or metric we reuse |

5. **KILL-LEVEL** = one work that covers **all** of the object's steps *and* its evaluation. If found, put it at the top of the report and stop widening the search. Verify it twice.
6. For each row, state which novelty statement it weakens, and how (does it remove the statement, or only narrow it?).

## Table schema (`collision_table.csv`)

work | date/venue | URL | what it does | steps covered | evaluation covered | level | label (V / V-pdf / U) | novelty statement weakened | note

## Anti-patterns

- Do not claim "no one has done X". Write "not found in N queries across engines E by date D".
- Do not rely on memory for citations. Every row needs a URL that was opened.
- Do not read the advisors' expected answers before finishing the search.
