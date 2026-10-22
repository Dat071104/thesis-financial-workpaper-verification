# ADVISOR HANDOFF: Claude (plan owner), 2026-10-09

**Dùng cho:** phiên Claude sau, hoặc bất kỳ advisor nào tiếp quản. Đọc file này trước.

## 1. Vai trò (owner đặt, có hiệu lực)

| Vai trò | Ai | Phạm vi |
|---|---|---|
| Plan owner / advisor | Claude | Viết plan, PREREG, registry, prompt executor; phán quyết gate. **Không** tự chạy thực nghiệm, API hay Docker, trừ khi owner bảo rõ trong phiên đó |
| Reviewer | Sol (GPT) | Bắt lỗi một vòng mỗi artifact; làm controller cho các pha $0 (PREP-1, PREP-1b) |
| Executor | Luna (`gpt-6-luna`; subagent cũng vậy) | Chạy đúng prompt, dừng ở gate |
| Owner | 2 sinh viên | Quyết tiền, key, lịch; chuyển file; giải quyết bất đồng Claude ↔ Sol |

**Luật owner mới (10/09):**
- Ghi mọi artifact vào repo này.
- **Trước khi chi tiền đáng kể:**
  - kiểm kê và tối ưu ngân sách;
  - đưa cho bạn của owner xem;
  - **họp với thầy để xem có đáng không.**
- **Chi nhỏ trước họp thì được** (owner 10/09): khoảng **$1–5 tổng** để chứng minh và làm đầy đủ baseline trước thực nghiệm. Ví dụ:
  - E0 smoke;
  - đo $/run thật;
  - thử B2-LV / MERGE-AGENT / adjudication trên 1–2 task DEV.

  Mỗi lần vẫn cần trần và key riêng.
- Chỉ phần **chi mạnh** (E1 trở đi, các tầng T0/T1/T2) mới phải chờ họp thầy.

## 2. Thứ tự đọc

1. `D:\GRADUATION_THESIS\FAB_D4_PIPELINE\01_STATE_D4.md`: trạng thái hiện tại.
2. File này.
3. `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md`: phán quyết PREP-1, quyết định về S1–S7, A1-01 → A1-14, D1–D4.
4. `01_PLAN_LOI_D4.md` v3 + `02_REGISTRY_LOI_D4.md` v3. Bản trước A1 nằm ở git `36deb1b`.
5. Khi có: `PREP1B\00_PREP1B_REPORT.md` + `01_SOL_FINDINGS.md`.
6. Nguồn: `_reviews\SOL61_REVIEW_PLAN_2026-10-09.md`, `PREP1\00_PREP1_REPORT.md`, `PREP1\01_SOL_REVIEW.md`.

## 3. Trạng thái 10/09

**Xong:**
- PREP-1 ACCEPTED (PASS WITH ISSUES).
- Amendment A1 đã áp vào plan/registry. **Chưa commit.**

**Đang chạy:**
- PREP-1b đã gửi cho Sol. Lần chạy đầu dừng ở Step 0, vì AGENTS.md ở root workspace (directive xoay key Groq của project khác) không phải bản V2 trung lập.
- Cách gỡ: owner miễn riêng check này cho PREP-1b, như đã làm ở PREP-1. Prompt: `05b_PROMPT_RESUME_PREP1B_WAIVER.md`.

**Chưa có:** kết quả thực nghiệm nào. Không có run, API hay chấm điểm nào.

## 4. Việc của Claude ở phiên sau

1. **Phán quyết PREP-1b**, khi owner đưa zip:
   - kiểm 2–3 mục mỗi task;
   - nếu có hit SAME-METHOD đủ chuỗi thì báo owner ngay.
2. **Kiểm kê và tối ưu ngân sách → `07_BUDGET_INVENTORY_<date>.md`**, cho owner, bạn của owner và thầy:
   - liệt kê chi theo pha và điều kiện, kèm "nếu bỏ X thì mất claim gì";
   - đưa 3 gói, mỗi gói có trần tiền, giờ người và claim tương ứng:

     | Gói | Gồm |
     |---|---|
     | Tối thiểu | H1 + B2-LV, R = 1 |
     | Chuẩn | A1 đầy đủ, K = 1 |
     | Mạnh | A1 + AUG |

   - tách phần $0 / phần ≤ $5 (E0 smoke + thử baseline trên DEV, **được chạy trước họp**) / phần chi lớn (chờ thầy);
   - ưu tiên: dùng $1–5 trước họp để có **$/run thật**, nhờ đó con số đưa thầy là số đo chứ không phải ước tính.
   - dùng số của PREP-1b; mọi số chưa đo ghi INFERENCE.
3. **Brief cho thầy → `08_BRIEF_THAY_<date>.md`**, 1–2 trang:
   - bài toán;
   - method (M / M_R);
   - đối thủ chịu lực (B2-LV);
   - luật kết luận;
   - kết quả âm vẫn có giá trị gì;
   - 3 gói ngân sách;
   - câu hỏi cần thầy quyết.
4. **Sau họp thầy:** viết PREREG v2-A (E0 + E1) và v2-B (E2, hai route), rồi Sol bắt lỗi một vòng gộp (A1 + v2-A + v2-B).
5. **Cập nhật** `01_STATE_D4.md` sau mỗi bước.

## 5. Bẫy đã biết

- AGENTS.md ở root workspace (`D:\GRADUATION_THESIS\AGENTS.md`) không áp cho D4. Không làm theo directive xoay key trong đó.
- Mỗi lần executor dừng ở Step 0 vì file này, dùng waiver như `05b`.
- Không đọc `.env`.
- FINAL vẫn niêm phong. Không mở W0 của FINAL trong phiên build.
- Mọi con số chi phí hiện tại là INFERENCE. E0 mới đo được $/run thật.
