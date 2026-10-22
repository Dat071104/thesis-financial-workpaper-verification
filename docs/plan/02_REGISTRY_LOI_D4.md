# REGISTRY LÕI D4 v3 (A1) (DRAFT / EXECUTION HOLD)

**Ngày:** 2026-10-08; **v3 (Amendment A1):** 2026-10-09. **Người viết:** Claude.
**Áp dụng cho:** `01_PLAN_LOI_D4.md` v3. Lý do thay đổi: `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md`. Bản 10/08 nằm ở git `36deb1b`.
**A2 (2026-10-10):** chỉ sửa §1.3 (A2-02). Lý do ở `07_PHAN_QUYET_PREP1B_2026-10-10.md`.

**Quy ước:**
- T = template trống chính thức của FAB.
- W0 = workpaper chính thức.
- W_B1 = output của run B1-NEW.
- D = binder bằng chứng.
- P = thủ tục / system prompt của task.
- Mọi điều kiện agent dùng: `gpt-6-luna`, effort medium, provider đã ghim, harness FAB, `max_model_calls` = 200 (trừ khi ghi khác).
- "Hợp đồng bằng chứng" = plan §2.3 (VALUE / COMPUTED / TEXT + kiểm tất định + kiểm TEXT độc lập).

---

## 1. Điều kiện lõi

### 1.1 Method

| ID | Định nghĩa | Thấy gì | Có tool/D? | Nguồn | Đơn vị chạy | Trả lời câu hỏi |
|---|---|---|---|---|---|---|
| **M** | EIR trên W0 (plan §2.1–§2.6) | Bước 1: T, D, P. Bước 3: block, D, P (không có file W0/W_fresh) | Có | NEW | 1 fresh + phiên adjudication mỗi task (mỗi lượt) | Method, cánh 1 |
| **M_R** [A1-07] | EIR trên W_B1 (plan §2.7): cùng thuật toán, bản gốc = W_B1 | Như M; block dựng từ W_B1 vs W_fresh | Có | NEW, **dùng lại** run B1-NEW + W_fresh cùng lượt | 1 phiên adjudication mỗi task (mỗi lượt) | Method, cánh 2: EIR như lớp kiểm thứ hai sau review |

### 1.2 Đối thủ

| ID | Định nghĩa | Thấy gì | Có tool/D? | Nguồn | Đơn vị chạy | Trả lời câu hỏi |
|---|---|---|---|---|---|---|
| **B0** | W1 = W0 | — | — | offline | — | Mốc PRE: review sửa được gì, phá thêm gì |
| **B1-NEW** | Review chính thức của FAB ("review and correct…, preserve correct work") | W0, D, P | Có | NEW | 1 run mỗi task (R = 2 ở FINAL) | Baseline chính (H1) |
| **FRESH** | Bước 1 của M: tái dựng từ T (plan §2.1) | T, D, P | Có | NEW, **cùng run với bước 1 của M/M_R** | 1 run mỗi task | Làm lại từ đầu đã đủ chưa |
| **B2-LV** [A1-02] | Kiểm chứng cục bộ W0 bằng D, kiểu RARR/CRITIC. Chi tiết ở §1.3 | Lập danh sách: W0, P. Kiểm: đơn vị kiểm dạng văn bản chuẩn hoá (gồm giá trị W0), D, P | Có | NEW | Pipeline nhiều phiên mỗi task | Kiểm chứng + sửa cục bộ tốt, cùng gate và ngân sách, đã đủ chưa? (ứng viên S* mặc định) |
| **MERGE-AGENT** [A1-03] | Một run agent thấy **cả hai** file W0 và W_fresh (W_fresh dùng chung với M), cùng D, P. Hai file được đặt tên `candidate_A` / `candidate_B` theo gán ngẫu nhiên (seed = hash(task_id, 20261008)), nên agent không biết bản nào là gốc. Instruction: đối chiếu hai bản bằng bằng chứng, giữ phần đúng, nộp một workbook | W0, W_fresh, D, P | Có | NEW | 1 run mỗi task | Một agent gộp hai bản có D có thay được cấu trúc Δ + adjudication ẩn nguồn + gate không |
| **B5** | Chain review 3 vòng: W0 → W1 → W2 → W3, mỗi vòng là review chuẩn. **B5-r2** = W2, **B5-r3** = W3. Mức r cho mỗi cánh chọn trên DEV theo cost gần nhất, rồi freeze [A1-05] | W0 (rồi Wk), D, P | Có | NEW | 1 chain mỗi task | **Budget-matched**, không gọi exact compute-matched. Báo độ lệch chi phí theo task |
| **B4E** | Adjudication với **cùng** W_fresh, Δ, block, gán A/B, P, schema và chia lô như M. Gate: áp lựa chọn ≠ W0 khi `self_confidence = HIGH` | Δ, P | **Không** có D, không tool | NEW | 1 phiên mỗi task | **Ablation** của truy cập bằng chứng, không phải đối thủ thực dụng. Diễn giải đúng phạm vi |
| **B3** | Tất định, không LLM: footing/cross-footing các hàng tổng của template; so giá trị lưu với giá trị recalc của ô công thức trong template; tham chiếu chéo giữa sheet (ô lead = tổng chi tiết). Chỉ sửa sai lệch số học khi đủ thành phần | W0, D, P | Script | NEW (script) | mỗi task | Lợi ích có đạt được bằng luật đơn giản không |

### 1.3 B2-LV chi tiết [A1-02]

1. **Đơn vị kiểm (tất định):**
   - Lấy mọi ô có giá trị trong W0 thuộc vùng trả lời của T, tức ô trống trong T, cộng ô công thức của T.
   - Gom thành đơn vị theo cùng luật block của M (cùng hàng hoặc phụ thuộc công thức).
   - Dạng văn bản chuẩn hoá như M: vị trí, ngữ cảnh hàng, giá trị W0.
2. **Chọn đơn vị khi vượt ngân sách:**
   - Nếu mọi đơn vị vừa ngân sách thì kiểm hết.
   - Nếu không, một phiên triage (thấy W0, P, D) xếp hạng rủi ro và chọn top-K. K được chọn trên DEV để cost ≤ 1.2 × cost của cánh EIR tương ứng.
   - **[A2-02]** PREP-1b T10 ước ≈ 102 đơn vị mỗi workbook (proxy chỉ từ template, dải 49–143), tức khoảng 10 lô nếu lô 10. Vì vậy:
     - kích thước lô của B2-LV là tham số † **riêng**, không buộc bằng lô của M. Nó được chỉnh trong 3 lần sửa của B2-LV;
     - báo **coverage** của B2-LV theo task: số đơn vị đã kiểm / tổng đơn vị;
     - chất lượng triage là chỗ chịu lực của tính công bằng với S*. Ghi rõ điều này trong limitations.
3. **Phiên kiểm** (mới, chia lô như M, không có file W0). Với mỗi đơn vị, phiên trả:
   - `verdict ∈ {SUPPORTED, CONTRADICTED, CANNOT_DETERMINE}`;
   - `evidence_level`, `self_confidence`, `evidence_type`;
   - `citations[]`;
   - nếu CONTRADICTED: `proposed_value` cùng citation cho nó.
4. **Gate:** sửa **chỉ khi** CONTRADICTED **và** proposed_value đạt STRONG sau hợp đồng bằng chứng (y hệt M). CANNOT_DETERMINE, hoặc CONTRADICTED mà không STRONG → UNRESOLVED, giữ W0.
5. **Apply patch, kiểm hợp lệ, quyết định a:** như plan §2.4–§2.5.
   - B2-LV được tạo giá trị mới (proposed_value). Đây là chỗ khác lớp phép sửa của M, và được ghi rõ.

**Phạm vi công khai của B3:**
- Tập ô B3 được phép chạm = ô công thức trong T + hàng tổng/tổng phụ + ô tham chiếu chéo. Tập này được xác định từ T, **không** từ rubric.
- Khi đánh giá, chỉ so B3 trên các tiêu chí có vị trí (theo rubric; chỉ evaluator dùng) giao với tập ô này.
- **Kiểm chất lượng B3 (DEV) [A1-05]:** lỗi số học bơm vào phải được sửa 100%.
- **Tie-out tuỳ chọn:** chỉ mở khi bộ so khớp nhãn W0 → bảng xlsx/csv trong D đạt precision ≥ 0.90 trên 30 cặp người kiểm. Nếu mở, phạm vi B3 mở rộng tương ứng, ghi trước E3.

**Chi phí:**
- cost_M (full) = fresh + adjudication (+ kiểm TEXT).
- cost_M_R (full) = B1-NEW + fresh + adjudication (+ kiểm TEXT).
- cost_FRESH (khoa học) = chi phí của fresh run, dù run đó được dùng chung.
- cost_MERGE-AGENT (khoa học) = fresh + run gộp.
- Ledger tách riêng chi phí tiền mặt incremental của campaign.

**Ngân sách tuning:** mọi điều kiện dựa trên LLM được tối đa 3 lần sửa trên DEV, có log (plan §3).

---

## 2. Phân tích offline (không chạy agent) [A1-11]

| ID | Luật (đăng ký trước, áp trên log của M/M_R) | Đo gì |
|---|---|---|
| ABL-NOGATE | Áp mọi `forced_choice` có trong log (bỏ cả gate STRONG lẫn escalation). Đây cũng là "merge có D" từ log | Giá trị ròng của gate + escalation (KR, CR) |
| ABL-NOCHECK | Gate theo `evidence_level` **tự khai** trước khi kiểm, tức bỏ hợp đồng bằng chứng tất định và kiểm TEXT | Giá trị của kiểm citation |
| ABL-SELFCONF | Gate theo `self_confidence = HIGH` thay cho evidence_level, trên log có D | Gate bằng bằng chứng so với gate bằng độ tự tin. So với B4E (cùng kiểu gate, không có D) để tách phần đóng góp của D |
| NAIVE-MERGE | Áp mọi `forced_choice` từ log của B4E | **Chỉ mô tả**; không vào họ Holm, không vào Pareto |
| OMP | max(z0, zF) theo từng tiêu chí | **Chỉ chẩn đoán.** Không phải trần workbook khả thi, không phải gate |
| Miss funnel | Xếp mỗi lỗi W0 vào F0–F6 (M_R thêm FB-KEPT / FB-REVERTED), plan §5 | Điểm mù và chỗ rơi của correction |

**Đã thay:** ABL-PRES và ABL-ESC của bản 10/08 tạo cùng W1 (lý do ở file `04` §2), nên được thay bằng ba ablation trên.

**Giới hạn:** ablation offline đo **chính sách** trên log cố định. Nó không đại diện cho một agent chạy lại với instruction khác.

---

## 3. Contrast → claim

| Contrast | Pha | Vai trò | Claim nếu đạt luật |
|---|---|---|---|
| FRESH vs B1-NEW (H_CR) | E2 | Gate R-M | Có headroom để build M |
| FSRM / G_R | E2 | Gate R-MR | Có headroom để build M_R |
| E vs B1-NEW, E ∈ {M, M_R} | E3 | Gate G3 | Đầu tư tiếp cánh E |
| **H1: M\* vs B1-NEW** (ΔCR, ΔKR) | **E4 xác nhận** | Chính | M* cải thiện correction có ý nghĩa, với mức tăng corruption bị chặn ≤ NIM_KR, trên luna/FAB |
| **H2: M\* vs S\*** | **E4 xác nhận**, chỉ khi H1 POSITIVE | Chính, bước 2 | M* hơn đối thủ mạnh nhất cùng ngân sách |
| M* vs {B2-LV, B5, FRESH, MERGE-AGENT} \ {S*} | E4 | Phụ (Holm) | Hơn từng đối thủ tương ứng |
| M* vs B4E; ABL-*; NAIVE-MERGE | E4 | Mô tả | Chức năng của bằng chứng, gate, kiểm citation |
| M* vs B3 (trong phạm vi B3) | E3 luật numeric, E4 | Phạm vi | Lợi ích numeric không chỉ là tính lại số |
| Cánh EIR không được chọn | E4 | Mô tả | — |

- **Luật chọn M\* và S\*:** plan §7.4.
- **Nhãn kết luận:** plan §7.5.
- **Suy luận:** plan §8.1.

---

## 4. Log bắt buộc (để tái hiện)

**Mọi run:**
- task_id, split, điều kiện, **lượt r**;
- model ID, provider thực tế, effort, tham số (kể cả `max_tokens` thực truyền);
- hash của prompt/spec;
- harness version;
- thứ tự chạy và seed;
- input hash, output workbook hash;
- usage: token in/cached/out, số call, số tool call, thời gian, $;
- lỗi/retry, status.

**Riêng M, M_R, B4E, B2-LV:**
- W_fresh hash, W_base hash (M_R);
- Δ / đơn vị kiểm: các block, mỗi block kèm ô, loại, giá trị A/B (hoặc giá trị W0), ánh xạ A/B và seed;
- forced_choice / verdict, evidence_level (trước và sau khi kiểm), self_confidence, evidence_type;
- citations, operands, expression kèm kết quả kiểm; output của phiên kiểm TEXT;
- proposed_value (B2-LV); danh sách triage (nếu có);
- quyết định block, patch, kết quả kiểm patch;
- quyết định a; danh sách LATENT.

**Riêng B5:** output và chi phí của từng vòng.

**Evaluator:**
- fingerprint request;
- mọi phiếu và trạng thái;
- đồng thuận, UNSCORED;
- verdict của judge thứ hai X5;
- nhãn người theo chuyển trạng thái (PRE + POST; của từng người và sau hoà giải), mức độ nghiêm trọng;
- κ, kết quả calibration người chấm;
- thời gian xử lý trong mẫu workload;
- ánh xạ tiêu chí → ô dùng cho miss funnel (evaluator-only).

**Không bao giờ lưu credential.**

---

## 5. Chuyển đổi ID so với các bản cũ

| Bản cũ | Bản hiện tại (v3) | Ghi chú |
|---|---|---|
| B3 = FRESH (10/06) | **FRESH** | Có tên riêng |
| B6 = DETERMINISTIC (10/06) | **B3** | Chỉ numeric, trong phạm vi công khai; thêm test bơm lỗi (A1) |
| B4 = NAIVE-ADJ (run riêng) | NAIVE-MERGE (offline, từ log B4E) | Từ A1 chỉ còn mô tả |
| A3 = M−EVIDENCE | **B4E** | Từ A1: ablation, ngoài họ Holm |
| B5 = COMPUTE-MATCHED | **B5 budget-matched, chain 3 vòng** | A1: lấy r2/r3 từ một chain |
| **B2 (verify-then-revise, 1 prompt) — 10/08** | **B2-LV** | A1-02: pipeline nhiều phiên, cùng hợp đồng bằng chứng, cùng gate, cùng ngân sách |
| — | **MERGE-AGENT** | A1-03: mới |
| — | **M_R** | A1-07: cánh EIR thứ hai |
| UB1 = ORACLE-MERGE | **OMP** | Chỉ chẩn đoán |
| UB2 = ORACLE-EVIDENCE | — | Đã bỏ |
| A1 = M-UNMASKED | **X1** (mở rộng) | Không thuộc lõi |
| A4 / A5 → ABL-PRES / ABL-ESC (10/08) | **ABL-NOGATE / ABL-NOCHECK / ABL-SELFCONF** | A1-11: hai ablation cũ trùng nhau |
| Backbone terra / gpt-5.6-sol | **gpt-6-luna** | Owner chọn 10/07 |
