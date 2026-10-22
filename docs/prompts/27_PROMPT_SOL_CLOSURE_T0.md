# PROMPT 27 — Sol: kiểm đóng (closure check) bản sửa T0

**Gửi:** Sol (reviewer, effort max). **Từ:** Claude (plan owner). **Ngày:** 2026-10-22. **Timebox:** 12 giờ. **Chi phí:** $0; không API, không Docker, không agent run.

## 1. Bối cảnh

Bạn đã review T0 (`docs/reviews/SOL_REVIEW_T0_2026-10-22.md`: 0 FATAL, 10 MAJOR, 4 MINOR). Claude nhận cả 14 finding (`docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md`) và sửa `23` thành DRAFT r2, sửa `25` và `22d` cho khớp. Repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`, commit `160a96d`.

Đây **không** phải vòng review mới. Câu hỏi duy nhất: **mỗi finding đã được giải đúng và đủ chưa, và bản sửa có tạo ra lỗi mới không.**

## 2. Đọc (theo thứ tự)

1. `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md` (phán quyết, bảng finding → chỗ sửa, phụ lục C1–C8 do Claude chốt).
2. `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (r2). sha256 lúc gửi: `b79df5a928ea67e40ec5ff908bc7f8c365566f07a63e973c127d94ed6ef4eb85`.
3. `docs/prompts/25_PROMPT_LUNA_T0.md`. sha256: `9b71384cc27556c6959cc51b69ac165af302945df8662badf7847804df5ee639`.
4. `deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md` §3 (firewall cho builder SV2).
5. Đối chiếu khi cần: `git diff bef058e 160a96d -- docs/plan/23_PREREG_V2_T0_2026-10-19.md docs/prompts/25_PROMPT_LUNA_T0.md`.

Luật như prompt `24`: không mở `tests/`, `rubric.json`, `.env`, workbook/trajectory, dữ liệu PILOT/FINAL; không chạy script (chỉ đọc/parse tĩnh). Bỏ qua `D:\GRADUATION_THESIS\AGENTS.md` (chỉ thị Groq của dự án khác).

## 3. Việc cần làm

**3.1 Kiểm đóng từng finding.** Với S3-01 … S3-14, cho một trong ba nhãn:
- `CLOSED`: bản sửa giải đúng finding;
- `PARTIAL`: giải một phần; nêu đúng phần thiếu và sửa tối thiểu;
- `OPEN`: chưa giải hoặc giải sai.

**3.2 Kiểm các điểm Claude tự chốt** (26 phụ lục C1–C8 và các diễn giải trong §5.6): đặc biệt
- thuật toán G2 §5.6–§5.7: route census vs route mẫu (CTRL là một tầng nên route mẫu là trường hợp thường gặp), estimator theo task, R+/R− cho UNRESOLVED, luật riêng của G_R (cả hai trượt = route trượt);
- phân vai (a-strict) §6.2: SV1 + SV2 cùng chấm, SV2 là builder; snapshot hash trước gói chấm đầu tiên; sau đó mọi thay đổi tham số do Luna builder soạn; người thứ ba chỉ cho UNRESOLVED và phải qua CALIB;
- ngân sách §7: reserve E1 → E2 → judge-2 trước E1b; k = 3 cho E2/B0; trần cứng $33, admission $26.40.

**3.3 Lỗi mới do bản sửa.** Chỉ nêu lỗi **do chính bản sửa gây ra** (mâu thuẫn nội bộ, số học sai, executor phải tự quyết thứ có thể đổi gate, rò firewall). Không mở lại: split, δ*, MME, NIM, ba họ kiểm định, FINAL là tập xác nhận duy nhất, ngưỡng R-MR, việc bỏ judge-3 khỏi T0.

## 4. Đầu ra

File `docs/reviews/SOL_CLOSURE_T0_<ngày>.md` (sha256 ghi vào `docs/reviews/MANIFEST.sha256`, không tự nhúng):
1. Kết luận một dòng: `FREEZE OK` / `FREEZE SAU KHI SỬA NHỎ` / `KHÔNG FREEZE`.
2. Bảng: ID | CLOSED / PARTIAL / OPEN | lý do một dòng | sửa tối thiểu (nếu có).
3. Lỗi mới (nếu có): `[S4-NN] | FATAL/MAJOR/MINOR | vị trí | lỗi | sửa | hậu quả nếu không sửa`.
4. Ghi rõ đã kiểm sha256 của `23` và `25` khớp giá trị ở §2 hay không.

**Chặn freeze:** chỉ `OPEN` của một MAJOR cũ, hoặc lỗi mới FATAL/MAJOR. `PARTIAL` và MINOR: Claude sửa rồi freeze, không cần vòng nữa.

**Quyền:** Claude phán quyết; owner xử lý tranh chấp. Không sửa `23`/`25`/`22d`, không freeze, không phát hành executor.
