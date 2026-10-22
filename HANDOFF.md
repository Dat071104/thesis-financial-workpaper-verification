# HANDOFF: điểm vào cho phiên sau (Claude / advisor tiếp quản)

**Cập nhật:** 2026-10-22, Claude (plan owner). File này thay `docs/handoffs/11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` và luôn là bản hiện hành: mỗi phiên sửa tại chỗ, không tạo bản số mới.

## 1. Thứ tự đọc

1. File này.
2. `STATE.md`: trạng thái, việc tiếp theo, lịch sử phiên.
3. `PIPELINE.md`: vai trò, luật, quy ước thư mục (§6).
4. `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md`: thầy GO, A5 fast-track, lịch.
5. `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (DRAFT), `docs/prompts/24_PROMPT_SOL_REVIEW_T0.md`, `docs/prompts/25_PROMPT_LUNA_T0.md`.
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
- **Chưa có kết quả thực nghiệm khoa học nào.** T0 chưa chạy. `23` chưa freeze. Chưa có review T0 của Sol.

## 3. Quyết định owner đang chờ

| # | Việc | Ghi chú của Claude |
|---|---|---|
| OD-T0-1 | **Thêm `gemini-4-argon` làm judge kiểm chéo thứ ba?** | 22b ghi "proposed, pending Sol"; `23` **chưa sửa**. Đề xuất: đồng ý, nhưng chỉ là kiểm độ nhạy trên các mục tranh chấp; không đổi luật quyết định nào. Chi phí ≈ +$1–3, đẩy cận trên T0 sát $33, nên xếp ưu tiên **thấp nhất** (chạy cuối, nếu còn tiền). Nếu owner đồng ý: Claude thêm vào `23` (judge-3, chỉ sensitivity) và `25` (launch block + priority list) **trước** khi gửi `24` cho Sol. |
| OD-T0-2 | Nạp ≈ $60, tạo 2 key (D4-T0 $33, D4-BUILD $20) | Theo A5 |
| OD-T0-3 | Gửi `24` cho Sol (timebox 24 giờ) | Đang trễ: lịch A5 dự kiến review 10/20 |
| OD-T0-4 | Phân vai người chấm (A5-05; mặc định (a)) | |
| OD-T0-5 | Nhắn thầy mốc thời gian (`22` §6) | Báo cáo #1 ≈ 10/28 **có nguy cơ trễ**, vì T0 (≈ 10/21–25) chưa bắt đầu |

**Judge chính giữ `gpt-5.6-luna`.** Các số của paper (13/45, 87.34%) đều do judge này chấm, nên Gate 1 chỉ so được với paper khi dùng cùng judge. Thứ cần là tính nhất quán, không phải model mới nhất. `claude-sonnet-5.5` là judge-2 khác họ để chống thiên vị cùng họ OpenAI. Giá OpenRouter đọc ngày 10/19 (REPORTED), $ mỗi 1M token in / out: luna-judge $0.20 / $1.20, sonnet-5.5 $2 / $10, gemini-4-argon $2 / $10, glm-5.3 $0.08 / $1.40.

## 4. Việc của Claude ở phiên sau

1. Nếu owner trả lời OD-T0-1, sửa `23` và `25` cho khớp, rồi commit.
2. Khi có `docs/reviews/SOL_REVIEW_T0_<ngày>.md`, việc cần làm:
   - phán quyết từng finding (file `26_PHAN_QUYET_SOL_T0_<ngày>.md` hoặc ghép vào số kế tiếp);
   - freeze `23` (sha256 vào `docs/plan/23_….sha256`);
   - điền sha vào launch block của `25`.
3. Viết `NN_PROMPT_LUNA_BUILD_DEV` (Track B: xây EIR + baseline, **chỉ DEV**). STATE ghi số dự kiến là `26`; nếu `26` đã dùng cho phán quyết thì lấy số kế tiếp.
4. Khi Luna trả zip T0:
   - kiểm sha;
   - phán quyết G1/G2;
   - viết báo cáo #1 cho thầy vào `deliverables/advisor/`.
5. Sau mỗi bước: cập nhật `STATE.md` và file này, rồi commit và push.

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
