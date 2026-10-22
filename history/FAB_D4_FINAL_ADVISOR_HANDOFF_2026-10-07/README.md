# FAB D4 — final advisor handoff cho Opus

**Khởi tạo:** theo trao đổi advisor ngày 2026-10-07. **Hoàn tất đóng gói:** 2026-10-08, Asia/Bangkok. Tên thư mục giữ ngày của vòng advisor để liên kết các gói đã trao đổi.

**Trạng thái:** PLAN INPUT / EXECUTION HOLD. Đây là tài liệu mới do owner yêu cầu tổng hợp; không sửa file governance/frozen/STATE hoặc mở pha.

## Đọc theo thứ tự

1. `00_TIN_NHAN_GUI_OPUS.md`: dán nguyên văn kèm zip.
2. `01_FINAL_ADVISOR_BRIEF.md`: brief thống nhất để Claude/Opus viết plan mới.
3. `05_CLOSURE_CHECKLIST.md`: bảng kiểm đóng vòng, tối đa một blocker thực chất.
4. `02_PRIOR_ADVISOR_BASELINE_SIGNOFF.md`: position trước về baseline/luna và J01.
5. `03_PRIOR_REVIEW_GPT_WEB_AND_CORRECTIONS.md`: review của Sol đối với bản GPT web.
6. `04_GPT_WEB_ORIGINAL.txt`: bản người dùng cung cấp, giữ nguyên bytes; đọc như ý kiến tham khảo, không như protocol.
7. `INPUT_RECEIPTS.json`: hash input đã xác minh và phạm vi lookup/write.

`MANIFEST.sha256` bao phủ mọi file payload, loại chính manifest khỏi danh sách để tránh vòng hash. Zip SHA-256 được ghi trong file `.zip.sha256` nằm cạnh zip, không đưa chính hash zip vào payload.

## Authority và giới hạn

- Chỉ đạo owner mới nhất và HOLD là ưu tiên cao nhất.
- `01` tổng hợp căn cứ cho plan; `02`/`03` là bản lưu position từ chat, không phải export từng byte của log hệ thống.
- `04` chứa lỗi FFP và các mục tiêu mở rộng; đã sửa/giới hạn trong `01`/`03`.
- Những bản plan/prompt cũ giữ read-only; không chạy PREP-1 vì dòng “ready to send” trong gói cũ.
- Gói này không chứng minh evaluator/harness/readiness gate đã pass. EIR chưa có result. Budget chưa duyệt.
- Không có credential, raw experiment receipt hoặc dataset trong gói.

## Kết quả mong đợi

Opus trả plan/registry DRAFT thống nhất + checklist đối chiếu, kết `PLAN CONSOLIDATED / EXECUTION HOLD`. Chỉ một blocker nếu ảnh hưởng validity không thể giải bằng sửa tối thiểu. Không tự mở phase, model search hoặc causal/transfer suite.
