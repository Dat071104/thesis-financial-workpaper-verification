# Panel R3-03: Vietnamese committee grade optimiser

Tags: V = read by me on the page or file; R = reported (search snippet or another panel); I = inference. Web: 9 calls (UIT regulation and UFM rubric read in full; HCMUS, HCMUT and hoatieu pages returned 404, 403 or empty, so those are R from search snippets).

## 1. Verdict on the lean candidate
Right: money only where it buys a claim; the cuts (P8, Layer-2 grid, paid GPU, paid legal) buy nothing a Vietnamese rubric scores. Wrong: it optimises the science and ignores what the committee grades directly.

**How the grade is built (V).**
- UIT Regulation 159/QĐ-ĐHCNTT (2024), Art. 12-13: each member, the advisor and the reviewer score 0-10 in 0.5 steps. Final = committee members x1, advisor x2, reviewer x2, e.g. (TV1+TV2+2·CBHD+2·CBPB)/6. The committee scores "cho từng SV" (each student) after a talk of at most 15 minutes plus Q&A. A score 2 or more points off the mean is discussed, else discarded. A reviewer score under 5 blocks the defence (Art. 10). Topics take 1-2 students, with responsibilities written in the proposal (Art. 5).
- UFM Marketing rubric (V, economics faculty): written score = mean(advisor, reviewer); a gap over 1.0 means dialogue, then a third grader. A thesis that breaks the format rules may be refused grading. Content cap 70 pages.
- Others (R): ULIS plain average; Banking Academy (3 committee + advisor)/4.
- (I) Advisor and reviewer set about two thirds of the grade. The reviewer is the unknown swing vote.

**Defects, ranked.**
1. MAJOR: no item for the defence (15 min, per-student Q&A) or packaging (title, abstract, format, language, plagiarism report).
2. MAJOR: K4 is committed at $40 key cap and about 65 student hours, yet its Vietnamese payoff depends on the reviewer's field and a student must explain CEI live. Gate it (spike 11/22, KC1 12/15).
3. MAJOR: objective wording. Rubrics ask whether "results meet the stated objectives" (UFM, V). An EIR NEGATIVE or INCONCLUSIVE reads as failure unless the objectives are measurement questions.
4. MINOR: K7 (mutation, N-version) is invisible to a generalist committee; K9 belongs inside K1; K11 is one future-work paragraph; K10 is pilot-only.

**Expected Vietnamese-scale grade (I).** Lean as written 8.5 (8.0-9.0). Lean plus K0 and K12 below: 8.8 (8.3-9.2). v2 if finished 8.8, but P(finish) is 40-50%, so E is about 8.2. R2 panels' "upgraded 8.25" is on an international rigour scale; R2-15 says Vietnamese committees grade 1-1.5 higher (R, not evidence), so I add only 0.5. Unknown: the students' university, its template, page cap, language, bonus clause.

## 2. Optimal plan at three caps
Added items: **K0** packaging ($0, 8 h: title echoing topic #4, abstract, objectives as measurement RQs, format); **K12** three mock defences plus a Q&A bank ($0, 20 h each).

| Cap | Do | Hours SV1 / SV2 / builder | Dates | E[grade] |
|---|---|---|---|---|
| $0 | K0, K12, K1, K2, K3 on the T0 key, K5-lite (40 questions, local BM25), K8-lite (static replay, no API), K6 via the professor's letter (1-2 volunteers, signed acknowledgement) | 280 / 290 / 5 wk | status 11/05, prereg 11/13, midterm 11/19, RQ4 run 12/16-22 | 8.3-8.7 |
| about $50 | add K5 full (60 questions, $10), judge-robust census and probes ($5-10), K4 spike ($10), expert thank-you vouchers ($20) | +10 / +10 / +3 wk | spike 11/22, KC1 12/15 | 8.6-9.0 |
| about $150 | add K4 full if KC1 passes ($40), B1 PILOT only if G2 is not NO-GO ($20), second expert ($30) | +40 / +25 / +6 wk | grid by 2/15 | 8.8-9.1 |

The last $100 buys about +0.15 (I): poor value.

## 3. Ranking (deliverable d). Delta-grade values are I; non-additive; trust the order, not the magnitudes
| Item | Delta grade | Student h | $ | Delta/100 h | Delta/$ |
|---|---|---|---|---|---|
| K0 packaging | +0.25 | 8 | 0 | 3.1 | inf |
| K12 mock defences | +0.40 | 40 | 0 | 1.0 | inf |
| K8 demo, Vietnamese as-of panel | +0.50 | 35 | 0 | 1.4 | inf |
| K6 expert acknowledgement | +0.25 | 20 | 0-50 | 1.25 | 0.01 |
| K1 integrity (incl. K9) | +0.60 | 50 | 0 | 1.2 | inf |
| K2 prereg and OSF | +0.15 | 14 | 0 | 1.1 | inf |
| K5 RQ4-VN | +0.50 | 60 | 10 | 0.8 | **0.05** |
| K3 judge-robust add-on | +0.20 | 25 | 5-10 | 0.8 | 0.03 |
| K4 Study 2-lean | +0.35 (P 0.7) | 65 | 40 | 0.5 | 0.009 |
| K7 assurance | +0.10 | 30 | 0 | 0.3 | inf |
| K10 FAB chain (P(GO) 0.3) | +0.10 | 30 | 90-140 | 0.3 | 0.001 |
| K11 training | 0 | - | 0 | 0 | - |

K3's T0 core is the spine and not ranked. K1's value is mostly tail protection: Circular 49/2026 act 4 ("nhờ người khác thực hiện") and act 5 (R2-12, R).

## 4. Cut list and must-keep
- **Must-keep:** K0, K12, K1 (with K9 as a 3-page appendix), K2, K3, K5, K8-lite, K6-lite.
- **Gated:** K4 (spike, then KC1); K10 B1 PILOT only.
- **Cut or demote:** K7 to "one-command rerun plus 3 numbers live"; K11 to one paragraph; all v2 cuts stay cut.
- **Bonus lever dissemination left out (I):** UFM gives +0.5 for a journal or conference paper or an English thesis, HCMUS reportedly 10%. Cheapest: an English thesis if the faculty allows, or a faculty student-research conference (about 20 h, only if G1 and the expert labels are done by February). arXiv alone likely does not count.

## 5. Persona deliverable
### (a) Rubric (weights synthesised: V for UFM and UIT, R otherwise) and K-scoring
| Criterion | Weight | K-items scoring | Cut v2 items |
|---|---|---|---|
| Format, language, references | 10% (UFM 1.0) | K0 ++, K1 + | - |
| Problem, objectives, literature | 10-25% (UFM 0.5 + 1.0-1.5) | K0 ++ (topic #4 mapping), K5 + | related-work expansion |
| Method and design | 15% (UFM 1.0-1.5) | K2 +, K3 ++, K4 ++, K7 + | K>=10 validity |
| Results and discussion | 35-50% (UFM 3.5-5.0) | K3 ++, K4 ++, K5 ++, K6 +, K10 (if GO) | Layer-2 grid, P8, 2nd-family judge |
| Conclusion, limits | 5-10% | K9 +, K11 as future work | - |
| Novelty, application, prospects | 5-15% (UIT 13.1: novelty, science, creativity, practicality) | K4 ++, K5 ++ (Vietnam), K6 ++, K8 + | paid legal review |
| Bonus | up to +0.5 | none | dissemination |
| Defence: talk, Q&A, per student | not found on pages read | K8 ++, K5 +, K1 +, K12 ++ | - |

### (b) Chapters, about 88 pages (70-page cap: Ch2 -3, Ch5 -3, Ch7 -3, Ch8 -2, Ch3 -2, Ch1 -2, Ch4 -3; check the faculty cap)
| Ch | Content | Pages | SV1 | SV2 |
|---|---|---|---|---|
| 1 | Problem, topic #4 mapping, RQs, scope, contributions | 8 | 5 | 3 |
| 2 | Verification, judges, correlated errors; RAG, citations, VN regulation | 12 | 6 | 6 |
| 3 | Method: FAB, estimands, prereg, firewall, grader protocol | 10 | 7 | 3 |
| 4 | Study 1 results; grader validity | 14 | 10 | 4 |
| 5 | Study 2-lean and bound (or "not run" with gate record) | 12 | 10 | 2 |
| 6 | RQ4-VN regulatory drift and scope guard | 14 | 0 | 14 |
| 7 | System, demo, assurance, threat model | 10 | 2 | 8 |
| 8 | Discussion, limits, conclusion, future work | 8 | 4 | 4 |
| Total | | 88 | 44 | 44 |

Appendices (outside the cap): AI-use declaration and role matrix, prereg hashes, question set, expert protocol, reproduction recipe. SV1 owns the statistics, SV2 owns the Vietnamese, application and system chapters; each can still answer on the whole thesis.

### (c) What separates 9-10 from 8 in a Vietnamese committee (I unless marked)
1. **Advisor written comment** at weight 2. The professor wrote topic #4; weekly one-page status, a signed "T0 finished" definition and his rerun of one table row (R2-03) buy a 9.5 or higher.
2. **Reviewer at least 9.** Needs no visible flaw, so show the demo and the expert letter in the pre-defence meeting (UIT Art. 9, V).
3. **Topic fit in the professor's own words.** Title and abstract name "verification and risk control", "citation-aware", "numeric consistency", "independent evaluator", "misread regulations", "unsuitable advice". Only K5 reaches the last three; without it fit is partial (R2-03 matrix).
4. **A live demo on Vietnamese content** that does not crash (recorded fallback).
5. **Both students fluent in Q&A**, scored individually.
6. **Publication**: a bonus line in some rubrics; a peer-reviewed paper moves a committee to 9.5; a preprint moves little. Honours (A+ at 9.0 or above, check the school's table) depend on the same people.

### (e) Defence strategy
**Slides.** 15 minutes (UIT limit): 11 slides plus 6 backup; midterm 20 minutes, 12 slides (R2-01).
1. Title and topic #4 fit (SV1, 1 min)
2. Problem: AI reviewing AI, fix or break (SV1, 1)
3. Objectives and scope sentence (SV1, 1)
4. Method, prereg, firewall, roles (SV1, 1)
5. Study 1 results with CIs (SV1, 2)
6. Study 2 or its gate record (SV1, 1)
7. RQ4-VN setup (SV2, 1)
8. Live demo (SV2, 3.5 minutes, hard stop)
9. System and honest limits (SV2, 1)
10. Roles, AI use, ledger (both, 1)
11. Conclusion and future work (both, 1.5)

Backup slides: power table, failure cases, spend, question list, CPA protocol.

**Demo (3.5 minutes).** Static replay of real logs, no network.
1. One Vietnamese question flips Circular 200 to Circular 99 via the as-of selector (45 s).
2. One abstention and one refused advice prompt (30 s).
3. Break-it: forge a quote and the checker rejects it (45 s).
4. One wrong repair that passed, one false assurance (60 s).
5. Footer hashes (30 s).

**The 10 hardest questions.**
| # | Question | Who | Core answer |
|---|---|---|---|
| 1 | Who did what? AI wrote the code | both, separately | role matrix, own memos, blind grading, live rerun |
| 2 | What is new beyond FAB and Reitich? | SV1 | reused-vs-added table, human fix/break counts, VN drift set |
| 3 | Synthetic English USD: relevance to Vietnam? | SV2 | scope sentence, RQ4-VN, expert letter |
| 4 | Why trust an LLM grader of the same vendor? | SV2 | kappa with CI, CPA subset, metamorphic probes |
| 5 | 22 tasks, 3 binders: what follows? INCONCLUSIVE = failure? | SV1 | hand Clopper-Pearson; the objective was measurement |
| 6 | Misread regulations and unsuitable advice? | SV2 | citation, in-force and numbers gate; scope guard refuses advice; no legal-interpretation claim |
| 7 | Is the demo real? How do you know the code is right? | SV2 | real logs, black-box tests, one-command rerun |
| 8 | Define CR and KR on 10 cells | SV1 | worked on paper |
| 9 | Who is liable if the AI misses an error? | SV2 | false assurance, human sign-off, ISA 230 block |
| 10 | Limits and what would you do with more budget? | SV1 then SV2 | CEI, the gate record, training as a master's proposal |

### (f) Minimum set for 9/10 at lowest cost
Exists but is not a guarantee. **K0 + K12 + K1 + K2 + K3 + K5 + K8-lite + K6-lite**, plus weekly status to the professor from this Friday. New money about $15-25 ($10 K5, $5-10 K3 add-on); about 250 hours per student. Illustrative UIT arithmetic (I): advisor 10, reviewer 9, committee 8.5, 8.5 gives (17+20+18)/6 = 9.2; reviewer 8.5 gives 8.9. P(final >= 9.0) is about 35% for the minimum set, about 45% with K4 gated in, about 40% for v2 (completion risk). Ask by 11/05: university and faculty, template, page cap, language, the reviewer's field, any bonus clause, how many students the committee scores.

## 6. Sources
- V: UIT Regulation 159/QĐ-ĐHCNTT, 2024: https://daa.uit.edu.vn/sites/daa/files/202410/159-qd-dhcntt_05-03-2024_ban_hanh_quy_dinh_kltn.pdf
- V: UFM Marketing KLTN rubric: https://khoamarketing.ufm.edu.vn/Resources/Images/SubDomain/HomePage/files/Ph%E1%BB%A5%20l%E1%BB%A5c%20KLTN-2026.docx
- R (search snippets): HCMUS criteria https://www.ctda.hcmus.edu.vn/download-attachment/-GC_iJq38HxiYDs0DbWgzX7wwFXoDN2W0Sx5Lq8OsRw, ; ULIS https://daotao.ulis.vnu.edu.vn/files/uploads/2021/12/Signed.03.12.2021.-Phụ-lục-2.-Hướng-dẫn-tổ-chức-Hội-đồng-chấm-KLTN-Final.pdf ; Banking Academy https://hvnh.edu.vn/medias/biz/vi/05.2019/system/archivedate/Quy%20dinh%20tam%20thoi%20ve%20Dieu%20kien%20va%20danh%20gia%20Khoa%20luan%20-Chuyen%20de-converted4633993490682205764.pdf ; sample forms https://hoatieu.vn/bieu-mau/mau-phieu-cham-diem-bao-ve-do-an-tot-nghiep-137525
- Local V: F\plans\02_PROPOSAL_v2.md; F\round2\panel_r2_01, 03, 07, 12, 13-17.
