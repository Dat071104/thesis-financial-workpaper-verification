# ADVISOR HANDOFF: Claude (plan owner), 2026-10-10

**Dùng cho:** phiên Claude sau, hoặc bất kỳ advisor nào tiếp quản. File này thay `06_ADVISOR_HANDOFF_CLAUDE_2026-10-09.md`. Vai trò, luật owner và bẫy đã biết vẫn như `06` §1 và §5.

> **Cập nhật 10/11:** E0 đã xong và được phán quyết (`12_PHAN_QUYET_E0_2026-10-11.md`). Bước 3.1 ở dưới đã làm. Bước tiếp: họp thầy → PREREG v2-A/B.
>
> **Cập nhật 11/10 (chiều):** đã chạy đợt phản biện 5 agent (`REDTEAM_2026-10-11/`).
> - Phán quyết và Amendment A3 (A3-01 → A3-16): `14`.
> - Báo cáo cho thầy bản 2: `15`.
> - Gói chuyên gia: `16`.
>
> **Cập nhật 11/10 tối:**
> - Sol review v2 → phán quyết + A4 (`18`).
> - **Baseline hiện hành: `19` (báo cáo v3) và `20` (phiếu v2).**
> - A4 sửa A3: chỉ FINAL là xác nhận; ba họ kiểm định; FFP là chẩn đoán.
> - PREREG v2 phải gồm cả A3, quan trọng nhất là: chấm đối xứng; gộp PILOT + FINAL với M*/S* chốt trước; R = 3; K_aug = 2; họ lỗi bơm; lưới chế độ soát xét; E1b; RQ1b lỗi chung.

## 1. Thứ tự đọc

1. `D:\GRADUATION_THESIS\FAB_D4_PIPELINE\01_STATE_D4.md`.
2. File này.
3. `07_PHAN_QUYET_PREP1B_2026-10-10.md`: phán quyết PREP-1b, Amendment A2, các quyết định owner OD-5 → OD-8.
4. `08_BUDGET_INVENTORY_2026-10-10.md` + `09_BRIEF_THAY_2026-10-10.md`.
5. `10_PROMPT_LUNA_E0_SMOKE.md`.
6. Khi cần thêm: `04` (A1), `01`/`02` (plan/registry v3 + A2), `PREP1B/`.

## 2. Trạng thái 10/10

**Xong:**
- PREP-1b ACCEPTED, PASS WITH ISSUES.
- A2 đã áp vào `01`/`02`.
- Patch R11 đã áp vào skill harness-facts, kèm mục "Running the harness".
- Claude đã ký split (sha `a0357c8c…7f97`).

**Chưa commit git:** A1, A2, file 04–11, `PREP1B/`. Owner muốn commit thì bảo.

**Chưa có kết quả thực nghiệm nào.**

## 3. Việc của Claude ở phiên sau

1. **Khi owner đưa zip E0:**
   - kiểm sha;
   - kiểm 2–3 mục: route/provider, $/run tính lại, firewall;
   - phán quyết E0;
   - thay **a** trong `08` bằng $/run đo được, tính lại ba gói;
   - cập nhật `09` §6 nếu số đổi đáng kể.
2. **Sau họp thầy:** ghi quyết định của thầy vào STATE (T0, gói, rủi ro power, người chấm). Rồi viết **PREREG v2-A (E1)** và **v2-B (E2, hai route)**. Hai PREREG này phải gồm:
   - facts của E0;
   - R01–R13 (file `04` §1.2);
   - A1 + A2;
   - caller của judge (k = 3, route, `:batch`).
3. **Sol review một vòng gộp:** A1 + A2 + v2-A + v2-B + báo cáo E0. Lời nhắn ở `07` §6, gồm việc kiểm nguồn của SelfCheckGPT/CoVe/… (C-01).
4. **Freeze → prompt Luna T0 (E1 → E2) → gate G1/G2.**

## 4. Điểm cần nhớ (mới)

- **Power là rủi ro chính, không phải tiền.**
  - Minh hoạ trong `07` C-03: K = 1, R = 2 cho power ≈ 0.19 ở 10 pp và ≈ 0.67 ở 20 pp.
  - Không đổi δ* hay MME vì lý do power (D4 trong file `04`).
- **R = 2 giữ ở mọi gói,** vì rẻ mà tăng power nhiều. Handoff 10/09 ghi "Tối thiểu: R = 1"; định nghĩa đó đã bị thay.
- **AUG chỉ nên dùng route REPLAY hoặc CHEAP.** Route FAB tốn ≥ $85 chỉ cho phần nguồn W0.
- **E0 chỉ hỗ trợ route OpenRouter** (`openrouter/openai/gpt-6-luna`, pin provider qua `extra_body`). Muốn OpenAI direct thì phải sửa prompt.
- **Harness:**
  - chạy không có `--grade` thì không gọi judge (`verifier.disable = True`);
  - container của task có `network_mode: none`;
  - `prepare()` đọc `tests/rubric.json` để lấy tên output. Executor không được mở file đó.
