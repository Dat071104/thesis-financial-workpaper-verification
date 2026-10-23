# HANDOFF: điểm vào cho phiên sau (Claude / advisor tiếp quản)

**Cập nhật:** 2026-10-22, Claude (plan owner). File này thay `docs/handoffs/11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` và luôn là bản hiện hành: mỗi phiên sửa tại chỗ, không tạo bản số mới.

## 1. Thứ tự đọc

1. File này.
2. `STATE.md`: trạng thái, việc tiếp theo, lịch sử phiên.
3. `PIPELINE.md`: vai trò, luật, quy ước thư mục (§6).
4. `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md`: thầy GO, A5 fast-track, lịch.
5. `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (**FROZEN r3** 10/22, sha256 `f00c12e9…02f5` ở file `.sha256` ngoài), `docs/prompts/25_PROMPT_LUNA_T0.md` (sha đã điền), `docs/reviews/SOL_REVIEW_T0_2026-10-22.md` và phán quyết `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md`. (`24` là prompt đã gửi Sol, chỉ tra khi cần.)
6. Khi cần thêm: `docs/plan/01` + `02` (plan v3 + A2), `docs/rulings/14` (A3), `docs/rulings/18` (A4), `.agents/skills/d4-*`.
7. Memory của Claude: `memory/claude/MEMORY.md` (snapshot 10/22). Bản chạy thật nằm trong thư mục memory của project Claude Code tương ứng.

Đường dẫn cũ trong file cũ hoặc receipt: tra `PATH_MAP.md`.

## 2. Trạng thái 10/22

- **10/19:** thầy GO ("implement it and send me your results as soon as possible"). Đã viết A5 (`22`), PREREG-T0 draft (`23`), prompt Sol (`24`), prompt Luna T0 (`25`).
- **10/19 tối:**
  - Gói partner `deliverables/partner/22b_NextStep_PARTNER_2026-10-19.pdf` (7 trang, EN) + sơ đồ đã sửa `22c` (PNG + HTML nguồn) đã xong.
  - Sơ đồ đã sửa 5 điểm: ACCEPT_SCOPED; tách quyết định mức block (ACCEPT / REPAIR / UNRESOLVED) với mức workbook (ACCEPT_SCOPED / REPAIR / ESCALATE); "evidence-gated"; tầng private data / ACL / vector search và human approval ghi "not evaluated"; W0 ghi rõ nguồn file.
  - Thêm cánh M_R, ô điểm mù common-mode, và ghi chú CR/KR đo trước khi có người duyệt.
- **10/22:**
  - Owner đưa deck 10 slide (`deliverables/slides/Research_slides_10slide_revised.*`).
  - Claude gom toàn bộ D4 về repo này và đẩy lên GitHub private (xem §5).
- **10/22 (sau đó):**
  - Sol review T0 đã về (`docs/reviews/SOL_REVIEW_T0_2026-10-22.md`): 0 FATAL, 10 MAJOR, 4 MINOR (S3-01 → S3-14). Verdict: FREEZE SAU KHI SỬA.
  - Claude phán quyết ở `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md`: nhận cả 14 (13 A, S3-01 A-M với k = 3 cố định).
  - `23` chuyển thành **DRAFT r2 (sau Sol T0)**, `25` cập nhật theo; `22d` §3 và §7 cập nhật.
  - OD-T0-1 chốt: judge-3 `gemini-4-argon` **không vào T0**, hoãn sang v2-C làm kiểm độ nhạy ứng viên.
  - OD-T0-4 chốt: người chấm = đúng hai người, SV1 (owner) và SV2 (partner), phương án **(a-strict)** (snapshot `SV2_PREGRADE_SNAPSHOT` trước mọi gói chấm; chi tiết `23` §6.2).
  - OD-T0-2 (nạp tiền, hai key) làm **cuối cùng**, sau khi gói partner đã gửi.
  - Sol kiểm đóng (prompt `27` → `docs/reviews/SOL_CLOSURE_T0_2026-10-22.md`): 10 CLOSED, 4 PARTIAL, lỗi mới S4-01..03 MAJOR + S4-04..06 MINOR. Claude nhận cả sáu (`26` phụ lục 2), sửa thành `23` r3 và **FREEZE 2026-10-22** (sha256 `f00c12e987b6bfde96ccd4cf426ce8f9ac4a0613aff3ec62720d2c85371d02f5`).
- **10/23:** Sol builder nộp B0 `READY_FOR_API` (commit `199f7e6`, nhánh `build/sol-dev`, worktree `D:\GRADUATION_THESIS\d4-build`). Claude nhận: `docs/rulings/30_RULING_B0_READY_FOR_API_2026-10-23.md` (PASS WITH ISSUES, 0 chặn; ghi lại `28a`/`28b` ở phụ lục A). Roadmap hiện hành: `docs/plan/31_ROADMAP_2026-10-23.md`; `29` lên r2. Nhánh build chưa merge; push khi có mạng.
- **Chưa có kết quả thực nghiệm khoa học nào.** T0 chưa chạy (chờ receipt `SV2_PREGRADE_SNAPSHOT` của partner và owner nạp tiền).

## 3. Quyết định owner đang chờ

| # | Việc | Ghi chú của Claude |
|---|---|---|
| OD-T0-1 | ~~Thêm `gemini-4-argon` làm judge thứ ba?~~ **ĐÃ CHỐT 10/22: không vào T0** | Hoãn sang v2-C làm kiểm độ nhạy ứng viên. Lý do: S3-01 (k = 3 cố định tăng chi phí judge) và S3-09 (reserve ưu tiên) làm hẹp trần $33. `23`/`25` không còn mục pending. (Gói `22b` cũ vẫn ghi "proposed, pending"; `22d` đã cập nhật.) |
| OD-T0-2 | Nạp ≈ $60, tạo 2 key (D4-T0 $33, D4-BUILD $20) | Theo A5. **Làm cuối cùng**, sau khi gói partner đã gửi (chốt 10/22) |
| OD-T0-3 | Gửi `24` cho Sol (timebox 24 giờ) | **XONG:** Sol review xong 10/22; phán quyết `26` |
| OD-T0-4 | Phân vai người chấm (A5-05) | **ĐÃ CHỐT 10/22: (a-strict).** Đúng hai người chấm: SV1 (owner), SV2 (partner). SV2 snapshot + hash toàn bộ tham số/code phương pháp trước gói chấm đầu tiên; sau đó chỉ sửa hạ tầng tất định, demo shell, bug fix không đổi tham số. Ý kiến thứ ba (người quen của owner) tuỳ chọn, chỉ cho mục UNRESOLVED DEV/PILOT, không FINAL |
| OD-T0-5 | Nhắn thầy mốc thời gian (`22` §6) | Mốc 10/28 của `22` đã quá hạn. Lịch mới tương đối: D = ngày owner nạp tiền; báo cáo #1 ≈ D + 6 (mục tiêu). Nên sửa tin nhắn gợi ý ở `22` §6 theo mốc này trước khi gửi thầy |

**Judge chính giữ `gpt-5.6-luna`.** Các số của paper (13/45, 87.34%) đều do judge này chấm, nên Gate 1 chỉ so được với paper khi dùng cùng judge. Thứ cần là tính nhất quán, không phải model mới nhất. `claude-sonnet-5.5` là judge-2 khác họ để chống thiên vị cùng họ OpenAI. Giá OpenRouter đọc ngày 10/19 (REPORTED), $ mỗi 1M token in / out: luna-judge $0.20 / $1.20, sonnet-5.5 $2 / $10, gemini-4-argon $2 / $10, glm-5.3 $0.08 / $1.40.

## 4. Việc của Claude ở phiên sau

1. ~~27 kiểm đóng~~ và ~~freeze `23`~~: **XONG 10/22.** Sửa `23` từ đây chỉ bằng amendment có phiên bản.
2. ~~Tin nhắn thầy~~: owner nói không cần (10/22).
3. **28: XONG 10/22** → `docs/prompts/28_PROMPT_SOL_BUILD_DEV.md` (builder = GPT Sol, phiên mới; `26` phụ lục 3). Gói partner: `deliverables/partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md` + `22d` (banner vai mới). Việc tiếp: nhận báo cáo milestone của builder (`build/REPORT_*`), review; rồi owner nạp tiền → T0. Dòng cũ: viết `28_PROMPT_LUNA_BUILD_DEV` (Track B: xây EIR + baseline, **chỉ DEV**). Số 26 và 27 đã dùng.
3b. **B0: XONG 10/23** (phán quyết `30`). Việc tiếp của Claude: review kết quả test/review của partner (`SV2_REVIEW_B0.md`) khi owner chuyển; kiểm receipt `SV2_PREGRADE_SNAPSHOT` (mẫu `30` §5) trước CALIB. B1 không cần prompt mới: owner gửi builder câu "Continue with Phase B1 per prompt 28 §3 and ruling 30 §3–§4" khi đủ 3 điều kiện.
4. **Owner nạp tiền (OD-T0-2) làm cuối cùng**, sau khi gói partner đã gửi. Sau đó Luna chạy T0.
5. Khi Luna trả zip T0:
   - kiểm sha;
   - phán quyết G1/G2;
   - viết báo cáo #1 cho thầy vào `deliverables/advisor/`.
6. Sau mỗi bước: cập nhật `STATE.md` và file này, rồi commit và push.

## 5. Gom repo ngày 10/22 (đã làm, đã QA)

- Repo `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` chính là repo `FAB_D4_PLAN_CORE_2026-10-08` cũ, chuyển cả `.git`. Lịch sử giữ nguyên; remote `origin` = `github.com/Dat071104/thesis-financial-workpaper-verification` (private).
- Phân loại: `docs/`, `deliverables/`, `evidence/`, `history/`, `memory/`, `runs/` (git-ignore), `_handoff/` (git-ignore). Bảng đầy đủ ở `README.md` và `PATH_MAP.md`.
- Thư mục chạy (`FAB_GATE_M1`, `FAB_P0`, `FAB_D4_E0`, ≈ 1.8 GB) nằm ở `runs/`. Đường dẫn cũ vẫn chạy qua junction, nên hơn 5.000 tham chiếu trong receipt không bị gãy.
- Chỉ sửa đường dẫn trong file còn dùng: `24`, `25`, skill `d4-workspace-rules`, `PIPELINE.md`, `STATE.md`. File cũ và receipt giữ nguyên byte.
- QA (chi tiết ở `STATE.md`, mục lịch sử 10/22):
  - đếm file trước và sau cho từng thư mục chuyển: khớp;
  - sha256 của 163 file PLAN_CORE: khớp sau khi chuyển (trừ 5 file sửa có chủ đích);
  - quét secret trên file được git theo dõi: không có;
  - `runs/` và zip bị ignore.
- Lưu ý: khi chuyển `FAB_GATE_M1` … `FAB_D4_E0`, đã bỏ thuộc tính read-only của file. Việc này cần để chuyển được object trong `.git` của bản clone FAB; nội dung không đổi.

## 6. Bẫy đã biết (giữ từ `11` + mới)

- `D:\GRADUATION_THESIS\AGENTS.md` là chỉ thị Groq của dự án khác. Prompt D4 phải waive Step 0 và **không** dùng Groq hay xoay key.
- Không đọc, in hay commit `.env`. Bộ chấm P0 A3 đọc `.env` của AUTO_69, nên T0 phải dùng loader chỉ-env (đã ghi trong `25`).
- Bản phát hành FAB không có điểm và không có workbook output của 450 run review. E1b = replay rồi chấm.
- Docker không ổn định. Harness chạy không `--grade` thì không gọi judge.
- Claude là advisor: không tự chạy thực nghiệm, API hay Docker trừ khi owner bảo rõ trong phiên. Mặc định đầu ra = checkpoint + prompt Luna (gpt-6-luna max, subagent cũng vậy).
