# STATE D4: trạng thái hiện tại (Claude cập nhật sau mỗi bước)

**Cập nhật lần cuối:** 2026-10-23, Claude (phán quyết B0 `30`, roadmap `31`). Điểm vào: `HANDOFF.md`.

## MỚI NHẤT (10/23): B0 READY_FOR_API được nhận; roadmap 31

- Sol builder xong Phase B0: commit `199f7e6` trên `build/sol-dev` (worktree `D:\GRADUATION_THESIS\d4-build`). 140 test pass, 8 task DEV chạy mock đủ mọi arm/baseline, 415 artifact giống hệt qua 2 lần chạy, B3 sửa 460/460 lỗi cài, CI coverage tổng hợp 0.955, chi $0. Trước đó builder STOP một lần (lệch ngưỡng plan `01` §7.2 vs `23` §5.7), được giải bằng `28a`; export lại theo `28b` (ghi lại ở `30` phụ lục A).
- Claude review → `docs/rulings/30_RULING_B0_READY_FOR_API_2026-10-23.md`: **ACCEPTED, PASS WITH ISSUES**, 0 lỗi chặn. Claude tự kiểm (VERIFIED): chạy lại pytest 140 pass; nhánh không có secret, không file > 5 MB, không đường dẫn cấm; mạng/env chỉ ở `llm/client.py`.
- Trả lời câu hỏi builder (`30` §4): pin token theo receipt T0; B1 không cần harness adapter (dùng output E2); thêm tầng 20 block bị gate từ chối để đo false-reject; giả định power do Claude đặt ở v2-C.
- **Đường găng mới:** receipt `SV2_PREGRADE_SNAPSHOT` (mẫu ở `30` §5) phải có trước CALIB. Partner không viết code phương pháp, nên receipt = sha `PARAMS_SNAPSHOT_B0` (`9444703e…a772`) + danh sách file của partner (có thể rỗng).
- Roadmap ngắn tiếng Anh: `docs/plan/31_ROADMAP_2026-10-23.md` (P2–P10 có subphase). `29` lên r2: P2 thành kiểm build đã xong, receipt làm trước.
- Nhánh `build/sol-dev` cần push lên origin (10/23 máy không kết nối được GitHub; push khi có mạng); **chưa merge vào main** (đợi `V2C_INPUT_PACKAGE`). Thư mục proof (`d4-build/build/B0_PROOF_RUN*`, …) chỉ có ở máy này, không xoá.
- **Việc tiếp theo:** partner ký receipt + P2 → owner nạp tiền (D) → Luna T0 (`25`) → Claude G1/G2 + báo cáo #1 → nếu G2 ≠ NO-GO: builder B1 ("Continue with Phase B1 per prompt 28 §3 and ruling 30 §3–§4").

## (10/22 khuya): prompt 28 + gói partner 29

- `28_PROMPT_SOL_BUILD_DEV.md`: GPT Sol là AI builder (B0 không API ngay; B1 trên DEV sau khi nạp tiền + có export T0 + G2 ≠ NO-GO). Ghi ở `26` phụ lục 3.
- Partner (SV2) đổi vai: test độc lập, review milestone, demo, chấm điểm. Roadmap: `deliverables/partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md`; `22d` có banner.
- Luật ngôn ngữ: file của bài viết bằng tiếng Anh; báo cáo chat viết bằng tiếng Việt.
- Tin nhắn thầy: owner nói không cần.

## (10/22 tối): `23` r3 FROZEN

- Sol kiểm đóng (`27` → `docs/reviews/SOL_CLOSURE_T0_2026-10-22.md`): "KHÔNG FREEZE": 10 CLOSED, 4 PARTIAL, 0 OPEN; lỗi mới S4-01 (frame CALIB/G1C/G2), S4-02 (R+/R− chưa thành phép tính), S4-03 (admission ledger), S4-04..06 MINOR.
- Claude nhận cả sáu (`26` phụ lục 2), sửa: `CALIB_POOL` khoá trước + loại theo định nghĩa, G1C ∩ G2 được phép; trạng thái COMPLETE/PARTIAL/MISSING + R± bằng Dinkelbach, toàn bộ gate mỗi kịch bản; R0 writer duy nhất, HOLD/REQ, admission `S + F + H + max(0, r − h_X) ≤ 26.40`; E1 soft cap $12.30.
- **`23` r3 FROZEN 2026-10-22**, sha256 `f00c12e987b6bfde96ccd4cf426ce8f9ac4a0613aff3ec62720d2c85371d02f5` (file `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256`); đã điền vào launch block `25`.
- **Việc tiếp theo:** tin nhắn thầy (D + 6) → `28_PROMPT_LUNA_BUILD_DEV` → gửi gói partner (22d) → owner nạp tiền, ký trần ở receipt launch (cuối) → T0.

## (10/22 muộn): Sol T0 review về, phán quyết 26, `23` DRAFT r2

- **Sol T0 review** (`docs/reviews/SOL_REVIEW_T0_2026-10-22.md`): 0 FATAL, 10 MAJOR, 4 MINOR (S3-01 → S3-14); verdict FREEZE SAU KHI SỬA.
- **Phán quyết** `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md`: nhận cả 14 (13 A, S3-01 A-M: k = 3 cố định cho mọi contrast quyết định và B0; E1b gated dùng k = 1, nhãn mô tả).
- **`23` = DRAFT r2 (sau Sol T0)**, `25` r2 khớp; `22d` §3 và §7 cập nhật. Chưa freeze; hash chỉ tính khi freeze và nằm ở file ngoài `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256`.
- **OD-T0-1 chốt:** judge-3 `gemini-4-argon` không vào T0, hoãn sang v2-C làm kiểm độ nhạy ứng viên.
- **OD-T0-4 chốt:** người chấm = đúng hai người (SV1 owner, SV2 partner), phương án **(a-strict)** với `SV2_PREGRADE_SNAPSHOT` trước mọi gói chấm (`23` §6.2).
- **OD-T0-2 (nạp tiền, hai key) làm cuối cùng**, sau khi gói partner đã gửi.
- **Việc tiếp theo:** 27 Sol kiểm đóng → freeze `23` (sha ngoài file) → điền sha vào `25` → 28 `PROMPT_LUNA_BUILD_DEV` → owner nạp tiền (cuối) → T0. Lịch mới tương đối: D = ngày nạp tiền, báo cáo #1 ≈ D + 6.

## (10/22, sớm hơn): gom repo; T0 vẫn chờ owner

- Mọi thứ D4 đã nằm trong repo này (bản đồ ở `README.md` và `PATH_MAP.md`). Thư mục chạy nằm ở `runs/` (git-ignore); đường dẫn cũ chạy qua junction.
- Gói partner `22b` + sơ đồ `22c` đã xong (10/19 tối). Owner thêm deck 10 slide (10/22).
- (Đã cũ, xem mục MỚI NHẤT phía trên.) Chờ owner: OD-T0-1 (đã chốt: không vào T0) và các việc ở mục 10/19 dưới đây. Lịch A5 trễ khoảng 2 ngày; lịch mới theo D (ngày nạp tiền).

## 10/19: thầy GO → T0 + xây song song

**Thầy (chat 10/19):** "I read your report and I think your idea is good… Let's implement it and send me your results as soon as possible."
- Formulation: ĐẠT.
- T0: GO.
- Chưa trả lời: novelty nếu EIR thua, ε_abs/h/C, INCONCLUSIVE, gói E4. Hỏi kèm báo cáo #1.

**Phát hiện (VERIFIED 10/19):** bản phát hành FAB **không** có điểm và **không** có workbook output của 450 run review. Chỉ có trajectory, gồm lệnh bash và observation. Vì vậy E1b(a) = replay (hạ tầng P0 A1) rồi chấm. Bộ chấm P0 A3 đã sẵn, nhưng loader của nó đọc `.env` → phải thay.

**A5 (file `22`):**
- Track A (T0: E1, E1b, E2) chạy song song với Track B (xây EIR + baseline **chỉ trên DEV**).
- Gộp v2-A/B thành `23_PREREG_V2_T0`.
- Sol review một vòng `23` + `25`, timebox 24 giờ.
- Hai key: D4-T0 $33, D4-BUILD $20.
- Báo cáo cho thầy: #1 ≈ 10/28, #2 (pilot EIR) ≈ 11/10.

**File mới:**

| File | Nội dung |
|---|---|
| `22` | Phán quyết, A5, lịch, việc owner, tin nhắn gợi ý cho thầy |
| `23` | PREREG-T0, **DRAFT** |
| `24` | Prompt cho Sol |
| `25` | Prompt cho Luna T0; ô sha của `23` để trống tới khi freeze |

**Việc tiếp theo:**
1. **[Owner]**
   - Nạp ≈ $60, tạo 2 key.
   - Gửi `24` cho Sol.
   - Chọn phân vai người chấm (A5-05; mặc định (a)).
   - Nhắn thầy mốc thời gian (`22` §6).
2. **[Sol]** Review → `docs/reviews/SOL_REVIEW_T0_<ngày>.md`.
3. **[Claude]**
   - Phán quyết review → freeze `23` → điền sha vào `25`.
   - Viết `28_PROMPT_LUNA_BUILD_DEV` (Track B; số 26 và 27 đã dùng cho phán quyết Sol T0 và kiểm đóng).
4. **[Luna]** T0, rồi Track B.
5. **[Claude]** Phán quyết G1/G2 → báo cáo #1 cho thầy.

## Đã chốt

| Mục | Trạng thái |
|---|---|
| Hướng #4 | PRIMARY. Dừng tìm topic thay thế. FinchAudit giữ nguyên làm backup. |
| P0 | CLOSED (gate về hạ tầng, chưa có kết quả khoa học) |
| Method | EIR (Evidence-First Independent Reperformance), hai cánh: **M** (trên W0) và **M_R** (trên bản đã review W_B1). UNFROZEN. Chỉ build sau G2. |
| Backbone | gpt-6-luna, effort medium (owner chọn 10/07) |
| PREP-1 | **ACCEPTED, PASS WITH ISSUES** (Claude, 10/09). R01–R13 đã có hướng xử lý |
| PREP-1b | **ACCEPTED, PASS WITH ISSUES** (Claude, 10/10). PB01–PB08 đã nhận; thêm C-01 → C-06 |
| Plan | **v3 + A2**, DRAFT / EXECUTION HOLD |
| E0 smoke | **ACCEPTED, PASS WITH ISSUES** (Claude, 10/11; file `12`). Chi $0.17. $/run median: B1-NEW $0.027, FRESH $0.038, MERGE $0.019. Firewall OK; provider pin OpenAI hoạt động |
| Split | Claude ký 10/10 (sha `a0357c8c…7f97`); chờ Sol ký ở vòng gộp |
| Vai trò | Claude là plan owner; Sol review; Luna thực thi; owner quyết (pipeline §1) |

## Kế hoạch hiện hành

Repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (đổi từ `FAB_D4_PLAN_CORE_2026-10-08` ngày 10/22; file 00–25 đã commit ngày 10/22). Vị trí từng file: `README.md` / `PATH_MAP.md`. Bảng dưới là trạng thái 10/10, giữ để tra.

| File | Nội dung |
|---|---|
| `01_PLAN_LOI_D4.md` | Plan v3 + A2 |
| `02_REGISTRY_LOI_D4.md` | Registry v3 + A2 |
| `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md` | Phán quyết PREP-1; S1–S7; A1-01 → A1-14 |
| `07_PHAN_QUYET_PREP1B_2026-10-10.md` | Phán quyết PREP-1b; A2-01 → A2-06; OD-5 → OD-8; lời nhắn Sol |
| `08_BUDGET_INVENTORY_2026-10-10.md` | Ba gói Tối thiểu / Chuẩn / Mạnh |
| `09_BRIEF_THAY_2026-10-10.md` | Brief 1–2 trang cho thầy |
| `10_PROMPT_LUNA_E0_SMOKE.md` | Prompt E0 smoke (≤ $5, DEV, không chấm) |
| `11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` | Handoff cho phiên sau |

**A2 tóm tắt** (không đổi gate hay ngưỡng):
- **A2-01:** phạm vi ngữ cảnh VALUE gồm header cột và khối tiêu đề sheet.
- **A2-02:** lô B2-LV là tham số riêng; báo coverage.
- **A2-03:** bỏ adjudication khỏi E0; E0 smoke được chạy trước họp.
- **A2-04:** AUG có ba route REPLAY / CHEAP / FAB; đóng băng luật draw.
- **A2-05:** minh hoạ power.
- **A2-06:** không claim "tái sinh rồi so" là mới; cite SelfCheckGPT / CoVe (REPORTED).

## Sự kiện đã kiểm (VERIFIED)

| Sự kiện | Hệ quả |
|---|---|
| Split DEV = mfg_01 (8), PILOT = mfg_03 + stf_01 (15), FINAL = mfg_02 + stf_02 + stf_03 (22) | Claude đã ký |
| Paper in 28.89% = 13/45; mẫu số 44 / je_risk chưa được xác nhận | G1(a) dùng hai quy ước |
| D: 1,029 file (684 PDF, 336 xlsx, …); trích xuất được trên mẫu 30 PDF + 10 xlsx (PREP-1b T9) | Nhãn và kỳ hay nằm ở header → A2-01 |
| Template: proxy đơn vị kiểm median 102 (49–143) | B2-LV phải triage → A2-02 |
| Completion: 120 biến thể mỗi task FINAL; không có workbook nhị phân trong cây trajectory | AUG-REPLAY cần đo độ trung thực replay của completion |
| Judge: một lượt PRE trên 45 W0 = 346 request, 6.08M token ≈ $2.18 (P0 A3 dry run) | j ≈ $0.03–0.10 mỗi workbook |
| Harness: không `--grade` thì không gọi judge (`verifier.disable`); container `network_mode: none`; không có cờ pin provider (dùng `model_kwargs`) | E0 dùng một patch nhỏ cho cli.py, có ghi lại |
| Giá OpenRouter 10/07: luna $0.10 / $0.50 / $0.01 mỗi M token | $/run của luna: INFERENCE $0.015–0.087 → E0 đo |

## Ngân sách (INFERENCE; chi tiết ở `08`)

| Gói | $ (Thấp / Giữa / Cao) | Giờ người mỗi sinh viên |
|---|---|---|
| Tối thiểu | ≈ $45–52 / $87–101 / $145–170 | ≈ 18–24 h |
| Chuẩn | ≈ $56–65 / $110–128 / $184–217 | ≈ 25–35 h |
| Mạnh | Chuẩn + ≈ $25–75 (REPLAY/CHEAP) | ≈ 28–39 h |

- **T0 (E0 + E1 + E2) trần $25** dùng chung cho mọi gói.
- Power (minh hoạ): K = 1, R = 2 → ≈ 0.19 ở 10 pp, ≈ 0.67 ở 20 pp. AUG K_aug = 2 → ≈ 0.41 / 0.94.

## BASELINE HIỆN HÀNH (11/10 tối): v3, sau review của Sol

- Gửi thầy: `19_BAO_CAO_TONG_HOP_THAY_v3_2026-10-11.pdf`.
- Gửi chuyên gia nhóm D: `20_GOI_CHUYEN_GIA_TAI_CHINH_v2_2026-10-11.pdf`.
- Phán quyết và A4: `18`. A4 sửa A3; điểm chính:
  - **FINAL là tập xác nhận độc lập duy nhất** (huỷ gộp PILOT + FINAL);
  - FFP chỉ là chẩn đoán, không phải trần;
  - ba họ kiểm định, không chuyển α;
  - không claim lưới 2×2;
  - E1b chỉ DEV + PILOT;
  - K_aug = 2 hoặc 4.
- Gói: Hợp lệ tối thiểu ≈ $97–245, Chuẩn+ ≈ $120–300, Khuyến nghị ≈ $142–345; T0 ≤ $33.
- **Trước khi gửi:** nhóm điền §11 (đóng góp của từng sinh viên).
- Mục "11/10 chiều" ngay dưới đây đã bị A4 thay một phần: gộp 37 task và số gói cũ không còn hiệu lực.

## Việc tiếp theo (11/10 chiều, sau phản biện; thay mục "sau E0" bên dưới)

1. **[Owner]**
   - Gửi `16_GOI_CHUYEN_GIA_TAI_CHINH_2026-10-11.pdf` cho 1–2 người làm tài chính. Đây là nhóm D (phía thiết kế); những người này không chấm FINAL sau này.
   - Giữ 3–4 người khác cho nhóm E (chấm sau khi đóng băng).
   - Mở bản đầy đủ của HCOMP'26 (ACM chặn bot).
2. **[Owner]** Họp thầy với **`15_BAO_CAO_TONG_HOP_THAY_v2_2026-10-11.pdf`**. Báo partner rằng roadmap docx 10/07 đã cũ. Xin thầy quyết:
   - T0 ≤ $33;
   - gói Khuyến nghị (≈ $125–315) hay Chuẩn+ (≈ $100–260);
   - gộp PILOT + FINAL;
   - lưới 2×2 và RQ1b;
   - INCONCLUSIVE là kết quả hợp lệ;
   - duyệt đạo đức.
3. **[Claude]** Viết PREREG v2-A/B kèm A3 (file `14` §3–§4) và facts E0. Kiểm xem bản phát hành FAB có verdict từng tiêu chí cho E1b không, ở phía đánh giá.
4. **[Sol]** Review một vòng gộp A1 + A2 + A3 + v2-A/B → freeze → Luna T0 (E1, E1b, E2).

**Điểm then chốt từ phản biện:**
- Power theo cả nhãn POSITIVE chỉ ≈ 0.03–0.08 với plan cũ. Gói khuyến nghị nâng lên ≈ 0.23–0.50.
- Lỗi kế thừa nhãn judge (plan §6.1) đã được chặn bằng chấm đối xứng.
- Gap B cũ sai (SpreadsheetBench 2, VeriFin) nên đã bỏ.
- Novelty phương pháp là 3/10 hiện tại, ≈ 6.5/10 nếu thắng sau khi áp thay đổi.
- Đóng góp chắc chắn: đo sửa/phá và lỗi chung.

## Việc tiếp theo (10/11, sau E0)

1. **[Owner]** Họp thầy (cùng bạn). Mang báo cáo đầy đủ **`13_BAO_CAO_TONG_HOP_THAY_2026-10-11.pdf`**, hoặc bản ngắn `09` + ngân sách `08` (mục ★).
2. **[Claude]** Ghi quyết định của thầy, rồi viết PREREG v2-A/B. Phải gồm: facts E0, sửa harness I-01/I-02, recorder I-04, chuẩn hoá MERGE I-05.
3. **[Sol]** Review một vòng gộp → freeze → owner tạo key D4 riêng cho T0 → T0.

## Việc tiếp theo (10/10, đã xong bước 1–2)

1. **[Owner]** Quyết OD-5 → OD-8 (`07` §5).
   - Tạo key OpenRouter có hạn mức cứng $5, đặt `OPENROUTER_API_KEY` trong shell khởi chạy Codex.
   - Điền launch block rồi dán `10_PROMPT_LUNA_E0_SMOKE.md` cho Luna (gpt-6-luna max).
2. **[Claude]** Phán quyết E0 và tính lại `08` bằng $/run đo được.
3. **[Owner]** Họp thầy (cùng bạn) với `08` + `09`: duyệt T0, chọn gói mặc định, chấp nhận rủi ro power, quyết người chấm.
4. **[Claude]** Viết PREREG v2-A/B → Sol review một vòng gộp → freeze → Luna T0 (E1 → E2) → G1/G2.

Handoff cho phiên sau: `HANDOFF.md` (thay `docs/handoffs/11_…`).

## Lịch sử phiên

- **10/05:** Gate −1.
- **10/06:** P0 closeout; package D4 proposal.
- **10/07:**
  - Sol gửi bản compiled;
  - Claude trả lời;
  - owner chuyển vai trò: Claude là plan owner;
  - gói handoff v2 + pipeline;
  - owner chọn backbone luna.
- **10/08:** plan lõi hợp nhất (repo); PREP-1 chạy xong (Sol controller): PASS WITH ISSUES.
- **10/09:**
  - Claude phán quyết PREP-1;
  - review Sol 6.1 (max) → Amendment A1 (plan v3);
  - prompt PREP-1b; chạy xong (waiver Step 0).
- **10/10:**
  - Claude phán quyết PREP-1b → A2;
  - áp patch R11 vào skill;
  - ký split;
  - minh hoạ power;
  - kiểm kê ngân sách ba gói, brief cho thầy, prompt E0 smoke.
- **10/11:** owner bảo Claude khởi chạy subagent Sonnet 5.5 cho E0 → PASS WITH ISSUES, $0.17; Claude phán quyết (file `12`), cập nhật `08`/`09`. `.env` của AUTO_69 là cấu hình free cũ (NVIDIA …), D4 không dùng.
- **10/11 (sau):** báo cáo tổng hợp cho thầy (PDF, file `13`): 6 mục của thầy, research gap đã hẹp lại theo phân tích GPT 9/11 (HCOMP 2026, FinED, AUDITFLOW, FinVerBench, CoVe, RARR; các nguồn REPORTED phải kiểm lại trước proposal), phase 0–5.
- **11/10 chiều:** owner yêu cầu phản biện sâu.
  - Claude spawn 5 agent: RT1 Opus max (novelty), RT2 Opus xhigh (power), RT3 Sonnet xhigh (kiểm nguồn), RT4 Sonnet high (miền tài chính + chuyên gia), RT5 Opus medium (hội đồng).
  - RT3: 22/22 nguồn VERIFIED.
  - Claude tự kiểm FAB, HCOMP, C&C, SpreadsheetBench 2, VeriFin, Canay 2017; chạy lại mô phỏng RT2 (khớp); lấy ví dụ DEV thật từ output E0.
  - Đầu ra: `14` (phán quyết + A3), `15` (báo cáo v2, 21 trang), `16` (gói chuyên gia).
- **11/10 tối:** Sol review v2 (20 finding, GỬI SAU KHI SỬA). Claude nhận cả 20:
  - A4 → file `18`;
  - baseline v3 → `19`;
  - phiếu chuyên gia v2 → `20`;
  - power chỉ-FINAL đã chạy lại.
- **10/12 → 10/18:**
  - bản rút gọn `21` gửi thầy;
  - nhóm làm deck 40 slide `THESIS_EIR_ADVISOR_DEFENSE_2026-10-19.pptx` (khớp `19`/`21`).
- **10/19:**
  - thầy GO ("implement… results ASAP");
  - Claude kiểm bản phát hành FAB: E1b phải replay;
  - viết `22` (A5), `23` (PREREG-T0 draft), `24` (Sol), `25` (Luna T0).
- **10/19 tối:** gói partner `22b` (7 trang, EN) + sơ đồ kiến trúc đã sửa `22c`. Đề xuất `gemini-4-argon` làm judge kiểm chéo (pending owner/Sol; `23` chưa sửa).
- **10/22:** owner bảo gom toàn bộ D4 về `Thesis-financial-workpaper-verification` (full quyền).
  - Chuyển repo PLAN_CORE (kèm `.git`), `FAB_D4_PIPELINE`, 4 gói 10/06–10/07, file D4 ở thư mục gốc (PDF, docx, pptx, md).
  - Chuyển 3 thư mục chạy vào `runs/` và đặt junction ở đường dẫn cũ.
  - Sửa đường dẫn trong `24`, `25`, skill workspace-rules, PIPELINE §6. Viết `README`, `PATH_MAP`, `HANDOFF`. Snapshot memory vào `memory/claude/`.
  - QA:
    - 163 file PLAN_CORE: 158 sha giống hệt, 5 sửa có chủ đích, 0 thiếu;
    - GATE_M1 24,991 / P0 8,684 / E0 14,936 file: khớp trước và sau;
    - 219 file được theo dõi: 0 khớp mẫu secret, 0 file > 5 MB, 0 file trong `runs/`, 0 zip;
    - `MANIFEST.sha256` làm lại.
  - Sự cố đã xử lý:
    - `Move-Item` dừng giữa chừng ở GATE_M1 (object `.git` read-only), đã chuyển nốt bằng robocopy, đếm lại khớp;
    - 4 gói history lỡ rơi vào `AUTO_69_R417_CODEX\2026-10-0x\`, do biến PowerShell không phân biệt hoa thường; đã chuyển về, đủ 33 file.
- **10/22 (muộn):** Sol T0 review về (0F/10M/4m). Claude nhận cả 14 finding, viết `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md`, sửa `23` → DRAFT r2 và `25` → r2 (k = 3 cố định, ranh giới FINAL bằng script, slot E2 cố định, tầng fidelity replay, thuật toán G2 đóng băng, vòng CALIB, ledger có reservation, bảng đường dẫn tuyệt đối, gói R-VERIFY khử rubric), cập nhật `22d`. OD-T0-1 = judge-3 hoãn sang v2-C; OD-T0-4 = (a-strict). Funding (OD-T0-2) làm cuối. Việc tiếp: 27 kiểm đóng, freeze, 28 BUILD_DEV.
