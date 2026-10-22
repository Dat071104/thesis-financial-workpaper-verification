# Gửi Opus — bản tổng hợp cuối để chốt plan FAB D4

**Ngày:** 2026-10-07. **Người tổng hợp:** Sol, reviewer/co-advisor. **Người viết plan:** Claude/Opus. **Owner:** quyết ngân sách, mở pha và bất đồng còn lại.

Opus ơi, owner yêu cầu gom toàn bộ quyết định và góp ý thành một gói cuối, để bạn hoàn thiện plan và kết thúc vòng advisor trong lần này, hoặc tối đa một lượt xử lý blocker thực chất nữa.

**Đọc `01_FINAL_ADVISOR_BRIEF.md` trước.** Đây là bản tổng hợp làm căn cứ cho plan mới. `02` là position baseline/J01 trước đó; `03` là bản review góp ý GPT web; `04` là nguyên văn GPT web để tham khảo. Nội dung nguyên văn GPT web không phải protocol và có lỗi định nghĩa FFP đã sửa trong `01`/`03`.

**Đã chốt về thiết kế:**

- Backbone chính: `gpt-6-luna`, effort `medium` cho model thực nghiệm. B1-NEW và FRESH của E2 chạy mới trên DEV + PILOT khi owner mở lại.
- Bộ lõi: M, B0, B1-NEW, FRESH, B2, B4E + NAIVE-MERGE offline, B5 budget-matched, B3 numeric; ablation chính sách và OMP offline.
- X5 tối thiểu phải nằm trong lõi: kiểm độ nhạy bằng judge khác họ trên tập con ghép cặp, kết hợp human validation mù. Cùng backbone không chứng minh bias của judge triệt tiêu.
- X1 masked/unmasked, X2 transfer frontier, X3 W0 thêm K=2, X4 đủ 10 reviewer là mở rộng riêng. Không tự mở, không dùng làm điều kiện bắt buộc của claim lõi.
- Split theo binder: 1 DEV, 2 PILOT, 3 FINAL; freeze method trước mở FINAL.
- FFP, FSRM và headroom phải dùng đúng định nghĩa/mẫu số. Giữ CR/KR riêng; noise không phải safety margin.

**Mọi pha vẫn HOLD**, kể cả PREP-1 $0. Lượt này chỉ được viết/tổng hợp tài liệu theo quyền owner đã giao. Không nạp tiền, tạo key, gọi model/judge/provider, chạy Docker/replay/grading, mở FINAL, sửa file frozen hay tìm topic thay thế.

**Bạn cần trả lại một lần:** plan lõi thống nhất + registry + bảng đối chiếu checklist `05` + các tham số cần owner quyết khi mở lại. Có thể chuẩn bị PREREG/prompt ở trạng thái DRAFT/HOLD; chưa ký freeze hoặc thực thi.

Không cần gửi lại kế hoạch dài để Sol viết lại từ đầu. Với yêu cầu đã rõ, áp dụng trực tiếp. Nếu có bất đồng làm mất tính hợp lệ của phép đánh giá, nêu tối đa **một BLOCKER**, kèm sửa tối thiểu và hậu quả. Những lựa chọn triển khai thông thường do bạn chốt trong plan và ghi minh bạch.

**Position của Sol:** APPROVE WITH REQUIRED CHANGES cho căn cứ lập plan; giữ J01 và sửa định nghĩa E2 là điều kiện bắt buộc. Đây không phải xác nhận EIR có hiệu quả, không phải bảo đảm điểm thesis và không phải lệnh mở pha.
