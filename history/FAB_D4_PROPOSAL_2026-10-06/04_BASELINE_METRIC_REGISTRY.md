# Registry: điều kiện, baseline, ablation, chỉ số, phép so sánh

**Ngày:** 2026-10-06. **Trạng thái:** DRAFT. Sẽ thành §Conditions của PREREG v2 sau khi Sol duyệt.
**Gửi:** Sol, owner, và Luna (executor) khi PREREG v2 đã chốt.

**Quy ước:**
- **Visibility** = thứ điều kiện đó được nhìn thấy.
  - W0 = workpaper điền sẵn;
  - T = template trống;
  - D = binder;
  - P = hướng dẫn/thủ tục.
  - Không điều kiện nào thấy rubric/gold, trừ UB.
- **Source:**
  - PUB = trajectory công bố (replay, chỉ tốn tiền chấm);
  - NEW = chạy agent mới trong harness chính thức (Docker, OpenRouter);
  - OFF = dựng lại offline từ log;
  - — = không cần chạy.
- **$/task** là ước tính cho backbone terra (INFERENCE), dựa trên chi phí trung vị đã VERIFIED: review terra $0.34, completion terra $0.39.

---

## 1. Điều kiện

| ID | Tên | Định nghĩa | Visibility | Source | $/task (terra) | Phase | Vai trò |
|---|---|---|---|---|---:|---|---|
| B0 | NO-REVIEW | W1 = W0 | — | — | 0 | E1 | Mốc |
| B1 | STD-REVIEW | Review chính thức của FAB ("review and correct…, preserve correct work") | W0, D, P | PUB (+ NEW trên 6 task để đo drift) | 0 (0.34 khi NEW) | E2, E3, E4 | Baseline chính |
| B2 | VERIFY-THEN-REVISE | Prompt mạnh: liệt kê các cell/claim chịu kiểm → kiểm từng mục bằng bằng chứng → sửa. Kiểu CoVe/Self-Refine, cùng harness và step budget với B1. | W0, D, P | NEW | ≈0.40 | E3, E4 | Baseline prompt mạnh |
| B3 | FRESH | Workbook completion của cùng backbone, bỏ W0. Lượt theo luật §4. | T, D, P | PUB | 0 | E2, E3, E4 | Absorber "làm lại là đủ" |
| B4 | NAIVE-ADJ | LLM thấy Δ (hai phiên bản, nhãn A/B ẩn nguồn), **không có tool, không có binder**; chọn từng δ. Không có nhánh UNVERIFIABLE. | Δ | NEW (chỉ adjudication) | ≈0.10 | E3, E4 | Absorber "glue" |
| B5 | COMPUTE-MATCHED | B1 chạy 2 lượt nối tiếp (review lại W1 của lượt 1), hoặc B1 với step budget ×2. Chọn một trong PREREG v2. | W0, D, P | NEW | ≈0.70 | E4 | Kiểm "lợi ích chỉ do thêm compute" |
| B6 | DETERMINISTIC | Không LLM: căn W0 với Source Index, kiểm footing/tie-out, sửa chỉ các lỗi số học rõ ràng | W0, D | NEW (script) | 0 | E4 (tuỳ chọn) | Absorber cho loại NUMERIC |
| **M** | **EIR** | (1) W_fresh = B3. (2) Δ = căn hàng W0 với W_fresh. (3) Adjudication ẩn nguồn, có tool và binder. (4) Preservation gate. (5) Escalation. | Bước 1: T, D, P. Bước 3: Δ, D, P. Bước 3 không biết bản nào là W0. | PUB (bước 1) + NEW (bước 2–5) | ≈0.30–0.40 | E3, E4 | Method |
| UB1 | ORACLE-MERGE | Theo từng tiêu chí: max(z⁰, z^fresh) | Rubric | OFF | 0 | E2, E3, E4 | Trần cho adjudication |
| UB2 | ORACLE-EVIDENCE | B1 kèm danh sách file bằng chứng quyết định, lấy từ A2 map (dẫn xuất từ rubric) | Rubric-derived | NEW | ≈0.40 | E4 (tuỳ chọn) | Phân tích H-A, nằm ngoài claim chính |

## 2. Ablation của M

| ID | Bỏ hoặc đổi | Source | Trả lời câu hỏi |
|---|---|---|---|
| **A1 M-UNMASKED** | Bước 1 nhận W0 thay vì T, kèm lệnh "tính lại độc lập từ nguồn". Mọi thứ khác giữ nguyên. | NEW (≈0.75/task) | **Test nhân quả cho anchoring** |
| A2 M−SOURCE-BLIND | Bước 3 biết bản nào là W0 | NEW (chỉ adjudication, ≈0.3) | Thiên lệch nguồn ở bước so sánh |
| A3 M−EVIDENCE | Bước 3 không có tool/binder (= B4) | — | Adjudication có căn cứ có cần không |
| A4 M−PRESERVATION | Áp mọi lựa chọn của adjudicator, kể cả chỗ bằng chứng yếu | OFF | Giá trị của gate trong việc giảm KR |
| A5 M−ESCALATION | Buộc chọn A/B, không có UNVERIFIABLE | OFF nếu adjudicator log lựa chọn ép buộc; nếu không thì NEW | Giá trị của escalation |
| A6 M-TOOLLESS | Bước 1 không cho python/tool tính toán | NEW | Tuỳ chọn, chỉ nếu ngân sách cho phép |

**Yêu cầu log để có A4/A5 offline.** Với mỗi δ, adjudicator ghi:
- lựa chọn ép buộc (A hoặc B, kể cả khi không chắc);
- mức bằng chứng ∈ {STRONG, WEAK, NONE};
- trích dẫn.

Preservation gate và escalation khi đó là các **luật trên log**. Luật phải được đăng ký trước và không chỉnh sau khi đã thấy kết quả TEST.

## 3. Chỉ số

| Chỉ số | Định nghĩa | Ghi chú |
|---|---|---|
| CR | P(z¹=1 \| z⁰=0) trên tiêu chí PRE ổn định, đã chấm | Mẫu số: lỗi có verdict POST. UNSCORED đếm riêng. |
| KR | P(z¹=0 \| z⁰=1) trên tiêu chí PRE ổn định | Ràng buộc non-inferiority: KR(M) ≤ KR(B1) + δ |
| Residual | 1 − CR | |
| Strict | 1[∀k: z¹=1]. Tính trên 44 task (task je_risk UNDETERMINED). | Theo cách tính chính thức |
| Partial | Điểm partial chính thức | `notes_have_context` gộp 1 điểm |
| Detection P/R | So F với E. `row_value`: khớp theo ô. Loại khác: matcher LLM có human validation. | Chỉ đo được cho M, B2, B4 (có finding có cấu trúc) |
| Escalation | Risk–coverage, AURC. Risk = tỉ lệ lỗi còn lại trong các mục ACCEPT. | RQ3 |
| Cost | $, token, số call; tách phần PUB và NEW | Báo cáo cả "chi phí nếu chạy mới bước 1" để so công bằng |
| Touch-rate | Số cell bị sửa; số request POST khác PRE | Dùng điều chỉnh noise (file 01, F8) |
| FFP, KBM, FBR, OM | Xem file 02 §3 | E2 |
| Noise floor | Flip rate một lượt chấm, đo trên PRE ổn định (E1) | δ |
| V-H precision | Số chuyển trạng thái được người xác nhận / số chuyển trạng thái judge gán, theo từng tầng | Headline về corruption cần ≥ 70% |

## 4. Luật chọn lượt completion cho B3 và M (đăng ký trước)

1. Lấy attempt-01 của backbone.
2. Sau replay, nếu cell-diff với W0 = 0 (tức đó chính là generator của W0), hoặc replay không TRUSTED, thì lấy attempt kế tiếp. Ghi lý do.
3. E2 dùng attempt-01 và attempt-02 để ước FFP. M dùng đúng lượt mà luật 1–2 chọn ra; không chọn lượt "tốt nhất".

## 5. Phép so sánh (contrast) và claim tương ứng

| Contrast | So sánh | Claim nếu thắng |
|---|---|---|
| C-MECH | M vs A1 (M-UNMASKED) | Nhìn W0 trước làm giảm sửa lỗi: bằng chứng **nhân quả** cho anchoring trong setting này |
| C-UTIL | M vs max(B1, B2, B3) | M có ích thực tế |
| C-GLUE | M vs B4, và (M − B1) / (UB1 − B1) | Adjudication có căn cứ là thành phần chịu lực, không phải glue |
| C-PRES | M vs A4 | Preservation giảm KR |
| C-COMP | M vs B5 | Lợi ích không chỉ do compute |
| C-TRANSFER | M vs B1 trên backbone mạnh | Method còn giá trị với model mạnh |
| C-TYPE | Mọi contrast trên, chia theo loại tiêu chí | Bản đồ "độc lập giúp ở đâu" |

**Firewall.** M và mọi baseline không phải UB chỉ dùng phần nhìn thấy được (W0 hoặc T, D, P). A2 map và mọi đại lượng dẫn xuất từ rubric chỉ được dùng cho UB2, cho phân tầng và cho đánh giá. Vi phạm thì run đó vô hiệu.
