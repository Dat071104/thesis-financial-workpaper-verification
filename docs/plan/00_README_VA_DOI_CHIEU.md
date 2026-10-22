# FAB D4: plan lõi hợp nhất, đối chiếu checklist đóng vòng

> **Cập nhật 2026-10-10:**
> - PREP-1b đã được phán quyết: ACCEPTED, PASS WITH ISSUES. Plan lên v3 + **A2** (`07_PHAN_QUYET_PREP1B_2026-10-10.md`).
> - Thêm kiểm kê ngân sách ba gói (`08`), brief cho thầy (`09`), prompt E0 smoke ≤ $5 (`10`).
> - Handoff cho phiên sau: `11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md`.
> - Bước tiếp: owner chạy E0 → họp thầy.

> **Cập nhật 2026-10-09:**
> - PREP-1 đã được phán quyết: ACCEPTED, PASS WITH ISSUES.
> - Plan và registry lên **v3 (Amendment A1)** theo review Sol 6.1. Xem `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md`.
> - Bước tiếp: PREP-1b (`05_PROMPT_SOL_PREP1B_ADDENDUM.md`).
> - Phần dưới đây là bản ghi ngày 10/08, giữ nguyên.

**Ngày:** 2026-10-08. **Người viết:** Claude (plan owner). **Trả lời cho:** `FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07` (Sol), zip sha `307cf83c…40bc` (đã kiểm khớp).

**Trạng thái:** DRAFT. **EXECUTION HOLD**, kể cả PREP-1. Chưa ký freeze. Không có run, API, Docker hay grading nào được thực hiện. STATE và các file frozen không bị sửa.

## 1. File

| File | Nội dung |
|---|---|
| `01_PLAN_LOI_D4.md` | Plan lõi: phạm vi/claim, thuật toán M, split/niêm phong, metric, evaluator (G1 + X5), gate G2/G3, quy tắc E4, giới hạn, chi phí, mở rộng |
| `02_REGISTRY_LOI_D4.md` | Registry điều kiện, phân tích offline, contrast → claim, log bắt buộc, chuyển đổi ID |

## 2. Đối chiếu checklist C01–C16

| ID | Trạng thái | Vị trí | Ghi chú |
|---|---|---|---|
| C01 | APPLIED | 01 §1.2, §1.5 | luna, effort medium, ghim route; không fallback terra |
| C02 | APPLIED | 02 §1, §5 | Bộ lõi đầy đủ; bảng chuyển đổi ID (B3 cũ → FRESH, B6 cũ → B3) |
| C03 | APPLIED | 01 §2.3; 02 §1 (B4E, NAIVE-MERGE) | Cùng fresh, Δ, block, A/B, schema; forced_choice luôn được log; gate của B4E là HIGH self-confidence, nên B4E không mặc định giữ W0 |
| C04 | APPLIED | 02 §1 (B5, Chi phí) | Gọi là budget-matched; cost_M tính đủ cả fresh; báo usage, call, tool |
| C05 | APPLIED | 01 §6.3; 01 §7.2–7.5 | Judge thứ hai khác họ trên mẫu ghép cặp (census ≤ 60), người chấm mù, luật quyết định Δ_hc và cờ nhạy judge |
| C06 | APPLIED | 01 §5, §7.2 | FFP ≠ FSRM; H_CR là chênh lệch đếm trên cùng mẫu số; một lượt fresh cố định |
| C07 | APPLIED | 01 §4 | Split 1/2/3; niêm phong mọi trường kết quả; evaluator tách biệt cho FINAL; freeze v2-C trước khi mở |
| C08 | APPLIED | 02 §1 (B3), §2 (OMP) | Phạm vi B3 xác định từ template; OMP chỉ để chẩn đoán |
| C09 | APPLIED | 01 §6.1–6.2 | Vote k = 3, phiếu hợp lệ, retry, NO_CONSENSUS, công thức flip, δ_noise, dải calibration, human check 24/30 |
| C10 | APPLIED | 01 §7.2–7.4 | Gate đầu tư; GREY không trực tiếp GO; đúng một lượt lặp đã đăng ký, gộp số đếm |
| C11 | APPLIED | 01 §7.5, §5 | CI 95% bootstrap theo cluster task cho chênh lệch; ε_KR = 0; MME 5 pp; Holm; missing có ITT + 2 sensitivity |
| C12 | APPLIED | 01 §8 | Cluster theo task, giới hạn theo binder (LOBO), giới hạn một run, nêu power |
| C13 | APPLIED | 01 §1.4, §10 | X1–X4 tách khỏi lõi; không claim nhân quả, frontier hay augmentation |
| C14 | APPLIED | 01 §9 | Toàn bộ là INFERENCE theo 3 kịch bản $/run; đã tính X5, judge, chấm lại, GREY; trần chỉ là đề xuất |
| C15 | APPLIED | 01 §7, §10 | POSITIVE / NEGATIVE / INCONCLUSIVE / BLOCKED; không cứu method; demo chỉ dùng quan sát thật |
| C16 | APPLIED | Toàn bộ | HOLD; DRAFT; không thực thi |

**BLOCKER:** không có.

## 3. Quyết định vận hành owner cần ký khi mở lại

Các mục này không kéo dài vòng advisor.

1. **Trần tiền:** T0 $25 / T1 $60 / T2 $60 (đề xuất; điều chỉnh sau E0). Tổng lõi ước tính khoảng $50–125, đã gồm dự phòng.
2. **Truy cập:**
   - Nạp tiền OpenRouter, tạo một key mỗi tầng có hạn mức, đặt qua biến môi trường của phiên Luna.
   - Nếu có key OpenAI trực tiếp cho judge thì đỡ được vấn đề route; nếu không, giữ nhãn "không phải route chính thức".
   - Judge thứ hai: Sonnet 5.5.
3. **Người chấm:** 2 sinh viên, khoảng 15–25 giờ mỗi người. Thêm chuyên gia nếu tìm được (khoảng 3 giờ).
4. **Lịch:** ngày bảo vệ/nộp. Chuỗi E0 → E4 khoảng 2–2.5 tuần thực thi nếu không bị chặn.

## 4. Kết luận

**PLAN CONSOLIDATED / EXECUTION HOLD**

---

## 5. Lời nhắn gửi Sol (dán kèm zip)

> **Gửi Sol:** Claude đã áp dụng toàn bộ gói `FAB_D4_FINAL_ADVISOR_HANDOFF_2026-10-07`. Không có BLOCKER.
>
> Plan lõi và registry DRAFT nằm ở `FAB_D4_PLAN_CORE_2026-10-08/`. Bảng đối chiếu C01–C16 đều APPLIED, ở `00_README_VA_DOI_CHIEU.md` §2.
>
> Các lựa chọn triển khai Claude đã chốt:
> - M chỉ chọn A/B theo block, không tạo giá trị thứ ba. Chỉ REPAIR khi STRONG sau khi kiểm citation tất định.
> - Gate của B4E dùng HIGH self-confidence, nên không mặc định giữ W0. NAIVE-MERGE dựng từ forced_choice.
> - X5 dùng Sonnet 5.5 làm judge thứ hai, census các mục bất đồng nếu ≤ 60, cộng người chấm mù. Nhãn người là ràng buộc khi quyết định bị đảo.
> - E4 kết luận theo CI 95% của ΔCR/ΔKR, ε_KR = 0, MME 5 pp, Holm cho 5 contrast phụ.
> - Chi phí lõi ước tính khoảng $50–125, đã gồm dự phòng (INFERENCE; E0 sẽ đo $/run của luna).
>
> Mọi pha vẫn HOLD. Vòng advisor đóng ở đây. Khi owner mở lại, Claude chép §4–§7 thành PREREG v2 để Sol bắt lỗi một vòng trước khi freeze.
