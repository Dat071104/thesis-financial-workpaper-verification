# KẾ HOẠCH & LỘ TRÌNH CHÍNH THỨC — Luận văn "Fix or Break?"

**Phiên bản:** Plan v4.2, bản sửa ngày 05/12/2026 (sau Step 3)
**Vị trí file:** `Thesis-financial-workpaper-verification\PLAN_ROADMAP_OFFICIAL.md`, ngay thư mục gốc repo. Muốn biết đang ở đâu thì mở file này trước.
**Trạng thái:** Bản đề xuất do AI soạn. File chỉ thành chính thức khi Đạt và Pai mỗi người ghi một dòng chấp nhận (mục 6).
**Chi tiết kỹ thuật** (dành cho executor và PREREG-G): `evidence\REDTEAM_2026-11-01\plans\08_PLAN_v4.2_REVISION_POST_STEP3_PC8-PC17_2026-12-05.md`

---

## 1. Luận văn trong 3 câu

1. Khi AI kiểm tra lại một workpaper tài chính, nó có thể **sửa được lỗi** nhưng cũng có thể **làm hỏng phần đang đúng**. Luận văn đo cả hai.
2. Phép đo làm hai lớp. **Study 1** đo trên bộ FAB, chấm bằng judge kèm người xác nhận. **Study 2/2b** đo trên các binder do nhóm tự sinh, có **đáp án chính xác** nên không cần judge.
3. Câu hỏi chính: **cho reviewer xem bản nháp thì có lợi hay có hại?** Và phương pháp EIR của nhóm có tốt hơn cách review thông thường không?

---

## 2. Lộ trình theo Step (đang ở đâu)

| Step | Nội dung | Điều kiện qua bước | Trạng thái (cập nhật 07/12) |
|---|---|---|---|
| **1** | Hồ sơ D1, công bố vai trò AI, họp giảng viên | Giảng viên chấp nhận phạm vi tối thiểu | ✅ Xong (vẫn còn lưu tin nhắn giảng viên ngày 22/11) |
| **2** | T0 trên FAB: chấm tay G1/G2, báo cáo T0 | G1 PASS, G2 GO | ✅ Xong. 38b đã lock và đối soát xong 07/12 (24/24 item); còn Part C (chấm điểm, ruling T0-R40) |
| **3** | Spike: generator giữ đáp án, checker, pilot preparer, C2 kiểm tra người giải được | Gate R4 | 🟡 **Kỹ thuật xong 07/12, chờ gate R4** (xem 2.1) |
| **3.5** | Viết **PREREG-G** theo bản sửa 05/12, freeze trước khi có dữ liệu | Gate R5 (mới) | ⏳ **TIẾP THEO**, bắt đầu sau R4 (xem 2.4) |
| **G** | **Gate Study 2, ngày 15/12** | Đủ 4 điều kiện (mục 2.2) | ⏳ |
| **4** | RQ4-VN: freeze bộ câu hỏi, rồi chạy | Khóa đáp án đã kiểm tra | ⏳ Freeze câu hỏi 12/12 |
| **5** | Chạy Study 2 + 2b (+ 2W thăm dò), auditor panel | Phân tích xong khoảng 20/01 | ⏳ Nếu gate GO |
| **6** | Study 3, model riêng (có điều kiện) | Gate Study 3 | ⏳ Chờ giảng viên quyết |
| **7** | Viết luận văn tiếng Anh 90–110 trang, rerun có người chứng kiến, bảo vệ | Chốt phạm vi 15/02 | ⏳ Bảo vệ tháng 5 (cần xác nhận) |

### 2.1 Step 3 còn những việc gì

| Việc | Trạng thái |
|---|---|
| Part D: test checker trên held-out | ✅ Xong (R1 PASS) |
| Pilot preparer (200 lượt gọi, $0,09) | ✅ Đã chạy, đã commit local 07/12, Claude kiểm tra lại khớp. Dữ liệu thô đã zip trong `_handoff/` (còn chép ra ngoài máy) |
| C2: Đạt và Pai chấm 150 mục | ✅ **PASS 07/12**: 30/30 cả 5 nhóm (D-42 đã ghi, đủ 2 lời xác nhận) |
| Q11: rebuild 2 lần, full test suite, manifest | ✅ Xong 07/12: 1.183 hash khớp; 320 + 180 test pass; manifest 536 file |
| Báo cáo Step 3 run 2 | ✅ `SPIKE_P_GEN_1_REPORT.md` (phần số liệu). Phần chữ báo cáo Step 3: Đạt và Pai tự viết |
| Gửi Pai zip C2 + Part D, backup Part D | ⏳ Chưa tick trong checklist |
| **Gate R4** → đóng Step 3 | 🟡 Đã gửi yêu cầu 07/12. Cần: Claude phiên mới review + Codex kiểm tra chéo (prompt 43) |

### 2.1b Commit (07/12)

- `d4-spike`, nhánh `spike/p-gen-1-r2`: `1e893dd` (bằng chứng đóng Step 3) và `3bb02aa` (ghi hash vào yêu cầu R4). **Chưa push.**
- Repo này (`main`): ruling T0-R40, prompt 43, file roadmap, bản sửa 08. **Chưa push.**
- Cố ý **không** commit:
  - các CSV trong `c2_lock/`, vì đáp án đã đối soát trùng hết với key niêm phong (giữ local, có zip và hash);
  - `Submit/`;
  - `HOURS_LOG.md` (Đạt tự commit giờ của mình).

### 2.2 Bốn điều kiện của gate 15/12 (thiếu một là Study 2 không chạy)

| # | Điều kiện | Tình hình |
|---|---|---|
| G-a | Spike hợp lệ, C2 đạt | C2 ✅ PASS; chờ R4 |
| G-b | Dự báo ≥ 40 **binder** có target dùng được | Khoảng 117 nếu dùng 180 binder ứng viên (bản sửa) |
| G-c | Chi phí nằm trong đợt $8 đầu | ✅ Pilot rất rẻ |
| G-d | Mỗi người ≥ 11 giờ/tuần, **≥ 25 trang tự viết** có lịch sử phiên bản, RQ4 đúng hạn | ❗ **Rủi ro cao nhất.** HOURS_LOG gần như trống. Bản midterm do AI soạn nên không tính |

> Nếu bảo vệ **tháng 3** thì gate là 01/12, tức đã qua. Cần chốt ngày bảo vệ với giảng viên ngay.

### 2.4 Step 3.5: các bước còn lại (cập nhật 07/12)

**Mục tiêu:** PREREG-G được freeze (gate R5) **trước** khi sinh bất kỳ seed TEST nào của Study 2 và trước mọi lượt gọi reviewer trên DEV. Hạn chót là trước gate 15/12.

**A. Đóng nốt Step 3 (bắt buộc trước R5)**

| # | Việc | Ai | Ghi chú |
|---|---|---|---|
| A1 | Push 2 commit `d4-spike` và commit `main` khi muốn | Đạt | Hiện mới commit local |
| A2 | Chép 3 zip trong `d4-spike\_handoff\` ra ngoài máy: Part D, pilot raw, C2 lock. Gửi Pai zip Part D | Đạt | Hash nằm trong `GATES.md` |
| A3 | Đọc lại key usage OpenRouter (`/api/v1/key`, $0) để đóng dòng "NOT VERIFIED" trong `PILOT_RESULT.md` | Đạt | 08 §7.1c |
| A4 | Ghi giao thức đo thời gian sinh binder (v4.1 A6, D-09). Đo trong lúc sinh TEST | Đạt hoặc Pai | 08 §7.1d |
| A5 | Lưu tin nhắn ngày 22/11 của giảng viên | Đạt | E-3 bước 6 |
| A6 | Review R4 trong một **phiên Claude mới**, rồi Codex chạy **prompt 43**, rồi viết dòng `GATE R4 PASSED` | Claude (phiên mới), Codex | Không tự review trong phiên đã tạo bằng chứng |
| A7 | Viết phần chữ báo cáo Step 3, chia phần cho mỗi người | Đạt, Pai | Tính trang và giờ làm (G-d) |

**B. Chấp nhận bản sửa 05/12**

| # | Việc | Ai |
|---|---|---|
| B1 | Mỗi người ghi **một dòng có ngày** ở mục 6 bên dưới: đồng ý hoặc sửa gì. Bản 08 chỉ có hiệu lực khi đủ 2 dòng | Đạt, Pai |
| B2 | Ghi nhận PC-10: luật được viết ngày 05/12 (trước khi lock C2 ngày 07/12) nhưng commit sau. Cả 5 nhóm đều đạt 30/30, nên luật này nhận đủ 5 nhóm và không có lựa chọn nào phụ thuộc vào nó. Ghi một dòng trong PREREG-G | Claude soạn, hai bạn duyệt |
| B3 | Chốt ngày bảo vệ với giảng viên. Nếu bảo vệ tháng 3 thì gate là 01/12, tức đã qua | Đạt |

**C. Viết PREREG-G (Study 2, 2b, 2W)**

1. Claude soạn bản nháp từ v4.2, PC-1 đến PC-17 (file 08), CR-06 và E-3. Bản nháp gồm:
   - pool TEST 180 binder ứng viên (90 mỗi industry), lấy mọi binder đủ điều kiện;
   - G-b tính trên **binder** (PC-8), chỉ trên các nhóm C2 đã nhận (PC-10, cả 5 nhóm);
   - chỉ số chính H, B, π*; luật "chưa kết luận" khi CI chứa 0; MDE tính lại theo N thực tế (PC-9);
   - target đúng ghép cùng family với target sai; phân loại lỗi tự nhiên (PC-11);
   - danh sách tối đa 3 reviewer ứng viên, chọn theo headroom, reviewer khác preparer, khai báo trước chế độ "khó hơn" (PC-12);
   - prompt parity giữa bản ẩn và bản hiện nháp, có hash; điều kiện nháp rỗng (PC-13);
   - hai mốc prevalence: (a) tỷ lệ lỗi preparer trên pool TEST, (b) 12,4% từ T0 (PC-14);
   - Study 2W, thăm dò, ≤ $8 (PC-15); preparer C, tùy chọn, ≤ $3 (PC-16);
   - claim contract và trích dẫn 2604.01029, 2602.04288, 2602.02416 (PC-17);
   - EIR arm dùng checker v2.1 nếu được hỗ trợ; claim ARITHMETIC tính là COMPUTED;
   - trần chi phí $40, đợt đầu $8; thứ tự cắt: preparer C → dòng model mạnh → 2W → Study 3 → diagnostics.
2. Đạt và Pai đọc, sửa, và mỗi người viết một phần (để được tính trang).
3. Claude review, sau đó Codex kiểm tra chéo.
4. Freeze: commit, ghi SHA-256 vào `GATES.md`, rồi viết dòng `GATE R5 PASSED`. **Từ lúc này mới được sinh seed TEST.**

**D. Song song (không chặn R5)**

| # | Việc | Hạn |
|---|---|---|
| D1 | 38b Part C: gõ `PART C` cho Codex, kèm `docs/rulings/T0_R40_…md`. Claude review `REPORT_38B`. Sau đó chạy Part D (phiên Codex mới). Hai bạn viết 2 lời xác nhận ở T0-R40 §6 | Sớm, trước khi trích dẫn 38b |
| D2 | RQ4-VN: freeze bộ câu hỏi | 12/12 |
| D3 | G-d: mỗi người ≥ 11 giờ/tuần trong `HOURS_LOG.md`, ≥ 25 trang tự viết có lịch sử phiên bản | Liên tục, kiểm tại gate 15/12 |
| D4 | Codex kiểm tra chéo bản sửa roadmap (prompt 43, phần B) | Cùng lúc với A6 |

**E. Gate 15/12:** G-a (spike hợp lệ, C2 PASS, R4 PASSED), G-b (≥ 40 binder đủ điều kiện), G-c (đợt $8), G-d. Đủ 4 điều kiện thì GO và bắt đầu sinh pool TEST.

### 2.3 Lịch đề xuất

| Ngày | Việc |
|---|---|
| Đến ~08/12 | Xong C2 (nộp, lock, đối soát, chấm điểm). Commit pilot. Q11 |
| ~09–10/12 | R4 đóng Step 3. 38b nộp nhãn (hạn 10/12) |
| ~10–13/12 | Viết và freeze PREREG-G (R5). Freeze câu hỏi RQ4 (12/12) |
| **15/12** | **Gate Study 2: GO hoặc NO-GO** |
| 16/12–20/01 | Chạy và phân tích Study 2 + 2b (+ 2W). Chạy RQ4 |
| 15/02 | Chốt phạm vi |
| Tháng 5 | Bảo vệ |

---

## 3. Bản sửa 05/12 cải tiến gì so với v4.2 cũ

| # | Cải tiến | Bản cũ | Bản mới | Lấp khoảng trống nào | Giá trị |
|---|---|---|---|---|---|
| 1 | **Đếm đúng đơn vị** | Pilot đếm số ô lỗi (ra 87,5) | Đếm **binder** có lỗi (pilot: manufacturing 9/10, staffing 4/10) | Gate quyết theo con số đúng | Tránh qua gate bằng một con số sai đơn vị |
| 2 | **Tăng cỡ mẫu** | 60 binder TEST (tối đa 120 ứng viên) | 180 ứng viên, lấy **mọi binder đủ điều kiện** (ước tính ~117) | "Chỉ khoảng 60 đơn vị độc lập" | Phát hiện hiệu ứng 5 điểm %: từ 50% lên 82%. Tốn thêm khoảng $2–4 |
| 3 | **Không kết luận vội** | Không có luật cho kết quả null | Ghi trước MDE. CI chứa 0 thì viết "chưa kết luận", không viết "không hại" | Chống phát biểu quá mức | Hội đồng khó bắt lỗi thống kê |
| 4 | **Chọn reviewer có headroom** | PC-5 chỉ có band 50–90% | Chọn ứng viên theo band từ trước, khai báo trước chế độ "khó hơn", reviewer ≠ preparer, thêm dòng tham chiếu model mạnh | Rủi ro Study 2 chạm trần (model flash đã đúng 96%) | Giữ được đóng góp mạnh nhất |
| 5 | **Ghép target cùng family** | Target đúng lấy ngẫu nhiên mọi family | Target đúng cùng family với target sai | Lỗi chỉ có ở AGGREGATE/ARITHMETIC, không có COPY | π* (tỷ lệ hòa vốn) diễn giải được |
| 6 | **Phân loại lỗi tự nhiên** | Chỉ ghi chung chung | Tự động phân loại cơ chế lỗi (sai record, sai kỳ, cộng thiếu, tính sai) | "Dữ liệu tổng hợp" (khoanh vùng được, không xóa được) | Có thêm một kết quả mô tả, $0 |
| 7 | **Đối chứng nháp rỗng** | Không có | Thêm điều kiện "không có nháp" để tách framing khỏi nội dung | So sánh trực tiếp với bài CMU 2026 | Trả lời được câu "hiệu ứng do nội dung hay do cách hỏi?" |
| 8 | **C2 quyết nhóm nào vào Study 2** | Để dành tới R4 mới quyết | Chốt luật **trước** khi lock C2 | Tránh quyết định sau khi đã thấy kết quả | Tính trung thực của quy trình |
| 9 | **Chốt mốc prevalence** | Chỉ nêu tên | (a) tỷ lệ lỗi preparer trên pool TEST, (b) 12,4% từ T0 | Đọc kết quả theo bối cảnh thực | Tính được U(π) cho EIR |
| 10 | **Study 2W: cấp workpaper** (thăm dò) | Chỉ ở cấp từng ô | Review cả 6 ô của một binder trong một lượt, so với review từng ô | "Chỉ ở cấp ô, chưa ở cấp workpaper" | Kiểm tra kết quả cấp ô có còn đúng khi xem cả workpaper. ≤ $8 |
| 11 | **Preparer C** (tùy chọn) | 2 preparer, lỗi chủ yếu từ một model 8B | Thêm preparer thuộc họ model khác | "Lỗi chỉ từ một model" | Lỗi đa dạng hơn, đồng thời là preparer "chưa thấy" cho Study 3 |
| 12 | **Định vị lại đóng góp** | Chưa trích dẫn 2 bài 2026 rất gần | Thêm 2604.01029, Contextual Drag, 2602.02416. Claim hẹp và chính xác | Gap rõ hơn | Hội đồng không bắt được lỗi "bài này đã có người làm" |

**Những gì không thể lấp, chỉ khoanh vùng được:**
- dữ liệu vẫn là tổng hợp;
- 2W mới ở mức 6 ô, chưa phải cả hồ sơ kiểm toán;
- nếu không reviewer nào có headroom thì báo cáo "chạm trần" như một kết quả.

**Không đổi:** T0, Study 1, 38b, CR-06, luật C2, Part D, preparer A/B, chỉ số chính H, trần $40.

**Chi phí cả gói:** khoảng $5–25, trần $40. Nếu thiếu thời gian hoặc tiền thì cắt theo thứ tự: preparer C → dòng model mạnh → 2W → Study 3 → diagnostics.

---

## 4. Đóng góp của luận văn nếu chạy đủ

| Đóng góp | Từ đâu | Độ mạnh |
|---|---|---|
| Đo fix/break trên FAB, có người xác nhận | Study 1 | Nền tảng (đã có kết quả) |
| Môi trường có đáp án chính xác, không cần judge | Step 3 | Mạnh |
| Thí nghiệm nhân quả đối xứng: xem nháp hại bao nhiêu (H), lợi bao nhiêu (B), hòa vốn ở đâu (π*) | Study 2 | **Mạnh nhất** |
| Kiểm tra EIR không cần judge | Study 2b | Mạnh |
| Kết quả có còn đúng ở cấp workpaper không | Study 2W | Thăm dò |
| Checker trích dẫn có kiểu | K4-D (Part D) | Hỗ trợ |
| Bộ dữ liệu quy định kế toán VN 2026 | RQ4-VN | Hỗ trợ |

---

## 5. Nộp file chấm ở đâu (Đạt và Pai)

### 5.1 C2 (150 mục, thuộc Step 3)

| | **Đạt (SV1)** | **Pai (SV2)** |
|---|---|---|
| Chấm bằng | `GRADER.html` trong zip `C2_PACKET_2026-11-22.zip`, nhập mã **SV1** | Cùng zip đó, nhập mã **SV2** |
| File tải về | `LABELS_C2_SV1.csv` (thường vào Downloads) | `LABELS_C2_SV2.csv` |
| Nộp | Trong `D:\GRADUATION_THESIS\d4-spike`, chạy:<br>`python -m d4s2.c2_audit handin --labeler SV1 <đường-dẫn>\LABELS_C2_SV1.csv` | **Không tự nộp.** Chờ thấy dòng `C2 SV1 hand-in: …` trên GitHub (file `build/spike/GATES.md`), rồi mới **gửi file cho Đạt** |
| Sau đó | Thêm một dòng **chỉ có hash** vào `build/spike/GATES.md`: `C2 SV1 hand-in: label sha256 <…>, receipt sha256 <…>, <giờ UTC>`. Commit và push | — |
| Bước Đạt làm tiếp | Nhận file của Pai, **không mở**, chạy `handin --labeler SV2 <file>`, rồi `lock --label-sv1 <file SV1> --label-sv2 <file SV2> --out-dir <thư mục>`. Gửi lock receipt cho Claude kiểm tra | — |
| Rồi | Hai người đối soát những mục bất đồng (Pai nói trước), sau đó chạy `score` để ra `C2_REPORT.md` | Như bên trái |

Môi trường chạy lệnh: `_upstream\fab\.venv\Scripts\python.exe`, đặt `PYTHONUTF8=1` và `PYTHONPATH=src`.

Quy tắc: mỗi người chấm một mình, không dùng AI, không bàn trước khi lock, không nộp file chấm dở.

### 5.2 38b (xác nhận break, thuộc Study 1, hạn 10/12)

| | **Đạt (SV1)** | **Pai (SV2)** |
|---|---|---|
| Chấm bằng | `GRADER.html` trong `SV1_38B.zip` (bản mới, đã bỏ timer) | `GRADER.html` trong `PAI_38B.zip` |
| File tải về | `LABELS_B38_SV1.csv` | `LABELS_B38_SV2.csv` |
| Nộp vào | `Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\HUMAN\IN\` | Gửi file cho Đạt để Đạt đặt vào cùng thư mục `HUMAN\IN\` |
| Cách dễ nhất | Để file trong **Downloads**, chạy `deliverables\team\grading_tool\SUBMIT_LABELS.bat`. Script kiểm tra file rồi tự chép vào `HUMAN\IN` | Như bên trái, sau khi Đạt nhận file |
| Lưu ý | Nếu script báo **WAIT** (plan 38b chưa freeze): giữ nguyên file, chưa nộp | — |
| Sau đó | Script chỉ lệnh `b38_reconcile.py lock`. Hai người điền `HUMAN\RECONCILE_38B\WORKSHEET_B38.csv`, rồi chạy `finalize` | Cùng đối soát |

Quy tắc: chấm Version A và Version B riêng; mỗi người một mình; không bàn trước khi lock.

---

## 6. Chấp nhận bản kế hoạch này

| Người | Đồng ý / Sửa gì | Ngày |
|---|---|---|
| Đạt | | |
| Pai | | |
| Giảng viên (tùy chọn: Study 3, ngày bảo vệ) | | |
