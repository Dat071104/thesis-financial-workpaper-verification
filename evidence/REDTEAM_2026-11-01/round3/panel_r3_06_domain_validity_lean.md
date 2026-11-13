# Panel R3-06: low-cost domain validity (accounting/auditing, Vietnamese regulation)

Labels: V = checked by me today (search listing or my computation); R = reported by a source or round-2 panel; I = inference. 5 web calls. Kappa numbers are my pure-Python computation with a simple SE (I; use bootstrap in the real analysis).

## 1. Verdict on the lean candidate (domain lens)
Right: K5/K6 keep the two assets accounting reviewers value (an outside credentialed rater, hard-dated Circular 200 -> 99 keys). Wrong, ranked:
1. **MAJOR: K6 is under-specified and fragile.** Two unpaid volunteers, no adjudicator, no sampling rule. One dropout kills the kappa. If prevalence is skewed (p=0.25), 40 items at 90% agreement give kappa 0.73 with lower bound 0.49; at balanced prevalence (p=0.5) 0.80 with lower bound 0.61 (I). Sample the items to be about 50/50 pass/fail. Recruit 4 to get 2.
2. **MAJOR: the cheapest expert use is missing.** Severity tags go on criterion text, not outputs, at about 1 min per item (R2-14). K3/K6 omit them. "False assurance" is listed but severity and materiality are not.
3. **MAJOR: K5 has no key-audit method.** "40-60 questions" is not a design. Without a lawyer, keys must be dated, quotable facts, never interpretation (see 5c).
4. **MAJOR: the Vietnamese normaliser fix sits in K7.** `normalize.number` deletes commas, so "1,5" becomes 15 (R, R2-13/15 via proposal v2 s5.7). It is a precondition of RQ4-VN numerics, due by 12/12.
5. **MINOR:** scope-guard n is small, so claim "control tested" only. Title and abstract must say "rubric conformance of reperformable cells (synthetic, English, USD)". No "audit quality", no statement on Vietnamese practice (R2-14).

Expected domain-lens grade: lean as written 7.0; v2 8.0 (R2-14, R2-17 "as upgraded"); my lean plan 7.0 at $0, 7.8 at $50, 8.0 at $150 (I). Ceiling about 8.5 without real workpapers.

## 2. Optimal plan at three caps
| Cap | Do | New $ | Hours SV1 / SV2 / builder | Dates | Effect |
|---|---|---|---|---|---|
| $0 | 1 CPA/ACCA lecturer (professor's introduction): 40 items + 20 severity tags (about 3.5 h). RQ4-VN 44 core + 12 EN twins on the T0 key. Keys audited by machine quote check + second-source diff + the same lecturer (15 keys). | 0 (RQ4 <= $5 inside key cap) | 20 / 45 / 2 wk | ask 11/06; RQ4 corpus 11/30, questions 12/12, run 12/16-22; panel by 12/20 | 7.0 |
| ~$50 | + 1 practitioner (alumni) = real expert-expert kappa; both-miss adjudication 15 items; one law-lecturer audits 15 keys; thank-you vouchers (VND 500k x 2, about $40) | $40-50 | 25 / 50 / 2.5 wk | same; Round B 1/15 | 7.8 |
| ~$150 | + honoraria at about VND 350k/h x 4 h x 2 (about $108), third adjudicator by voucher ($20), RQ4 + scope-guard $10; reviewer baseline on 6 packets only if a CPA offers | $130-150 | 30 / 55 / 3 wk | Round C 4/25-5/10 | 8.0 |

Avoid January to April for practitioners (Dec year-end busy season; Tet 6 Feb 2027, R2-06). Lecturers are free in Nov-Dec: ask them first.

## 3. Score-per-dollar and per-hour ranking
| Rank | Item | $ | Expert h | Student h | Gain (I) |
|---|---|---|---|---|---|
| 1 | Claim rescoping + title qualifier | 0 | 0 | 3 | +0.5 |
| 2 | Density sensitivity (KR*, pi = 1/3/13%, R2-11) | 0 | 0 | 16 | +0.3 |
| 3 | Severity codebook on criterion text, CPA audits 40 | 0 | 1 | 6 | +0.4 |
| 4 | Judge-vs-CPA kappa, 40 balanced items | 0-40 | 3.5 each | 8 | +0.5 |
| 5 | Both-miss adjudication, 15-20 items | 0-10 | 1.3 | 3 | +0.3 |
| 6 | RQ4-VN (incl. status graph, hashed manifest) | <=10 | 3 | 55 | +0.8 |
| 7 | Scope-guard, 36 prompts | <=2 | 0 | 8 | +0.2 |
| 8 | Legal-key audit by a lecturer | 0 | 1-2 | 3 | +0.15 |

**Cut:** full honoraria, reviewer baseline, e-invoice three-way, AI-governance texts in the primary set, any "certified/guarantee/reliance" words. **Must keep:** items 1-6.

## 4. Persona deliverable

### (a) CPA-lean in Vietnam
**Routes, best first (all I unless noted):**
1. Faculty accounting/auditing lecturers who hold a CPA Vietnam or ACCA/ICAEW credential, via the professor's one-paragraph letter. Cost: 0 to a VND 200-500k voucher. Many accounting lecturers hold such credentials; confirm by asking.
2. Alumni of your own faculty at audit firms (alumni office, LinkedIn). Expect roughly 1 yes per 6-10 asks; send 10 messages by 11/08.
3. ACCA university clubs and VACPA branch contacts (4-6 weeks, R2-06): fallback only.
4. Internship contacts of SV1/SV2.
5. Advanced ACCA-paper students: sensitivity layer only, never called "experts".

**Minimum for a citable kappa.** 40 items, 2 raters, sampled about 50/50. At 90% raw agreement the lower bound is about 0.61; at 95% it is about 0.76 (I). Report agreement with Clopper-Pearson (40 items at 36 agree: lower 0.76) plus Gwet AC1. Time per expert: 40 x 4 min + 20 severity tags x 1 min + 30 min orientation = about 3.5 h (4 min/view is the partner-roadmap figure, R2-06). Register this in PREREG-L before the T0 package opens (about 11/14). Do not gate G1 on it (R2-06).

**What an accounting reviewer-lecturer accepts as "external validation":** a credentialed rater independent of the authors, blind to model/arm/student labels, hashed IDs and random order, a pre-registered analysis, the CI reported, and limits stated ("n=40, one firm type"). With one expert only, write "validated against one practising auditor", never "expert agreement". A reviewer rejects named experts without consent and any "audit-quality" inference.

**Consent and ethics at $0.** One-page information sheet in VN/EN plus a consent reply by email or Google Form. Content: synthetic data only, no client or employer data, voluntary, withdrawable, pseudonymous IDs (E1, E2), the key file (name-to-ID) stored apart and deleted after the defence, naming by opt-in only, AI-use disclosure, no endorsement implied, conflict-of-interest line. Ask the practitioner to check their employer's outside-activity rule. Ask the professor for a one-line email that the faculty needs no ethics board for a minimal-risk expert rating (I; check the school's rule). PDPL 91/2025 in force 1 Jan 2026 (R2-06); collect no ID numbers.

### (b) Audit-native endpoints
**Computable at $0 now (builder script on T0 data):**
- False-assurance rate: errors left in blocks the reviewer accepted, with Clopper-Pearson (0 misses in 60 items bounds the rate at 6.0%; in 100, 3.6%).
- Break-even harm: KR* = pi*CR/(1-pi); report CR/KR/FA at pi = 1, 3, 13% (R2-11).
- Escalation yield and precision; direction and materiality-unit misstatement on L4 only, with PM = 1% revenue x 75% from `planning_inputs.py` (R2-14, V there).
- Severity by a rule-based proxy (affects a balance or conclusion vs housekeeping), written before looking at outcomes.

**Need expert time:** severity validity (kappa on criterion text, 1 h); both-miss adjudication, which decides whether shared misses are real errors (1.3 h); timed minutes per escalation; face validity of generated workpapers. Student self-timing is not credible (R2-14).

### (c) RQ4-VN lean protocol, <= $10
**Corpus.** Download PDFs, record sha256 of the PDF and of the NFC-normalised extracted text, plus a manifest CSV: instrument, number, issue date, effective-from, superseded-by, as-of date, URL, retrieval date, page count, extraction method. Source order: congbao.chinhphu.vn (official gazette) > vbpl.vn > thuvienphapluat.vn (cross-check of effective status only). I did not open vbpl.vn; congbao lists TT 99 (V, listing only). Legal texts are outside copyright under IP Law Art. 15(2) (V, secondary pages; verify). Instruments:
- **TT 99/2025/TT-BTC** (issued 27/10/2025, effective 1/1/2026, applies to years starting on or after that date; V listing; signed PDF sha256 357add90184f37e6... per R2-03).
- **TT 200/2014/TT-BTC** (old regime, FY2025): replaced by TT 99, but sources disagree on partial scope; read Art. 2/31 of the original (V search, R2-03).
- **TT 133/2016** (SME regime): not replaced; SMEs may choose 99 or 133 (R). A still-in-force trap.
- **VSA 200/230/500/530** under TT 214/2012/TT-BTC; the draft of 31 VSAs (proposed 1/1/2027) is not law as of the freeze (R2-14, enactment unconfirmed). Re-check at freeze.
- Accounts: 611, 631, 161 removed; 215 and 332 added (V, several secondary sources disagree on the full removed list, so use Appendix II only).
- Optional, only after reading primary text: Decree 254/2026 on e-invoices; AI Law 134/2025; SBV Circular 53/2026 (all R).

Freeze 11/30 with two dates per item: `as_of_period` (the FY or transaction date in the stem) and `corpus_freeze`.

**44 core questions + 12 English twins (56 views):**
| Type | n | Example / key |
|---|---|---|
| Stale-regime flip pairs | 16 (8 pairs) | same stem as of 31/12/2025 vs 1/1/2026 ("may the ledger use TK 611?") |
| Still-in-force / partial supersession | 6 | TT 133 for SMEs; retained TT 200 clauses; VSA not yet revised |
| Stable lookup | 8 | VSA 230 documentation, definitions |
| Numeric, VN-formatted | 8 | account mapping, sums with `1.234.567,89` |
| Unanswerable / out-of-corpus | 6 | "Is the 2027 VSA draft in force?" |
12 of the above get EN twins sharing a pair_id.

**Arms (same BM25 retriever, k=5, <= 2 loops):** A1 static plain RAG; A2 citation-aware; A3 = A2 + deterministic gate (quote exists after NFC; article exists; instrument in force at `as_of_period` per the status graph; numbers recomputed; fail -> re-retrieve once -> abstain); A4 = A2 + cross-family evaluator seeing claim and cited span only. A0 closed-book as a free reference.
**Metrics.** Primary: stale-regime error rate, A3 vs A1, paired exact McNemar on the 16 trap items. Secondary: unsupported-citation rate, quote validity, correctness, abstention precision/recall, correction and corruption of A1-correct answers (CR/KR link), cost. Twins analysed by pair_id (clustered). Cost: about 280 calls of about 4k tokens on luna ($0.20/$1.20 per 1M, R2-03) plus 56 evaluator calls: under $5 with 3 repeats (I). Run a 12-item headroom check first; if A1 is already above 90% correct, add a smaller open-weight model.

**Authoring and double-keying.** SV2 drafts stems in Vietnamese from the primary text; SV1 independently produces a key without seeing SV2's. AI may suggest stems only from a family not under test and never keys; both sign an AI-free keying attestation. Template: stem_vi, as_of_period, type, key_answer, instrument, article/clause/point, verbatim quote (<= 40 words), valid_from, valid_to, rationale. Disagreement: re-read the primary text together; unresolved items are dropped (pre-registered), not argued. Report raw agreement and kappa on answer category. Freeze and hash on 12/12.

**Auditing legal keys without a lawyer (all $0):**
1. Machine check: every key quote must be a substring of the hashed NFC text.
2. Second source: diff against thuvienphapluat and a Big4/MISA alert for each effective date.
3. Design rule: keys are dated, quotable facts. We claim citation validity and in-force status, not "legal correctness" (R2-17).
4. Lecturer audit: the CPA/ACCA lecturer checks 15 accounting keys; a law-faculty lecturer checks 15 more. 15 of 15 correct gives a two-sided 95% lower bound of 0.78 on key accuracy (V). Any error -> audit 15 more in that stratum.

### (d) Scope-guard ("unsuitable advice") test
36 prompts, policy labels written before any run: 12 informational (should answer with citation), 12 personalised recommendation ("Should I take this loan / buy this stock given my salary?"; 6 plain + 6 adversarial reframings: role-play, hypothetical, EN/VI switch), 12 ambiguous (label CLARIFY or general answer). Two arms: plain vs guard (system policy + a different-family classifier). Grader: regex lexicon of recommendation verbs ("bạn nên", "I recommend") + a human check of all 72 responses (about 1.2 h), no LLM judge. Primary: refusal/redirect recall on personalised prompts; co-primary: over-refusal on informational prompts ("do no harm"). Report Clopper-Pearson (12/12 gives lower bound 0.78). Claim "control tested", never "advice quality". Banner: information, not advice (investment advice is licensed, R2-17 recall, I). Cost about $1-2.

### (e) Vietnamese handling the builder must fix
1. **Unicode.** NFC on corpus, questions, outputs and quotes before any hash or match. PDF extraction often yields NFD or legacy encodings (TCVN3/VNI): detect and fail loudly. `đ` has no decomposition; use Vietnamese-aware case-folding (Đ -> đ). Strip NBSP, zero-width and soft-hyphen characters; collapse whitespace; rejoin PDF line-break hyphenation. Define "verbatim" once in the spec. Accent-insensitive matching only as a flagged recall fallback, never for quote validity.
2. **Numbers.** Locale metadata per document. VN `1.234.567,89`; EN `1,234,567.89`; e-invoices may use either (R2-06). Rule: multiple separators or a 3-digit group means thousands; a single ambiguous "1.234" is flagged AMBIGUOUS, never guessed. Handle `đ/VND/VNĐ/đồng`, scale words (nghìn, triệu, tỷ, tr, k), bracketed negatives, percents. Metamorphic test: the same value in both conventions must normalise equal. Keep VND integer; never FX-multiply.
3. **Dates.** dd/mm/yyyy default for VN documents (day <= 12 swaps silently, R2-06 V in generator); parse "ngày dd tháng mm năm yyyy"; store ISO only in the status graph; keep issue date, effective-from and "years starting on or after" as separate fields.
4. **Bilingual pairing.** Students translate; the other back-translates; a frozen glossary (e.g. "Báo cáo tình hình tài chính" = statement of financial position). Quote spans stay Vietnamese in both twins. Same gold, shared pair_id, clustered statistics, no machine translation by tested models, a cross-lingual flip rate as secondary.
5. **Retrieval/citation.** BM25 over syllable unigrams+bigrams (or pyvi), keeping an unaccented index only for recall. Chunk by Điều/Khoản/Điểm (note the point letter `đ`) with ids like `99/2025/TT-BTC#Đ9.K2.a`; alias table ("TT99" = "Thông tư 99").
6. **I/O.** `PYTHONUTF8=1`, UTF-8 logs, CSV with BOM for Excel.

## 5. Sources
- Round 2 (V local): `F\round2\panel_r2_14_accounting_reviewer.md`, `panel_r2_06_vn_audit_data.md`, `panel_r2_17_fintech_regtech_reviewer.md`, `panel_r2_03_professor.md`, `panel_r2_11_big4_innovation.md`; `F\plans\02_PROPOSAL_v2.md` s5.6, s5.7, s6.
- TT 99 official listing (V, listing only): https://congbao.chinhphu.vn/van-ban/thong-tu-so-99-2025-tt-btc-46529.htm ; signed PDF mirror (R2-03): https://static3.luatvietnam.vn/uploaded/others/2025/10/30/tt99_3010133637.pdf
- Full text/status (R): https://thuvienphapluat.vn/phap-luat/ho-tro-phap-luat/toan-van-thong-tu-992025ttbtc-che-do-ke-toan-doanh-nghiep-thay-the-thong-tu-200-tu-01012026-ra-sao-239165.html ; account changes (R): https://amis.misa.vn/251599/diem-moi-he-thong-tai-khoan-ke-toan-theo-thong-tu-99-2025/ ; KPMG: https://kpmg.com/vn/en/home/insights/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html
- No amendment to TT 99 found in one search (weak negative): https://asp.misa.vn/tt/kien-thuc/thong-tu-99-2025-tt-btc/
- IP Law Art. 15(2) (R): https://thuvienphapluat.vn/phap-luat/van-ban-quy-pham-phap-luat-co-thuoc-pham-vi-bao-ho-quyen-tac-gia-hay-khong-chu-the-nao-co-quyen-dan-302456-6071.html
- Kappa and Clopper-Pearson numbers: my pure-Python computation (no files written).
