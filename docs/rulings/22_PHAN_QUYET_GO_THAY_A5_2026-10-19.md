# Phán quyết sau phản hồi của thầy (10/19) và Amendment A5 (fast-track)

**Người viết:** Claude (plan owner), 2026-10-19 (thứ Hai).

**Đầu vào:**
- Tin nhắn của thầy, 10/19, ảnh chụp chat do owner chuyển. Nguyên văn:
  - Thầy (14:38): "Hi, I read your report and I think your idea is good. Have you implemented your method and evaluated it?"
  - Nhóm (14:51): "Not yet, we just decided our base but haven't implemented."
  - Thầy (14:53): "OK, no problem. Let's implement it and send me your results as soon as possible."
  - Nhóm (15:01): "Yes, we will do it and report you back ASAP."
- Deck `D:\GRADUATION_THESIS\THESIS_EIR_ADVISOR_DEFENSE_2026-10-19.pptx`: 40 slide. Claude đã đọc phần chữ; nội dung khớp `19`/`21`, không thấy claim vượt plan.
- Kiểm dữ liệu FAB của Claude hôm nay (§2).

---

## 0. Kết luận

**GO cho phase 2 (T0).** Thầy đã đọc báo cáo, thấy ý tưởng tốt, và yêu cầu implement rồi gửi kết quả sớm.

Vì thầy nói "ASAP", nhóm áp **Amendment A5 (fast-track)**:
- chạy song song việc đo (T0) và việc xây EIR trên DEV;
- gộp hai bản đăng ký trước thành một;
- gửi thầy kết quả theo hai đợt, đợt 1 khoảng 10/28.

A5 **không đổi** gate, ngưỡng, MME/NIM/δ\*, split, hay niêm phong FINAL.

## 1. Năm câu xin duyệt (slide 32) sau phản hồi của thầy

| # | Câu hỏi | Trạng thái | Ghi chú |
|---|---|---|---|
| 1 | Formulation và phạm vi CS | **ĐẠT** | "idea is good", sau khi thầy đọc báo cáo |
| 2 | Gap và novelty phương pháp đã đủ chưa | **Chưa trả lời** | Hỏi kèm báo cáo kết quả #1 |
| 3 | ε_abs, h, luật chi phí, người kiểm | **Chưa trả lời** | Cần trước PREREG v2-C (E3/E4), không cần cho T0 |
| 4 | Duyệt T0 ≤ $33 | **GO** (suy từ "implement it") | T0 ≤ $33 ghi rõ trong `21` và slide 22. Nếu owner thấy chưa đủ rõ thì hỏi lại thầy một dòng |
| 5 | Kết quả âm/INCONCLUSIVE có được chấp nhận | **Chưa trả lời** | Hỏi kèm báo cáo #1 |

**Gói ngân sách E4** (≈ $97–345, sẽ tính lại bằng số đo thật) **chưa** được duyệt. Gói này sẽ xin sau E3, khi đã có kết quả pilot để thầy cân nhắc.

## 2. Phát hiện mới (VERIFIED, Claude kiểm hôm nay)

**2.1 Giả định của E1b là sai.** A3-12 viết E1b "phân tích lại 450 run review công bố, nếu bản phát hành có verdict từng tiêu chí". Thực tế:
- `data\fab\data\review.parquet` chỉ có 45 dòng metadata task (task_id, binder, đường dẫn rubric, …). Không có điểm.
- `data\traj\review\` có 450 trajectory = 10 model × 45 task (attempt-01). Mỗi step có `tool_calls` (lệnh bash), `observation` (stdout, exit code) và `metrics` (token, $).
- **Không có điểm, không có workbook output.**

**Hệ quả:** E1b(a) chỉ làm được bằng cách **replay** trajectory để dựng lại workbook output, rồi **chấm** nó.

**Hạ tầng replay đã có sẵn** (REPORTED):
- P0 A1: image `fabp0-replay:1` (LibreOffice 7.4.7) và các script `01_replay_all.py`, `container_runner.py`, `wpdetect.py`, `06_recalc_post.py`.
- Gate −1 W2: 63 run sạch; exit code khớp 94.7%; 47/63 run replay thành công mọi lệnh ghi workbook.

Replay không tốn tiền. Chi phí của E1b(a) chỉ là phần judge.

**2.2 Bộ chấm đã có sẵn** (P0 A3; PROVEN offline, chưa chạy thật):
- `regrade.py`: lặp k lần, cache, trần $, log từng call.
- `grade_post.py`: fingerprint gating và xác nhận tuần tự.
- `analyze_pre.py`: tính trạng thái PRE và độ nhiễu.
- 346 request judge trên 45 W0. 6 request quá 272k token (đều của task DEV `manufacturing_v1_01_je_risk_testing_review`), còn 340 hợp lệ.
- Chi phí input ≈ $0.67 mỗi lượt chấm 45 W0. Token output/reasoning chưa đo.
- **Lỗi an toàn phải sửa:** `fab_env.load_env()` đọc `shared_runtime\.env`. T0 phải thay bằng loader chỉ đọc key từ biến môi trường (A5-07).

## 3. Amendment A5 (fast-track)

| ID | Nội dung | Lý do |
|---|---|---|
| A5-01 | **Hai track song song.** Track A = T0 (E1, E1b, E2). Track B = xây EIR và baseline **chỉ trên DEV**, bắt đầu ngay sau khi PREREG-T0 freeze. Track B dùng workbook DEV của E2 (W_B1, W_fresh) làm đầu vào, nhưng **không** thấy điểm. G2 vẫn quyết cánh nào (M, M_R) được vào E3. G2 NO-GO thì Track B dừng; phần code chuyển sang demo và mục kết quả âm | Thầy yêu cầu implement. Xây trên DEV rẻ. Trước đây "xây sau G2" chỉ để tiết kiệm công, không phải để giữ tính hợp lệ khoa học. Rủi ro: mất công nếu G2 NO-GO; chấp nhận |
| A5-02 | **Gộp v2-A và v2-B** thành một bản `23_PREREG_V2_T0`. Sol review **một vòng**, gồm cả `23` lẫn prompt Luna `25`. Timebox 24 giờ. Chỉ finding FATAL/MAJOR mới chặn freeze; MINOR ghi lại để sửa sau | Bớt một vòng review |
| A5-03 | **E1b(a) = replay rồi chấm.** Chỉ DEV + PILOT (A4-06). Có luật fidelity (`23` §4). Chấm theo luật "gated" (chỉ chấm lại request có đổi), vì đây là số đo mô tả, không phải so sánh quyết định. Số của luna B1-NEW cũng được tính theo cùng luật để so được với 10 model | Sửa giả định sai ở §2.1 |
| A5-04 | **Báo cáo tạm cho thầy.** #1 sau T0 (mục tiêu 10/28); #2 sau E3 (mục tiêu ≈ 11/10). Báo cáo nào cũng ghi rõ: DEV/PILOT **không** phải kết quả xác nhận; FINAL vẫn niêm phong | Thầy cần kết quả sớm; giữ liêm chính |
| A5-05 | **Người chấm trước freeze** (giải mâu thuẫn A3-08 với plan §6.2/§7.2). G1(c) và các mục người của G2 được chấm trên DEV + PILOT, vì gate cần vậy. Người đã đọc tiêu chí **không bao giờ** tự viết prompt hay tham số của method/baseline: mọi sửa ở Track B do phiên builder Luna soạn, lý do chỉ dựa vào artifact phía build của DEV. **Không ai** xem tiêu chí FINAL trước freeze v2-C. Phân vai: owner chọn (§5, bước 5) | Gate cần người chấm PILOT. FINAL vẫn được bảo vệ |
| A5-06 | **Hai key riêng.** `D4-T0`, hạn mức cứng $33. `D4-BUILD`, hạn mức cứng $20 (Track B, chỉ chạy DEV). Luật 80% / 100% như plan §9 | Tách chi phí và quyền truy cập |
| A5-07 | **Key.** Chỉ lấy từ biến môi trường của shell khởi chạy, hoặc từ một file key D4 riêng chỉ có một dòng `OPENROUTER_API_KEY=` (owner tạo). Không đọc `shared_runtime\.env` hay `AUTO_69_R417_CODEX\.env`. Không in key | Sửa lỗi an toàn ở §2.2 |

## 4. Lịch mục tiêu (INFERENCE)

| Ngày | Track A (đo) | Track B (xây) | Ai |
|---|---|---|---|
| T2 10/19 | Viết `22`–`25` (xong) | — | Claude |
| T2 10/19 | Nạp tiền, tạo 2 key, gửi Sol | — | Owner |
| T3 10/20 | Sol review → Claude phán quyết → **freeze** `23` | Claude viết `26_PROMPT_LUNA_BUILD_DEV` | Sol, Claude |
| T4 10/21 → CN 10/25 | Luna T0: E1 → E2 + E1b. Gói chấm người ra khoảng 10/23 | 10/22: bắt đầu xây trên DEV (căn khối, hợp đồng bằng chứng, patch, B2-LV, MERGE, B3) | Luna, 2 SV |
| 10/23 → 10/25 | Sinh viên chấm: calibration 10 mục; G1(c) 30 mục; G2 ≤ 80 mục | | 2 SV (mỗi người ≈ 8–10 h) |
| T2 10/26 → T4 10/28 | Tính gate → Claude phán quyết G1/G2 → **báo cáo #1 gửi thầy** | Tiếp tục xây; audit DEV | Claude, Luna |
| 10/29 → 11/04 | — | Audit DEV (căn khối 50 mục, gate 30 mục, BLIND-CHECK, B3) → PREREG v2-C → Sol → freeze | Luna, SV, Claude, Sol |
| 11/04 → 11/08 | E3 trên PILOT (cánh đã GO ở G2) và census người cho G3 | | Luna, SV |
| ≈ 11/10 | **Báo cáo #2 gửi thầy:** kết quả pilot của EIR, xin gói E4 | | Claude |
| Sau đó | E4 trên FINAL, chuyên gia, demo, viết | | |

**Nút thắt thật:**
- **Giờ chấm của sinh viên.** Calibration, G1(c) và G2 nằm trên đường găng.
- **Docker trên Windows** (E0 đã gặp WinError 206; đã có patch).

**Không phải nút thắt:** tiền. T0 ước ≈ $19–30, xem `23` §7.

## 5. Việc của owner hôm nay

1. **Nạp tiền OpenRouter ≈ $60.** Tài khoản còn ≈ $5.53. T0 trần $33, BUILD trần $20, cộng dư.
2. **Tạo 2 key có hạn mức cứng:** `D4-T0` = $33, `D4-BUILD` = $20.
   - Đặt key vào shell khởi chạy Codex, **hoặc** vào file một dòng do owner chọn đường dẫn. Ghi đường dẫn đó vào launch block của `25`.
   - Không đưa key cho Claude hay Sol.
3. **Gửi Sol** prompt `24`: review `23` và `25` (có `22` làm bối cảnh). Timebox 24 giờ.
4. **(Nên làm) Nhắn thầy mốc thời gian:** bản nháp ở §6.
5. **Chọn phân vai người chấm (A5-05):**
   - **(a) Khuyến nghị, nhanh nhất:** SV1 và SV2 cùng chấm. Mọi sửa prompt/tham số của Track B do phiên builder Luna soạn; sinh viên chỉ duyệt, không thêm nội dung.
   - **(b) Firewall mạnh hơn, chậm hơn:** SV1 chấm cùng một người ngoài nhóm (không thuộc nhóm chuyên gia D/E). SV2 không bao giờ xem tiêu chí.
   - Owner không trả lời → áp (a).
6. **Báo partner:**
   - Track B bắt đầu khoảng 10/22.
   - SV2 có thể dựng khung demo ASK/VERIFY ngay, $0. Engine VERIFY sẽ là code EIR của Track B.
   - Phần database/versioning trong blueprint (Source Vault, W0 bất biến, W1 phiên bản mới, approval log) dùng được cho demo. **Đừng** để demo ăn vào ngân sách API hay giờ chấm.

## 6. Tin nhắn gợi ý gửi thầy (tiếng Anh, tuỳ chọn)

> Dear Professor, thank you for your feedback. Our schedule: by **Oct 28** we will send our first measured results: how reliable the evaluator is, how standard LLM review fixes and breaks workpaper criteria (including 10 published reviewer models), and whether there is enough headroom for our method. By around **Nov 10** we will send pilot results of our method (EIR) against the main baselines. Best regards.

## 7. Câu hỏi kèm báo cáo #1 (không chặn T0)

1. Nếu EIR không thắng, phần đo lường (sửa/phá theo tiêu chí trên 10 model, lỗi chung) cộng với so sánh có kiểm soát có đủ làm đóng góp khoá luận CS không?
2. Kết quả INCONCLUSIVE có được chấp nhận nếu hiệu ứng nhỏ không?
3. Ngưỡng thiết kế ε_abs (KR tuyệt đối), h (tải chuyển người), và gói ngân sách E4 (sẽ tính lại bằng số đo của T0).

## 8. Trạng thái file

- `23` là DRAFT cho tới khi Sol review xong và Claude freeze (sha256).
- `25` có ô sha của `23` để trống; điền khi freeze.
- File `04`–`25` **chưa commit** git.
