# FAB D4: package advisor ngày 2026-10-07 (trả lời Sol, mục tiêu 10/10, ngân sách, kế hoạch thực thi)

**Người viết:** Claude (co-advisor). Đây là sản phẩm tư vấn: không gọi API, không dùng Docker, không chạy thực nghiệm.
- Số liệu VERIFIED được tính offline từ file local đã có (chi phí trajectory, cấu trúc binder, code harness).
- Package 10/06 và mọi file đã freeze được giữ nguyên.

**Người đọc:**
- **Sol:** file 01 (bắt buộc), 02 và 03 (nên đọc).
- **Owner:** tất cả; quan trọng nhất là file 03 (tiền) và bảng quyết định bên dưới.
- **Luna:** chỉ file 05, khi owner quyết gửi.
- **Đối tác / thầy:** chưa gửi gì từ package này (xem mục 6 của bảng quyết định).

## Thứ tự đọc

| # | File | Nội dung |
|---|---|---|
| 01 | `01_CLAUDE_TRA_LOI_SOL_10_MUC.md` | Đồng ý 10/10 mục của Sol (7 mục kèm sửa); rút lại 5 claim cũ của Claude; 6 bổ sung N1–N6; ma trận điều kiện E3/E4; 5 câu hỏi cho Sol |
| 02 | `02_PHAN_TICH_MUC_TIEU_10_10.md` | Đánh giá nhận xét 10/10 của Sol; bản đồ C1–C8; 7 mối đe doạ đặc thù FAB; power và cỡ mẫu; cây quyết định gồm cả nhánh thất bại; bản đồ điểm trung thực |
| 03 | `03_NGAN_SACH_API_VA_CHIEN_LUOC_MODEL.md` | **Tiền:** đơn giá từng model (VERIFIED), bản đồ API call theo pha, 3 kịch bản × 2 backbone, tiền đi đâu, chiến lược model Mỹ / Trung Quốc, đòn bẩy tiết kiệm, kiểm soát chi, quyết định B-1…B-6 |
| 04 | `04_KE_HOACH_THUC_THI_CHO_EXECUTOR.md` | Các pha PREP-1 → E0 → E1 → E2 → DEV → E3 → E4 → E4b → E5/E6: điều kiện vào, vai trò, gate, trần; ma trận độc lập; lịch |
| 05 | `05_PROMPT_LUNA_PREP1_DRAFT.md` | Prompt Luna **$0**: collision audit, kiểm paper và luật tạo W0, roster, chi phí, nháp split, pool W0 thêm, receipt cờ, giá và năng lực harness |

## Bốn điều thay đổi so với package 10/06

1. **Đồng ý thiết kế đã gộp của Sol**, kèm các sửa chặt định nghĩa:
   - provenance quyết bằng metadata;
   - B4E chỉ bỏ bằng chứng ở bước adjudication;
   - human validation n ≈ 30 mỗi tầng;
   - G3 có GREY cho đúng +1 corruption nhẹ;
   - luật tầng numeric.
2. **Power là lỗ hổng lớn nhất còn lại.** FINAL chỉ khoảng 34 lỗi, nên chỉ thấy được hiệu ứng ≥ 19–24 pp. Đề xuất tăng W0 theo đúng quy trình FAB (N1).
3. **Ngân sách tính lại:** Standard (terra) ≈ **$285**, ≈ **$340** kể cả dự phòng. Nếu backbone phải là gpt-5.6-sol thì ≈ **$545 / $655**.
   - Tiền mở theo gate. Trước khi biết EIR sống hay chết chỉ tiêu tối đa ≈ **$78**.
4. **Phát hiện mới trong code harness (VERIFIED):**
   - FAB gọi OpenAI và Anthropic **trực tiếp**; ta chỉ có OpenRouter.
   - Opus qua OpenRouter **mất prompt caching**.
   - Dự án **chưa từng chạy một run agent mới nào**.
   - Thêm **E0**: một run thử nghiệm ≈ $1, chạy trước G2.

## Owner cần quyết

| # | Quyết định | Khuyến nghị | Khi nào |
|---|---|---|---|
| 1 | Gửi file 01 (kèm zip này) cho Sol | Có | Ngay |
| 2 | Gửi file 05 (PREP-1, $0) cho Luna | Có, ngay hôm nay. Nó không phụ thuộc vào câu trả lời của Sol. | Ngay |
| 3 | **B-1:** trần ngân sách | Standard ≈ $340 (terra), mở theo tầng | Trước E1 |
| 4 | **B-2:** nạp tiền + key Tầng 0 hạn mức $20, đặt biến môi trường cho phiên Luna | Có. Số dư cũ ≈ $5.70 không đủ. | Trước E0/E1 |
| 5 | **B-6:** có mở được key OpenAI trực tiếp (và Anthropic) không? | Có, nếu được: giải R13 (parity của judge), cùng route với FAB, Opus giữ caching | Trước E1 |
| 6 | **B-3:** nếu terra trượt G2 mà gpt-5.6-sol đạt | Chọn trước giữa: (a) ≈ $655; (b) ≈ $500 với K = 1; (c) dừng ở thesis sàn | Trước G2 (≈ 10/11) |
| 7 | **B-5:** người chấm chuyên gia kế toán/kiểm toán (≈ 3 giờ) | Có. Đòn bẩy rẻ nhất để lên 10/10. | Trước E2 |
| 8 | Cho biết **hạn nộp / ngày bảo vệ** | — | Ngay; quyết định chọn Lean / Standard / Full |
| 9 | Gửi thầy bản một trang (file 03 của package 10/06, cập nhật metric Pareto + split) | Trước khi chi Tầng 1 | Sau khi Sol trả lời |
| 10 | Ghi một dòng cho **checkpoint governance 10/10**: "#4 PRIMARY; FinchAudit giữ nguyên làm backup; P1 xử lý thế nào" | Có | Trước 10/10 |
| 11 | Sửa tài liệu cho đối tác (roadmap 10/07 còn ghi "E4 = 45 task") | Sau khi Sol trả lời | Trước khi đối tác code VERIFY |

## Nhắc quan trọng

1. **Docker:** P1 dừng **10/07 23:59**. E0, E2 và mọi run mới chỉ chạy sau giờ đó.
2. **Chưa có kết quả mức task nào** (VERIFIED trong closeout P0). Giữ nguyên tình trạng này cho FINAL bằng **phong bì niêm phong** từ E1 trở đi (file 01 §C1).
3. **Firewall:** A2 map và mọi thứ dẫn xuất từ rubric không bao giờ vào M, baseline hay demo.
4. **Tên gọi:** "Sol" là co-advisor; model là "gpt-5.6-sol".
5. **Bước tiếp theo của advisor:** sau khi Sol trả lời 5 câu ở file 01 §F, Claude viết nháp `PREREG_V2_A_E1.md`, `PREREG_V2_B_E2.md`, `BASELINE_REGISTRY_V2.md` và `SPLIT_MANIFEST_DEV_PILOT_FINAL.json` (lấy từ nháp của PREP-1). Sol duyệt, rồi hai bên ký và freeze. Sau đó mới viết prompt Luna cho E0/E1/E2.
