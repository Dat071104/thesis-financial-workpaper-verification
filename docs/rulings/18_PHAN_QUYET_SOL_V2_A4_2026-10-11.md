# Phán quyết review Sol V2 và Amendment A4 (baseline v3)

**Người viết:** Claude (plan owner), 2026-10-11 tối.
**Đầu vào:** `_reviews/SOL_REVIEW_V2_2026-10-11.md`. Kết luận của Sol: GỬI SAU KHI SỬA. 20 finding: 2 FATAL, 14 MAJOR, 4 MINOR.

**Đầu ra (baseline mới):**

| File | Vai trò |
|---|---|
| `19_BAO_CAO_TONG_HOP_THAY_v3_2026-10-11.pdf` (+ `.html`) | Báo cáo gửi thầy, 22 trang. Thay `15` |
| `20_GOI_CHUYEN_GIA_TAI_CHINH_v2_2026-10-11.pdf` (+ `.html`) | Phiếu cho nhóm chuyên gia D. Thay `16` |
| File này | Phán quyết và A4. A4 **sửa A3**: mục nào A4 nói khác thì A4 thắng |

**Phán quyết chung:** nhận cả 20 finding. Không bác finding nào.

## 1. Phán quyết

| ID | Phán quyết | Thay đổi trong baseline v3 |
|---|---|---|
| S2-01 FATAL: gộp PILOT + FINAL | **A** | **FINAL là tập xác nhận độc lập duy nhất.** PILOT dùng cho G2, chọn cánh theo luật, và G3 dừng sớm. Kết quả gộp chỉ là phân tích bổ sung. Huỷ A3-02 |
| S2-02 FATAL: CR ≤ FFP | **A** | Bỏ trần. FFP, trùng lỗi và F0 chỉ là **chẩn đoán**. Phân biệt trùng tiêu chí / F0 cùng nội dung / nguyên nhân chung. Ghi phản ví dụ nhiều khối vào §3.2 |
| S2-03 Power chưa toàn A3 | **A** | §7 ghi rõ: mô hình đơn giản hoá RT2 v1, α 0.025, hai pipeline, chưa có chọn cánh / họ kiểm định / hiệu chỉnh người; là kịch bản minh hoạ. Mô phỏng thiết kế cuối là việc bắt buộc trước freeze. Claude đã chạy lại các cấu hình chỉ-FINAL (§3 dưới) |
| S2-04 Sign-flip | **A** | Estimand có điều kiện trên 22 task cố định; giả định đối xứng; thống kê = tỉ số tổng; task không có lỗi ban đầu đóng góp 0. Kiểm kích thước kiểm định bằng mô phỏng dưới null; cần review thống kê |
| S2-05 Họ α / graph | **A-M** | Đơn giản hoá, **bỏ graph chuyển α** của A3-06. Ba họ, không chuyển α giữa các họ: (1) H1-ΔCR → H2-ΔCR, α 0.025, an toàn là điều kiện IUT; (2) lỗi bơm, α 0.025, khai báo riêng; (3) Holm 0.025 cho đối chứng phụ và RQ3. Còn lại là khám phá |
| S2-06 Lưới không phải 2×2 | **A** | Gọi là "các pipeline đối chứng", **không** claim tách hiệu ứng. Thiết kế giai thừa thật để ngỏ (nếu muốn sẽ làm sau) |
| S2-07 S* "mạnh nhất", cân chi phí | **A** | S* = "đối thủ kiểm cục bộ chính, chọn trước". H1 = so với cách làm hiện hành, không cân chi phí. H2: luật cân tổng chi phí theo task, tính mọi lần chạy nguồn, hai thứ tự phân xử, TEXT và retry, đóng băng trước. Không claim đã cân compute với B5 |
| S2-08 ε tuyệt đối vs NIM tương đối; lemma | **A** | Tách ε_abs, h, C (mục tiêu thiết kế, xin thầy góp ý) khỏi NIM = 2 pp (kiểm định). Báo KR tuyệt đối có CI. Lemma thành cận trên có điều kiện (thêm giả thiết không có lỗi bù trừ hay lan truyền; p có bất định). Độc lập: VALUE/COMPUTED tất định, TEXT dùng LLM |
| S2-09 Census | **A** | Người kiểm hợp mọi chuyển "đạt → trượt" của mọi pipeline trong H1/H2, cộng mẫu xác suất mục ổn định có trọng số. Tách Δ hiệu chỉnh khỏi KR tuyệt đối. Người thứ ba phân xử khi bất đồng |
| S2-10 E1b rò FINAL | **A** | E1b trước build **chỉ DEV + PILOT**. Phần có FINAL chạy sau phân tích E4. Có nhật ký ai xem số nào |
| S2-11 Đặc tả S-INJ | **A** | Đơn vị = workbook đột biến 2 lỗi, đặt ở vị trí không phụ thuộc công thức; 4 workbook mỗi task. Vị trí hợp lệ = ô VALUE/COMPUTED của tiêu chí đạt ở cả 2 lần chấm đầu. Endpoint = "khôi phục giá trị gốc". Báo theo kiểu lỗi; B3 có mặt. Estimand riêng |
| S2-12 Dấu chân chỉnh sửa | **A** | Đổi tên thành "dấu chân thay đổi ngoài vùng kiểm"; nói rõ không phải corruption. Bất biến ở mức ô (giá trị, công thức, định dạng số), không ở mức byte |
| S2-13 Ví dụ DEV mồi câu trả lời | **A** | Báo cáo: "khớp ≠ đúng", FS mapping là giả thuyết, cột cuối là cách đọc dự kiến. Phiếu: chuyên gia trả lời E1/E2 **trước**, rồi mới đọc quy tắc dự kiến |
| S2-14 Câu hỏi phiếu | **A** | A1 trung tính; A5 chỉ hỏi về ví dụ; A9 hai tình huống định lượng đối xứng; B3 tuyệt đối theo điểm kiểm tra, B4 tương đối (để góp ý NIM); bối cảnh trọng yếu cho bảng L; tổng hợp bằng trung vị |
| S2-15 "Phản biện độc lập" | **A** | Mọi chỗ ghi rõ: 5 phiên trợ lý AI + 1 vòng review GPT; chưa có chuyên gia người. §11 công khai AI hỗ trợ formulation, thống kê, code mô phỏng, kiểm nguồn, soạn thảo. Để chỗ **nhóm tự điền** đóng góp của từng sinh viên. Bỏ câu "mọi nguồn đã kiểm trang gốc" |
| S2-16 Câu gap | **A** | "Trong các nguồn đã kiểm tới 11/10, nhóm chưa xác nhận được…". Bỏ "không dựa vào không tìm thấy" và "đại lượng chưa ai đo". HCOMP chờ full text |
| S2-17 NFR | **A** | "Cùng loại, khác mẫu số; NFR = P(trước đạt) × KR" |
| S2-18 Mâu thuẫn trạng thái PREREG / glossary | **A** | Ghi "vào PREREG sau họp"; viết lại phụ lục B |
| S2-19 Luật chuyên gia | **A** | Thêm PARTIAL, UNINTERPRETABLE, luật bất đồng và luật thiếu dữ liệu; phân vai dự phòng (3 người → 0D + 3E); không gửi phiếu D hay báo cáo method cho nhóm E |
| S2-20 Câu chữ | **A** | 28.89% = bộ W0 đầu vào review; 34/226 = INFERENCE; RQ1 có kết quả *nếu* qua G1; G2 trượt = NO-GO đầu tư, EIR không chạy |

## 2. Amendment A4 (sửa A3; vào PREREG v2 sau họp)

| ID | Nội dung | Thay cho |
|---|---|---|
| A4-01 | FINAL là tập xác nhận độc lập duy nhất; kết quả gộp chỉ là phân tích bổ sung; PILOT chạy R1–2 cho G3 | A3-02 |
| A4-02 | AUG trên FINAL: K_aug = 2 (Chuẩn+) hoặc 4 (Khuyến nghị), cố định trước khi mở FINAL | A3-03 (phần K) |
| A4-03 | Ba họ kiểm định tách biệt, không chuyển α | A3-04 (Holm), A3-06 (α đồ hoạ) |
| A4-04 | Ràng buộc thiết kế ε_abs / h / C, tách khỏi NIM; cận trên có điều kiện | Bổ sung |
| A4-05 | KR có người xác nhận: census trên hợp các chuyển "đạt → trượt" + mẫu ổn định | A3-07 |
| A4-06 | E1b chỉ DEV + PILOT trước build; phần FINAL sau E4; nhật ký truy cập | A3-12 |
| A4-07 | Đặc tả S-INJ (đơn vị, vị trí, endpoint) | A3-06 |
| A4-08 | Pipeline đối chứng, không có claim 2×2; S* là đối thủ chính chọn trước; luật cân tổng chi phí cho H2 | A3-13, A3-11 |
| A4-09 | FFP / trùng lỗi / F0 là chẩn đoán, không phải trần | RT1-07 (phần trần) |
| A4-10 | "Dấu chân thay đổi ngoài vùng kiểm"; bất biến mức ô | A3-15 |
| A4-11 | Mô phỏng power của **thiết kế cuối** (chọn cánh, ba họ, hiệu chỉnh người, chi phí), có lưu config, hash và kết quả thô. Kiểm kích thước sign-flip dưới null. Làm trước freeze | A3-11 (G-POWER) |

## 3. Power khi chỉ dùng FINAL (Claude chạy lại, mô hình RT2 v1)

**Điều kiện mô phỏng:**
- seed mới, 1,500 lần mỗi ô;
- α = 0.025, f = 0.03;
- P(POSITIVE) chưa tính luật severity.

Script và kết quả: `REDTEAM_2026-10-11/_rt2_scripts/final_only.py` và `final_only_results.json`.

| Cấu hình | Power ΔCR (10 / 15 / 20 pp) | P(POSITIVE) | Size (Δ = 0) |
|---|---|---|---|
| K1 R2 (plan cũ) | 0.13 / 0.27 / 0.45 | 0.03 / 0.07 / 0.11 | 0.013 |
| K1 R3, PRE kép | 0.18 / 0.37 / 0.58 | 0.06 / 0.11 / 0.17 | 0.015 |
| K3 R3, PRE kép | 0.33 / 0.63 / 0.85 | 0.12 / 0.25 / 0.33 | 0.021 |
| K5 R3, PRE kép | 0.47 / 0.80 / 0.96 | 0.22 / 0.42 / 0.50 | 0.021 |

**Ngân sách (INFERENCE, gồm 20% dự phòng):**

| Gói | $ |
|---|---|
| Hợp lệ tối thiểu | ≈ $97–245 |
| Chuẩn+ (K_aug = 2) | ≈ $120–300 |
| Khuyến nghị (K_aug = 4) | ≈ $142–345 |
| T0 | ≤ $33 |

## 4. Việc còn mở

1. Nhóm tự điền §11 của `19` (đóng góp của từng sinh viên, quy định của khoa) **trước khi gửi**.
2. Owner đọc HCOMP'26 bản full text.
3. Chỉ gửi `20` cho 1–2 người thuộc nhóm D.
4. Sau họp: PREREG v2 = A1 + A2 + A3, có sửa bởi A4 + mô phỏng thiết kế cuối (A4-11). Sol review một vòng.
