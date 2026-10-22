# PHÁN QUYẾT PREP-1 + PHẢN HỒI REVIEW SOL 6.1 + AMENDMENT A1

**Ngày:** 2026-10-09. **Người viết:** Claude (plan owner).

**Đầu vào:**
- `PREP1/00_PREP1_REPORT.md` và `PREP1/01_SOL_REVIEW.md` (R01–R13);
- review thứ hai của Sol (`gpt-6.1-sol`, max thinking). Owner dán review này trong chat ngày 10/09; nó **chưa có trên đĩa**. Mã S1–S7 ở §2 là tóm tắt của Claude.

**Trạng thái:**
- Plan lõi lên **v3 (A1)**, vẫn DRAFT / EXECUTION HOLD.
- `01_PLAN_LOI_D4.md` và `02_REGISTRY_LOI_D4.md` đã sửa tại chỗ. Bản 10/08 nằm ở git commit `36deb1b`.
- Không chạy gì: không API, không Docker, không chấm điểm.

**Nhãn:** VERIFIED / REPORTED / INFERENCE / DRAFT-PARAM, như trong plan.

---

## 0. Kết luận ngắn

1. **PREP-1: ACCEPTED, PASS WITH ISSUES.** Claude đồng ý với verdict của controller.
   - Nhận cả 13 finding R01–R13. Không finding nào giết D4.
   - Thiếu sót bổ sung (từ review Sol 6.1): T1 bỏ sót RARR, CRITIC, Verify-and-Edit, và luật KILL "một paper phải có đủ mọi bước" quá dễ qua. Phần này đi vào PREP-1b (file `05`).
2. **Review Sol 6.1: CÓ update baseline.** Nhận 6/7 điểm, nhận một phần 1 điểm (S4). Các thay đổi chịu lực:
   - **B2 → B2-LV:** kiểm chứng cục bộ W0 bằng D theo kiểu RARR/CRITIC, cùng hợp đồng bằng chứng, cùng gate và cùng ngân sách với M. Đây là đối thủ có thể "giết" claim ưu thế của M.
   - **MERGE-AGENT:** agent thấy W0 + W_fresh + D rồi gộp. Thay NAIVE-MERGE (không có D) trong họ contrast.
   - **Cánh M_R = EIR trên bản đã review (W_B1).** Đây là cách đúng để khai thác tính bổ sung Sol nêu ở S4. Chi phí incremental chỉ là một phiên adjudication mỗi task.
   - **Luật E4 loại trừ nhau:** harm được xét trước; có biên KR; xác nhận trước đối thủ mạnh S* bằng fixed-sequence H1 → H2.
   - **Suy luận:** sign-flip theo task (wild cluster bootstrap áp H0) và CI bằng nghịch đảo kiểm định. Bootstrap percentile chuyển thành sensitivity.
   - **Power:** gate G-POWER trước FINAL; R = 2 cho bộ ba chính; nhánh augmentation đăng ký trước, owner quyết.
   - **Hợp đồng bằng chứng có kiểu** (VALUE / COMPUTED / TEXT) và audit độ chính xác của gate.
   - **Ablation:** bỏ cặp trùng ABL-PRES/ABL-ESC, thay bằng 3 ablation khác nhau thật. Thêm miss funnel, ACCEPT_SCOPED và workload escalation.
3. **Chi phí lõi ≈ $55–165** gồm 20% dự phòng (INFERENCE; trước là $50–125). Nhánh AUG (contingent) thêm ≈ $30–85.
   - **Giờ người ≈ 25–35 giờ mỗi người** (trước 15–25). Đây là ràng buộc thật, không phải tiền.

---

## 1. Phán quyết PREP-1

### 1.1 Kiểm riêng của Claude (10/09)

| Kiểm | Kết quả | Nhãn |
|---|---|---|
| Split | DEV = mfg_01 (8); PILOT = mfg_03 + stf_01 (15); FINAL = mfg_02 + stf_02 + stf_03 (22). Khớp kỳ vọng ngày 10/07 | VERIFIED (SPLIT_REPORT) |
| $/run của luna | median ≈ $0.015–0.087 khi re-price profile terra/sol/opus. Mức giữa thấp hơn giả định trong plan | INFERENCE (T7) |
| **Bộ D (mới)** | 1,029 file trên 6 binder: 684 PDF, 336 xlsx, 3 csv, 5 txt, 1 docx. **684/684 PDF có object `/Font`, 0 PDF có image XObject** → có lớp text. Chất lượng trích xuất chưa kiểm | Số đếm VERIFIED (quét byte); trích xuất NOT VERIFIED |
| RARR / CRITIC trong collision table | 0 dòng | VERIFIED |

**Hệ quả:**
- Kiểm citation tất định là khả thi.
- Khoảng 1/3 bằng chứng là xlsx, nên làm được citation có địa chỉ ô và kiểm phép tính (COMPUTED, §2.3 plan).

### 1.2 Xử lý R01–R13

| ID | Xử lý | Nơi |
|---|---|---|
| R01 | G1(a) tính theo **cả hai** quy ước: /45 (UNDETERMINED tính FAIL) và /44 (loại task đó). PASS khi cả hai ∈ [9, 17]. Ghi đối chiếu với 28.89% = 13/45 của paper | plan §6.2 |
| R02 | E0 có bước audit mount và quyền đọc **trước** mọi call chính | PREREG v2-A |
| R03 | Ghim slug, provider/tag/tier, `allow_fallbacks = false`. E0 kiểm route và effort thực tế được trả về | v2-A |
| R04 | Freeze caller của judge trong v2-A: override route, k = 3, retry, fingerprint, receipt. Code chỉ viết ở pha E1 | v2-A |
| R05, R13 | W0 = artifact phát hành cố định. Limitation: không biết model/attempt nào sinh W0; không claim gì về sampling | plan §8 |
| R06 | Freeze `max_tokens` tường minh và ghi config thực truyền ở E0 | v2-A |
| R07 | Ngân sách theo đúng tier. E0 đo mọi loại phí. Giá thiếu ≠ 0 | v2-A; plan §9 |
| R08 | Viết prior work theo cơ chế. Bỏ mọi câu "first". Bổ sung PREP-1b T1b | plan §1.4 |
| R09 | `:batch` chỉ dùng sau khi kiểm ở E0/E1 (đã có), cộng receipt cho suffix chính xác | v2-A |
| R10 | Ký split và prereg khi freeze. Owner ký trần | plan §11 |
| R11, R12 | Sửa skill facts và đồng bộ tham chiếu ở pha được phép | PREP-1b T11 |

---

## 2. Review Sol 6.1: chấp nhận / bác từng điểm

| ID | Điểm của Sol (tóm tắt) | Quyết định | Lý do / thay đổi | Mục A1 |
|---|---|---|---|---|
| S1 | Luật E4 chồng nhau: CI ΔCR [1, 4] pp vừa POSITIVE vừa NEGATIVE; POSITIVE vẫn nhận UB(ΔKR) = +8 pp | **ACCEPT** | Đúng, đây là lỗi logic. Các nhãn giờ loại trừ nhau theo thứ tự ưu tiên, harm xét trước. POSITIVE cần ΔCR điểm ≥ MME và UB(ΔKR) ≤ NIM_KR | A1-01 |
| S2 | Bộ baseline đông nhưng thiếu đối thủ có thể giết M: kiểm chứng cục bộ W0 bằng D, có gate, cùng ngân sách; merge có D; luật collision quá dễ | **ACCEPT** | B2 → B2-LV; thêm MERGE-AGENT; S* được xác nhận qua fixed-sequence; luật "component dominance"; PREP-1b T1b | A1-02 → A1-05 |
| S3 | FINAL chỉ có 22 task / ≈ 34 lỗi, MDE 19–24 pp, trong khi MME = 5 pp | **ACCEPT** | Thêm G-POWER trước FINAL; R = 2 cho M*, B1-NEW, S*; nhánh AUG đăng ký trước, owner quyết. MME giữ 5 pp vì là ngưỡng ý nghĩa thực chất, không chỉnh theo power | A1-06 |
| S4 | G2 có thể loại nhầm một phương pháp khai thác tính bổ sung (ví dụ: B1 sửa 40, FRESH sửa 35, chung 15) | **PARTIAL** | Xem chi tiết ngay dưới bảng | A1-07 |
| S5 | Citation gate chỉ kiểm tồn tại; số đúng nhưng sai năm/đối tượng/đơn vị vẫn qua; số dẫn xuất bị loại oan | **ACCEPT** | Hợp đồng bằng chứng có kiểu VALUE / COMPUTED / TEXT, dùng chung cho M, M_R và B2-LV. Thêm audit độ chính xác của gate | A1-08 |
| S6 | Điểm mù common-mode; ACCEPT cần ghi rõ phạm vi; spec alignment; ABL-PRES ≡ ABL-ESC; workload escalation | **ACCEPT** | Xem chi tiết dưới bảng | A1-09 → A1-11 |
| S7 | Mẫu số 44 chưa xác nhận; route/vote chưa có; mount chưa kiểm; PRE của các mục quyết định; năng lực người chấm; p bootstrap chưa hiệu chuẩn | **ACCEPT** | Sign-flip theo task + CI nghịch đảo; người chấm xác nhận cả PRE lẫn POST; calibration người chấm; Sol review script thống kê trước v2-C | A1-12, A1-13 |

**Chi tiết S4 (PARTIAL):**
- Ví dụ của Sol **không áp dụng cho M**. M chỉ chọn giữa W0 và W_fresh, và không bao giờ thấy các sửa của B1.
  - Vì vậy CR_M ≲ FFP, cộng phần tái tổ hợp block, vốn hiếm.
  - Suy ra H_CR = FFP − CR_B1 ≥ 0 gần như là điều kiện cần để ΔCR(M − B1) > 0. Giữ route H_CR cho M.
- Nhưng tính bổ sung Sol nêu là có thật. Cách khai thác nó là **M_R = EIR trên W_B1**. Route G2 thứ hai cho M_R được đăng ký **trước** E2.
- Với chính ví dụ của Sol: G_R = 20/100 = 0.20, nên route M_R qua.

**Chi tiết S6:**
- Claude đã kiểm và xác nhận: ABL-PRES và ABL-ESC cho ra cùng W1.
  - Trong M, block có forced_choice = W0 thì là ACCEPT. Vì vậy mọi block UNRESOLVED đến từ adjudication đều có forced_choice ≠ W0.
  - Áp forced_choice ở UNRESOLVED do đó ≡ áp mọi forced_choice.
  - Hai ablation chỉ khác nhau ở block không có forced_choice (ALIGN_AMBIGUOUS, vượt hạn mức, INFRA), và ở đó cả hai đều giữ W0.
- Thay bằng ba ablation: ABL-NOGATE, ABL-NOCHECK, ABL-SELFCONF.
- Thêm ACCEPT_SCOPED, miss funnel F0–F6, spec alignment cộng audit trên DEV, và metric workload.

### 2.1 Điểm Claude bác hoặc làm khác Sol

Owner quyết nếu Sol không đồng ý sau một vòng.

- **D1 (S4):** không đổi gate H_CR của M sang FSRM. Lý do ở §2. FSRM trở thành route của M_R.
- **D2 (S2):** chọn S* trên PILOT, không trên DEV. DEV chỉ có 8 task, khoảng 12 lỗi, quá nhiễu. Nếu không đối thủ nào đủ điều kiện, S* = B2-LV.
- **D3 (S6):** công thức khác nhau nhưng cho cùng giá trị chỉ được **báo cáo** (danh sách LATENT), không adjudicate. Bằng chứng không phân biệt được hai công thức cho cùng một giá trị.
- **D4 (S3):** không hạ MME theo power, cũng không nâng MME cho dễ đạt. Giữ 5 pp và báo MDE thật.

### 2.2 Bổ sung của Claude (Sol không nêu)

- **BLIND-CHECK trên DEV:** một phiên riêng đoán phương án nào là bản "tái dựng". Accuracy ≈ 50% nghĩa là việc ẩn nguồn có tác dụng.
- **Báo P(chọn A):** để phát hiện thiên vị vị trí.
- **Test B3 bằng lỗi số học bơm vào** bản sao W0 của DEV: B3 phải sửa được 100%, để B3 không phải một baseline rơm.
- **Chain B5 3 vòng:** lấy output sau vòng 2 và vòng 3 từ cùng một chain, để khớp ngân sách cho cả M lẫn M_R mà không phải chạy thêm.

---

## 3. Amendment A1: danh sách thay đổi (đã áp vào 01/02)

| Mã | Nội dung | Vị trí |
|---|---|---|
| A1-01 | Nhãn E4 loại trừ nhau; IUT hai endpoint; MME 5 pp; NIM_KR 2 pp; ba câu hỏi báo riêng | plan §7.5 |
| A1-02 | B2 → B2-LV (RARR/CRITIC-style, cùng contract + gate, ngân sách ≤ 1.2 × cost_M*) | registry §1; plan §3 |
| A1-03 | Thêm MERGE-AGENT. NAIVE-MERGE chỉ còn mô tả | registry §1–§2 |
| A1-04 | S* chọn trên PILOT; fixed-sequence H1 → H2; họ Holm chỉ gồm đối thủ thật | plan §7.4–§7.5; registry §3 |
| A1-05 | Ngân sách tuning ngang nhau; chain B5; test B3 + điều kiện mở tie-out | plan §7.3; registry §1 |
| A1-06 | G-POWER, R = 2, nhánh AUG | plan §7.6 (mới), §8 |
| A1-07 | Cánh M_R; G2 hai route; G3 chọn M* | plan §2.7 (mới), §7.2, §7.4 |
| A1-08 | Hợp đồng bằng chứng có kiểu + audit gate | plan §2.3 |
| A1-09 | ACCEPT_SCOPED; miss funnel; FA / coverage / workload | plan §2.5, §5 |
| A1-10 | Spec alignment bổ sung + audit alignment trên DEV + danh sách LATENT | plan §2.2, §7.3 |
| A1-11 | Ablation NOGATE / NOCHECK / SELFCONF; BLIND-CHECK; P(chọn A) | registry §2; plan §5 |
| A1-12 | Suy luận sign-flip + CI nghịch đảo; bootstrap percentile → sensitivity; Sol review script | plan §8.1 |
| A1-13 | Người chấm xác nhận PRE + POST; calibration người chấm; κ; G1(a) hai quy ước | plan §6 |
| A1-14 | Chi phí và giờ người | plan §9 |

---

## 4. Chi phí và giờ người (INFERENCE; E0 đo $/run thật)

| Hạng mục | Trước (10/08) | A1 |
|---|---:|---:|
| Agent run (tương đương) | ≈ 480–585 | ≈ 680–815 |
| Agent $ (kịch bản $0.02 / $0.06 / $0.10 mỗi run) | $10–72 | $14–82 |
| Judge chính (gpt-5.6-luna) | ≈ $27 | ≈ $20–45 (thấp nếu dùng `:batch`) |
| X5 (Sonnet 5.5) | $4–6 | $8–10 |
| **Tổng lõi (+20%)** | **$50–125** | **≈ $55–165** |
| AUG (contingent, K_aug = 2) | — | +$30–65 (replay) / +$50–85 (completion mới) |
| Giờ người (2 người chấm) | 15–25 h/người | **≈ 25–35 h/người** |
| Lịch thực thi E0 → E4 | 2–2.5 tuần | ≈ 3 tuần |

**Trần đề xuất:**

| Tầng | Gồm | Trần |
|---|---|---:|
| T0 | E0 + E1 + E2 | $25 |
| T1 | DEV + E3 | $80 |
| T2 | E4 | $70 |
| T3 | AUG (chỉ khi owner chọn AUG-ON) | ≤ $85 |

**Núm cắt giảm khi thiếu giờ người** (owner chọn **trước** khi có kết quả liên quan):
1. X5 ở G3: 20 + 20 thay vì 30 + 30.
2. Bỏ timed-workload sample; chỉ đếm số block.
3. Audit alignment do 1 người chấm.

---

## 5. Owner cần quyết

| Mã | Quyết định | Khi nào |
|---|---|---|
| OD-1 | Trần T0/T1/T2 (T3 để sau) | Trước E0 |
| OD-2 | Giờ người ≈ 25–35 h/người: chấp nhận, hay chọn núm cắt nào | Trước E0 |
| OD-3 | Chạy PREP-1b ($0, file `05`) | Ngay |
| OD-4 | AUG-ON / AUG-OFF | Ở G-POWER, trước khi mở FINAL |

---

## 6. Bước tiếp

1. **[Owner]** Chạy PREP-1b bằng `05_PROMPT_SOL_PREP1B_ADDENDUM.md` ($0).
2. **[Claude, phiên sau]** Viết PREREG v2-A (E0 + E1) và v2-B (E2, hai route), có tích hợp A1 và R01–R13. Bước này làm song song với PREP-1b.
3. **[Sol]** Bắt lỗi **một vòng gộp** trên A1 + v2-A + v2-B, để không tốn thêm vòng.
4. Ký và freeze → owner nạp key T0 → Luna chạy E0 → E1 → E2.

---

## 7. Lời nhắn gửi Sol (dán kèm zip)

> **Gửi Sol:** Claude đã phán quyết PREP-1 là ACCEPTED, PASS WITH ISSUES, và nhận cả R01–R13.
>
> Review 6.1 của Sol dẫn tới **Amendment A1** (file `04` §2–§3; `01`/`02` đã lên v3):
> - Nhận S1, S2, S3, S5, S6, S7.
> - S4 nhận một phần. Ví dụ tính bổ sung không áp cho M, vì M chỉ chọn giữa W0 và W_fresh. Nó được khai thác bằng cánh mới M_R = EIR trên W_B1, với route G2 riêng đăng ký trước.
> - Bốn điểm Claude làm khác Sol: D1–D4 (§2.1).
>
> Nhờ Sol bắt lỗi một vòng, gộp A1 với PREREG v2-A/B khi Claude gửi, theo format `[ID] | severity | file:section | issue | fix | consequence`. Ưu tiên kiểm:
> - (a) nhãn E4 và NIM_KR = 2 pp;
> - (b) suy luận sign-flip / CI nghịch đảo;
> - (c) luật chọn M* và S*, xem có rò FINAL không;
> - (d) độ công bằng của B2-LV và MERGE-AGENT.
