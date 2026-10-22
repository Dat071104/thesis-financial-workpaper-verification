# Phán quyết đợt phản biện độc lập (red team) 11/10 và Amendment A3

**Người viết:** Claude (plan owner), 2026-10-11.
**Đầu vào:**
- 5 báo cáo trong `REDTEAM_2026-10-11/`:

  | File | Agent | Mức thinking |
  |---|---|---|
  | RT1 | Opus 5.5 | max |
  | RT2 | Opus 5.5 | xhigh |
  | RT3 | Sonnet 5.5 | xhigh |
  | RT4 | Sonnet 5.5 | high |
  | RT5 | Opus 5.5 | medium |

- Kiểm tra riêng của Claude (§1).

**Đầu ra:**
- báo cáo cho thầy bản 2 (`15_…`);
- gói chuyên gia tài chính (`16_…`);
- Amendment A3 (§3), áp vào PREREG v2. Plan `01` **chưa sửa**.

**Ràng buộc đã giữ:** không agent nào mở `tests/`, `rubric.json`, `.env`, hay dữ liệu PILOT/FINAL. Không gọi API LLM có tính phí. Ví dụ DEV chỉ dùng output E0, không chấm.

## 1. Kiểm tra riêng của Claude

| Kiểm | Kết quả |
|---|---|
| FAB arXiv 2609.32835 | VERIFIED. Tên đầy đủ: "FinancialAuditBench: Benchmark Construction under Differential Privacy Using Real-World Priors"; 90 task; 6 bộ hồ sơ; trung bình 179 file mỗi bộ |
| HCOMP'26 "From Answers to Audit Opinions" | VERIFIED (TOC SIGWEB). Tác giả Jiawei Li. Kiểm chứng cả "spreadsheet-style analyses". Chỉ có abstract |
| "Correction and Corruption" arXiv 2604.18245 | VERIFIED. Reitich, v3 tháng 8/2026, preprint |
| Canay, Romano & Shaikh (2017), Econometrica 85(3) | VERIFIED (thư mục tài liệu). Cơ sở cho kiểm định sign-flip khi số cluster cố định |
| Geifman & El-Yaniv (NeurIPS 2017) | VERIFIED. Selective classification, risk–coverage |
| Số 2,640 và 533 (RT3 không tìm thấy trong nguồn công khai) | Truy được về nguồn nội bộ. 2,640 = 22 task FINAL × 120 biến thể (PREP-1b T8). 533 = catalog review, gồm 346 tiêu chí LLM + 187 tiêu chí tất định (PREP-1). Báo cáo v2 đã ghi rõ |
| Ví dụ DEV: `manufacturing_v1_01/je_completeness`, W0 vs FRESH của E0 | Rollforward: 216/216 ô số khớp (lệch ≤ $0.01). Cột "FS mapping" khác ở 36/36 dòng: W0 ghi caption BCTC, FRESH ghi BS/PL. Diff ô thô: 86,599/87,214 (W0 10 sheet, FRESH 5 sheet) |
| Lỗi kế thừa nhãn (RT2-02) | **Có thật.** Plan §6.1 dòng 338: "POST: dùng fingerprint gating; request không đổi so với PRE thì kế thừa verdict PRE" |
| Chạy lại mô phỏng RT2 với seed khác | Khớp trong sai số Monte Carlo (bảng dưới) |

**Chạy lại mô phỏng RT2:**

| Cấu hình | Power ΔCR | P(POSITIVE) | RT2 báo |
|---|---|---|---|
| Plan, ΔCR = 10 pp | 0.149 | 0.022 | 0.13 / 0.027 |
| Plan, ΔCR = 20 pp | 0.441 | 0.080 | 0.45 / 0.08 |
| Gộp 37 task, K = 3, R = 3, double PRE, 10 pp | 0.578 | — | A19, mạnh hơn T-B một chút |

## 2. Phán quyết từng finding

Ký hiệu: **A** = nhận; **A-M** = nhận có sửa; **R** = bác; **L** = ghi vào giới hạn. Nơi áp dụng: `15` = báo cáo v2; `P2` = PREREG v2.

### RT5 (hội đồng, 10/10)

| ID | Phán quyết | Áp vào |
|---|---|---|
| RT5-01 dòng "AI soạn plan" | **A-M.** Bỏ khỏi bìa. Thay bằng một dòng công khai việc dùng công cụ AI (§11 của `15`). **Không che giấu** việc dùng AI. Hai sinh viên phải tự giải thích được Hình 1–2 và formulation | 15 |
| RT5-02 formulation | **A.** Viết lại §3 thành bài toán tối ưu có ràng buộc (ε, h), nối với selective prediction | 15, P2 |
| RT5-03 power | **A-M.** Xử lý theo RT2 (§3). Lỗi bơm là họ **phụ** (α 0.005), không phải co-primary như RT5 đề xuất, vì lỗi nhân tạo không thay được lỗi tự nhiên | 15, P2 |
| RT5-04 ví dụ thật | **A.** Ví dụ DEV ở §1.2 | 15 |
| RT5-05 nguồn REPORTED | **A.** Đã xong qua RT3: 22/22 VERIFIED (HCOMP chỉ ở mức abstract) | 15 |
| RT5-06 jargon | **A.** Hộp 6 thuật ngữ; phụ lục B; giảm chữ Anh | 15 |
| RT5-07 bảng phase dài | **A.** Gộp phần "đã xong" thành 1 dòng | 15 |
| RT5-08 roadmap partner lệch | **A.** Roadmap docx 10/07 đã cũ (3–4 model, ~10 task, E4 trên 45 task). `15` §6 thay thế nó. Owner báo partner | owner |
| RT5-09 KR theo ô hay theo tiêu chí | **A.** Thống nhất theo tiêu chí. Đã sửa `09` | 09 |
| RT5-10 ghi chú tái lập | **A.** Đưa vào P2: pin phiên bản, lưu log thô | P2 |

### RT4 (miền tài chính, giao thức chuyên gia)

| ID | Phán quyết | Áp vào |
|---|---|---|
| RT4-01 CR/KR dựa trên rubric + judge | **A.** Báo "mức đạt rubric FAB (CPA rà sửa)". Nhóm E chuyên gia kiểm mẫu với luật AGREE đăng ký trước | 15, P2 |
| RT4-02 "reperformance" dùng sai | **A.** EIR = Evidence-first Independent **Re-derivation**. AS 1105 chỉ dẫn cho recalculation và làm phép so sánh. Thêm AS 1201.05(c) và AS 1215 | 15, P2 |
| RT4-03 ACCEPT/REPAIR như AI tự quyết | **A.** Gọi là đề xuất. W1 kèm nhật ký thay đổi; người ký vẫn là con người | 15 |
| RT4-04 trọng số nghiêm trọng | **A** (phụ). Trọng số lấy từ nhóm D, đóng băng trong v2-C | P2 |
| RT4-05 phá ngầm vs phá có cảnh báo | **A** (phụ) | P2 |
| RT4-06 chi phí ESCALATE | **A** (phụ): số khối chuyển mỗi workpaper và precision của cảnh báo | P2 |
| RT4-07, -11, -14 | **L.** Dữ liệu mô phỏng; VAS vs US GAAP; panel nhỏ | 15 |
| RT4-08 sinh viên vừa xây vừa chấm | **A.** Trước khi đóng băng chỉ chấm tiêu chí DEV. Người đọc tiêu chí không sửa prompt (gộp với RT2-09). FAB MIT nên chia tiêu chí cho chuyên gia là hợp lệ | P2 |
| RT4-09 số học vs phi số học | **A** (phụ) | P2 |
| RT4-10, -12, -13 | **A.** Nguồn động lực; giảm thiên lệch khi hỏi chuyên gia; precision gate là kết quả phụ chính | 15, 16 |
| Part B: hai nhóm D/E, firewall, AC1, luật AGREE | **A.** Tóm tắt ở `15` §9. Phiếu cho nhóm D ở `16`. Phiếu chấm cho nhóm E làm sau, khi đã đóng băng | 15, 16 |

### RT3 (kiểm nguồn)

| Mục | Phán quyết |
|---|---|
| 22/22 VERIFIED | Gắn nhãn đã kiểm cho toàn bộ. HCOMP ghi "mức abstract"; **phải mở full text trước proposal** |
| "Rubric ẩn" có thể bị bác | **A.** Đổi thành "giữ khỏi method"; thêm rủi ro nhiễm (FAB công khai, MIT) |
| Nguồn gốc rubric | **A.** Rubric do AI soạn rồi CPA rà; không có IAA; judge của FAB là GPT-5.6 Luna (cùng họ backbone). Ghi vào §5 |
| Sửa trích dẫn | **A.** FinED theo bản ACL; Kamoi là survey; C&C là preprint v3; USC là workshop; ALCE do T. Gao viết |
| 8 nguồn phải cite | **A.** SpreadsheetBench, SheetCopilot, MT-Bench judge, Self-Refine, Tyen 2024, FinAuditing, AS 1201, AS 1215 / ISA 230 |
| Cameron & Miller không bao sign-flip | **A.** Thêm Canay, Romano & Shaikh (2017) |

### RT2 (phương pháp, power)

| ID | Phán quyết | Ghi chú |
|---|---|---|
| RT2-01 P(POSITIVE) thật | **A.** `15` §7 báo xác suất theo cả nhãn, không chỉ ΔCR. G-POWER phải mô phỏng cả nhãn | |
| RT2-02 kế thừa nhãn → RTM lệch giữa các cánh | **A, FATAL đã chặn.** Chấm lại đối xứng; PRE chấm 2 lần (cohort khớp); cánh giả B0-REJUDGE; E1 đo tỉ lệ request đổi theo từng cánh | Tăng chi judge ≈ $15–40 |
| RT2-03 NI 2 pp khó đạt | **A.** Giữ NIM = 2 pp. KR tính trên nhãn người xác nhận (census). Thêm giả thuyết phụ "KR thấp hơn" | |
| RT2-04 luật đếm nghiêm trọng | **A.** Chỉ bác khi chứng minh có hại (LB Δsevere > 0 trên nhãn người). Số đếm chỉ để mô tả | |
| RT2-05 G2/G3 quá chặt | **A-M.** G2 = ước lượng ≥ MME (5 pp) và LB80 > 0, dưới chấm đối xứng. G3 = luật dừng sớm, không ràng buộc | Owner xác nhận ở họp thầy |
| RT2-06 H2 gần như không bao giờ được kiểm | **A.** H2 chỉ cần H1 đạt phần ΔCR (vẫn là fixed-sequence) | |
| RT2-07 gộp PILOT + FINAL | **A.** Chốt trước: M* = M nếu route R-M GO, ngược lại M_R; S* = B2-LV. PILOT chạy sau v2-C ở R = 3. Không GREY rerun. Có phân tích riêng FINAL. Công khai rằng PILOT đã dùng cho G2 | Đây là thay đổi lớn nhất về thiết kế |
| RT2-08 nhiễm / judge cùng họ | **A.** Probe FRESH-NO-D và probe đọc thuộc rubric trên DEV; judge Sonnet có hiệu lực trên mục bất đồng; phiên build không có internet | |
| RT2-09 template DEV trùng FINAL; tuning lệch | **A.** Phản hồi tuning không dùng rubric (trừ điểm tổng DEV); tách vai; phân tích riêng sản xuất vs nhân sự | |
| RT2-10 chi phí H1 không cân | **A.** Cap token mỗi run; báo phân tích độ nhạy H1 cân chi phí với B5 | |
| RT2-11 suy luận cho Δ_hc | **A.** Dùng cùng kiểm định sign-flip; census ≈ 100–160 mục | Giờ người: chia cho 2 sinh viên (sau đóng băng) + nhóm E |
| RT2-12 test rời rạc | **A.** Exact là chính; mid-p và cluster-t là độ nhạy | |
| RT2-13 → RT2-19 | **A.** Đặc biệt RT2-17: cờ ESCALATE chỉ ghi trong F; W1 phải giống hệt W0 từng byte ngoài các khối đã sửa | |

### RT1 (novelty)

Xem §4.

## 3. Amendment A3 (áp vào PREREG v2-A/B/C; không đổi MME, NIM, δ*)

| ID | Nội dung |
|---|---|
| A3-01 | **Chấm đối xứng.** Bỏ kế thừa verdict ở mọi so sánh quyết định (E2, E3, E4). PRE chấm 2 lần; cohort FAIL/PASS chỉ gồm tiêu chí hai lần khớp. Thêm cánh giả B0-REJUDGE |
| A3-02 | **Tập xác nhận = PILOT + FINAL (37 task).** M*, S* chốt bằng luật ở trên. G3 thành luật dừng sớm (dừng nếu LB ΔKR > 0 hoặc ΔCR̂ ≤ 0). Không có thay đổi nào sau PILOT. Có phân tích riêng FINAL |
| A3-03 | **R = 3** cho bộ ba chính. **K_aug = 2** trên FINAL, cố định ngay. Route REPLAY nếu fidelity PB01 đạt, ngược lại CHEAP. Chỉ nâng lên K = 4 khi đếm FAIL khớp của FINAL (niêm phong) < 30 và còn ngân sách |
| A3-04 | **Luật nhãn.** Severity chỉ bác khi có hại. H2 chỉ cần H1 đạt phần ΔCR. "KR thấp hơn" là giả thuyết phụ có tên. Họ Holm phụ dùng α một phía 0.025 |
| A3-05 | **G2** = ước lượng ≥ 5 pp và LB80 > 0 (route M hoặc M_R), dưới chấm đối xứng |
| A3-06 | **Họ lỗi bơm (S-INJ).** 6 kiểu lỗi; 8 lỗi mỗi task FINAL; vị trí do phía đánh giá chọn từ các tiêu chí PASS khớp; chấm tất định; R = 2. α đồ hoạ: 0.02 cho lỗi tự nhiên, 0.005 cho lỗi bơm, có chuyển α (Bretz 2009). Nhóm chuyên gia D đánh giá độ thực tế của các kiểu lỗi |
| A3-07 | **Lớp người.** Census mọi mục bất đồng của H1/H2. KR tính trên nhãn người. Δ_hc suy luận bằng sign-flip. Nhóm chuyên gia E kiểm mẫu với luật AGREE / PARTIAL / DISAGREE |
| A3-08 | **Firewall.** Trước đóng băng, người chỉ chấm tiêu chí DEV. Người đọc tiêu chí không sửa prompt. Phiên build không có internet. Probe nhiễm trên DEV. So sánh riêng sản xuất vs nhân sự |
| A3-09 | **Metric phụ.** CR/KR có trọng số nghiêm trọng; phá ngầm vs phá có cảnh báo; tải ESCALATE và precision; tách số học / phi số học; cờ chỉ ghi trong F |
| A3-10 | **Đổi tên và quyết định.** EIR = Evidence-first Independent Re-derivation. a ∈ {ACCEPT, REPAIR, ESCALATE} là đề xuất cho người ký. W1 kèm nhật ký thay đổi |
| A3-11 | **Chi phí.** Cap token mỗi run. Phân tích độ nhạy H1 cân chi phí so với B-AGREE2 (≈ 2× chi phí B1), vì B5 đã tạm gác (A3-13). G-POWER mô phỏng cả nhãn |

**Ngân sách sau A3 (INFERENCE):**

| Gói | $ | Power ΔCR (10 / 15 / 20 pp) |
|---|---|---|
| Chuẩn+ (không có AUG) | ≈ $100–260 | 0.33 / 0.63 / 0.87 |
| Khuyến nghị (K_aug = 2) | ≈ $125–315 | 0.45 / 0.79 / 0.94 |

Các con số đã gồm phần thêm của RT1 (≈ +$5–20).
- Nếu vượt trần, cắt theo thứ tự: AUG → R của S*. B5 đã tạm gác.
- Không bao giờ cắt chấm đối xứng hay census.

## 4. RT1 (novelty)

**Claude tự kiểm:**
- SpreadsheetBench 2 (arXiv 2606.29955): VERIFIED. Task debugging chạy trên workbook có lỗi bơm. Task chỉ được chấm 1 "if every cell … matches the golden file (covering both target and non-target cells)".
- VeriFin (arXiv 2608.10213): VERIFIED. Unsat core "enabling targeted repair". Con số "từ chối 37–73 claim đúng" chỉ có trong full text, Claude chưa kiểm.
- Các nguồn còn lại của RT1 ghi "V, phản biện" trong `15` phụ lục C.

**Điểm novelty RT1 chấm:**

| Tình huống | Điểm |
|---|---|
| Hiện tại | 3/10 |
| Thắng H2 với thiết kế cũ | 5/10 |
| Áp 2 thay đổi và thắng | ≈ 6.5/10 |

Không có collision nào giết đề tài: chưa thấy công trình nào làm đủ chuỗi.

| ID | Phán quyết | Áp vào |
|---|---|---|
| RT1-01 Gap B sai (SpreadsheetBench 2, VeriFin, 2506.17282) | **A.** Bỏ Gap B. Thêm 4 dòng "không được nói". Khôi phục các dòng PREP-1 đã rơi | 15 |
| RT1-02 Giao thức có từ lâu (nhập liệu kép, N-version, certain fix) | **A.** Ghi rõ dòng dõi. Không claim giao thức. Chỉ claim (i) đo lường, (ii) so sánh chế độ có kiểm soát, (iii) hiện thực workbook + gate có kiểu + M_R | 15 |
| RT1-03 Gap A là phân tích lại dữ liệu công khai, dễ bị công bố trước | **A-M.** Thêm **E1b**: phân tích lại 450 run review công bố của FAB nếu bản phát hành có verdict từng tiêu chí. Chưa kiểm điều kiện này, phải kiểm trước. Làm ở phía đánh giá; người xây chỉ thấy số tổng hợp theo model và loại tiêu chí; chi tiết FINAL vẫn niêm phong | 15, P2 |
| RT1-04 Gap C là chuyển miền | **A.** Hạ Gap C xuống thành động lực. Đo hiệu ứng che W0 trong lưới, thay cho X1 riêng | 15 |
| RT1-05 H2 bị nhiễu: B2-LV thấy W0 | **A.** Thêm **B2-LV-BLIND**: cùng đơn vị, triage, gate và ngân sách, nhưng không thấy giá trị W0. Tạm gác B5. S* chốt trước vẫn là B2-LV. B2-LV-BLIND vào họ Holm phụ. Lưới thấy/mù × cục bộ/toàn bộ: {B2-LV, B2-LV-BLIND, M, MERGE} | 15, P2 |
| RT1-06 Thiếu baseline self-consistency | **A.** Thêm **B-AGREE2** và **NV-2of3**, dựng offline từ các run R = 3. Trên PILOT thêm khoảng 1 run B1 và 1 run FRESH mỗi task nếu cần | P2 |
| RT1-07 FRESH cùng backbone không độc lập | **A.** Tính độc lập nằm ở gate tất định với D. Thêm **RQ1b: lỗi chung**, tức tỉ số trùng lỗi theo loại tiêu chí. Trần CR(EIR) ≤ FFP, phân rã thành các thừa số, được đo ở E2 | 15, P2 |
| RT1-08 KR chỉ phủ ≈ 12 tiêu chí mỗi task | **A.** Thêm metric **dấu chân chỉnh sửa**: số ô đổi ngoài khối có bằng chứng và ngoài vùng rubric, đo bằng diff tất định, $0 | 15, P2 |
| RT1-09 A/B chỉ một thứ tự | **A.** Swap-and-agree: chỉ REPAIR khi hai thứ tự A/B cho cùng lựa chọn | 15, P2 |
| RT1-10 Câu chữ "reperformance" | **A.** Đã sửa cùng RT4-02 | 15 |
| RT1-11 Thiếu dòng data cleaning / spreadsheet QA | **A.** Đã thêm vào §4 của `15`. CR tương ứng repair recall; KR tương ứng negative flip rate | 15 |
| RT1-12 Kết quả âm phải báo theo từng ô của lưới | **A** | P2 |
| Change 1 (lỗi chung là đối tượng khoa học) | **A**, thành RQ1b. Chi ≈ $0–8 | 15, P2 |
| Change 2 (H2 thành lớp "không gây hại", M_R làm đại diện) | **A-M.** Giữ luật chốt M* theo route E2 (A3-02). Thêm **RQ3 / H-DNH**: M_R vs B1-NEW, KR thấp hơn và CR không kém hơn, là giả thuyết phụ có tên. Muốn đưa nó lên chính thì owner/thầy quyết ở họp | 15 |

**Bổ sung vào Amendment A3:**

| ID | Nội dung |
|---|---|
| A3-12 | **E1b, đo lường sớm.** CR/KR theo model từ các run review công bố (nếu có verdict từng tiêu chí). Lỗi chung từ E2 FRESH vs W0, cộng 1 seed FRESH thêm trên DEV + PILOT. Làm ở phía đánh giá; chỉ báo số tổng hợp |
| A3-13 | **Lưới chế độ soát xét.** Thêm B2-LV-BLIND; tạm gác B5. Họ Holm phụ = M* vs {B2-LV-BLIND, FRESH, MERGE-AGENT, NV-2of3, B-AGREE2}, α một phía 0.025 |
| A3-14 | **Swap-and-agree** trong adjudication |
| A3-15 | **Metric dấu chân chỉnh sửa** và precision của việc sửa |
| A3-16 | **H-DNH (RQ3):** M_R vs B1-NEW, ΔKR < 0 và ΔCR không kém hơn, là giả thuyết phụ có tên |

**Chi phí thêm của các mục RT1:** ≈ +$5–20. B2-LV-BLIND thay B5 nên gần như trung hoà chi phí. NV-2of3 và B-AGREE2 dựng offline.

## 5. Việc còn mở

1. Owner đọc HCOMP'26 bản đầy đủ: ACM DL chặn bot, người phải mở.
2. Hỏi khoa xem có cần duyệt đạo đức nghiên cứu khi có chuyên gia tham gia không.
3. Báo partner rằng roadmap docx 10/07 đã được `15` thay thế.
4. Sau họp thầy: viết PREREG v2-A/B kèm A3, rồi Sol review một vòng gộp (A1 + A2 + A3).
