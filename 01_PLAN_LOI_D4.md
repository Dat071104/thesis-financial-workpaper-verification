# PLAN LÕI D4 (DRAFT / EXECUTION HOLD)

**Ngày:** 2026-10-08. **Người viết:** Claude (plan owner). **Căn cứ:** `FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07/01_FINAL_ADVISOR_BRIEF.md` (Sol).

**Trạng thái:**
- Mọi pha **HOLD**, kể cả PREP-1.
- File này là DRAFT, chưa ký freeze. Khi owner mở lại, các mục §4–§9 được chép gần nguyên văn thành `PREREG_V2_A_E1` (E0 + E1), `PREREG_V2_B_E2` và `PREREG_V2_C` (freeze M + E3 + E4).
- File này thay thế, với vai trò kế hoạch, cho `FAB_D4_HANDOFF_SOL_2026-10-07/01_KE_HOACH_D4_V2_CLAUDE.md`.

**Nhãn:**
- **VERIFIED**: đã kiểm trên file local hoặc bảng giá công khai.
- **INFERENCE**: ước tính.
- **DRAFT-PARAM**: tham số Claude chọn. Chỉ được chỉnh trên DEV, và phải chỉnh trước khi freeze.

---

## 1. Phạm vi và claim

1. **Bài toán:** V(W0, D, P; backbone, tools, budget) → (F, W1, a).
   - Rubric, gold, prior score, grader report, annotation và mọi bảng dẫn xuất từ rubric chỉ dùng để đánh giá. Không bao giờ vào M, baseline hay demo.
2. **Backbone:** `gpt-6-luna`, effort `medium`, cho **mọi** điều kiện agent trong thí nghiệm.
   - Ghim model ID, provider route và tham số. Ghi lại cấu hình thực tế.
   - Đây không phải executor Luna của Codex, và effort của executor không đổi.
3. **Claim lõi:** EIR có tạo lợi thế correction–corruption và chất lượng–chi phí so với các baseline mạnh hay không. Phạm vi: gpt-6-luna, FAB, các task đã đăng ký, ngân sách đã đo.
   - Kết luận ∈ {POSITIVE, NEGATIVE, INCONCLUSIVE, BLOCKED}. Không định trước kết quả dương.
4. **Không claim:**
   - nguyên lý xác minh độc lập là mới;
   - CR/KR là metric mới;
   - novelty chỉ vì setting tài chính hoặc vì tích hợp nhiều block;
   - ρ ≈ −0.83 là bằng chứng anchoring;
   - ablation từng thành phần chứng minh interaction;
   - FAB PASS nghĩa là toàn bộ workbook đúng;
   - khái quát hoá sang model khác, loại task khác, hoặc cơ chế nhân quả. Các claim này chỉ có nếu chạy mở rộng X1–X4.
5. **Không fallback tự động.** Nếu luna trượt G2 hoặc G3 thì dừng nhánh M và báo kết quả. Đổi sang terra hay model khác là quyết định riêng của owner, kèm prereg riêng.

---

## 2. Đặc tả M (EIR): thuật toán

**DRAFT-PARAM** được đánh dấu †. Chỉ chỉnh trên DEV và freeze ở v2-C.

### 2.1 Bước 1: tái dựng (FRESH)

- **Đầu vào:** template completion chính thức của FAB (T), D, P. Instruction = system prompt completion của FAB, cộng đúng một câu cố định: *"Reconstruct the workpaper independently from the evidence."*
- **Một lượt duy nhất mỗi task.**
  - Lượt chạy đầu tiên có workbook hợp lệ được dùng.
  - Lỗi hạ tầng (không có workbook nộp) được chạy lại tối đa 1 lần.
  - Không bao giờ chọn lượt theo kết quả.
- **Đầu ra:** W_fresh. Đây chính là output của điều kiện FRESH.

### 2.2 Bước 2: căn hàng → Δ (tất định, không dùng LLM)

1. Cả W0 và W_fresh được recalc bằng LibreOffice (cùng pipeline của grader). Mọi so sánh dùng **giá trị đã tính**.
2. **Khớp sheet:** theo tên sheet của template.
3. **Khớp hàng:**
   - **Khoá hàng** = (sheet, giá trị của các cột khoá) †. Cột khoá được suy từ **template** (header và cột nhãn), không từ rubric.
   - **Hàng cố định** của template: khoá = (sheet, chỉ số hàng).
   - **Khoá trùng:** gắn hậu tố theo thứ tự xuất hiện. Nếu thứ tự không ổn định giữa hai bản thì gắn `ALIGN_AMBIGUOUS`.
   - **Hàng chỉ có ở một bản:** discrepancy loại `ROW_ADDED` hoặc `ROW_MISSING`.
4. **So ô:**
   - **Số:** khác nhau khi |a − b| > 0.5 × 10^(−d), với d = số chữ số thập phân hiển thị theo định dạng ô (mặc định 2) †.
   - **Ngày:** chuẩn hoá về ISO trước khi so.
   - **Text:** chuẩn hoá khoảng trắng và chữ hoa/thường trước khi so.
   - Công thức khác nhau nhưng giá trị bằng nhau thì **không** tính là discrepancy.
5. **Block:**
   - Gom discrepancy thành **block** = thành phần liên thông theo hai quan hệ: cùng hàng, hoặc phụ thuộc công thức trong workbook (precedent/dependent).
   - Block là đơn vị quyết định **nguyên tử**. Một ô chỉ thuộc một block, nên không có xung đột chồng lấn.
   - Block chứa ô `ALIGN_AMBIGUOUS` → `UNRESOLVED`, giữ W0.

### 2.3 Bước 3: adjudication

- **Phiên agent mới,** cùng backbone, harness và tool như B1-NEW.
- **Agent thấy:** P, D, và danh sách block dạng văn bản chuẩn hoá (vị trí, ngữ cảnh hàng, giá trị A, giá trị B).
- **Agent không thấy** file W0 hay file W_fresh.
- **Ẩn nguồn:** A/B gán ngẫu nhiên cho từng block, seed = hash(task_id, block_id, 20261008). Định dạng số được chuẩn hoá để giảm dấu vết.
  - Văn phong của text vẫn có thể lộ nguồn. Ghi vào limitations.
- **Chia lô:** tối đa 10 block mỗi lô †, tối đa 6 lô mỗi task †. Block vượt hạn mức → `UNRESOLVED`, có log.
- **Schema output cho mỗi block:**
  - `forced_choice ∈ {A, B}`: **bắt buộc có**, kể cả khi abstain;
  - `verdict ∈ {A_SUPPORTED, B_SUPPORTED, BOTH_UNSUPPORTED, CANNOT_DETERMINE}`;
  - `evidence_level ∈ {STRONG, WEAK, NONE}`;
  - `self_confidence ∈ {HIGH, MEDIUM, LOW}`;
  - `citations[]`: mỗi citation gồm file, trang/sheet, ô/dòng, trích ≤ 300 ký tự.
- **Kiểm citation (tất định):**
  - file phải thuộc D;
  - đoạn trích (đã chuẩn hoá) phải có trong text trích xuất của file/trang đó;
  - với số: giá trị ủng hộ lựa chọn phải xuất hiện trong đoạn trích.
  - Citation trượt kiểm → `evidence_level` bị hạ một bậc.

### 2.4 Bước 4: chính sách sửa (preservation)

**Lớp phép sửa:** chỉ **chọn A/B theo block**. Không tạo giá trị thứ ba. Chọn trước thí nghiệm.

**Luật:**

| Điều kiện | Kết quả block | Workbook |
|---|---|---|
| Chọn bản ≠ W0, verdict ủng hộ bản đó, `evidence_level` = **STRONG** sau kiểm | **REPAIR**: ghi giá trị và công thức của bản fresh | Thay đổi |
| Chọn W0 | **ACCEPT** | Giữ nguyên |
| Mọi trường hợp còn lại | **UNRESOLVED** | Giữ W0, gắn cờ |

**Apply patch:**
1. Ghi block vào bản sao W0.
2. Recalc.
3. Kiểm hợp lệ: mở được; không phát sinh lỗi `#REF!`/`#VALUE!` mới; cấu trúc sheet/cột không đổi, ngoài các hàng của block `ROW_ADDED`.
4. Kiểm trượt → hoàn nguyên block đó, đổi thành `UNRESOLVED (PATCH_FAIL)`.

### 2.5 Bước 5: quyết định a

- **Mức block:** ACCEPT / REPAIR / UNRESOLVED.
- **Mức workbook:**
  - ESCALATE nếu có ≥ 1 block UNRESOLVED (các repair khác vẫn được giữ);
  - không có UNRESOLVED nhưng có REPAIR → REPAIR;
  - còn lại → ACCEPT.
- **F** = danh sách block, mỗi block kèm vị trí, giá trị trước/sau, quyết định, citation.

### 2.6 Lỗi và kết thúc (fail-closed, dùng cho mọi điều kiện)

- **Lỗi một lô adjudication:** chạy lại 1 lần. Vẫn lỗi → các block của lô thành UNRESOLVED (`INFRA`).
- **Run không nộp workbook hợp lệ:** output := W0, status = `INFRA_FAIL`.
- **Giới hạn gọi model:**
  - mỗi run agent: `max_model_calls` = 200 (như FAB);
  - adjudication: 60 mỗi lô †.

---

## 3. Điều kiện lõi

Định nghĩa đầy đủ, quyền truy cập và log ở `02_REGISTRY_LOI_D4.md`.

**Điều kiện:**
- M;
- B0;
- B1-NEW;
- FRESH;
- B2;
- B4E + NAIVE-MERGE (offline);
- B5 (budget-matched);
- B3 (numeric).

**Phân tích offline:**
- ablation preservation: áp mọi `forced_choice` của M;
- ablation escalation: buộc chọn ở mọi block UNRESOLVED;
- OMP (chỉ chẩn đoán).

**Công bằng giữa các điều kiện:**
- Mọi điều kiện agent dùng cùng model ID, effort, provider đã ghim và harness.
- Trong E3 và E4, mỗi điều kiện có run riêng. Thứ tự (task × điều kiện) được xáo bằng seed 20261009 và chạy xen kẽ trong một cửa sổ thời gian.
- Không dùng lại run của E2 trong E3.

---

## 4. Dữ liệu, split, niêm phong

1. **Lõi K = 1:** chỉ W0 chính thức của FAB. Không thêm lỗi tổng hợp.
2. **Split:**
   - Chỉ dùng metadata. Luật và seed như trong PREP-1 T4 (seed 20261007).
   - Kỳ vọng DEV = 1 binder manufacturing (8 task), PILOT = 1 + 1 (15), FINAL = 1 manufacturing + 2 staffing (22).
   - Khi mở pha, số task được kiểm lại trước khi ký.
3. **Vai trò từng split:**
   - **DEV:** build và debug; prompt B2; script B3; tham số †; codebook.
   - **PILOT:** E2, E3, gate đầu tư. Không bao giờ vào headline xác nhận.
   - **FINAL:** chỉ chạy sau freeze v2-C.
4. **Niêm phong FINAL.**
   - **Phạm vi:** mọi trường kết quả, gồm score, report, annotation, bảng chuyển trạng thái, verdict của judge, trường outcome trong trajectory, và log adjudication của FINAL.
   - **E1** cần PRE của 45 W0 để calibration. Phần FINAL do một **tiến trình evaluator tách biệt** chấm:
     - task-level ghi vào `SEALED_FINAL/`;
     - tiến trình chỉ trả về các số tổng hợp đã khai báo trước: tổng strict, partial trung bình, flip rate gộp.
   - **Log đọc:** ghi quyền đọc và **nội dung thực tế đã đọc**. Hash không chứng minh được là không rò.
   - **Ai được xem gì:**
     - phiên build M chỉ thấy số tổng hợp của PILOT;
     - nhãn phân tầng dẫn xuất từ rubric chỉ dành cho evaluator và analyst.
5. **Sau khi mở FINAL:**
   - không đổi model, prompt, tham số, gate, ngưỡng, eligibility, hay luật chọn run;
   - bug thực thi → amendment fail-closed, báo phạm vi ảnh hưởng, không tuning.

---

## 5. Metric

**Ký hiệu:**
- z ∈ {0, 1} là verdict theo đồng thuận của judge cho tiêu chí (i, k);
- z0 = W0 (PRE); zR = B1-NEW; zF = FRESH; zX = điều kiện X.

**Eligible:** tiêu chí có verdict hợp lệ ở PRE và ở **mọi** điều kiện của contrast đang xét. Đây là tập cặp chung.

**Định nghĩa:**

| Metric | Công thức |
|---|---|
| CR_X | P(zX = 1 \| z0 = 0) |
| KR_X | P(zX = 0 \| z0 = 1) |
| Residual_X | 1 − CR_X, trên cùng cohort |
| FFP | P(zF = 1 \| z0 = 0) |
| FSRM_cond | P(zF = 1 \| z0 = 0, zR = 0) |
| FSRM_count | #(z0 = 0, zR = 0, zF = 1) |
| H_CR | FFP − CR_B1 = [#(zF=1, zR=0) − #(zF=0, zR=1)] / #(z0 = 0), trên cùng tập lỗi eligible |

**Lưu ý:**
- FFP ≠ FSRM_cond.
- H_CR là chẩn đoán và gate đầu tư, **không** phải trần của M.

**Bắt buộc báo cáo:**
- số đếm và mẫu số;
- ma trận chuyển trạng thái thô;
- strict/partial theo eligibility chính thức;
- chi phí full và chi phí incremental;
- usage (token, call, tool, thời gian).

**Theo claim:**
- risk–coverage và AURC chỉ khi claim quyết định chọn lọc;
- detection P/R chỉ khi matcher đã được định nghĩa và kiểm.

**Thiếu dữ liệu:**
- CR/KR tính trên toàn cohort eligible, kể cả task ESCALATE.
- UNSCORED, PRE không ổn định, INFRA_FAIL: báo số lượng và coverage.
- **Phân tích chính** coi INFRA_FAIL là output = W0 (giữ trong mẫu).
- **Hai sensitivity:**
  - (a) loại task có INFRA_FAIL ở bất kỳ điều kiện nào;
  - (b) cận xấu nhất cho M: UNSCORED tính FAIL cho M và PASS cho đối thủ.

---

## 6. Evaluator: G1 và X5 tối thiểu (lõi)

### 6.1 Chính sách judge (E1)

- **Judge chính:** gpt-5.6-luna, prompt chính thức trong `judge.py`.
- **Route:** OpenRouter, trừ khi owner mở key trực tiếp. Gắn nhãn "không phải route chính thức", nên không claim parity.
- **Vote:** k = 3 cho mọi request PRE.
  - Phiếu hợp lệ = verdict parse được, sau tối đa 1 retry.
  - Đồng thuận = ≥ 2 phiếu hợp lệ giống nhau. Không đạt → `NO_CONSENSUS` → tiêu chí UNSCORED.
- **POST:** dùng fingerprint gating; request không đổi so với PRE thì kế thừa verdict PRE.
- **Flip rate** = trung bình theo request của (số cặp phiếu bất đồng / 3), tức ước lượng P(hai lần gọi khác nhau). Tính riêng cho tiêu chí ngữ nghĩa và tiêu chí số.
  - Flip ngữ nghĩa > 10% → mọi request POST ngữ nghĩa **có thay đổi** dùng k = 3, ở mọi điều kiện, và ước tính lại chi phí.
  - Ngược lại → POST dùng 1 phiếu, cộng xác nhận tuần tự (lệch PRE thì gọi thêm 2 phiếu).
- **Pseudo-transition (δ_noise):** chấm PRE lại một lần nữa (k = 3) trên W0 của DEV + PILOT. δ_noise = tỉ lệ tiêu chí có verdict đồng thuận đổi giữa hai lần chấm.
  - **Chỉ là sai số đo.** Không bao giờ dùng làm biên an toàn.

### 6.2 Gate G1 (calibration screen, không phải parity)

PASS khi đủ cả ba điều kiện:
- **(a)** strict tính trên 44 task đủ điều kiện (bỏ task `je_risk` UNDETERMINED) ∈ [9, 17].
  - Cơ sở: 13/45 ≈ 12.7/44; độ lệch chuẩn nhị thức ≈ 3.0; dải ≈ ±1.4 SD.
- **(b)** partial trung bình lệch ≤ 3 pp so với 87.34.
- **(c)** human check: 30 tiêu chí ngữ nghĩa của DEV + PILOT, phân tầng 15 PASS / 15 FAIL theo judge.
  - 2 người chấm mù chấm độc lập.
  - Tỉ lệ khớp với judge ≥ 0.80, và cận dưới Clopper–Pearson một phía 80% ≥ 0.70 (tức ≥ 24/30).

**Ngoại lệ:**
- (a)/(b) trượt → thử lại một lần với k = 3 cho mọi request.
- Vẫn trượt, hoặc (c) trượt → `BLOCKED_EVALUATOR`. Đây không phải NO-GO khoa học của M, và **không** tự mở nhánh F-DET.

### 6.3 X5 tối thiểu (J01), dùng ở G2, G3, E4

**Judge thứ hai:**
- `anthropic/claude-sonnet-5.5`: khác họ, giá $2/$10 (VERIFIED bảng giá 10/07).
- Dùng cùng prompt judge của FAB, 1 phiếu, 1 retry.
- Che: tên điều kiện, model, nguồn, verdict trước, score trước.
- Là kiểm độ nhạy, **không phải ground truth**.

**Mẫu cho mỗi contrast quyết định:**
- **Mục bất đồng:** tiêu chí mà hai điều kiện cho POST verdict khác nhau, trên cohort lỗi (cho CR) hoặc cohort đúng (cho KR).
  - ≤ 60 mục → census.
  - > 60 → ngẫu nhiên phân tầng theo hướng (X tốt hơn / Y tốt hơn), 30 + 30, ghi trọng số.
- **Đối chứng:** 20 mục đồng thuận (cùng verdict) để kiểm độ ổn định.
- **Contrast quyết định:**

  | Pha | Contrast |
  |---|---|
  | G2 | FRESH vs B1-NEW |
  | G3 và E4 | M vs B1-NEW; M vs B5 |
  | E4 | Các contrast phụ chỉ khi chúng làm đổi một claim đang báo cáo |

**Người chấm:**
- Cùng các mục, 2 người chấm mù độc lập, theo codebook và gói bằng chứng, rồi hoà giải.
- Chuyên gia (nếu có) chấm một tập con và được ghi đúng phạm vi.
- Nếu không có chuyên gia, gọi đúng tên: "manually adjudicated subset".

**Luật quyết định (đăng ký trước):**
1. Ước lượng đã hiệu chỉnh bằng nhãn người:
   Δ_hc = Σ_w [người xác nhận "X tốt hơn"] − Σ_w [người xác nhận "Y tốt hơn"], chia cho mẫu số của cohort.
   - Census → chính xác.
   - Có lấy mẫu → có trọng số; các mục không lấy mẫu dùng judge.
2. Nếu quyết định gate/claim theo judge chính **khác** quyết định theo Δ_hc:
   - census: dùng Δ_hc;
   - lấy mẫu: kết luận INCONCLUSIVE.
3. **Cờ nhạy judge.** Bật khi một trong hai xảy ra:
   - judge thứ hai đảo dấu Δ trên mẫu;
   - tỉ lệ bất đồng giữa hai judge chênh > 15 pp giữa hai hướng.

   Cờ bật → nhãn người là ràng buộc (mở rộng thành census nếu còn mục chưa chấm). Không thể census → INCONCLUSIVE.
4. **Không bao giờ chọn judge cho kết quả thuận lợi.**

---

## 7. Gate đầu tư (G2, G3) và kết luận xác nhận (E4)

Trạng thái gate đầu tư: **GO / GREY / NO-GO / INCONCLUSIVE / BLOCKED**. NO-GO đầu tư không đồng nghĩa với NEGATIVE khoa học.

### 7.1 E0: hạ tầng

- **Chạy:** 1 task DEV, các run B1-NEW + FRESH với đúng model, effort và route.
- **Kiểm:**
  - harness chạy hết;
  - provider thực tế;
  - % cached;
  - $ của mỗi run;
  - ledger đủ cột;
  - danh sách file agent nhìn thấy trong container: không có rubric, gold hay outcome.
- **Kết luận:**
  - không chạy được → `BLOCKED_INFRASTRUCTURE`;
  - route hoặc effort không được hỗ trợ → dừng và báo; **không đổi âm thầm**.

### 7.2 E2 / G2: headroom trước khi build

- **Chạy:** B1-NEW + FRESH của luna trên DEV + PILOT (23 task, ≈ 46 run). Một lượt fresh cố định mỗi task.
- **CI:** bootstrap theo cluster task, B = 10,000, seed 20261010, phương pháp percentile. LB80 = phân vị thứ 20 của H_CR.
- **GO khi đủ cả bốn điều kiện:**
  1. H_CR ≥ 0.10;
  2. LB80 > 0;
  3. FSRM_count **đã được người xác nhận** ≥ 5, trên ≥ 3 task. Báo phân bố theo binder.
  4. Evaluator đủ tin cậy:
     - G1 PASS;
     - luật X5 (§6.3) cho contrast FRESH vs B1-NEW không đổi quyết định;
     - nếu dùng lấy mẫu thay vì census: precision của người trên các mục bất đồng ≥ 0.80 và cận dưới Clopper–Pearson 80% ≥ 0.70 (cần n ≥ 25).
- **Các kết luận khác:**
  - thiếu mẫu hoặc coverage → INCONCLUSIVE;
  - evaluator hoặc hạ tầng hỏng → BLOCKED;
  - còn lại → NO-GO: dừng nhánh M. Không best-of-N, không đổi backbone.

### 7.3 DEV → freeze v2-C

- **Build trên DEV:** M (các tham số †), B2, B4E, B5 (số vòng review), B3, codebook mức độ nghiêm trọng.
- **Đo chi phí thật** của từng điều kiện, rồi ước tính lại chi phí E3/E4 cho owner.
- **Thiếu tiền** để giữ đủ điều kiện lõi + X5: owner chọn dừng, hoặc thu hẹp scope **trước khi** có kết quả liên quan. Không bỏ baseline âm thầm.
- **Codebook mức độ nghiêm trọng của corruption:**
  - **NGHIÊM TRỌNG** khi tiêu chí FAIL mới liên quan tới một trong ba: (i) số dư/tổng được báo cáo; (ii) kết luận kiểm toán hoặc cờ ngoại lệ; (iii) xoá bằng chứng/ghi chú đúng đã có.
  - **NHẸ:** các trường hợp còn lại.
  - Chấm mù, 2 người.

### 7.4 E3 / G3: pilot đầu tư (PILOT, K = 1)

**Chi phí so sánh:**
- cost_X = chi phí $ đầy đủ mỗi task của điều kiện X;
- cost_M gồm cả fresh;
- dung sai so chi phí là 1.2 × cost_M.

**GO khi đủ cả bốn điều kiện:**

1. **Correction:**
   - ΔCR = CR(M) − CR(B1-NEW) ≥ 0.10, trên các cặp chung;
   - số correction **chỉ M có**, đã người xác nhận, trừ số correction chỉ B1 có, đã người xác nhận: ≥ 2;
   - các correction chỉ M có nằm trên ≥ 2 task.
2. **An toàn:** corruption người xác nhận của M ≤ của B1-NEW.
   - Đúng +1, **và** mục dư đó được chấm mù là NHẸ → **GREY**. GREY không bao giờ trực tiếp thành GO.
   - +1 NGHIÊM TRỌNG, hoặc ≥ +2 → NO-GO.
   - Không có codebook mức độ hợp lệ → không dùng ngoại lệ GREY.
3. **Không bị Pareto-dominate:** không có S ∈ {B2, B5, FRESH, NAIVE-MERGE, B4E} nào cùng lúc thoả CR_S ≥ CR_M, KR_S ≤ KR_M và cost_S ≤ 1.2 × cost_M. Hoà thì xử bất lợi cho M.
4. **Luật numeric:**
   - B3 chỉ so trên tiêu chí thuộc phạm vi công khai của nó (§registry B3).
   - Nếu ΔCR của M tính **ngoài** phạm vi B3 < 0.10 **và** trong phạm vi đó B3 đạt CR ≥ CR_M với KR ≤ KR_M → NO-GO ("chỉ là tính lại số").

**Ghi chú:**
- Strict chỉ báo cáo, không là gate.
- Luật X5 áp dụng cho M vs B1-NEW và M vs B5.

**GREY:**
- Chạy lại **đúng 1 lần** M, B1-NEW và mọi điều kiện của contrast đang GREY, trên toàn PILOT, theo thứ tự mới (seed 20261011).
- **Gộp** số đếm của cả hai lượt rồi áp lại luật 1–4.
- Không có lượt thứ ba. Không chọn lượt tốt hơn. Không sửa prompt.

### 7.5 E4: kết quả xác nhận (FINAL, K = 1)

**Contrast chính:**
- M vs B1-NEW trên ΔCR và ΔKR (chênh lệch ghép cặp).
- CI 95% hai phía, bootstrap theo cluster task, B = 10,000, seed 20261012, phương pháp percentile.

**Kết luận chính:**

| Kết luận | Điều kiện |
|---|---|
| **POSITIVE** | LB(ΔCR) > 0 **và** LB(ΔKR) ≤ 0 |
| **NEGATIVE (harm)** | LB(ΔKR) > 0 |
| **NEGATIVE (no meaningful gain)** | UB(ΔCR) < 0.05 (MME = 5 pp, đăng ký trước) |
| **INCONCLUSIVE** | Các trường hợp còn lại |
| **BLOCKED** | Evaluator hoặc hạ tầng không hợp lệ, theo §6 |

**An toàn (ε_KR = 0):**
- Chỉ viết "không tăng corruption" khi UB(ΔKR) ≤ 0.
- Ngược lại, báo ΔKR kèm CI và ghi rõ "an toàn chưa xác định; cận trên +x pp".

**Contrast phụ:**
- M vs B2, B5, FRESH, NAIVE-MERGE, B4E trên ΔCR; một phía; điều chỉnh Holm ở α = 0.05 cho cả họ 5 contrast.
- p bootstrap = tỉ lệ mẫu bootstrap có Δ ≤ 0.
- M vs B3 chỉ trong phạm vi của B3.
- Claim "M > S" chỉ khi contrast tương ứng đạt. Không bao giờ viết "thắng mọi baseline" nếu chỉ contrast chính đạt.

**Báo thêm:**
- kết quả theo từng binder;
- leave-one-binder-out cho contrast chính;
- strict/partial;
- chi phí;
- X5;
- hai sensitivity ở §5.

---

## 8. Giới hạn thống kê

Các giới hạn sau phải viết thẳng vào thesis:

- **Tiêu chí không độc lập:** ghép cặp theo task, cluster theo task.
- **Chỉ 3 binder trong FINAL:** cluster theo task chưa xử lý hết phụ thuộc theo binder. Vì vậy báo theo binder và leave-one-out, và không claim độ chính xác cao cho cả ngành.
- **Một run agent mỗi (task, điều kiện):** CI chỉ phản ánh biến thiên giữa các task, không phản ánh đủ ngẫu nhiên giữa các lần chạy. Không tự thêm repeat ngoài luật GREY.
- **Power:**
  - FINAL có khoảng 34 lỗi, nên MDE khoảng 19–24 pp (INFERENCE).
  - Kết quả thiếu power → INCONCLUSIVE, không phải NEGATIVE.
  - X3 (K = 2) là mở rộng, không phải điều kiện của lõi.
- **Lấy mẫu phân tầng theo kết quả** (X5, human validation): precision trên mẫu không phải tỉ lệ của toàn thể; báo kèm trọng số.

---

## 9. Chi phí (INFERENCE; E0 sẽ đo chi phí thật mỗi run của luna)

**Số run agent của luna** (lõi; tham số tham khảo, chưa đo):

| Pha | Số run |
|---|---:|
| E0 | ≈ 2–3 |
| E2 | ≈ 46 |
| DEV | ≈ 8 task × 7 điều kiện × 3 vòng ≈ 170 |
| E3 | ≈ 15 × 7 ≈ 105 (+ ≤ 105 nếu GREY) |
| E4 | ≈ 22 × 7 ≈ 154 |
| **Tổng** | **≈ 480 (≤ 585 nếu GREY)** |

**Chi phí agent theo $/run thật của luna** (giá $0.10/$0.50 mỗi 1M token là VERIFIED 10/07, nhưng **lượng token mỗi run thì chưa biết**):

| Giả định $/run | Tổng agent |
|---:|---:|
| $0.02 | ≈ $10 |
| $0.06 | ≈ $29 |
| $0.15 | ≈ $72 |

**Judge:**
- **gpt-5.6-luna:** ≈ $0.05 cho mỗi workbook mới (k = 3 cho các request có đổi).
  - E1 ≈ $4 (PRE + chấm lại); E2 ≈ $3; DEV ≈ $6; E3 ≈ $6; E4 ≈ $8.
  - Tổng ≈ **$27**.
  - Chỉ dùng `:batch` nếu E0/E1 kiểm thấy route, độ hợp lệ và tính sẵn có đều ổn.
- **X5 (Sonnet 5.5):** ≈ 300 mục × khoảng 5k token ≈ **$4–6**.

**Tổng lõi ≈ $40–105, cộng 20% dự phòng ≈ $50–125.**
- Con số $25–60 trước đây đã bị thay, vì chưa tính DEV, X5, chấm lại và dự phòng GREY.

**Thời gian người** (2 người chấm, khoảng 4 phút mỗi mục):

| Pha | Số mục |
|---|---:|
| G1 | 30 |
| G2 | ≈ 40–80 |
| G3 | ≈ 40–80 |
| E4 | ≈ 100–160 |
| Severity | Gắn với corruption |

Tổng khoảng **15–25 giờ mỗi người**. Chuyên gia (nếu có): khoảng 3 giờ.

**Trần đề xuất** (owner ký khi mở; điều chỉnh lại sau E0):

| Tầng | Gồm | Trần |
|---|---|---:|
| T0 | E0 + E1 + E2 | $25 |
| T1 | DEV + E3 | $60 |
| T2 | E4 | $60 |

**Luật chi tiêu:**
- chạm 80% trần → dừng, báo;
- hết trần → dừng hẳn, giữ receipt;
- không đổi provider, model hay fallback để chạy tiếp cohort đang chấm.

---

## 10. Kết quả âm, demo, mở rộng

- **Kết luận âm, INCONCLUSIVE, BLOCKED:** báo đúng như luật. Không cứu method, không tìm topic mới.
- **Demo:**
  - Chỉ dùng artifact quan sát thật: nguồn, vị trí, diff, quyết định.
  - Có cả một ca baseline bắt kịp, một ca M thất bại, và một ca ESCALATE.
  - Không viết "không làm hỏng nội dung đúng". Chỉ nói trong phạm vi đã kiểm.
  - Baseline không có ACCEPT có cấu trúc thì không được gán ACCEPT.
- **Mở rộng, owner mở riêng từng khối, không phải điều kiện của lõi:**
  - **X1:** masked/unmasked, chạy đồng thời, chỉ khác việc thấy W0.
  - **X2:** transfer sang model frontier. Ưu tiên đầu tiên nếu lõi đạt.
  - **X3:** augmentation có kiểm soát, K = 2. Không gắn nhãn tương đương FAB nếu luật W0 chưa được xác minh.
  - **X4:** RQ1 với 10 reviewer.
  - **X5 mở rộng:** phần lớn hơn X5 tối thiểu.

---

## 11. Khi owner mở lại

Theo thứ tự:
1. Owner ký các tham số ở `00_README` §3.
2. Cập nhật PREP-1:
   - bỏ roster PUB của E2 và bỏ T5 (thuộc X3);
   - thêm route/giá của luna và Sonnet;
   - giữ T1 (collision), T2, T4 (split) và T7 (harness).
3. Chép §4–§7 thành PREREG v2-A/B → Sol bắt lỗi một vòng → ký và freeze.
4. Viết prompt Luna cho E0 → E1 → E2.
