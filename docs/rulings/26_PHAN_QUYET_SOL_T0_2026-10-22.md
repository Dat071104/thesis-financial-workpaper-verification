# Phán quyết sau review T0 của Sol (S3-01 → S3-14)

**Ngày:** 2026-10-22.

**Người viết:** Claude (plan owner).

**Đầu vào:** `docs/reviews/SOL_REVIEW_T0_2026-10-22.md` (Sol, effort max, một vòng, $0, workers = 0).

**Bản DRAFT đã review (hash của Sol, §1 review; là định danh, không phải chữ ký freeze):**

| File | SHA-256 |
|---|---|
| `docs/prompts/24_PROMPT_SOL_REVIEW_T0.md` | `b8b9145c5e738c643fcd33392d2e0d53c646b5604ecd9572110eae61e1c7155a` |
| `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md` | `96cc78a64f2690e8f927235941c6ec051daa9f24a0ea3aa1a48bd080d57aecec` |
| `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (r1) | `a7e3bb41efd022e433865482cf6c2b3f333a29d130b77bdb494e69008c9ec1bf` |
| `docs/prompts/25_PROMPT_LUNA_T0.md` (r1) | `f464726c88d93db96ff41061923b1500190653bfd7f2c6f6fdb78b7cfbc46b9e` |

Hash của các file sau sửa (`23` r2, `25` r2) **không ghi ở đây**. Hash của `23` chỉ tính khi freeze và nằm ở file ngoài `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256`.

---

## 1. Kết luận

Verdict của Sol: **FREEZE SAU KHI SỬA**. Có **0 FATAL, 10 MAJOR, 4 MINOR**.

Claude **nhận cả 14 finding**: 13 finding nhận nguyên (A), S3-01 nhận có chỉnh (A-M, chọn k = 3 cố định, bỏ phương án k = 1 cho contrast quyết định). Không bác finding nào. `23` chuyển thành **DRAFT r2 (sau Sol T0)**, `25` chuyển theo.

Review này không đòi mở lại thiết kế. Phần sửa nằm ở luật phiếu, ranh giới FINAL, slot FRESH, fidelity replay, thuật toán G2, vòng người chấm, ngân sách và đường dẫn.

## 2. Quyết định của owner

| ID | Quyết định | Lý do và hệ quả |
|---|---|---|
| **OD-T0-1** | **Judge thứ ba `gemini-4-argon` KHÔNG vào T0.** Hoãn sang v2-C làm kiểm độ nhạy ứng viên | S3-01 (k = 3 cố định làm tăng chi phí judge) và S3-09 (reserve ưu tiên E1 → E2 → judge-2) làm hẹp trần $33. `23` và `25` không còn mục "pending" nào về judge-3 (`23` §0 và §2 ghi rõ không dùng). `22d` §7 đã cập nhật |
| **OD-T0-4** | **Người chấm = đúng hai người: SV1 (owner) và SV2 (partner). Phương án (a-strict)** | Xem dưới |

**(a-strict) gồm:**
- SV2 dựng Track B theo `22d`. Trước khi SV2 nhận **bất kỳ** gói chấm nào (kể cả CALIB), mọi tham số và code phương pháp/baseline SV2 đã viết (luật quyết định, baseline B3, cấu hình fault injector, prompt) được snapshot và hash sha256 (`SV2_PREGRADE_SNAPSHOT`), có receipt ghi log;
- sau đó SV2 chỉ được động vào hạ tầng tất định, demo shell và sửa lỗi không đổi tham số phương pháp nào;
- mọi thay đổi tham số hoặc prompt của phương pháp/baseline do phiên builder Luna soạn từ artifact phía build của DEV; SV1 và SV2 chỉ duyệt bằng checklist viết sẵn, không bao giờ chuyển tiêu chí PILOT, điểm, gói chấm hay nhận xét (S3-03);
- tuỳ chọn, không bắt buộc: người quen của owner (kế toán, kinh tế) cho ý kiến thứ ba **chỉ** trên mục UNRESOLVED của DEV/PILOT, **không bao giờ FINAL**. Nhãn đó chỉ tính nếu người đó đã đạt CALIB ≥ 8/10; không thì mục vẫn UNRESOLVED. Mặc định là hai người.

OD-T0-2 (nạp tiền, tạo hai key) giữ nguyên nội dung nhưng **làm cuối cùng**, sau khi gói partner đã gửi.

## 3. Bảng phán quyết

| ID | Mức | Phán quyết | Thay đổi | Ở đâu |
|---|---|---|---|---|
| S3-01 | MAJOR | **A-M** | Bỏ "k1-seq" và luật "chọn k theo flip rate E1". Mọi contrast quyết định (E2 → G2) và B0-REJUDGE: **k = 3 phiếu POST độc lập cố định**, không dừng, không so với PRE. E1b(a) giữ phạm vi gated nhưng mỗi request chấm lại nhận **k = 1 cố định**, nhãn "mô tả, nhiễu cao hơn", không trộn bảng đối xứng; luna cùng luật. Cập nhật worksheet phiếu/chi phí | `23` §2, §3.1, §3.3, §4.1, §5.3, §7.3; `25` S1, S4, S6, S7 |
| S3-02 | MAJOR | **A** | Cấm fallback "tự làm tuần tự" cho vai chạm dữ liệu ẩn. R-EVAL là context riêng. FINAL PRE chạy bằng script, mọi request/cache/report/stdout/log dưới `SEALED_FINAL\`, không rubric/verdict FINAL vào context LLM, chỉ xuất trường tổng hợp. Không có ranh giới này → `BLOCKED_FIREWALL` trước lần đọc ẩn đầu tiên. ACCESS_LOG ghi cả request/cache/report/export. Ghi rõ: tách context là quy trình, không phải cô lập OS | `23` §0, §3.1, §3.2, §8.1, §8.2; `25` §0, Step 0 mục 10, S4 |
| S3-03 | MAJOR | **A** | Cổng export DEV: quét và quarantine trước từng lần export; chỉ allowlist artifact DEV sạch kèm hash và receipt audit, vào context builder mới. "No grades exist" → "gói không chứa điểm". Mã hoá (a-strict). Phản chiếu cổng export và snapshot SV2 sang `22d` §3 | `23` §6 (6.1, 6.2); `25` S5, S4 bước 6; `22d` §3 |
| S3-04 | MAJOR | **A** | `condition` và `seed_slot` gán bất biến trước dispatch theo lịch đã xáo. "Hợp lệ đầu tiên" chỉ trong ≤ 2 attempt của cùng slot; cạn → slot giữ W0/`INFRA_FAIL`. FRESH-s2 không bao giờ thay FRESH và không vào G2. Log mọi attempt (kể cả thất bại), chi phí, thứ tự | `23` §5.1, §4.2; `25` S5 |
| S3-05 | MAJOR | **A** | Fidelity replay theo tầng, tái dùng `04_tiers.py` (chỉ tham chiếu, không chạy): đủ lệnh/không skip/container xong, workbook đọc được, ghi nhận bằng `wpdetect` tĩnh **và** đổi hash, read-back sau lần ghi cuối. `REPLAY_OK_FULL` vs `COMMAND_FIDELITY_ONLY` (báo riêng). Lỗi ghi tái hiện có provenance riêng. No-op hợp lệ không bị loại. Đổi tên estimand, không gọi là "điểm lịch sử được khôi phục" | `23` §0, §4.1, §9; `25` S7 |
| S3-06 | MAJOR | **A** | Bảng chính RQ1a trên giao task/tiêu chí đủ điều kiện ở mọi model được so, luna tính trên cùng tập; báo coverage, loại trừ, sensitivity cờ integrity, cận thiếu dữ liệu (dưới = C_obs/E_all; trên = (C_obs + E_missing)/E_all; KR tương tự). Giao quá nhỏ → bỏ xếp hạng/range, chỉ bảng riêng theo model. Giữ luật cắt ≥ 50% theo model | `23` §4.1 (bảng chính); `25` S7, S12 |
| S3-07 | MAJOR | **A** | Viết lại §5.6–§5.7 thành một thuật toán G2 đóng băng, bỏ mâu thuẫn "census đổi quyết định" vs "không được đổi". Route census, route mẫu, estimator nhất quán, PRE bị bác rời mẫu số, UNRESOLVED (R+/R−), FSRM cần ba nhãn đã hoà giải, luật riêng cho G_R. Giữ nguyên ngưỡng | `23` §5.6, §5.7; `25` S8, S10 |
| S3-08 | MAJOR | **A** | CALIB phát và chấm trước; nhãn thật chỉ nhận sau ≥ 8/10; item calibration và retry loại khỏi G1C/G2; manifest item_id và kiểm giao rỗng; vòng WAIT/LABELS READY theo đợt; thiếu/sai schema → một lần nộp lại; vẫn lỗi → `BLOCKED_EVALUATOR`, nhãn người đó không hỗ trợ GO | `23` §3.4; `25` S4, S9, S10, §5 |
| S3-09 | MAJOR | **A** | Một ledger chi tiêu chung có reservation cho mọi lần trả phí; admission khoá ở $26.40 tính cả reservation; reconcile theo generation ID; delta key chỉ là tổng đối soát. Thứ tự reserve E1 → E2 → judge-2 đủ trước khi mở E1b; E1b chỉ dùng phần dư. Định nghĩa "item đang chạy"; quyền ≤ $3 chỉ cho request đã reserve. Dựng lại bảng ngân sách dưới trần $33, k = 3, mọi số là INFERENCE | `23` §7 (7.1–7.4); `25` §3, §6 |
| S3-10 | MAJOR | **A** | Bảng đường dẫn nguồn tuyệt đối (P01–P12) dưới `REPO_ROOT`; mọi lệnh nêu cwd; Step 0 kiểm tồn tại và hash từ bảng này; hash split không đổi | `23` §1, §1.2; `25` §1, §1.1, Step 0, S1 |
| S3-11 | MINOR | **A** | Checklist preflight S1: ast/compile không import dữ liệu (`run_step.py:50` có SyntaxError), ghim order/fallback và giữ generation ID, một lớp retry tổng ≤ 2 attempt, lỗi HTTP fatal → STOP campaign, ghi usage khi nhận response kể cả parse lỗi, key chỉ từ ENV (launcher có thể đọc đúng một file key owner chỉ định), verify bằng transport mock trước probe | `23` §2 (Code, Phiếu hợp lệ, Log); `25` S1 (R-EVAL, mục 8) |
| S3-12 | MINOR | **A** | Lịch tương đối theo D = ngày owner nạp tiền; ngày freeze điền sau; báo cáo #1 ≈ D + 6. Ưu tiên G1/G2 và E1b DEV, PILOT best-effort. E1 cập nhật request/token/ETA trước lô kế tiếp | `23` §7.3, §7.4; `25` S4 bước 4 |
| S3-13 | MINOR | **A** | §0 nêu ngoại lệ PRE1-R đã cho phép; giữ cả hai receipt; nêu lượt nào là baseline downstream; thay PRE-1 thì dựng lại mọi dẫn xuất; không chọn lượt điểm tốt hơn ngoài luật retry. Bỏ "chọn k" khỏi danh sách dẫn xuất | `23` §0, §3.1, §3.3, §3.4; `25` S4 bước 3 |
| S3-14 | MINOR | **A** | Định nghĩa gói R-VERIFY đã khử rubric (raw votes với pass/request/rep/ID, kết quả tất định và judge-skipped, run ledger/status, eligibility, cohort provenance, phiên bản mapping A/B, trọng số lấy mẫu). Cho phép gói này; cấm nội dung request, lý do, rubric, raw FINAL. Verifier tính trước khi thấy gate evaluator. Cập nhật ma trận §8 | `23` §8.2, §8.3; `25` §0, S11 |

## 4. Bản đồ finding → thay đổi (các mục đã sửa)

**`23` (DRAFT r2):**
- Đầu file (trạng thái, người viết, căn cứ): r2, hash r1, dẫn `26`;
- §0: ngoại lệ PRE1-R (S3-13), judge-3 ngoài T0 (OD-T0-1), estimand E1b (S3-05);
- §1: dòng Split, Harness, Seed; **§1.2 mới** bảng đường dẫn (S3-10);
- §2: bảng judge (Phiếu hợp lệ, Luật POST k = 3, Luật E1b gated k = 1, Log, Code); ghi chú judge-3 (S3-01, S3-11, OD-T0-1);
- §3: 3.1 (PRE-1 bằng script, B0 k = 3, baseline downstream), 3.2, 3.3 (bỏ "chọn k"), 3.4 (người chấm, vòng CALIB, PRE1-R) (S3-01, S3-02, S3-08, S3-13);
- §4: 4.1 (estimand, tầng fidelity, gated k = 1, thứ tự, bảng chính cùng quần thể), 4.2 (slot) (S3-01, S3-04, S3-05, S3-06);
- §5: 5.1 (lịch slot cố định), 5.3 (k = 3), **5.6 và 5.7 viết lại** (S3-04, S3-01, S3-07);
- §6: dòng prompt BUILD_DEV đổi thành `28`; 6.1 cổng export; 6.2 người chấm (a-strict) (S3-03, OD-T0-4);
- §7: **viết lại** (ledger, bảng ngân sách, worksheet, lịch) (S3-09, S3-12, S3-01);
- §8: **viết lại** (ranh giới FINAL, ma trận, gói verifier) (S3-02, S3-14);
- §9: bảng RQ1a, fidelity, ledger, receipt (S3-05, S3-06, S3-09);
- §11: bảng chữ ký.

**`25` (r2):**
- Đầu file, launch block (REPO_ROOT, PREREG SHA256 ngoài file, GRADERS a-strict, THIRD OPINION), §0 (model policy, vai, firewall), §1 (Write scope, Secrets, **§1.1 mới** bảng đường dẫn), Step 0 (mục 4, 6, 9, **mục 10 mới**), §3 (viết lại, ledger), S1 (đường dẫn + cwd, **checklist preflight**), S2 (đường dẫn), S3 (ledger);
- S4 → §6 **viết lại**: PRE-1 bằng script, PRE1-R, worksheet, cổng snapshot SV2, gói theo đợt, lịch slot E2, cổng export DEV, k = 3, replay tầng, gated k = 1, bảng chính, G2 theo `23` §5.6, vòng chờ nhãn, ledger.

**`22d`:** §3 (cổng export và quy tắc snapshot SV2, tiếng Anh đơn giản), §1.2 (ước tính API), §7 (OD-T0-1, OD-T0-2, OD-T0-3, OD-T0-4, câu cuối).

## 5. Không mở lại (giữ nguyên)

- split (DEV 8 / PILOT 15 / FINAL 22; hash `a0357c8c…7f97`);
- δ\*, MME, NIM;
- ba họ kiểm định;
- FINAL là tập xác nhận duy nhất;
- ngưỡng R-MR và R-M: Ĥ_CR hoặc Ĝ_R ≥ 0.05, LB80 > 0, FSRM ≥ 5 trên ≥ 3 task, G1, cận dưới Clopper–Pearson (24/30 ở G1(c));
- luật cắt ≥ 50% theo model của E1b.

## 6. Việc tiếp theo

1. **27**: Sol kiểm đóng (closure check) trên `23` r2 và `25` r2, không mở vòng review mới. Gồm việc điền các ô `<CLAUDE: …>` còn lại trước khi freeze.
2. **Freeze `23`:** Claude tính sha256 trên bytes cuối cùng, ghi vào file ngoài `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256`. **Không nhúng hash vào `23`.**
3. Điền sha vào launch block của `25`.
4. **28**: `28_PROMPT_LUNA_BUILD_DEV` (Track B, chỉ DEV). Số 26 và 27 đã dùng.
5. **Owner nạp tiền (OD-T0-2) làm cuối cùng**, sau khi gói partner đã gửi.
6. Luna chạy T0.

## 7. Ghi chú kiểm đường dẫn (Test-Path, 2026-10-22)

Cả 12 đường dẫn P01–P12 trong bảng `23` §1.2 **tồn tại** (kiểm sự tồn tại, không mở nội dung). Đường dẫn cũ `PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json` tính từ repo root **không tồn tại** (file nằm ở `evidence\PREP1\SPLIT\…`), đúng như Sol báo.

## Phụ lục: Claude chốt các điểm mở sau khi soạn r2 (2026-10-22)

| # | Điểm | Chốt |
|---|---|---|
| C1 | G1(a)/(b) sau PRE1-R | Tính lại trên cặp PRE1-R với PRE-2; không gộp với PRE-1 |
| C2 | `wpdetect` và hash bất đồng | `COMMAND_FIDELITY_ONLY` + cờ `WRITE_SIGNAL_MISMATCH`; chỉ vào sensitivity |
| C3 | "1 phiếu" của luna cho số gated offline | Phiếu repeat-index 0 của E2, cố định trước |
| C4 | Ngưỡng tối thiểu của giao G (RQ1a) | ≥ 8 task (bằng cỡ DEV) hoặc ≥ 40 tiêu chí thuộc cohort lỗi; dưới ngưỡng → chỉ bảng riêng theo model |
| C5 | Model `LOW_FIDELITY` theo `REPLAY_OK_FULL` | Không vào bảng chính; nếu đạt ≥ 50% khi gộp FULL + COMMAND_FIDELITY_ONLY thì vẫn báo ở bảng sensitivity theo tầng |
| C6 | G_R: cả judge lẫn người đều không đạt | Route không đạt (NO-GO cho M_R), không phải INCONCLUSIVE. Chỉ một đạt, một không → INCONCLUSIVE |
| C7 | Cách giải UNRESOLVED | R+ / R− = gán nhãn làm ước lượng lớn nhất / nhỏ nhất; khác quyết định → INCONCLUSIVE |
| C8 | Ngày freeze | Điền khi freeze |

## Phụ lục 2: phán quyết kiểm đóng của Sol (S4, 2026-10-22) và freeze

Nguồn: `docs/reviews/SOL_CLOSURE_T0_2026-10-22.md`, kết luận "KHÔNG FREEZE": 10 CLOSED, 4 PARTIAL (S3-06/07/08/09), 0 OPEN; lỗi mới 3 MAJOR + 3 MINOR. Claude nhận cả sáu, sửa ở `23` r3 và `25`, không cần vòng review mới (theo §5 của báo cáo closure).

| ID | Phán quyết | Sửa (r3) |
|---|---|---|
| S4-01 (MAJOR) | A | `CALIB_POOL` = 20 cặp (task_id, criterion_id) DEV rút một lần trước mọi gói (10 CALIB + 10 CALIB-R). Loại **theo định nghĩa** khỏi quần thể G1C và frame G2, áp như nhau cho judge, người, N_s, tử/mẫu số, CI. **G1C ∩ G2 được phép** (chấm lại mù, không dùng lại nhãn G1C). Giao `CALIB_POOL` với G1C ∪ G2 khác rỗng = lỗi thực thi → STOP, không dựng lại gói. G1C thiếu mục → `BLOCKED_EVALUATOR`, không rút lại (`23` §3.4, §5.6; `25` S4.7, S8, S10) |
| S4-02 (MAJOR) | A | Trạng thái mục COMPLETE/PARTIAL/MISSING; đóng góp e_i, d_i, f_i định nghĩa rõ; R+/R− giữ nhãn đã biết, điền phần thiếu, tìm cực trị chính xác bằng Dinkelbach; một estimator cho mọi kịch bản với w_s = N_s/n_s cố định; tính **toàn bộ** gate trong mỗi kịch bản; FSRM chỉ đếm COMPLETE (`23` §5.6 bước 3, 6; `25` S10.3) |
| S4-03 (MAJOR) | A | R0 là writer duy nhất, `reserve()` nguyên tử dưới khoá file; dòng HOLD theo giai đoạn + REQ; admission `S + F + H + max(0, r − h_X) ≤ 26.40`; E1b chỉ dùng phần tự do; settle trả phần dư về hold; luật giải phóng hold (`23` §7.1; `25` §0, §3, §6) |
| S4-04 (MINOR) | A | Giữ C4 (OR): chỉ bỏ so sánh khi (task < 8) **và** (tiêu chí lỗi < 40) (`23` §4.1) |
| S4-05 (MINOR) | A | Trần mềm E1 = $12.30 = reserve 8.2 + 4.1 (`23` §7.2; `25` §3) |
| S4-06 (MINOR) | A | "Hai người chấm chính"; người thứ ba được làm CALIB chỉ để phân giải UNRESOLVED DEV/PILOT (`23` §6.2) |

**Freeze:** `23` = r3, FROZEN 2026-10-22. sha256 ở `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256` và trong launch block của `25`. Chữ ký trần của owner ghi ở receipt launch lúc nạp tiền (không đổi bytes của `23`). Sửa sau freeze chỉ bằng amendment có phiên bản.

## Phụ lục 3: builder và vai partner (2026-10-22 tối)

- **Builder không phụ thuộc model.** Cụm "phiên builder Luna" trong `23` §6.2 được đọc là "phiên AI builder". Owner chỉ định GPT Sol (phiên mới, effort tối đa) qua prompt `28_PROMPT_SOL_BUILD_DEV.md`. Mọi luật của `23` §6 và §8 giữ nguyên, nên bytes và sha256 của `23` không đổi. Builder Sol không bao giờ review build của chính nó; v2-C do Claude và một phiên Sol reviewer mới (không có context build) review.
- **Vai partner (SV2):** viết test độc lập dạng black-box theo spec `22d`, review từng milestone, dựng demo shell, chấm điểm với vai SV2. Partner không viết tham số phương pháp, nên `SV2_PREGRADE_SNAPSHOT` = danh sách file của partner kèm `PARAMS_SNAPSHOT_B0` của builder. Roadmap của partner: `deliverables/partner/29_PARTNER_THESIS_ROADMAP_2026-10-22.md`.
- **Ngôn ngữ (owner, 10/22):** mọi file mới của bài (prompt, deliverable, thesis) viết hoàn toàn bằng tiếng Anh; báo cáo cho owner trong chat viết bằng tiếng Việt.
