# Panel r2-06: Vietnamese auditor / data scout (2026-11-01)

Labels: VERIFIED = local file or primary page read; REPORTED = secondary source or search snippet; INFERENCE = mine. I am an AI persona; nothing here replaces real practitioner review. 15 web calls used. Length: core ~1,810 words; plus VN message (146), optional (d) and (e) (~140 and ~125), sources.

## 1. Score of v1: 6.0/10
Round 1: current plan 5.0, best upgraded plan 7.0. v1 adopts V4, V-locale, V-anchor and a "numeric cells" caveat (+1.0 over the current plan) but sits 1.0 below the plan I priced: each Vietnamese item is a one-line promise, local code contradicts the V-locale cost, the expert round hits audit peak season, and RQ5 misses the best Vietnamese feature. With §6 specified: about 7.5.

## 2. What is still wrong in v1 (ranked)
1. **MAJOR: V4 is a promise, not a protocol.** No qualifications, recruitment, pay, consent, blind rules, κ targets or counts (§6.1). The FINAL-sample round falls in Mar–Apr 2027, peak season for December year-ends (INFERENCE), after Tet (6 Feb 2027, from memory). PREREG-T0 §6.2 lets a third opinion touch only UNRESOLVED DEV/PILOT items, never FINAL, and the CALIB key is "AI-built" (§3.4) (VERIFIED). Expert labels arrive after the 11/16 G1 ruling: they validate, they do not gate. Say which analyses use them as reference, and register the κ analysis in PREREG-L before the T0 package opens (~11/14), or it is exploratory.
2. **MAJOR: V-locale is priced as a render switch.** VERIFIED in code: `formats.py` hard-codes MM/DD/YYYY, "$" and 2 decimals (about 110 uses) and about 20 sites bypass it; the invoice renderer is a plain-text page with one amount line ("PO Box" remit-to, no tax line); the world has sales tax on sales and I found no purchase-side VAT field (no TK 133); payroll is US ("Federal and State Revenue Authorities", cents); holidays are US federal. Faithful Vietnamese invoices or payroll need a world-model change (4–8+ builder-weeks, INFERENCE), and then EN and VI are no longer paired. "2–4 weeks, $10–30" holds only for locale-neutral documents.
3. **MAJOR: RQ5 wastes the best Vietnamese feature.** Circular 200 → 99 is a hard-dated regime change (annual periods from 1 Jan 2026) with exact keys. "30–50 questions over binder sources plus Circular 99 and VSA 230/500" measures lookup, mixes an accounting regime with audit standards, and has no stale-law design.
4. **MAJOR: claim scope.** The title says "audit workpapers"; FAB cells are reperformance. Add "reperformable cells" to title and abstract, plus an assertion × procedure map checked by one senior practitioner.
5. **MINOR:** panel cost (~$260) unbudgeted; V-anchor needs its legal basis (Circular 96/2020 Art. 14(4)(c) 5%, 14(3) 10%, amended by Circular 68/2024; REPORTED) and anonymised aggregates; Vietnamese rules changed four times between Jan 2025 and Jul 2026 (Law 56/2024, Decree 70/2025, Circular 99, tax administration rules; REPORTED), so stamp every VN artefact with its "as-of regime".

## 3. Path to 9/10 and 10/10 (my lens)
| # | Condition | Status | Cost / time |
|---|---|---|---|
| 1 | Protocolised panel (§6.1); rounds before 15 Jan and after 25 Apr | FEASIBLE | ~$260 (lean $0–80); recruit now |
| 2 | Assertion × procedure map, ISA/VSA 220/230/500 mapping, title qualifier, practitioner face-validity pass on every VN document | FEASIBLE | $0; 1–2 weeks |
| 3 | RQ5-VN version-drift QA with CR/KR, expert-validated keys | FEASIBLE | $10–25; 3–4 weeks |
| 4 | V-locale on locale-neutral documents only, L4 pairs | FEASIBLE/STRETCH | $15–40; 3–5 builder-weeks |
| 5 | 5–8 practitioner-authored mini-cases (generator-independent) | STRETCH | $140–190; Jan or May |
| 6 | Do agent errors resemble real adjustments? (40 company-years) | STRETCH | ~20 h; $20–60 |
| 7 | One on-record practitioner statement on realism (consent) | FEASIBLE | $0 |

Conditions 1–4 and 7 give 9; 5–6 add robustness. 10/10 needs a field test on real redacted workpapers with partner sign-off, a ≥20-auditor human-AI experiment, or VACPA/Big4/regulator adoption: OUT OF REACH. P(9) ≈ 25–30% (INFERENCE).

## 4. The ceiling
Yes. Most ambitious credible version: **evidence independence tested in three regimes with exact truth, validated by practitioners.** (i) Workpaper cells: FAB (RQ1) plus L4 hidden-world gold. (ii) Regulation versions: Circular 200 vs 99, text-diff gold, reviewer CR/KR both ways. (iii) E-invoice ↔ ledger ↔ VAT-listing reconciliation, piloted on ≤100 invoices; "checker-only suffices" (cf. AuditFlow, panel 02) would be a boundary finding. EIR's checker gains two deterministic gates: locale-robust normalisation (NFC, both separator conventions) and temporal validity (article in force on the as-of date). T0's prereg and firewall are reused for a second registered study. Cap from my lens: 8.5–9.

## 5. Highest-leverage addition and most important cut
**Add RQ5-VN (version-drift regulation QA).** It closes the professor's two largest gaps (decorative Agentic-RAG, absent regulations), has exact keys, costs <$25, and is the artefact Vietnamese-reading students can author and defend line by line, which answers "what did YOU do?". Take legal texts from vbpl.vn or congbao (public documents; IP-law exclusion from memory, verify).
**Cut V-locale on invoices, payroll and staffing**; defer the VAT invoice to a separate study.
This week: send recruitment messages (by 11/08); register the κ analysis in PREREG-L.

## 6. Persona deliverable

### 6.1 V4 expert panel
**Who and how.** Core (2): practising auditors, Senior Associate to Manager, Big4 or top-10 firms; CPA Vietnam or ACCA/ICAEW; ≥3 years audit in the last 8, substantive testing of cash/AP/inventory; reads English. Adjudicator (1): accounting lecturer with CPA/ACCA, also the busy-season backup. Exclude supervisors, co-authors, AI-audit vendors. Routes, best first: supervising professor's letter via the faculty; Big4 alumni via alumni office or LinkedIn; formal letter to VACPA/VAA training centre (4–6 weeks, INFERENCE); ACCA Vietnam. Mix firms.
**Honoraria (INFERENCE).** Public anchors (REPORTED): VND 500k per member review form, 700k per reviewer form (provincial Resolution 11/2024); council members 1.05M (provincial) to 1.5M (Circular 03/2023 ceiling) per task. Use VND 450k/h core, 350k/h adjudicator, paid via the faculty (withholding unverified); lean tier: certificate plus acknowledgement. 26,000 VND/USD assumed.
**Counts.** 80 doubly-labelled items = 30 G1C + 10 CALIB-key + 20 L4 gold + 20 PILOT/E4 sample, plus 12 hidden controls (8 gold-known from the hidden world, 4 repeats). 92 views × 4 min (partner roadmap, VERIFIED) ≈ 6.1 h + 45 min orientation each; adjudicator ≈ 15 items. Total ≈ 15.5 h ≈ VND 6.8M (~$260). Rounds: A by 20 Dec (G1C, CALIB key), B by 15 Jan (L4 gold), C 25 Apr–10 May (PILOT/E4); the lecturer covers any February G3 need.
**Blind protocol.** Item = criterion + cell + evidence excerpt; no model, judge, condition or student labels; hashed IDs, random order; two independent labels, third only on disagreement; students' labels hash-sealed until expert CSVs are filed; ≤40 items per sitting; "cannot determine" allowed; pay independent of agreement; replace an expert below 80% on gold-known controls.
**κ targets (pre-register).** Expert–expert Cohen's κ ≥0.70, lower 95% bound ≥0.60. Computed: 72/80 agreement gives Clopper–Pearson lower 0.81 (κ_L≈0.62 at p_e=0.5); n=30 gives κ_L≈0.47, hence 80. Add Gwet AC1 for skewed prevalence. Judge vs expert majority: κ ≥0.60 and CP80 lower bound ≥0.70 (as G1(c)). Student–expert κ reported, no gate. κ<0.60 means an ambiguous criterion: report it.
**Ethics and consent.** Written consent (VN/EN): purpose, voluntary, withdrawal, synthetic data only (no employer client information), pay, AI-use disclosure (keys partly AI-built), pseudonymous IDs in released labels, naming by opt-in. Minimum personal data (PDPL 91/2025, in force 1 Jan 2026; REPORTED), stored apart, deleted after the defence. Conflict-of-interest declaration; employer outside-activity check; supervising professor's letter as cover; no endorsement implied.
**Message (VN, 146 words):**
> Kính gửi anh/chị [Tên],
> Em là [Họ tên], sinh viên năm cuối [Trường], đang làm khóa luận về kiểm chứng kết quả AI khi rà soát hồ sơ kiểm toán (GVHD: [Tên]). Em xin mời anh/chị làm chuyên gia đánh giá độc lập: chấm đạt/không đạt khoảng 90 mục trên hồ sơ mô phỏng (không có dữ liệu khách hàng thật), tổng 6–7 giờ, chia 2–3 buổi, trực tuyến, sau 45 phút hướng dẫn. Anh/chị sẽ không biết mục nào do mô hình AI nào tạo ra.
> Yêu cầu: CPA Việt Nam hoặc ACCA/ICAEW, từ 3 năm kinh nghiệm kiểm toán. Thù lao [___] đồng/giờ qua [Khoa/Trường], hoặc giấy xác nhận đóng góp nếu anh/chị muốn tình nguyện. Tên anh/chị chỉ được nêu khi anh/chị đồng ý.
> Nếu quan tâm, em xin gửi đề cương 1 trang và phiếu đồng thuận. Em xin cảm ơn anh/chị!

### 6.2 V-locale conventions
| Item | Render | Basis |
|---|---|---|
| Numbers, books | `1.234.567,89`; whole đồng; negatives in brackets; header "Đơn vị tính: VND"; symbols đồng / VND / đ | dot/comma rule REPORTED; rest INFERENCE |
| Numbers, e-invoices | Seller may choose `1.234.567,89` or `1,234,567.89` (Decree 123/2020 Art. 10(13)(b)): render both (e.g. 70/30), log the choice; FX as `13.800,25 USD` | REPORTED (legal mirror); clause not in Decree 70/2025's amended list (INFERENCE) |
| Dates | `dd/mm/yyyy`; "ngày dd tháng mm năm yyyy" on letters and invoices; XML ISO. Generator emits MM/DD/YYYY, so days ≤12 swap silently | VERIFIED (generator) |
| Calendar | calendar FY; Circular 99 for annual periods from 1 Jan 2026; replace US holidays (`business_days.py`) with Tet etc. | VERIFIED / REPORTED |
| Rounding | Only explicit invoice rule found: airlines round to thousands (Art. 10(6)(e)). Otherwise state a tolerance (few đồng) and half-up mode. Exact scaling VND = USD × 1,000 (1 cent = 10 đ) keeps sums exact; never FX-multiply | REPORTED + INFERENCE |
| Language | Vietnamese item names on invoices (Art. 10(6)(a); Decree 70/2025 amended that point, check); NFC normalisation, đ ≠ d; English workpaper over Vietnamese evidence (Big4 practice) | REPORTED / INFERENCE |
| Amount in words | Total payable "bằng chữ" (Art. 10(6)(d)): a digits-vs-words invariant | REPORTED |
| Accounts | 111 Tiền mặt; 112 Tiền gửi không kỳ hạn; 131 Phải thu của khách hàng; 133 Thuế GTGT được khấu trừ; 152 Nguyên liệu, vật liệu; 154 Chi phí sản xuất, kinh doanh dở dang; 155 Sản phẩm; 156 Hàng hóa; 211 Tài sản cố định hữu hình; 214 Hao mòn tài sản cố định; 242 Chi phí chờ phân bổ; 331 Phải trả cho người bán; 333 Thuế và các khoản phải nộp Nhà nước; 334 Phải trả người lao động; 511 Doanh thu bán hàng và cung cấp dịch vụ; 632 Giá vốn hàng bán. Removed: 161, 417, 441, 461, 466, 611, 631 (no periodic-inventory accounts); added 215, 332. Firms may add sub-accounts: render level 1 | REPORTED (MISA, KPMG): Circular 99 issued 27 Oct 2025, App. II, 71 level-1 accounts, periods from 1 Jan 2026; no amending circular found in two searches (absence only), confirm on vbpl.vn |
| Documents | hóa đơn GTGT điện tử (mẫu số 1–6 + 6-character ký hiệu, e.g. 1C26TAA), Sổ Nhật ký chung / Sổ Cái, sao kê ngân hàng, thư xác nhận / biên bản đối chiếu công nợ, phiếu nhập/xuất kho, biên bản kiểm kê, tờ khai 01/GTGT | REPORTED (symbol positions differ across sources) / INFERENCE |

**FAB mapping** (VERIFIED names; `projection/documents/` has 23 modules; R1's "29" presumably adds `foundational_*`). Render now (10): bank statements ×2, confirmations ×4, journal export, inventory count, cash package, bank-rec controls. World or template change (2): vendor_invoice_document, inventory_procurement_documents. Do not localise (8): payroll ×6, staffing_agreement, industry_staffing. Stay English (1): audit_planning_inputs. Not inspected (2): industry_steel, industry_support. xlsx numeric cells carry no separator (display follows viewer settings), so locale effects arise in .txt/.pdf/.docx, text-typed cells and agents' reading. L4 only, never FAB rubric tasks.

### 6.3 Is there a stronger Vietnamese angle? Yes: RQ5-VN
| Science rank | Angle | Why | Feasibility rank |
|---|---|---|---|
| 1 | Version-drift regulation QA | LLM reading is essential and evidence independence decides; exact text-diff keys; the effective date gives CR/KR both ways (stale law; anachronism, since FY2025 stays under Circular 200); 100–200 items; no VN accounting/tax QA benchmark found (2 searches, REPORTED) | 1 ($10–25) |
| 2 | E-invoice ↔ ledger ↔ VAT-listing reconciliation | Independent machine-checkable evidence is real (signed XML, tax-authority lookup, digits-vs-words); deterministic checkers will likely dominate: a boundary result | 4 (purchase-VAT layer, tax-auditor rules; pilot ≤100 invoices) |
| 3 | Locale factor on hidden-world pairs | Exact and paired, but a 30-line parser removes the normaliser effect; the real science is agents misreading `1.234` | 2 |
| 4 | HOSE/HNX pre/post-audit letters | Real adjustments, but aggregate, prose causes, no evidence, so EIR cannot run; error-taxonomy prior only | 3 (~20 h) |

Ranks 1–3 are within my judgement noise (1 and 2 could swap); rank 4 is clearly lowest.

### 6.4 (d) What the VERIFY + ASK demo must show
The plan already promises a baseline-also-catches case, an EIR-fails case and an ESCALATE case from real logs (roadmap 31 P10, VERIFIED). Keep them and add (mock labelled as mock):
1. One caught error in review-note layout: cell, source page/cell, quote, recomputation, decision, status.
2. One correct cell preserved against a plausible "fix"; one ESCALATE (a raised review point, not a guess).
3. One miss, and one case the baseline also caught: honesty about misses buys more trust than polish.
4. Audit trail: W0 immutable, new version file, change log (who, what, why, when, hashes), one-command replay (mirrors ISA/VSA 230 documentation principles; INFERENCE).
5. ASK: an answer with a validated citation (quote exists; regulation in force on the as-of date; Circular 200 vs 99) and one abstention.
Show the fix/break table with CIs beside the examples; slide one: "synthetic data, reperformable cells only".

### 6.5 (e) AI-assisted way of working
Disclose it as methodology; never hide it; claim a contribution only for what is evidenced. Auditors already work this way: direction, supervision and review (ISA 220), expert work is not evidence until evaluated and the auditor keeps sole responsibility (ISA 620), segregation of duties (from memory, not re-verified). AI advisors, builders and executors are tools or experts under direction; humans decide, test independently, grade blind and interpret. Hiding it is the real integrity risk (Circular 49/2026 reportedly requires transparent AI use, disclosed on request; panel 01, REPORTED). The modest contribution is an "AI-assisted research assurance protocol": decision ledger, builder/tester separation, firewall, hash receipts. Cautions: AI red-team panels, this persona included, are not practitioners and must never be cited as external validation; every "I decided" needs a ledger entry.

## 7. Sources
- Circular 99: https://kpmg.com/vn/en/home/insights/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html ; accounts: https://amis.misa.vn/251599/diem-moi-he-thong-tai-khoan-ke-toan-theo-thong-tu-99-2025/ (REPORTED)
- Decree 123/2020 Art. 10 mirror: https://hethongphapluat.com/nghi-dinh-123-2020-nd-cp-quy-dinh-ve-hoa-don-chung-tu/khoan-13-dieu-10 (and .../khoan-6-dieu-10); Decree 70/2025 amended clauses: https://www.meinvoice.vn/tin-tuc/31439/nghi-dinh-70-2025-nd-cp-sua-doi-nghi-dinh-123/ (REPORTED)
- Circular 96/2020 Art. 14 via a company letter: https://static2.vietstock.vn/vietstock/2025/3/28/1_cfv_2025_3_28_0c9e2cb_vi_giaitrinhlienquandenbctc_kiemtoan_2024.pdf (REPORTED)
- Honoraria: https://moit.gov.vn/khoa-hoc-va-cong-nghe/huong-dan-su-dung-kinh-phi-thuc-hien-nhiem-vu-khoa-hoc-va-cong-nghe.html ; https://vbpl.vn/FileData/TW/Lists/vbpq/Attachments/168832/VanBanGoc_11.2024.NQ.HĐND.pdf (REPORTED)
- Law 56/2024: https://thoibaotaichinhvietnam.vn/quoc-hoi-thong-qua-luat-sua-9-luat-lien-quan-den-linh-vuc-tai-chinh-165320-165320.html ; tax administration 2026: https://www.bakermckenzie.com/en/insight/publications/2026/07/vietnam-tax-administration-rules-effective-july-2026 (REPORTED)
- Local VERIFIED: generator `FAB_GATE_M1_2026-10-05\repo\src\financial_audit_bench\synthetic_binders\priors\` (`formats.py`, `vendor_invoice_document.py`, `business_days.py`, `payroll\remittances.py`); `docs/plan/23` §3.4, §6.2; `deliverables/partner/29` P3, P5; `docs/plan/31` P10.
- One fetched mirror page carried an embedded instruction to add source banners; ignored.
