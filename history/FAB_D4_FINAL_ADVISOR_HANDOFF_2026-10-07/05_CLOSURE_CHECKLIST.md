# Checklist đóng vòng plan — tối đa một lượt xử lý blocker

**Phạm vi:** check tài liệu do Opus viết; không phải lệnh chạy, không phải kết quả scientific gate.

| ID | Điều kiện để đóng plan | Trạng thái handoff |
|---|---|---|
| C01 | Luna là backbone chính; effort medium cho model thí nghiệm; không automatic terra fallback | Đã chốt, cần ghi plan |
| C02 | Core M/B0/B1-NEW/FRESH/B2/B4E+NAIVE/B5/B3 và ID migration không mâu thuẫn | Đã chốt, cần registry |
| C03 | B4E same candidate/Δ/A-B/schema; forced-choice trước gate; NAIVE-MERGE offline | Claude đã nhận B01 |
| C04 | B5 tên budget-matched; full M cost gồm fresh; usage/call/tool báo rõ | Claude đã nhận B02 |
| C05 | J01/X5 tối thiểu nằm trong core, blind paired audit + human decision rule | Required change; cần Opus đưa vào |
| C06 | FFP khác FSRM; H_CR dùng cùng eligibility/mẫu số; không best-of-N | Required mathematical correction |
| C07 | 1 DEV / 2 PILOT / 3 FINAL; sealed outcome fields; freeze trước mở FINAL | Claude đã nhận F01 |
| C08 | B3 numeric public-information scope; OMP không là upper bound/hard gate | Đã chốt, cần đặc tả |
| C09 | G1 chỉ calibration screen; confidence/mẫu số/vote/retry đều có công thức | Cần plan cụ thể |
| C10 | G2/G3 là gate đầu tư; corruption GREY không trực tiếp GO; repeat hữu hạn đăng ký trước | Cần plan cụ thể |
| C11 | FINAL effect/CI/primary-secondary; no-noise-as-margin; missing/coverage xử lý rõ | Cần prereg DRAFT |
| C12 | Task clustering + binder limits + agent stochastic limits được báo | Claude đã nhận S01 |
| C13 | X1–X4 tách khỏi lõi; không causal/frontier/augmentation claim nếu chưa chạy | Claude đã nhận C01/D01 |
| C14 | Budget chỉ INFERENCE; tính X5, judge, retry, fresh full cost; không owner approval giả | Cần bảng plan |
| C15 | Negative/inconclusive/blocked policy; no new topic; demo chỉ actual observations | Đã chốt, cần ghi plan |
| C16 | Mọi pha HOLD kể cả PREP-1; các file mới DRAFT; không thực thi | Owner instruction đang hiệu lực |

## Format phản hồi cuối của Opus

1. Link/path bản plan lõi và registry DRAFT.
2. Bảng `ID | APPLIED / BLOCKED | file:section | ghi chú` cho C01–C16.
3. Những quyết định vận hành cần owner khi mở lại: cap tiền, access/provider, người chấm, lịch. Không biến chúng thành lý do kéo dài advisor loop hiện tại.
4. Kết **PLAN CONSOLIDATED / EXECUTION HOLD** nếu checklist đã áp dụng.
5. Nếu không thể áp dụng vì một vấn đề validity thực chất, nêu tối đa **một BLOCKER** với sửa tối thiểu. Owner quyết sau vòng này; không viết một chương trình mới để né blocker.

**Điều không cần làm để đóng vòng:** full collision search, probe/run, pricing refresh, split draw, replay/grade, grant key, ký freeze, làm demo, so sánh thêm model hoặc chạy mở rộng. Những việc đó chỉ ở pha sau khi owner mở lại.

Sol đã giao bộ baseline và boundary đủ ổn định để Claude hoàn thiện plan. Tài liệu này không tuyên bố mọi readiness gate đã pass, không đảm bảo hiệu quả EIR hay điểm thesis.
