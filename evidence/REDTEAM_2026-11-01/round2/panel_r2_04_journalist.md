# Panel R2-04 (technology journalist): review of proposal v1

Labels: VERIFIED (fetched or read today), REPORTED (secondary), INFERENCE (mine). Web calls: 22 (16 before the pause).

## 1. Score of v1: 6.0/10 (round 1: 4.0 for the plan, 7.0 for my best upgrade; delta +2.0)
v1 adopted the spine I asked for: fix/break first, an owned resource, a CPA panel, risk framing. Still missing: a number, a specimen, a demo from real logs, a dissemination plan, and a title or contribution sentence a headline editor could use. On paper a plan tops out near 6; executed well, 7.5; 9 needs a Big4 or regulator citation.

## 2. What is still wrong (ranked)
1. **FATAL (public trust): AI roles are understated.** Report 13 says the plan was "drafted by AI assistants (Claude writes, GPT Sol reviews, Codex Luna executes)"; report 19 says AI "supports drafting, simulation coding and source checking" and design decisions are the team's (VERIFIED locally; found by R2-12). If a reporter or committee compares them, the story becomes the students, not the finding.
2. **MAJOR: the headline is a slogan plus a mechanism claim.** "Do No Harm ... How Evidence Independence Decides" promises what RQ2 cannot deliver (secondary; MDE80 about 0.24) and presupposes harm. If reviewers' edits are mostly ignored ("revision inertia", Tanveer 2609.04270, VERIFIED by R1-02), "do no harm" reads as "do nothing".
3. **MAJOR: no plain headline numbers are pre-registered, and the most robust is buried.** RQ1's reported quantity is an identified upper bound; nobody can print that. Register fixed and broken counts per reviewer plus the share of errors every reviewer missed. That share survives G2 = NO-GO: lead with the pair, not the fallback sentence.
4. **MAJOR: no dissemination plan; the story decays.** FAB is five weeks old with public trajectories; the first credible number wins. First-time arXiv submitters now need a personal endorsement from an established author in the field (VERIFIED, 21 Jan 2026 policy): book the professor now.
5. **MINOR:** the locale factor is invisible to readers (only "validated by N Vietnamese CPAs" reads); RQ5/ASK dilutes; "certified" and "guarantee" invite scepticism.

## 3. Path to 9/10 and 10/10
**To 9:**
- Headline pair (counts, CIs) on human-validated labels, pre-registered. FEASIBLE; $0; judge-only preview 11/16 (internal), validated DEV+PILOT mid-Dec. Risk: a boring number.
- 3-5 specimens with source quotes (a break, an all-model miss, a blocked fake quote) and the KPI card (6.2). FEASIBLE; $0; about 11/13 and Dec.
- Demo from real logs (d). FEASIBLE after B1; $0; 1-2 builder-weeks; Dec.
- Plain disclosure before the midterm (e). FEASIBLE; $0.
- One named practitioner on record via the V4 panel. STRETCH; $0; Dec-Jan.
- Public one-command scorer, HF card, 5+ reviewer rows on L4. STRETCH; $30-80; Jan-Feb. Fallback (FEASIBLE): release T0 labels and replay CSVs in Dec.
- Third-party rerun of the headline. STRETCH; $0-50; Mar-Apr.
- IAASB comment letter with the KPI card (audit-evidence consultation reportedly open to 15 Dec 2026; check iaasb.org). STRETCH; needs validated numbers by about 12/08.

**To 10:** a Big4 methodology team, FRC, IAASB or VACPA cites or pilots the card, or trade press runs it. OUT OF REACH to plan; STRETCH to try (<10%, INFERENCE).

## 4. The ceiling
Higher than v1: an **AI-reviewer scorecard**, an open, regulator-legible measurement standard: KPI definitions and a pre-registered protocol; 11 reviewers on FAB with CPA-validated labels; the exact-gold environment (MIT generator, hidden world) with a one-command scorer and a 5-8 reviewer board including EIR, checker-only and cross-family reviewers; the deterministic checker as reference gate; a two-page brief mapping the KPIs to FRC's "appropriate confidence" language. All of it exists inside D4 and fits $300-700. Ceiling about 8.5-9; outside adoption is the missing point.

## 5. Highest-leverage addition; most important cut
**Add:** the two-page AI-reviewer KPI card with three specimens, pre-registered and shipped with the first number. Cheap, survives G2 = NO-GO, fills a documented regulatory gap.
**Cut:** "how evidence independence decides" and "risk-coverage guarantee" from the title, abstract opening and contribution sentence; keep them as secondary results.

## 6. Persona deliverable
### 6.1 Does "Do No Harm" work? Half.
As a tagline, yes: risk, not technique. As a title, no: an oath carries no number, presupposes the finding and is not distinctive (one search found no arXiv title with the phrase; INFERENCE).
1. **Fix or Break? Counting What AI Reviewers Do to Correct Audit Work.**
2. **Second Opinions: How Often an AI Reviewer Repairs, Breaks or Misses Errors in AI-Prepared Audit Workpapers.**
3. **Do No Harm, Measured: Correction and Corruption Rates of AI Review on Audit Workpapers.**

Recommend 1; tagline "Do no harm, measured"; mechanism in abstract sentence two. Vietnamese hook: "AI soát xét AI: sửa đúng bao nhiêu, làm hỏng bao nhiêu?"

### 6.2 One figure, one table, one 60-second demo
**Figure, "the review ledger".** Diverging bars, one row per reviewer (luna B1-NEW and 10 published models by replay; later EIR, checker-only, cross-family). Right: failing criteria fixed; left: correct criteria broken. Print k of n (denominators differ about 7x: roughly 34 vs 227; INFERENCE, R1-08), binder-clustered CIs, replay coverage. Grey strip: missed by every reviewer. Template: "On a synthetic audit benchmark, 11 AI reviewers fixed F of N errors and broke B of M correct entries; K escaped all of them."
*Data:* E1b replay, human-validated labels, a human audit of both-miss items (v1 RQ1). *Exists:* judge-only preview 11/16 (internal); validated DEV+PILOT rows mid-Dec; EIR rows Jan-Feb; FINAL rows Mar-Apr.

**Table, "AI-review KPI card".** Rows: fix rate, break rate, net cells, shared-miss share, share flagged to a human instead of changed, cost per workpaper. Columns: one-line plain definition; luna B1-NEW; best published; EIR (n, CI). *Data:* the figure's CSVs plus E2 costs. *Exists:* definitions lockable now in PREREG-L; values on the figure's dates.

**Demo, 60 seconds, "synthetic" on screen.** 0-10 two AIs, one workpaper. 10-22 the break: a reviewer overwrites a correct cell; the quote shows it was right. 22-40 the gate: block card, highlighted quote, checker ticks; one block refused (quote not found), one escalated. 40-52 the ledger animates with real numbers. 52-60 "Score your own reviewer" (repo, KPI card). *Data:* the break from T0 (E2 plus G2 labels, about 11/13); gate frames need B1 logs (Dec, only if G2 is not NO-GO; else show an all-model-miss specimen); the midterm gets a labelled animatic.

### 6.3 Dissemination (reach is INFERENCE; comparator VERIFIED: FAB's own HF dataset card shows 5,170 downloads last month, 3 likes)
- **arXiv, December preprint #1.** DO. 200-800 abstract views, 50-250 PDF downloads in three months. Needs endorser and AI-use statement.
- **LinkedIn post (both students plus professor) and one X thread.** DO once, after arXiv: figure plus three specimens. LinkedIn 2-8k impressions, X 1-5k. The value is 5-10 practitioner forwards; tag Modus Labs.
- **Hugging Face card (T0 labels, replay CSVs; L4 later).** DO-LITE. 50-500 downloads a month, 0-5 likes: credibility, not reach.
- **University news office.** DO. 1-5k readers; free; admissions readers see it.
- **VACPA or faculty newsletters.** DO if practitioner-framed (KPI card); 500-3,000; formats unverified.
- **VnExpress, Tuoi Tre, Thanh Nien, Genk.** WAIT. The local frame is venue acceptance and counts (e.g. a valedictorian with 11 international AI papers; REPORTED). A preprint is no story; an acceptance plus a CPA quote is. Pitch success 10-20%.
- **Industry blog.** DO one, "How to measure your AI reviewer: five numbers", emailed to ten named people; readers (200-1,500) are not the point.
- **Vanity:** Product Hunt, wire releases, paid promotion, mass newsletter pitches, an ASK "launch", naming a Big4 product in a headline.

Email Modus Labs first: their post says agents "stopped looking too early and trusted the wrong evidence"; your numbers quantify it. Ask about a leaderboard row (no submission process is described; VERIFIED).

### 6.4 What makes a Big4 or regulator person forward it
A regulator-shaped gap, filled in pasteable form. FRC's June 2025 review found no formal monitoring of AI tools' audit-quality impact; KPMG UK's head of audit quality called it "a subjective matter" (VERIFIED; that review excluded generative AI). FRC's 30 March 2026 guidance offers a framework for "appropriate confidence in the quality of AI tool outputs", illustrates two uses (board-minute summaries, contract review), neither AI reviewing AI-prepared workpapers, and calls itself a foundation for future work (VERIFIED). They forward: (1) an objective KPI where the market says "subjective"; (2) a one-page recipe a methodology team can run on its own tool; (3) a specimen resembling their own findings; (4) a neutral, pre-registered source that reports negatives and says "synthetic" in sentence one; (5) named CPA validation; (6) no vendor named, no "first", "novel" or "guarantee". Route: professor, then named FRC, IAASB and Big4 audit-quality contacts. Reply below 10% (INFERENCE); one methodology lead forwarding is the realistic win. Vietnam: R2-17 found no AI-in-audit instrument, so a MoF or VACPA forward is unlikely.

## (d) Demo (VERIFY + ASK shell)
VERIFY is the story; ASK is decoration. Diagram 22c's title ("Private Enterprise Financial Intelligence") implies a product the thesis disclaims; its honesty (ACCEPT_SCOPED, "known blind spot") is its best asset. Ruling 33's shell (ask, verify, review) prints "mock", hashes W0 and refuses to approve ESCALATE: right behaviour, but no visual front end (both VERIFIED). Convincing means:
- open with a break, then the gate;
- show refusals (quote not found, ESCALATE) and one "no difference found" case labelled as the shared blind spot;
- every on-screen number clickable to a real block and equal to the paper's table;
- four cases picked by a published rule: baseline also catches; EIR fails; ESCALATE; false assurance (R2-17's addition);
- banner: synthetic, prototype, N tasks; no bring-your-own-workbook;
- ASK becomes an "explain this change" panel inside VERIFY, or is evaluated (RQ5).

Real logs must show: locator, before/after, blind verdict, highlighted quote with checker result, W0 hash, change log, escalation reason and timestamped human decision, cost per task. Earliest: after B1 (about Dec).

## (e) The AI-assisted way of working
Disclose it as a methodology, keep it out of the headline, and call it a contribution only if measured. "AI ran the research" is no longer news (Agents4Science 2025 required AI first authors; about 48 papers accepted; REPORTED); only concealment would make news. The theme helps: the thesis is about trusting AI only after independent checks; the students are that check. Present:
1. a one-page roles-and-controls matrix (activity, AI role, human control, evidence) plus R2-12's AI-use declaration, claiming only what the ledger proves;
2. plain first-page disclosure, matching ARR checklist E1 (VERIFIED by R2-12);
3. humans visibly own grading, adjudication, gate decisions, interpretation; each student reruns a metric live;
4. AI red-team panels called "adversarial review", never peer review or external validation (shared vendor families, R2-17).

A short appendix or blog is worth it if measured: 15 resumes, seven STOP questions in three days, a check that failed twice before passing (VERIFIED: CHECKPOINT, HEARTBEAT). Local-press angle, after results: "did not write the code, verified the AI independently".

## 7. Sources
VERIFIED: https://www.frc.org.uk/news-and-events/news/2026/03/innovative-new-guidance-supports-audit-firm-adoption-of-emerging-ai-technologies/ ; https://accountancyage.com/2025/06/27/big-accountancy-firms-fail-to-monitor-ais-impact-on-audit-quality-says-frc/ ; https://lsvp.com/stories/introducing-financial-audit-bench/ ; https://huggingface.co/datasets/modusaudit/FinancialAuditBench ; https://blog.arxiv.org/2026/01/21/attention-authors-updated-endorsement-policy/ ; local ruling 33, diagram 22c, CHECKPOINT.json, HEARTBEAT.log.
REPORTED: https://agents4science.stanford.edu ; https://www.theaccountant-online.com/news/iaasb-opens-new-engagement-options-on-audit-proposals/ ; https://vnexpress.net/thu-khoa-kinh-te-quoc-dan-co-11-cong-bo-quoc-te-ve-ai-5114527.html ; https://arxiv.org/pdf/2609.04270 ; panels R1-02, R1-08, R2-12 (ARR https://aclrollingreview.org/responsibleNLPresearch/), R2-17.
