# PLAN LÕI D4 v3 (A1) (DRAFT / EXECUTION HOLD)

**Ngày:** 2026-10-08; **v3 (Amendment A1):** 2026-10-09. **Người viết:** Claude (plan owner). **Căn cứ:** `FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07/01_FINAL_ADVISOR_BRIEF.md` (Sol); `PREP1/`; review Sol 6.1 (S1–S7).

**Amendment A1:** lý do và bảng chấp nhận/bác ở `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md`. Mục có thay đổi được đánh dấu **[A1-xx]**. Bản 10/08 nằm ở git commit `36deb1b`.

**Amendment A2 (2026-10-10, sau PREP-1b):** lý do ở `07_PHAN_QUYET_PREP1B_2026-10-10.md`. Mục có thay đổi được đánh dấu **[A2-xx]**. A2 không đổi gate, ngưỡng hay điều kiện nào.

**Trạng thái:**
- PREP-1 đã xong: ACCEPTED, PASS WITH ISSUES. Các pha khác vẫn **HOLD**.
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
3. **Claim lõi [A1-04, A1-07]:** EIR có tạo lợi thế correction–corruption và chất lượng–chi phí hay không, trước hai đối thủ:
   - review chính thức (**H1**);
   - đối thủ mạnh nhất cùng ngân sách S* (**H2**).

   EIR có hai cánh đăng ký trước:
   - **M:** EIR trên W0;
   - **M_R:** EIR trên bản đã review W_B1 (§2.7).

   Cánh xác nhận **M*** được chọn trên PILOT theo luật §7.4. Phạm vi: gpt-6-luna, FAB, các task đã đăng ký, ngân sách đã đo.
   - Kết luận ∈ {POSITIVE, NEGATIVE-HARM, NEGATIVE-NO-MEANINGFUL-GAIN, INCONCLUSIVE, BLOCKED} (§7.5). Không định trước kết quả dương.
4. **Không claim:**
   - novelty chỉ vì không tìm thấy paper trùng. Novelty của tổ hợp chỉ được bảo vệ bằng H2 và các contrast thành phần [A1-04];
   - "tái sinh độc lập rồi so sánh để bắt lỗi" là ý tưởng mới. Ở mức văn bản nó đã có tiền lệ, ví dụ SelfCheckGPT và Chain-of-Verification (bản factored) (REPORTED; Sol kiểm nguồn chính). Đóng góp của D4 nằm ở mức artifact: workbook, căn hàng/khối, adjudication ẩn nguồn với hợp đồng bằng chứng có kiểu, preservation [A2-06];
   - ACCEPT_SCOPED nghĩa là workbook đúng. Nó chỉ nói không còn discrepancy chưa giải quyết trong phạm vi đã so [A1-09];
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
   - **Chuẩn hoá số trước khi so [A1-10]:**
     - phần trăm: 0.05 ≡ 5% khi ô có định dạng %;
     - số âm trong ngoặc: (1,234) ≡ −1234;
     - chuỗi trông như số được ép sang số;
     - scale ("in thousands", "000s") **chỉ** khi header của template khai báo đơn vị.
   - **Ngày:** chuẩn hoá về ISO trước khi so.
   - **Text:** chuẩn hoá khoảng trắng và chữ hoa/thường trước khi so.
   - Công thức khác nhau nhưng giá trị bằng nhau thì **không** tính là discrepancy.
     - Các ô này vào danh sách **LATENT** (báo cáo, không adjudicate) [A1-10].
5. **Block:**
   - Gom discrepancy thành **block** = thành phần liên thông theo hai quan hệ: cùng hàng, hoặc phụ thuộc công thức trong workbook (precedent/dependent).
   - Block là đơn vị quyết định **nguyên tử**. Một ô chỉ thuộc một block, nên không có xung đột chồng lấn.
   - Block chứa ô `ALIGN_AMBIGUOUS` → `UNRESOLVED`, giữ W0.
6. **Kiểm alignment [A1-10]:**
   - Có bộ test đơn vị với các cặp workbook dựng tay, phủ: khoá trùng, hàng thêm/xoá, tham chiếu công thức, %, scale, số trong ngoặc.
   - Trên DEV: 1 người kiểm 50 block lấy ngẫu nhiên (seed 20261009). Cần ≥ 95% block ghép đúng thì mới được freeze †. Sửa trên DEV, không bao giờ sửa sau freeze.
7. **Giới hạn của lớp phương pháp [A1-09]:** lỗi mà W0 và W_fresh sai giống nhau (common-mode) không tạo discrepancy nên M không thấy. Phần này được đo bằng miss funnel (§5), không bị che.

### 2.3 Bước 3: adjudication

- **Phiên agent mới,** cùng backbone, harness và tool như B1-NEW.
- **Agent thấy:** P, D, và danh sách block dạng văn bản chuẩn hoá (vị trí, ngữ cảnh hàng, giá trị A, giá trị B).
- **Agent không thấy** file W0 hay file W_fresh.
- **Ẩn nguồn:** A/B gán ngẫu nhiên cho từng block, seed = hash(task_id, block_id, 20261008). Định dạng số được chuẩn hoá để giảm dấu vết.
  - Văn phong của text vẫn có thể lộ nguồn. Ghi vào limitations.
  - **BLIND-CHECK (DEV) [A1-11]:** một phiên riêng nhận danh sách block A/B và đoán phương án nào là bản tái dựng. Báo accuracy kèm CI (≈ 50% nghĩa là ẩn nguồn có tác dụng). Báo P(chọn A) ở mọi pha để phát hiện thiên vị vị trí.
- **Chia lô:** tối đa 10 block mỗi lô †, tối đa 6 lô mỗi task †. Block vượt hạn mức → `UNRESOLVED`, có log.
- **Schema output cho mỗi block:**
  - `forced_choice ∈ {A, B}`: **bắt buộc có**, kể cả khi abstain;
  - `verdict ∈ {A_SUPPORTED, B_SUPPORTED, BOTH_UNSUPPORTED, CANNOT_DETERMINE}`;
  - `evidence_level ∈ {STRONG, WEAK, NONE}`;
  - `self_confidence ∈ {HIGH, MEDIUM, LOW}`;
  - `evidence_type ∈ {VALUE, COMPUTED, TEXT}` [A1-08];
  - `citations[]`: mỗi citation gồm file, trang/sheet, ô/dòng, trích ≤ 300 ký tự;
  - với COMPUTED: thêm `operands[]` (mỗi operand là một citation) và `expression`.

**Hợp đồng bằng chứng (tất định trừ TEXT) [A1-08].** Áp y hệt cho M, M_R và B2-LV.

- **Điều kiện chung:** file phải thuộc D, và đoạn trích (đã chuẩn hoá) phải có trong text trích xuất của file/trang/sheet đó.
- **VALUE:**
  - giá trị ủng hộ lựa chọn phải xuất hiện trong đoạn trích, sau chuẩn hoá §2.2.4 (%, ngoặc, scale);
  - **và** khớp **ngữ cảnh**: có ít nhất một nhãn của block (tài khoản, đối tượng, nhà cung cấp/khách hàng) trong **phạm vi ngữ cảnh** [A2-01]:
    - xlsx: đoạn trích, cùng hàng, ô header của cùng cột, hoặc khối tiêu đề của sheet (các hàng phía trên hàng header);
    - PDF: đoạn trích hoặc cùng trang;
  - nếu block có kỳ (năm/ngày) thì kỳ đó cũng phải có mặt, trong cùng phạm vi †;
  - lý do (PREP-1b T9): nhãn và kỳ trong xlsx thường nằm ở header hoặc tiêu đề, không nằm cùng hàng với giá trị. Phạm vi rộng hơn thì dễ hỗ trợ sai hơn (khớp nhầm đối tượng/kỳ). Audit gate trên DEV báo **cả** tỉ lệ loại oan **lẫn** tỉ lệ hỗ trợ sai, theo từng loại phạm vi.
- **COMPUTED:**
  - mỗi operand phải là một citation VALUE hợp lệ;
  - `expression` thuộc văn phạm hạn chế: + − × ÷, SUM, ROUND, ABS, và tham chiếu operand;
  - checker tính lại; kết quả phải khớp giá trị được chọn trong dung sai §2.2.4;
  - giá trị không cần xuất hiện nguyên văn, nên một repair dẫn xuất đúng không bị loại oan.
- **TEXT** (kết luận, cờ ngoại lệ, ghi chú):
  - đoạn trích phải tồn tại;
  - **kiểm hỗ trợ độc lập:** một phiên LLM riêng, cùng backbone, không thấy lập luận của adjudicator. Phiên này chỉ thấy đoạn trích và hai phương án A/B đã ẩn nguồn, rồi trả lời "trích hỗ trợ A / B / không phân định".
  - Chỉ được STRONG khi phiên kiểm chọn cùng phương án với adjudicator.
- **Trượt kiểm** → `evidence_level` hạ một bậc. Log mức trước và sau khi kiểm.
- **Audit độ chính xác của gate:**
  - DEV: 2 người chấm mù 30 block REPAIR (lấy toàn bộ nếu ít hơn 30), phân tầng theo `evidence_type`. Tham số † chỉ được chỉnh trên DEV.
  - E4: báo precision của gate trên mẫu 30 REPAIR của M* (cùng phân tầng), kèm cận dưới Clopper–Pearson.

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
  - còn lại → **ACCEPT_SCOPED** [A1-09]: không còn discrepancy chưa giải quyết **trong phạm vi đã so**. Nhãn này **không** có nghĩa workbook đúng, vì lỗi common-mode không sinh discrepancy (§2.2.7).
- **F** = danh sách block, mỗi block kèm vị trí, giá trị trước/sau, quyết định, citation.

### 2.6 Lỗi và kết thúc (fail-closed, dùng cho mọi điều kiện)

- **Lỗi một lô adjudication:** chạy lại 1 lần. Vẫn lỗi → các block của lô thành UNRESOLVED (`INFRA`).
- **Run không nộp workbook hợp lệ:** output := W0, status = `INFRA_FAIL`.
- **Giới hạn gọi model:**
  - mỗi run agent: `max_model_calls` = 200 (như FAB);
  - adjudication: 60 mỗi lô †.

### 2.7 Cánh M_R: EIR trên bản đã review [A1-07]

- **Thuật toán:** y hệt §2.2–§2.6. Chỉ đổi bản gốc: W_base = **W_B1** (output của run B1-NEW cùng task, cùng lượt r), thay cho W0.
  - Mọi chỗ "W0" trong §2.2–§2.6 được đọc là W_base.
  - Metric vẫn tính so với W0 (z0), như mọi điều kiện khác.
- **Dùng lại run:** M_R dùng lại run B1-NEW và W_fresh của task (shared draw).
  - Chi phí incremental = một phiên adjudication, cộng kiểm TEXT.
  - cost_M_R (full) = cost_B1-NEW + cost_FRESH + adjudication.
- **Lý do:** khai thác tính bổ sung giữa review và tái dựng (Sol S4). M_R có thể:
  - sửa các lỗi B1 bỏ sót mà FRESH đúng;
  - hoàn nguyên corruption của B1 khi FRESH khớp giá trị đúng ban đầu.

  M (trên W0) không lấy được phần này, vì M không thấy các sửa của B1.
- **Rủi ro được đo:** M_R có thể hoàn nguyên một correction đúng của B1 nếu chọn sai. Đếm REVERT_RISK (§5).
- **Firewall, ẩn nguồn và hợp đồng bằng chứng:** như M.

---

## 3. Điều kiện lõi

Định nghĩa đầy đủ, quyền truy cập và log ở `02_REGISTRY_LOI_D4.md`.

**Điều kiện [A1-02, A1-03, A1-07]:**
- **Method:** M; M_R.
- **Đối thủ:** B1-NEW; FRESH; **B2-LV** (thay B2); **MERGE-AGENT** (mới); B5 (chain, budget-matched).
- **Ablation chạy riêng:** B4E (không có D).
- **Mốc và tất định:** B0; B3 (numeric).

**Phân tích offline (trên log) [A1-11]:**
- ABL-NOGATE;
- ABL-NOCHECK;
- ABL-SELFCONF;
- NAIVE-MERGE (từ B4E; chỉ mô tả);
- OMP (chỉ chẩn đoán);
- miss funnel.

Định nghĩa ở registry §2.

**Công bằng giữa các điều kiện:**
- Mọi điều kiện agent dùng cùng model ID, effort, provider đã ghim và harness.
- Trong E3 và E4, mỗi điều kiện có run riêng. Thứ tự (task × điều kiện) được xáo bằng seed 20261009 và chạy xen kẽ trong một cửa sổ thời gian.
  - **Ngoại lệ đã đăng ký:** FRESH = bước 1 của M và của M_R; M_R dùng lại run B1-NEW cùng lượt (nested).
- Không dùng lại run của E2 trong E3.
- **Ngân sách tuning ngang nhau [A1-05]:**
  - mọi điều kiện dựa trên LLM (M, M_R, B2-LV, MERGE-AGENT, B5, B4E) được tối đa 3 lần sửa prompt/tham số trên DEV, mỗi lần có log và lý do;
  - B1-NEW giữ prompt chính thức của FAB;
  - không tuning gì trên PILOT hay FINAL.
- **Lặp lượt [A1-06]:** FINAL chạy R = 2 lượt độc lập cho M*, B1-NEW và S* (§7.6). Mọi điều kiện còn lại chạy 1 lượt.

---

## 4. Dữ liệu, split, niêm phong

1. **Lõi K = 1:** chỉ W0 chính thức của FAB. Không thêm lỗi tổng hợp.
2. **Split:**
   - Chỉ dùng metadata. Luật và seed như trong PREP-1 T4 (seed 20261007).
   - Kỳ vọng DEV = 1 binder manufacturing (8 task), PILOT = 1 + 1 (15), FINAL = 1 manufacturing + 2 staffing (22).
   - Khi mở pha, số task được kiểm lại trước khi ký.
3. **Vai trò từng split:**
   - **DEV:** build và debug M/M_R, B2-LV, MERGE-AGENT, B4E, B5; script B3; tham số †; codebook; các audit ở §7.3.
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
| G_R [A1-07] | FSRM_count / #(z0 = 0): phần lỗi của W0 mà B1 bỏ sót và FRESH đúng (headroom của M_R) |
| REVERT_RISK [A1-07] | #(z0 = 0, zR = 1, zF = 0): chỗ M_R có thể hoàn nguyên một correction đúng của B1 |
| KR_RECOV [A1-07] | #(z0 = 1, zR = 0, zF = 1): corruption của B1 mà FRESH có thể hoàn nguyên |

**Lưu ý:**
- FFP ≠ FSRM_cond.
- H_CR là chẩn đoán và gate đầu tư, **không** phải trần của M.
- M chỉ chọn giữa W0 và W_fresh, nên CR_M ≲ FFP (cộng phần tái tổ hợp block, vốn hiếm). Vì vậy H_CR ≥ 0 gần như là điều kiện cần để M hơn B1 về CR. Tính bổ sung giữa B1 và FRESH thuộc về M_R, đo bằng G_R.

**Escalation, false acceptance, workload [A1-09].** Bắt buộc cho M và M_R; với B2-LV thì theo nhãn của chính nó.
- **Coverage block** = (ACCEPT + REPAIR) / tổng block.
- **Coverage workbook** = tỉ lệ workbook không ESCALATE.
- **FA** = P(zX = 0 | z0 = 0, a = ACCEPT_SCOPED): lỗi còn sót trong các workbook được ACCEPT_SCOPED. Báo cả tỉ lệ workbook ACCEPT_SCOPED còn ≥ 1 tiêu chí FAIL.
- **Workload:**
  - số block UNRESOLVED mỗi workbook;
  - số phút người cần để xử lý, ước từ mẫu 20 block được bấm giờ (2 người chấm).
  - Claim chất lượng–chi phí phải tính cả workload này.
- **Risk–coverage** ở mức block: mô tả.

**Miss funnel của M* (chỉ evaluator, mô tả) [A1-09].**
- Ánh xạ tiêu chí → ô lấy từ rubric hoặc từ các ô bằng chứng mà judge trả về. Chỉ evaluator dùng, không bao giờ vào M.
- Mỗi lỗi của W0 (z0 = 0) được xếp vào đúng một tầng:

| Tầng | Ý nghĩa |
|---|---|
| F0 COMMON-MODE | FRESH cũng sai và các ô liên quan giống hệt W0: không có discrepancy |
| F1 BOTH-WRONG | Có discrepancy nhưng không phương án nào đúng |
| F2 WRONG-CHOICE | FRESH đúng nhưng adjudicator chọn W0, hoặc verdict không ủng hộ |
| F3 GATE-BLOCKED | Chọn đúng FRESH nhưng không đạt STRONG sau kiểm (thận trọng) |
| F4 PATCH / INFRA | PATCH_FAIL, vượt hạn mức, INFRA, ALIGN_AMBIGUOUS |
| F5 CORRECTED | Đã sửa |
| F6 UNMAPPED | Không ánh xạ được tiêu chí → ô |

- Báo tỉ lệ F6. F0 là đo trực tiếp "điểm mù" của lớp phương pháp.
- **Với M_R:** "W0" trong F0–F4 được đọc là W_base = W_B1. Thêm hai tầng:
  - **FB-KEPT:** B1 đã sửa và M_R giữ;
  - **FB-REVERTED:** B1 đã sửa nhưng M_R hoàn nguyên.

**Chẩn đoán ẩn nguồn [A1-11]:** accuracy của BLIND-CHECK (DEV) và P(chọn A).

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
- **(a)** số task strict pass ∈ [9, 17] theo **cả hai** quy ước [A1-13, R01]:
  - /45, task `je_risk` UNDETERMINED tính FAIL;
  - /44, loại task đó.
  - Cơ sở: paper in 28.89% = 13/45 (VERIFIED, PREP-1 T2). Mẫu số 44 chưa được paper xác nhận. Độ lệch chuẩn nhị thức ≈ 3.0; dải ≈ ±1.4 SD.
- **(b)** partial trung bình lệch ≤ 3 pp so với 87.34.
- **(c)** human check: 30 tiêu chí ngữ nghĩa của DEV + PILOT, phân tầng 15 PASS / 15 FAIL theo judge.
  - 2 người chấm mù chấm độc lập.
  - Tỉ lệ khớp với judge ≥ 0.80, và cận dưới Clopper–Pearson một phía 80% ≥ 0.70 (tức ≥ 24/30).

**Calibration người chấm (trước G1(c)) [A1-13]:**
- Mỗi người chấm 10 mục DEV. Khoá do analyst dựng từ rubric + bằng chứng (phía evaluator, chỉ trên DEV).
- Cần ≥ 8/10 khớp mới được chấm thật. Trượt → học lại codebook, làm lại một lần.
- Báo Cohen's κ giữa hai người ở mọi lượt chấm.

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

  | Pha | Contrast [A1-04, A1-07] |
  |---|---|
  | G2 | FRESH vs B1-NEW (route M); các mục FSRM (route M_R) |
  | G3 | Với mỗi cánh còn sống: cánh vs B1-NEW; cánh vs B2-LV |
  | E4 | H1: M* vs B1-NEW; H2: M* vs S* |
  | E4 | Các contrast phụ chỉ khi chúng làm đổi một claim đang báo cáo |

**Người chấm:**
- Cùng các mục, 2 người chấm mù độc lập, theo codebook và gói bằng chứng, rồi hoà giải.
- **Nhãn theo chuyển trạng thái [A1-13]:** với mỗi mục, người chấm xác nhận **cả** trạng thái PRE (W0 có thật sự sai/đúng ở tiêu chí này không) **lẫn** POST. PRE quyết định mẫu số CR/KR. Mục có PRE bị người bác được loại khỏi cohort đã hiệu chỉnh, và được đếm và báo riêng.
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
- **Bổ sung từ PREP-1:**
  - **R02:** audit mount và quyền đọc (gồm `/logs/agent`, `tests/`) **trước** mọi call chính, bằng một lệnh liệt kê không gọi model;
  - **R03:** ghim slug + provider/tag/tier + `allow_fallbacks = false`; ghi route và effort thực tế được trả về;
  - **R06:** ghi `max_tokens` thực truyền;
  - **R07:** ghi mọi loại phí (cache, request, tool).
  - **A1 → A2-03:** thêm 1 run MERGE-AGENT trên cùng task. **Bỏ** phiên adjudication thử: M chỉ được build sau G2, nên E0 chưa có code căn hàng/khối. Chi phí adjudication được ước từ token đọc D của FRESH, rồi đo thật ở DEV.
  - **Smoke trước họp thầy (owner 10/09, ≤ $5):** E0 chạy được trước khi PREREG v2-A freeze, vì E0 chỉ đo hạ tầng và chi phí trên DEV, không chấm điểm và không có quyết định khoa học. Prompt: `10_PROMPT_LUNA_E0_SMOKE.md`.
- **Kết luận:**
  - không chạy được → `BLOCKED_INFRASTRUCTURE`;
  - route hoặc effort không được hỗ trợ → dừng và báo; **không đổi âm thầm**.

### 7.2 E2 / G2: headroom trước khi build

- **Chạy:** B1-NEW + FRESH của luna trên DEV + PILOT (23 task, ≈ 46 run). Một lượt fresh cố định mỗi task.
- **CI:** cận dưới 80% hai phía (LB80) theo phương pháp §8.1 (sign-flip theo task, seed 20261010). Bootstrap percentile (B = 10,000) chỉ là sensitivity.
- **Hai route, đăng ký trước E2 [A1-07].** Mỗi route được xét độc lập.

  | Route | Cho cánh | GO khi đủ |
  |---|---|---|
  | **R-M** | M | (1) H_CR ≥ 0.10; (2) LB80(H_CR) > 0; (3) FSRM_count người xác nhận ≥ 5, trên ≥ 3 task; (4) evaluator đủ tin cậy |
  | **R-MR** | M_R | (1) G_R ≥ 0.10; (2) LB80(G_R) ≥ 0.05; (3) FSRM_count người xác nhận ≥ 5, trên ≥ 3 task; (4) evaluator đủ tin cậy |

  - Báo phân bố theo binder, REVERT_RISK và KR_RECOV (mô tả).
  - **(4) Evaluator đủ tin cậy:**
    - G1 PASS;
    - luật X5 (§6.3) không đổi quyết định của route;
    - nếu dùng lấy mẫu thay vì census: precision của người trên các mục bất đồng ≥ 0.80 và cận dưới Clopper–Pearson 80% ≥ 0.70 (cần n ≥ 25).
- **Kết luận G2:**
  - Có ít nhất một route GO → GO cho đúng (các) cánh đó. Cánh có route trượt dừng ở đây.
  - Thiếu mẫu hoặc coverage → INCONCLUSIVE.
  - Evaluator hoặc hạ tầng hỏng → BLOCKED.
  - Cả hai route trượt → NO-GO: dừng nhánh EIR. Không best-of-N, không đổi backbone. Nhánh F-PRES chỉ mở theo pipeline, kèm mini-prereg.

### 7.3 DEV → freeze v2-C

- **Build trên DEV [A1-02, A1-05, A1-07, A1-08, A1-10]:**
  - M và/hoặc M_R (các cánh đã GO ở G2), với các tham số †;
  - hợp đồng bằng chứng, gồm checker COMPUTED và phiên kiểm TEXT;
  - B2-LV, MERGE-AGENT, B4E;
  - chain B5 3 vòng;
  - B3;
  - codebook mức độ nghiêm trọng.
- **Kiểm chất lượng trước freeze** (mỗi mục trượt thì sửa trên DEV, không bao giờ sửa sau freeze):
  - audit alignment (§2.2.6);
  - audit độ chính xác của gate (§2.3);
  - BLIND-CHECK (§2.3);
  - calibration người chấm (§6.2);
  - **B3:** bơm lỗi footing/cross-footing/công thức vào bản sao W0 của DEV (script, seed 20261009). B3 phải sửa được 100%, nếu không B3 là baseline rơm.
  - **B3 tie-out (tuỳ chọn):** chỉ mở nếu bộ so khớp tất định nhãn W0 → bảng xlsx/csv trong D đạt precision ≥ 0.90 trên 30 cặp người kiểm.
  - **Script phân tích (§8.1):** viết xong, test trên dữ liệu tổng hợp (coverage của CI qua mô phỏng ≥ 0.93 ở mức danh nghĩa 0.95 †), Sol review một lần.
- **Ngân sách các đối thủ:**
  - B2-LV: số lô kiểm chọn để chi phí ≤ 1.2 × cost của cánh EIR tương ứng (median DEV). Nếu mọi đơn vị kiểm đều vừa ngân sách thì kiểm hết.
  - B5: chain 3 vòng. B5-r2 = output sau vòng 2, B5-r3 = sau vòng 3. Cánh nào dùng bản nào: chọn mức gần cost của cánh nhất (median DEV) và freeze. Báo độ lệch chi phí thực tế theo từng task.
- **Đo chi phí thật** của từng điều kiện, rồi ước tính lại chi phí E3/E4 cho owner.
- **Thiếu tiền** để giữ đủ điều kiện lõi + X5: owner chọn dừng, hoặc thu hẹp scope **trước khi** có kết quả liên quan. Không bỏ baseline âm thầm.
- **Codebook mức độ nghiêm trọng của corruption:**
  - **NGHIÊM TRỌNG** khi tiêu chí FAIL mới liên quan tới một trong ba: (i) số dư/tổng được báo cáo; (ii) kết luận kiểm toán hoặc cờ ngoại lệ; (iii) xoá bằng chứng/ghi chú đúng đã có.
  - **NHẸ:** các trường hợp còn lại.
  - Chấm mù, 2 người.

### 7.4 E3 / G3: pilot đầu tư (PILOT, K = 1) [A1-04, A1-07]

**Phạm vi:** áp riêng cho từng cánh EIR còn sống sau G2 (M, M_R). E ký hiệu cánh đang xét.

**Chi phí so sánh:**
- cost_X = chi phí $ đầy đủ mỗi task của điều kiện X;
- cost_M gồm cả fresh;
- cost_M_R gồm B1-NEW + fresh + adjudication;
- dung sai so chi phí là 1.2 × cost_E.

**GO cho cánh E khi đủ cả bốn điều kiện:**

1. **Correction:**
   - ΔCR = CR(E) − CR(B1-NEW) ≥ 0.10, trên các cặp chung;
   - số correction **chỉ E có**, đã người xác nhận, trừ số correction chỉ B1 có, đã người xác nhận: ≥ 2;
   - các correction chỉ E có nằm trên ≥ 2 task.
2. **An toàn:** corruption người xác nhận của E ≤ của B1-NEW.
   - Đúng +1, **và** mục dư đó được chấm mù là NHẸ → **GREY**. GREY không bao giờ trực tiếp thành GO.
   - +1 NGHIÊM TRỌNG, hoặc ≥ +2 → NO-GO.
   - Không có codebook mức độ hợp lệ → không dùng ngoại lệ GREY.
3. **Không bị Pareto-dominate:** không có S ∈ {B2-LV, B5, FRESH, MERGE-AGENT, B4E} nào cùng lúc thoả CR_S ≥ CR_E, KR_S ≤ KR_E và cost_S ≤ 1.2 × cost_E.
   - Hoà thì xử bất lợi cho E.
   - B5 dùng mức r đã freeze cho E (§7.3).
4. **Luật numeric:**
   - B3 chỉ so trên tiêu chí thuộc phạm vi công khai của nó (§registry B3).
   - Nếu ΔCR của E tính **ngoài** phạm vi B3 < 0.10 **và** trong phạm vi đó B3 đạt CR ≥ CR_E với KR ≤ KR_E → NO-GO ("chỉ là tính lại số").

**Ghi chú:**
- Strict chỉ báo cáo, không là gate.
- Luật X5 áp dụng cho E vs B1-NEW và E vs B2-LV.

**GREY:**
- Chạy lại **đúng 1 lần** E, B1-NEW và mọi điều kiện của contrast đang GREY, trên toàn PILOT, theo thứ tự mới (seed 20261011).
- **Gộp** số đếm của cả hai lượt rồi áp lại luật 1–4.
- Không có lượt thứ ba. Không chọn lượt tốt hơn. Không sửa prompt.

**Chọn M\* (đăng ký trước, áp ở cuối G3):**
- Chỉ một cánh GO → M* = cánh đó.
- Cả hai GO → M* = cánh có ΔCR(PILOT) so với B1-NEW cao hơn.
  - Chênh < 2 pp → cánh rẻ hơn.
  - Vẫn hoà → M.
- Không cánh nào GO → dừng nhánh EIR và báo theo luật.
- Cánh không được chọn vẫn chạy trên FINAL (1 lượt), chỉ để mô tả, không claim xác nhận.

**Chọn S\* [A1-04]:**
- **Ứng viên:** {B2-LV, B5, MERGE-AGENT, FRESH}, với điều kiện:
  - cost ≤ 1.2 × cost_M* (median PILOT);
  - KR(PILOT) ≤ KR(B1-NEW, PILOT).
- S* = ứng viên có CR(PILOT) cao nhất. Hoà → B2-LV nếu B2-LV nằm trong nhóm hoà.
- Không ứng viên nào đạt điều kiện → S* = B2-LV.
- M* và S* được ghi vào v2-C **trước** khi mở FINAL. Chỉ dùng dữ liệu PILOT, FINAL vẫn niêm phong.

### 7.5 E4: kết quả xác nhận (FINAL) [A1-01, A1-04, A1-12]

**Giả thuyết xác nhận (fixed-sequence):**
- **H1:** M* vs B1-NEW.
- **H2:** M* vs S*. Chỉ là kiểm định xác nhận khi H1 = POSITIVE; ngược lại chỉ mô tả.
- **Cấu trúc kiểm định:**
  - Mỗi Hk là kiểm định giao–hợp (IUT) trên hai endpoint: ΔCR (superiority) và ΔKR (non-inferiority với biên NIM_KR).
  - Mỗi endpoint ở α một phía = 0.025.
  - IUT nên không cần hiệu chỉnh giữa hai endpoint; fixed-sequence giữ FWER cho H1 → H2.

**Ước lượng:**
- Δ ghép cặp theo task, trên cặp chung của contrast.
- R = 2: trung bình theo lượt trong mỗi task trước khi suy luận.
- Suy luận theo §8.1: p một phía bằng sign-flip theo task; CI 95% hai phía bằng nghịch đảo kiểm định.
- AUG-ON → phân tích chính gộp (§7.6).

**Tham số đăng ký trước (không chỉnh theo dữ liệu):**
- **MME_CR = 5 pp:** ngưỡng lợi ích tối thiểu có ý nghĩa.
- **NIM_KR = 2 pp:** dung sai thực chất cho mức tăng corruption.
  - Tương đương khoảng 4–5 trong ≈ 227 tiêu chí đúng ở FINAL (INFERENCE: 533/45 ≈ 11.8 tiêu chí mỗi task × 22 task × 87.34%).
  - **Không** suy từ δ_noise.

**Nhãn cho mỗi Hk.** Xét theo thứ tự; nhãn đầu tiên thoả là nhãn duy nhất.

| # | Nhãn | Điều kiện |
|---|---|---|
| 1 | **BLOCKED** | Evaluator hoặc hạ tầng không hợp lệ (§6) |
| 2 | **NEGATIVE-HARM** | LB(ΔKR) > 0 |
| 3 | **POSITIVE** | LB(ΔCR) > 0 **và** ΔCR (ước lượng điểm) ≥ MME **và** UB(ΔKR) ≤ NIM_KR **và** số corruption NGHIÊM TRỌNG đã người xác nhận của M* ≤ của đối thủ |
| 4 | **NEGATIVE-NO-MEANINGFUL-GAIN** | UB(ΔCR) < MME |
| 5 | **INCONCLUSIVE** | Mọi trường hợp còn lại; ghi kèm lý do con |

**Lý do con của INCONCLUSIVE:**
- **GAIN-SAFETY-UNRESOLVED:** LB(ΔCR) > 0 và ΔCR ≥ MME, nhưng UB(ΔKR) > NIM_KR, hoặc điều kiện NGHIÊM TRỌNG trượt.
- **GAIN-SIZE-UNCERTAIN:** LB(ΔCR) > 0 và ΔCR < MME ≤ UB(ΔCR).
- **UNDERPOWERED:** LB(ΔCR) ≤ 0 và UB(ΔCR) ≥ MME.
- **SEVERITY-UNAVAILABLE:** không có codebook mức độ hợp lệ.

**Kiểm hai ví dụ của Sol:**
- CI ΔCR = [1, 4] pp: không POSITIVE (điểm 2.5 < MME) → **NEGATIVE-NO-MEANINGFUL-GAIN**, ghi rõ "phát hiện được nhưng dưới MME".
- ΔCR tốt nhưng CI ΔKR = [−2, +8] pp → **INCONCLUSIVE (GAIN-SAFETY-UNRESOLVED)**.

**Ba câu hỏi, luôn báo riêng (Sol S1):**

| Câu hỏi | Đo bằng |
|---|---|
| Q1. Có lợi ích correction có ý nghĩa? | ΔCR và CI, so với MME |
| Q2. Đã loại trừ mức tăng corruption không chấp nhận được? | UB(ΔKR) so với NIM_KR. Chỉ viết "không tăng corruption" khi UB(ΔKR) ≤ 0; ngược lại ghi "cận trên +x pp" |
| Q3. Lợi ích còn đứng được trước baseline mạnh cùng ngân sách? | H2 |

**Claim được phép:**

| H1 | H2 | Claim |
|---|---|---|
| POSITIVE | POSITIVE | M* hơn review chính thức **và** hơn đối thủ mạnh nhất cùng ngân sách (luna, FAB, các task đã đăng ký) |
| POSITIVE | khác POSITIVE | M* hơn review chính thức, nhưng **chưa** chứng minh hơn S* → thu hẹp claim. Giá trị riêng của tái dựng + adjudication chưa được chứng minh |
| khác POSITIVE | — | Báo đúng nhãn H1; H2 chỉ mô tả |

**Contrast phụ (Holm, α = 0.05 một phía, chỉ ΔCR):**
- **Họ Holm:** M* vs {B2-LV, B5, FRESH, MERGE-AGENT}, bỏ S*.
- **Chỉ mô tả kèm CI, không claim xác nhận:**
  - B4E;
  - các ablation;
  - NAIVE-MERGE;
  - cánh EIR không được chọn;
  - M* vs B3 (trong phạm vi B3).
- Claim "M* > S" chỉ khi contrast tương ứng đạt. Chỉ viết "hơn mọi đối thủ" khi cả H2 và toàn bộ họ phụ đều đạt.

**Báo thêm:**
- theo binder; leave-one-binder-out cho H1/H2;
- strict/partial;
- chi phí full, chi phí incremental và workload người (§5);
- X5;
- hai sensitivity ở §5;
- bootstrap percentile (sensitivity của suy luận);
- kết quả chỉ trên W0 chính thức, nếu AUG-ON;
- miss funnel, FA, coverage, precision của gate;
- biến thiên giữa hai lượt R.

### 7.6 G-POWER và nhánh augmentation (trước khi mở FINAL) [A1-06]

**Lặp lượt (lõi, luôn áp dụng):**
- FINAL chạy R = 2 lượt độc lập cho M*, B1-NEW và S*. Thứ tự xáo bằng seed 20261012 + r.
- M_R lượt r dùng B1-NEW lượt r. Mỗi lượt của M/M_R gồm cả một fresh mới.
- Ước lượng = trung bình theo lượt trong task.
- R đo ngẫu nhiên của agent. Nó **không** thêm task hay engagement.

**G-POWER:**
- **Khi nào:** sau G3, trước khi ký v2-C và trước khi mở FINAL.
- **Ai:** analyst, không phải phiên build.
- **Đầu vào:**
  - các tỉ lệ của PILOT: CR/KR theo điều kiện, phương sai giữa task, tương quan giữa lượt (từ GREY nếu có, nếu không thì dùng giả định đã khai);
  - **một con số tổng** do evaluator niêm phong trả về: tổng số lỗi PRE của FINAL. Không có số theo task.
- **Tính:** power mô phỏng (≥ 2,000 lần, seed 20261013) cho H1-ΔCR, với:
  - hiệu ứng mục tiêu δ* = 10 pp;
  - α một phía 0.025;
  - đúng thiết kế FINAL (22 task, R = 2) và đúng thủ tục §8.1.

**Luật:**

| Power | Hành động |
|---|---|
| ≥ 0.80 | FINAL K = 1 (W0 chính thức) |
| < 0.80 | Owner chọn AUG-ON hoặc AUG-OFF, **trước** khi có bất kỳ kết quả FINAL nào |

- **AUG-ON:**
  - Thêm K_aug W0 cho mỗi task FINAL, theo luật của FAB ("model ngẫu nhiên trong main experiments"). Rút bằng seed 20261014, trước mọi lần chấm.
  - K_aug = giá trị nhỏ nhất đạt power ≥ 0.80, hoặc dừng ở trần T3.
  - **Nguồn W0 [A2-04].** Owner chọn **một** route ở G-POWER, trước mọi kết quả FINAL:

    | Route | Cách làm | Chi phí sinh W0, K_aug = 2 (INFERENCE, PREP-1b T8) | Điều kiện |
    |---|---|---|---|
    | **AUG-REPLAY** | Replay completion đã công bố của FAB, trong container | $0 API; ≈ 0.5 giờ Docker + công kiểm | Cần receipt độ trung thực **của completion** (PB01). Đo trên trajectory của DEV/PILOT, không trên FINAL. Run trượt kiểm được giữ và báo, không thay bằng run khác |
    | **AUG-CHEAP** | Completion mới bằng pool đăng ký trước: model **không thuộc họ OpenAI**, median T7 ≤ $0.60 mỗi completion (deepseek-v4.1-flash, kimi-k3, glm-5.2) | ≈ $10–25 | Quần thể W0 lệch so với luật FAB. Gọi là "controlled augmentation (cheap pool)" |
    | **AUG-FAB** | Completion mới theo đúng luật FAB: model ngẫu nhiên trong 11 model | ≥ $85, cộng 1 run chưa có giá (muse-spark) | Vượt trần T3 hiện tại |

    - Mọi route đều không dùng luna, để tránh tự ưu tiên.
    - **Luật rút (PB02):** đóng băng đúng cách `PREP1B\AUG\AUG_DRAW.py` đang làm:
      - model đều, có hoàn lại;
      - effort đều trong các effort có sẵn của model đó;
      - attempt đều, không hoàn lại trong (task, model, effort).
    - Ghi sha256 của script và của `aug_draw_K123.json` vào v2-C. AUG-CHEAP rút lại theo cùng luật, trên pool rẻ, cùng seed 20261014.
    - Chi phí hạ nguồn (chạy M*, B1-NEW, S* với R = 1, cộng judge) ≈ $14–52 cho 44 instance, đã gồm 20% dự phòng, với mọi route (file `08`).
  - PRE của W0 augmented do evaluator niêm phong chấm.
  - **Phân tích chính** = gộp (W0 chính thức + augmented, cluster theo task). **Sensitivity** = chỉ W0 chính thức. Instance augmented chạy R = 1.
  - Gọi là "controlled augmentation", không gọi là tương đương FAB.
- **AUG-OFF:** giữ K = 1. Thesis ghi MDE thật. INCONCLUSIVE vì thiếu power không phải NEGATIVE.
- PREP-1b T8 kiểm trước tính khả thi của nguồn (1).

---

## 8. Giới hạn thống kê

### 8.1 Suy luận [A1-12]

**Đơn vị độc lập** là task. Với contrast X vs Y trên ΔCR:
- d_t = số correction của X − số correction của Y, trên tập lỗi chung của task t (trung bình theo lượt nếu R = 2);
- e_t = số lỗi chung của task t;
- ΔCR = Σ d_t / Σ e_t;
- ΔKR tính tương tự, với n_t = số tiêu chí đúng ở PRE.

**p một phía:** kiểm định sign-flip (Rademacher) trên d_t.
- Liệt kê đủ 2^n tổ hợp nếu khả thi; nếu không thì ≥ 100,000 lần, seed theo pha.
- Đây là wild cluster bootstrap áp H0, theo hướng Cameron & Miller (2015) cho trường hợp ít cluster.
- Kiểm định chính xác dưới H0 "nhãn điều kiện trao đổi được trong task".

**CI:** nghịch đảo kiểm định.
- CI là tập các δ không bị bác khi lật dấu d_t − δ·e_t (xấp xỉ, giả định đối xứng).
- Non-inferiority của KR dùng cùng cách, với δ = NIM_KR.

**Khác:**
- **Sensitivity:** bootstrap theo cluster task, percentile, B = 10,000, giữ seed của từng pha như bản cũ.
- **Holm** chỉ áp trên p sign-flip.
- **Nếu AUG-ON:** cluster vẫn là task; d_t gộp mọi instance của task.
- Script được test và review trước v2-C (§7.3).

### 8.2 Giới hạn phải viết thẳng vào thesis

- **Tiêu chí không độc lập:** ghép cặp theo task, cluster theo task.
- **Chỉ 3 binder trong FINAL:** cluster theo task chưa xử lý hết phụ thuộc theo binder. Vì vậy báo theo binder và leave-one-out, và không claim độ chính xác cao cho cả ngành.
- **Số lượt:** R = 2 chỉ cho bộ ba chính; các điều kiện khác 1 lượt. Biến thiên giữa lượt được báo, không bao giờ dùng để chọn lượt.
- **Power:**
  - FINAL K = 1 có khoảng 34 lỗi, nên MDE khoảng 19–24 pp (INFERENCE).
  - **Minh hoạ power để lập kế hoạch [A2-05]** (INFERENCE; Claude, 10/10; chi tiết và giả định ở file `07` §3, C-03). Kiểm H1-ΔCR, sign-flip, α một phía 0.025:

    | Thiết kế | ΔCR = 10 pp | 15 pp | 20 pp |
    |---|---:|---:|---:|
    | K = 1, R = 1 | ≈ 0.10 | ≈ 0.18 | ≈ 0.34 |
    | K = 1, R = 2 | ≈ 0.19 | ≈ 0.39 | ≈ 0.67 |
    | K_aug = 2 (3 W0 mỗi task), R = 2 | ≈ 0.41 | ≈ 0.73 | ≈ 0.94 |

    - Không đổi δ* = 10 pp hay luật G-POWER: không power theo hiệu ứng quan sát ở PILOT.
    - Hệ quả: với δ* = 10 pp, G-POWER gần như chắc chắn < 0.80, kể cả khi có AUG. Kết quả xác nhận chỉ có khả năng đạt khi hiệu ứng lớn (≈ ≥ 15–20 pp). R = 2 rẻ mà tăng power đáng kể, nên giữ ở mọi gói.
  - G-POWER (§7.6) quyết AUG trước khi mở FINAL.
  - Kết quả thiếu power → INCONCLUSIVE, không phải NEGATIVE.
- **Lấy mẫu phân tầng theo kết quả** (X5, human validation): precision trên mẫu không phải tỉ lệ của toàn thể; báo kèm trọng số.
- **W0** là artifact phát hành cố định. Không biết model/attempt/seed nào sinh ra W0 (PREP-1 R05), nên không claim gì về sampling.
- **Lỗi common-mode** nằm ngoài tầm của EIR. Tầng F0 của miss funnel đo phần này.

---

## 9. Chi phí (INFERENCE; E0 sẽ đo chi phí thật mỗi run của luna) [A1-14]

**[A2] Kiểm kê ba gói (Tối thiểu / Chuẩn / Mạnh) theo $/run và $/workbook:** `08_BUDGET_INVENTORY_2026-10-10.md`. Số đo judge: một lượt PRE trên 45 W0 ≈ $2.18 (P0 A3 dry run, 6.08M token vào).

PREP-1 T7 (INFERENCE): re-price các profile terra/sol/opus theo giá luna cho median ≈ $0.015–0.087 mỗi run.

**Số run agent quy đổi** (lõi, K = 1). Quy đổi: một phiên adjudication ≈ 0.3 run; B2-LV ≈ 1.3 run; chain B5 = 3 run.

| Pha | Quy đổi |
|---|---:|
| E0 | ≈ 3 |
| E2 | ≈ 46 |
| DEV | ≈ 8 task × ~9 × 3 vòng ≈ 216 |
| E3 | ≈ 15 × 9 ≈ 135 (+ ≤ 135 nếu GREY) |
| E4 | ≈ 22 × 12.6 (gồm R = 2 cho bộ ba) ≈ 277 |
| **Tổng** | **≈ 680 (≤ 815 nếu GREY)** |

**Chi phí agent:**

| Giả định $/run | Tổng agent |
|---:|---:|
| $0.02 | ≈ $14–16 |
| $0.06 | ≈ $41–49 |
| $0.10 | ≈ $68–82 |

**Judge:**
- **gpt-5.6-luna:** ≈ $0.05 cho mỗi workbook mới (k = 3 cho các request có đổi).
  - Khoảng 750–890 workbook → ≈ $40–49, kể cả E1.
  - ≈ $20–25 nếu `:batch` qua được kiểm ở E0/E1.
- **X5 (Sonnet 5.5):** ≈ 8 contrast quyết định × ≤ 80 mục × khoảng 5k token ≈ **$8–10**.

**Tổng lõi ≈ $45–140, cộng 20% dự phòng ≈ $55–165.**
- **AUG (chỉ khi AUG-ON, K_aug = 2):** thêm ≈ $30–65 nếu replay; ≈ $50–85 nếu phải sinh completion mới.

**Thời gian người** (2 người chấm, khoảng 4 phút mỗi mục):

| Hạng mục | Số mục |
|---|---:|
| Calibration người chấm | 10 |
| G1 | 30 |
| G2 (hai route, dùng chung mục) | ≈ 40–80 |
| DEV: audit gate | ≈ 30 |
| DEV: audit alignment (1 người, ~2 phút mỗi mục) | 50 |
| G3 (mỗi cánh × 2 contrast) | ≈ 60–120 |
| E4 (H1, H2, precision gate, severity) | ≈ 120–200 |
| Workload bấm giờ | 20 |

Tổng khoảng **25–35 giờ mỗi người** (INFERENCE). Chuyên gia (nếu có): khoảng 3–4 giờ. Núm cắt giảm: xem file `04` §4.

**Trần đề xuất** (owner ký khi mở; điều chỉnh lại sau E0):

| Tầng | Gồm | Trần |
|---|---|---:|
| T0 | E0 + E1 + E2 | $25 |
| T1 | DEV + E3 | $80 |
| T2 | E4 | $70 |
| T3 | AUG (chỉ khi AUG-ON) | ≤ $85 |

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
  - Baseline không có ACCEPT có cấu trúc thì không được gán ACCEPT. Với M/M_R, demo ghi ACCEPT_SCOPED kèm phạm vi đã so.
- **Mở rộng, owner mở riêng từng khối, không phải điều kiện của lõi:**
  - **X1:** masked/unmasked, chạy đồng thời, chỉ khác việc thấy W0.
  - **X2:** transfer sang model frontier. Ưu tiên đầu tiên nếu lõi đạt.
  - **X3:** augmentation có kiểm soát. Từ A1, X3 vào lõi **chỉ** qua nhánh AUG của §7.6, do owner quyết ở G-POWER. Không gắn nhãn tương đương FAB nếu luật W0 chưa được xác minh.
  - **X4:** RQ1 với 10 reviewer.
  - **X5 mở rộng:** phần lớn hơn X5 tối thiểu.

---

## 11. Khi owner mở lại

**[A2] Cập nhật 10/10:**
- PREP-1b đã xong (ACCEPTED, PASS WITH ISSUES).
- Thứ tự mới:
  1. E0 smoke ≤ $5 (file `10`);
  2. họp thầy với file `08` + `09`;
  3. PREREG v2-A/B;
  4. Sol review một vòng gộp;
  5. T0 (E1 → E2).
- Danh sách cũ bên dưới giữ để đối chiếu.

PREP-1 đã xong (ACCEPTED, PASS WITH ISSUES). Từ A1, thứ tự là:
1. Owner quyết OD-1 → OD-3 (file `04` §5). OD-4 (AUG) để tới G-POWER.
2. PREP-1b ($0, file `05`): bổ sung collision, kiểm khả thi AUG, khả năng trích xuất của D, profile template, sửa skill facts.
3. Claude viết PREREG v2-A (E0 + E1) và v2-B (E2, hai route), tích hợp A1 và R01–R13 → Sol bắt lỗi một vòng gộp (A1 + v2-A + v2-B) → ký và freeze.
4. Viết prompt Luna cho E0 → E1 → E2.
5. Sau G2: DEV → v2-C (gồm M*, S*, G-POWER) → E3 → E4.
