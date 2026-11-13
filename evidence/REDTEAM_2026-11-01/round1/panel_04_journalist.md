# Panel 04 (Tech journalist) report

## 1. Verdict
Nothing here is newsworthy today. There are no measured results, and the method is a careful pipeline on someone else's benchmark with a mock-tested core. It could become a story if you produce one hard, surprising number about AI reviewers damaging correct audit work, ideally with a repair mechanism that provably does not. The students' worry is half right. The public will not see ownership in "we ran a model on a benchmark." They will see it in "we measured X and found Y, and here is a thing you can try."

## 2. Newsworthiness, ranked
1. **Corruption rate of AI reviewers (KR), measured on real audit-style workpapers.** INFERENCE: this is the only potential headline. The FAB paper reports only net gains and says some workpapers scored lower after review. It gives no counts of cells fixed versus broken (the draft's own VERIFIED claim, from the local read). Nobody has quantified "reviewers break correct work" in audit. Related coverage exists: Microsoft DELEGATE-52 on LLMs silently corrupting documents, including accounting (REPORTED, via VentureBeat per search summary). So the angle is already warm, and you need audit-specific numbers to be a new story.
2. **A guarantee that repairs do not corrupt (L2).** Interesting to researchers and risk people. Journalists will not cover conformal bounds unless the headline is plain ("only 1 in 20 repairs wrong, guaranteed").
3. **Own environment with free exact gold (L4).** A releasable dataset gets citations, not press. Worth doing for credibility (it is "yours") but it is a researcher-facing story.
4. **On-prem small verifier (L5).** Strong industry hook: audit firms cannot send client data to external APIs (INFERENCE, plausible; not verified). Weak if it only matches the big model. Compelling only if it is within a few points at about 1/50 of the cost, running on a laptop.
5. **EIR itself, the Vietnamese angle, "framework":** not news. Jargon.

Context: Big Four rollouts are real and noisy. EY announced agentic AI in assurance on 2026-04-07, with agents that raise review notes (REPORTED, trade press; the 130k auditors figure is not from EY's own release). Deloitte announced agents in June 2026 (REPORTED, Bloomberg Law). Agents that raise review notes are exactly the thing your KR number would test. That is the news hook.

## Headlines and pitches
**(a) Current D4 (EIR on FAB)**
- "A second AI redoes the audit blind, and refuses to overrule the first without proof"
- "Student team tests whether AI auditors can be trusted to correct each other"
- "Evidence or it does not change: a protocol for AI audit review"
Pitch (about 100 words): Auditors now use AI agents to prepare and review workpapers, but nobody knows how often the reviewer fixes a mistake versus breaks a correct number. Two Vietnamese students built a pipeline in which a second model recomputes the workpaper from source files without seeing the first, and a deterministic checker confirms every quote and calculation before a change is allowed. Verdict, honestly: it is a pitch for a method with no result. Spike only after G1/G2 numbers exist. Today it would be an "ongoing project" blurb.

**(b) L1+L2**
- "AI reviewers break correct audit work. Here is how often."
- "The reviewer problem: 11 AI models checked, X% of right answers corrupted"
- "Certified repairs: an AI auditor that is statistically barred from making things worse"
Pitch: Take every published review run (230 trajectories, 10 models) and count, cell by cell, what was fixed and what was broken. Headline: the fix-to-break ratio of AI review, and the share of errors every model misses together. Then add a gate that edits only when the risk of corrupting a correct cell is bounded at, say, 5%. Strongest candidate. Caveat: the replay measures what the published trajectories allow, so fidelity must be stated up front.

**(c) L4+L5**
- "A free audit-AI test bench with answers built in, and a small model that runs inside the firm"
- "Teaching a laptop-sized model to double-check audit workpapers"
- "No client data leaves the building: open-source AI checks AI-prepared audit files"
Pitch: Reuse the benchmark's synthetic-binder generator, which already holds the true ledger, to produce hundreds of auto-graded audit tasks with injected errors, then train a 4-8B open model to adjudicate. Industry reader value: confidentiality. Risks: synthetic realism, and an easy "so what" if the small model is merely adequate. The dataset release is solid. The model is a bonus.

**(d) Vietnamese angle**
- "Vietnamese accounting standards meet AI: first test of whether audit checkers survive VND, VAS and Vietnamese-language files"
- "Sinh viên Việt Nam đo lỗi 'sửa thành sai' của AI kiểm toán"
- "Bilingual statements of listed Vietnamese firms as a natural test for AI consistency checks"
Pitch: Vietnamese listed companies publish audited statements in both Vietnamese and English, so a real parallel corpus exists for cross-lingual numeric consistency (draft claim V2; INFERENCE, not verified). Local press loves "Vietnamese students, global first." International press does not care about the language. It only matters if the cross-lingual drop in verifier accuracy is large and surprising. Treat it as a secondary story for the local outlet, not the core.

## 3. Upgrades that raise public and industry appeal
1. **One number, up front: "fix/break ratio of AI review" (L1).** Cost about $0 beyond T0 data, 2-3 weeks. Present it as a single chart (fixed vs broken per model). This is the figure that would make auditors and CFOs care.
2. **A named, plain failure case.** Pick 3 real examples of a correct cell the reviewer overwrote, with the source quote. Cost: days. Readers remember anecdotes, not rates.
3. **Live demo, 60 seconds:** drop in a workbook, the tool flags "3 repairs allowed, 5 blocked, here is why," with a visible evidence quote. Cost: 1-2 weeks of builder time (UI shell). Use synthetic data only and label it.
4. **Release L4 as an open dataset plus a leaderboard row.** Cost: weeks. This gives "ours" and citation potential.
5. **Real-auditor quote.** One Vietnamese Big4 or mid-tier auditor saying "this error pattern is what we see" (V4). Cost: a few emails, 1 week. Higher credibility than any metric.
6. **Frame by risk, not technique.** "Do no harm" is a story. "Evidence-first independent reperformance" is not.

I would be skeptical of: any "x% improvement" over the official review where the grader is an unvalidated LLM judge; a conformal guarantee from n=22 tasks; the claim that the on-prem verifier is "as good" without matched cost and latency; "first" claims (VP-CONTROL, AuditFlow, N-version, and cascade papers already exist). What would convince me: human-validated grading (G1 agreement), CR and KR with confidence intervals on sealed FINAL data, a negative result honestly reported, and an independent replication by a third person.

## 4. Cut or stop claiming
- Stop saying "framework" or "novel" for EIR before G2. The headroom may be zero.
- Do not market GRPO/RLVR or "teacher-student" as a headline. It is a technique, and the legal question (provider terms on training from outputs) is unresolved (INFERENCE; check terms).
- Drop V3 (Vietnamese student model) unless the on-prem story is real.
- Do not claim real auditing relevance from synthetic binders without saying "synthetic" in the first sentence.
- Do not put "fine-tuned model" in the midterm. T0 is the content.

## 5. Answers to draft section 5
- **Q1 (owner's worry):** Half right. What an admissions reader would find unimpressive: using an API on an existing benchmark with the work described as engineering. What they find impressive: a measured, surprising, well-controlled result and a released artifact. Ownership comes from measurement (L1), an environment (L4), and judgment (human-validated grader), not from owning weights. Also: "the owner and partner do not code" must be framed as direction, specification and verification of AI-built tooling. That is a legitimate story, but it must come with independent tests and honest disclosure, which the project already has.
- **Q2:** Keep L1 first, L2 second, L4 in parallel. Cut L3 unless free. L5 later, or as the master's proposal.
- **Q3:** Midterm should show G1 grader noise, the replay fix/break counts if available, and the plan. Do not promise G2.
- **Q4:** Gimmick as VAS/VND translation; plausibly real only as V2 (real bilingual statements) or V4 (local expert validation). Pick one of those, not the whole angle.
- **Q5:** Not a midterm item. Worth a pre-proposal, with a legality check first.

## 6. Pattern in comparable attention (REPORTED, from search summaries; I did not open the papers)
Work that got attention had a single sentence-sized finding about a failure of AI, often with a scary number, on a familiar domain: Microsoft DELEGATE-52 (silent document corruption across 52 domains including accounting), OpenAI's SWE-Bench Pro audit (about 30% of tasks broken), the smart-contract audit studies (agents miss over half of vulnerabilities). Vietnamese student coverage tends to be "published in a top journal" rather than about the finding. Big4 announcements create demand for "can we trust it" evidence.

## Sources
- Draft: D4_UPGRADE_DRAFT_v0.md (scratchpad, read)
- Search on AI auditing work corruption: https://arxiv.org/pdf/2608.22808 ; https://xenospectrum.com/en/openai-swe-bench-pro-audit-broken-tasks/ ; https://dev.to/ohmygod/evmbench-deep-dive-can-ai-agents-actually-find-smart-contract-bugs-better-than-human-auditors-we-2g39
- Big Four: https://news.bloomberglaw.com/business-and-practice/deloitte-adopts-advanced-ai-to-power-corporate-audits-globally ; https://www.webpronews.com/ey-bets-big-on-ai-agents-for-audit-work-signaling-a-fundamental-shift-across-the-big-four/ ; https://abmagazine.accaglobal.com/global/articles/2026/aug/practice/audit-s-not-so-secret-agents.html
- Vietnam: https://vietnamnews.vn/society/1779307/hcm-city-students-research-on-llm-accuracy-published-in-top-tier-ai-journal.html

## 7. Overall final product verdict (added after scope update; read roadmap 31 P10 and partner roadmap 29 s6, VERIFIED on disk)
Plan on disk: 7 chapters (intro, background, EIR method, experimental design, results T0/G2/E3/E4, system/demo led by the partner, limitations); demo must show a baseline-also-catches case, an EIR-failure case and an ESCALATE case from real logs. Good journalistic instincts: it already promises a failure case.

**What the thesis looks like per outcome (INFERENCE)**
- **G1 BLOCKED (grader unreliable):** a grader-reliability study of FAB plus a system demo. Press value: small but real ("the benchmark's judge cannot be trusted"), if the human-agreement numbers are stark. Reads as a negative-methodology thesis.
- **G2 NO-GO (no headroom):** RQ1 (what 10 AI reviewers fix and break, validated grader) plus shared-error analysis plus system. This is, ironically, the best news product: it IS the fix/break headline. Reframe the thesis around it deliberately; do not present it as a consolation prize.
- **G3 NO-GO:** the above plus an honest "why the evidence-gated redo did not beat simple baselines". Publishable as a careful negative result; weak for admissions unless the writing is sharp.
- **E4 positive (EIR beats rival at same budget):** the strongest story, but n=22 FINAL tasks gives wide intervals; headline must be hedged. **E4 inconclusive:** most likely single outcome given power; reads as "promising, underpowered."
- Across all outcomes, the demo plus decision logs is the shared, always-available asset.

**Strongest claims:** (1) the first cell-level count of fixed versus broken work by AI reviewers on audit workpapers (if the replay is faithful); (2) preregistered, frozen, gated design with sealed FINAL, which is rare in student work and makes a negative result credible; (3) an independently tested open pipeline.
**Weakest claims:** (1) "EIR beats review" at n=22, one backbone (gpt-6-luna), one benchmark of 6 synthetic engagements; (2) anything resting on the LLM judge before G1 agreement; (3) real-world audit relevance (synthetic binders, no practicing-auditor validation, two student graders); (4) novelty versus AuditFlow, VP-CONTROL, N-version work; (5) a human-effort story that depends on AI-built code.

**Score from my lens (public/industry interest, newsworthiness; not rigor)**
- Current plan: **4/10.** Rigorous and honest, but has no hook, no released artifact, and its headline depends on an unknown G2.
- Best upgraded plan (L1 fix/break headline up front, L2 bounded-risk repair, L4 open auto-gold dataset, one named-auditor quote, 60-second demo, plain "do no harm" framing): **7/10.** Reaching 8 needs a surprising KR number on human-validated labels plus a Vietnamese practitioner endorsement; no plan gets 9 without a Big4 or regulator citing it.

**Added caveat:** the 2,000-word limit is respected only approximately; sections 1-6 above are unchanged.
