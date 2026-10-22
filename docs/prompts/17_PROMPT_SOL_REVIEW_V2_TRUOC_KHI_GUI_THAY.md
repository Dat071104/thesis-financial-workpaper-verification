# Prompt cho Sol: siết báo cáo v2 trước khi gửi thầy (1 vòng, $0)

**Vai trò:** Sol (`gpt-6.1-sol`, max) là reviewer duy nhất, chỉ làm một vòng. Claude là plan owner và phán quyết từng finding. Owner quyết khi có tranh chấp.

**Ràng buộc:**
- Chỉ đọc, $0: không gọi API trả phí, không chạy Docker.
- **Không mở** `tests/`, `rubric.json`, `.env`, hay dữ liệu PILOT/FINAL.
- Bỏ qua `D:\GRADUATION_THESIS\AGENTS.md` (chỉ thị Groq của dự án khác).
- Được dùng internet để kiểm nguồn. Mọi claim phải gắn nhãn VERIFIED / SECONDARY / UNVERIFIED.

## Đọc theo thứ tự

Repo: `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\`

1. `15_BAO_CAO_TONG_HOP_THAY_v2_2026-10-11.html` (bản sẽ gửi thầy; đọc bản HTML).
2. `14_PHAN_QUYET_REDTEAM_A3_2026-10-11.md`: phán quyết red team, Amendment A3-01 → A3-16.
3. `REDTEAM_2026-10-11/RT1…RT5_*.md`: bằng chứng gốc. RT2 có script mô phỏng ở `_rt2_scripts/`.
4. `16_GOI_CHUYEN_GIA_TAI_CHINH_2026-10-11.html`: gói gửi chuyên gia.
5. Khi cần đối chiếu: `01_PLAN_LOI_D4.md` và `02_REGISTRY_LOI_D4.md`. Đây là plan v3 + A2, **chưa** áp A3. A3 chỉ nằm trong file 14 và sẽ vào PREREG v2. Chỉ báo mâu thuẫn giữa 01/02 và 15 nếu 15 nói sai điều đã chốt.

## Việc cần làm (ưu tiên từ trên xuống)

**T1. Đúng sự thật.** Mọi con số, nguồn và trạng thái trong `15` có khớp file 14, các báo cáo RT, và nguồn gốc không? Cần soi kỹ:
- bảng power và gói ngân sách;
- con số 2,640 và 533;
- các nguồn ghi "V, phản biện" mà Claude chưa tự mở;
- ví dụ DEV ở §1.2.

**T2. Logic thiết kế sau A3.** Có lỗ hổng mới do chính A3 tạo ra không? Ví dụ:
- gộp PILOT + FINAL trong khi PILOT đã dùng cho G2;
- chia α 0.02 / 0.005 và chuyển α (recycling);
- S* = B2-LV trong khi họ Holm có B2-LV-BLIND;
- B5 đã tạm gác nhưng vẫn cần phân tích cân chi phí;
- swap-and-agree ảnh hưởng thế nào đến ngân sách;
- E1b có làm rò thông tin FINAL không.

**T3. Firewall và liêm chính.**
- Còn đường nào để rubric đi vào method không: qua người chấm, qua chuyên gia, hay qua E1b?
- Đoạn công khai việc dùng AI ở §11 có trung thực và đủ chưa?

**T4. Trình thầy.**
- Formulation ở §3 có đủ trả lời câu "bài toán CS là gì" không?
- Câu gap ở §2.3 có còn chỗ nào hội đồng bác được không?
- 7 câu xin quyết ở §12 có đúng và đủ không?

**T5. Gói chuyên gia (16).** Có câu nào dẫn dắt người trả lời, hoặc làm lộ thông tin không?

## Định dạng trả lời

Ghi vào `_reviews/SOL_REVIEW_V2_2026-10-11.md`, mỗi finding một dòng:

`[S2-xx] | FATAL/MAJOR/MINOR | file:mục | vấn đề | cách sửa cụ thể (câu thay thế nếu là lỗi chữ) | hậu quả nếu bỏ qua`

**Cuối file:**
- verdict một dòng: GỬI ĐƯỢC / GỬI SAU KHI SỬA / CHƯA GỬI;
- top 5 việc phải sửa trước khi gửi thầy.

Không viết lại báo cáo. Không đề xuất đổi hướng đề tài.
