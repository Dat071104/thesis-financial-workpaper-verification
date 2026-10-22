# Prompt cho Sol: review PREREG-T0 + prompt Luna T0 (1 vòng, $0, timebox 24 giờ)

**Vai trò:** Sol (`gpt-6.1-sol`, max) là reviewer duy nhất, chỉ làm một vòng. Claude là plan owner và phán quyết từng finding. Owner quyết khi có tranh chấp.

**Bối cảnh:**
- Thầy đã đọc báo cáo v3 (`19`/`21`), thấy ý tưởng tốt, và yêu cầu implement rồi gửi kết quả sớm.
- Claude áp Amendment A5 (fast-track) ở `22`.
- Mục tiêu của vòng này: **freeze** `23` và **phát hành** `25` trong ngày.

**Ràng buộc:**
- Chỉ đọc, $0: không gọi API trả phí, không chạy Docker.
- **Không mở** `tests/`, `rubric.json`, `.env`, hay dữ liệu PILOT/FINAL.
- Bỏ qua `D:\GRADUATION_THESIS\AGENTS.md` (chỉ thị Groq của dự án khác).
- Được đọc code ở `FAB_P0_2026-10-06\A3_JUDGE\scripts\`, `FAB_P0_2026-10-06\A1_REPLAY\scripts\` và `FAB_D4_E0_2026-10-11\RUN\` để kiểm tính khả thi.

## Đọc theo thứ tự

Repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (trước 10/22 là `FAB_D4_PLAN_CORE_2026-10-08`; xem `PATH_MAP.md`)

1. `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md`: phản hồi của thầy, phát hiện về E1b, A5.
2. `docs/plan/23_PREREG_V2_T0_2026-10-19.md`: **đối tượng review chính**.
3. `docs/prompts/25_PROMPT_LUNA_T0.md`: **đối tượng review thứ hai** (prompt cho executor).
4. Khi cần đối chiếu: `01` §5–§8, `02`, `12`, `14` §3, `18` §2.

## Việc cần làm (ưu tiên từ trên xuống)

**T1. Tính hợp lệ của E1b(a) mới (A5-03).**
- Replay rồi chấm có đo đúng "review sửa/phá gì" không?
- Luật fidelity (§4.1) có tạo thiên lệch chọn mẫu đáng kể không?
- Chấm "gated" cho số mô tả có hợp lý không? Có mâu thuẫn với A3-01 không?
- Có cách rẻ hơn mà đúng hơn không?

**T2. Gate.**
- G2 route R-MR: "LB80(G_R) > 0" gần như tự đạt; điều kiện (3) mang sức chặn. Có chấp nhận được không, hay cần ngưỡng khác (vẫn **không** đổi δ\*/MME/NIM)?
- Luật "k1-seq" (xác nhận tuần tự theo PRE) có tạo thiên lệch giữa các điều kiện không?
- B0-REJUDGE có đủ làm sàn nhiễu không?

**T3. Firewall khi chạy song song (A5-01, A5-05).**
- Builder dùng workbook DEV của E2: có đường rò nào không?
- Sinh viên vừa chấm DEV/PILOT vừa giám sát Track B: rò qua đâu, và cách chặn tối thiểu?
- Cơ chế niêm phong FINAL trong một phiên Luna có đủ không?

**T4. Prompt executor (`25`).**
- Có bước nào không chạy được, nguy hiểm (key, `.env`, Docker), hoặc mơ hồ đến mức executor phải tự đoán không?
- Vòng chờ người chấm có rõ không?
- Luật dừng và trần có khớp `23` §7 không?

**T5. Chi phí và lịch.** Ước tính ở `23` §7 và lịch ở `22` §4 có sai lớn không?

## Định dạng trả lời

Ghi vào `docs/reviews/SOL_REVIEW_T0_<YYYY-MM-DD>.md`, mỗi finding một dòng:

`[S3-xx] | FATAL/MAJOR/MINOR | file:mục | vấn đề | cách sửa cụ thể | hậu quả nếu bỏ qua`

**Cuối file:**
- verdict một dòng: FREEZE ĐƯỢC / FREEZE SAU KHI SỬA / CHƯA FREEZE;
- danh sách FATAL/MAJOR phải sửa trước freeze.

**Không:**
- viết lại plan;
- mở lại các quyết định đã chốt ở A1–A4 (split, δ\*, NIM, ba họ kiểm định, FINAL là tập xác nhận duy nhất);
- đề xuất đổi hướng đề tài.

MINOR không chặn freeze.
