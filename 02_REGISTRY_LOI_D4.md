# REGISTRY LÕI D4 (DRAFT / EXECUTION HOLD)

**Ngày:** 2026-10-08. **Người viết:** Claude.
**Áp dụng cho:** `01_PLAN_LOI_D4.md`.

**Quy ước:**
- T = template trống chính thức của FAB.
- W0 = workpaper chính thức.
- D = binder bằng chứng.
- P = thủ tục / system prompt của task.
- Mọi điều kiện agent dùng: `gpt-6-luna`, effort medium, provider đã ghim, harness FAB, `max_model_calls` = 200 (trừ khi ghi khác).

---

## 1. Điều kiện lõi

| ID | Định nghĩa | Thấy gì | Có tool/D? | Nguồn | Đơn vị chạy | Trả lời câu hỏi |
|---|---|---|---|---|---|---|
| **B0** | W1 = W0 | — | — | offline | — | Mốc PRE: review sửa được gì, phá thêm gì |
| **B1-NEW** | Review chính thức của FAB ("review and correct…, preserve correct work") | W0, D, P | Có | NEW | 1 run mỗi task | Baseline chính |
| **FRESH** | Bước 1 của M: tái dựng từ T (plan §2.1) | T, D, P | Có | NEW, **cùng run với M bước 1** | 1 run mỗi task | Làm lại từ đầu đã đủ chưa |
| **B2** | Verify-then-revise: liệt kê các ô và claim cần kiểm trong W0 → kiểm từng mục bằng D → sửa. Prompt build trên DEV, không cố ý làm yếu, độ dài tương đương B1. | W0, D, P | Có | NEW | 1 run mỗi task | Một prompt tốt có hấp thụ được lợi ích của M không |
| **B4E** | Adjudication với **cùng** W_fresh, Δ, block, gán A/B, P, schema và chia lô như M. Gate: áp lựa chọn ≠ W0 khi `self_confidence = HIGH` (tầng cao nhất của schema khi không có bằng chứng). | Δ, P | **Không** có D, không tool | NEW | 1 phiên mỗi task | Truy cập bằng chứng đóng góp bao nhiêu (M − B4E) |
| **NAIVE-MERGE** | Áp **mọi** `forced_choice` từ log của B4E, trước gate | log B4E | — | offline | — | Đối thủ "glue": merge đơn giản nhưng vẫn sửa được |
| **B5** | Review chuẩn có thêm vòng: review W0 → W1, rồi review W1 → W2, …. Số vòng r ∈ {2, 3} chọn trên DEV để $ khớp cost_M ±20%. | W0, D, P | Có | NEW | 1 chuỗi mỗi task | Gọi là **budget-matched**, không gọi exact compute-matched |
| **B3** | Tất định, không LLM: footing/cross-footing các hàng tổng của template; so giá trị lưu với giá trị recalc của ô công thức trong template; tham chiếu chéo giữa sheet (ô lead = tổng chi tiết). Chỉ sửa sai lệch số học khi đủ thành phần. | W0, D, P | Script | NEW (script) | mỗi task | Lợi ích có đạt được bằng luật đơn giản không |
| **M** | EIR (plan §2) | Bước 1: T, D, P. Bước 3: block, D, P (không có file W0/W_fresh) | Có | NEW | 1 fresh + phiên adjudication mỗi task | Method |

**Phạm vi công khai của B3:**
- Tập ô B3 được phép chạm = ô công thức trong T + hàng tổng/tổng phụ + ô tham chiếu chéo. Tập này được xác định từ T, **không** từ rubric.
- Khi đánh giá, chỉ so B3 trên các tiêu chí có vị trí (theo rubric; chỉ evaluator dùng) giao với tập ô này.

**Chi phí:**
- cost_M (full) = fresh + adjudication.
- cost_FRESH (khoa học) = chi phí của fresh run, dù run đó được dùng chung với M.
- Ledger tách riêng chi phí tiền mặt incremental của campaign.

---

## 2. Phân tích offline (không chạy agent)

| ID | Luật (đăng ký trước, áp trên log của M) | Đo gì |
|---|---|---|
| ABL-PRES | Áp mọi `forced_choice` của M, bỏ gate STRONG | Đóng góp của preservation gate vào KR (và CR) |
| ABL-ESC | Ở block UNRESOLVED, áp `forced_choice` thay vì giữ W0 | Chức năng của escalation: KR/CR và coverage |
| OMP | max(z0, zF) theo từng tiêu chí | **Chỉ chẩn đoán.** Không phải trần workbook khả thi, không phải gate |

**Giới hạn:** ablation offline đo **chính sách** trên log cố định. Nó không đại diện cho một agent chạy lại với instruction khác.

---

## 3. Contrast → claim

| Contrast | Pha | Vai trò | Claim nếu đạt luật |
|---|---|---|---|
| M vs B1-NEW (ΔCR, ΔKR) | E3 gate; **E4 chính** | Chính | EIR cải thiện correction mà không phát hiện tăng corruption, trên luna/FAB |
| FRESH vs B1-NEW (H_CR) | E2 | Gate đầu tư | Có headroom để build |
| M vs B2 | E3, E4 phụ | Phụ | Hơn một prompt mạnh |
| M vs B5 | E3, E4 phụ | Phụ | Hơn đối chứng cùng ngân sách |
| M vs FRESH | E3, E4 phụ | Phụ | Kết hợp với W0 tốt hơn làm lại thuần |
| M vs NAIVE-MERGE | E3, E4 phụ | Phụ | Adjudication có gate hơn merge ngây thơ |
| M vs B4E | E3, E4 phụ | Phụ | Truy cập bằng chứng chịu lực |
| M vs B3 (trong phạm vi B3) | E3, E4 phụ | Phạm vi | Lợi ích numeric không chỉ là tính lại số |
| ABL-PRES, ABL-ESC | E4 | Mô tả | Chức năng của từng chính sách, trên log |

Contrast phụ: điều chỉnh Holm cho họ 5 contrast {B2, B5, FRESH, NAIVE-MERGE, B4E}.

---

## 4. Log bắt buộc (để tái hiện)

**Mọi run:**
- task_id, split, điều kiện;
- model ID, provider thực tế, effort, tham số;
- hash của prompt/spec;
- harness version;
- thứ tự chạy và seed;
- input hash, output workbook hash;
- usage: token in/cached/out, số call, số tool call, thời gian, $;
- lỗi/retry, status.

**Riêng M và B4E:**
- W_fresh hash;
- Δ: các block, mỗi block kèm ô, loại, giá trị A/B, ánh xạ A/B và seed;
- forced_choice, verdict, evidence_level (trước và sau khi kiểm citation), self_confidence;
- citations kèm kết quả kiểm;
- quyết định block;
- patch, kết quả kiểm patch;
- quyết định a.

**Evaluator:**
- fingerprint request;
- mọi phiếu và trạng thái;
- đồng thuận, UNSCORED;
- verdict của judge thứ hai X5;
- nhãn người (của từng người và sau hoà giải), mức độ nghiêm trọng.

**Không bao giờ lưu credential.**

---

## 5. Chuyển đổi ID so với các bản cũ

| Bản cũ (10/06 → 10/07) | Bản lõi hiện tại | Ghi chú |
|---|---|---|
| B3 = FRESH | **FRESH** | Có tên riêng |
| B6 = DETERMINISTIC | **B3** | Chỉ numeric, trong phạm vi công khai |
| B4 = NAIVE-ADJ (run riêng) | **NAIVE-MERGE** (offline từ log B4E) | Không còn run riêng |
| A3 = M−EVIDENCE | **B4E** | Định nghĩa khớp theo B01 |
| B5 = COMPUTE-MATCHED | **B5 budget-matched** | Đổi tên theo B02 |
| UB1 = ORACLE-MERGE | **OMP** | Chỉ chẩn đoán |
| UB2 = ORACLE-EVIDENCE | — | Đã bỏ |
| A1 = M-UNMASKED | **X1** (mở rộng) | Không thuộc lõi |
| A4 / A5 (preservation / escalation) | **ABL-PRES / ABL-ESC** | Offline |
| Backbone terra / gpt-5.6-sol | **gpt-6-luna** | Owner chọn 10/07 |
