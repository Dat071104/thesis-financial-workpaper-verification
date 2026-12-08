# KẾ HOẠCH & LỘ TRÌNH CHÍNH THỨC — Luận văn "Fix or Break?"

**Phiên bản:** Plan v4.2, bản sửa ngày 05/12/2026 (sau Step 3). Sửa lại 07/12 theo kết quả Codex kiểm tra chéo (prompt 43, phần B); danh sách thay đổi ở file 08 §10. **Cập nhật 08/12: Đạt chọn Gói 3 cho PREREG-G (bản r2.1); lý do ở mục 2.5, việc còn lại sau Step 3 ở mục 2.6. Cập nhật 08/12 tối: bản r2.2 (Codex review r2.1, khóa T3 cho Study 3); thay đổi so với bản gửi Pai tối 07/12 ở mục 2.5b, tác động tới các bước sau ở mục 2.5c**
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
| **3** | Spike: generator giữ đáp án, checker, pilot preparer, C2 kiểm tra người giải được | Gate R4 | ✅ **ĐÃ ĐÓNG 07/12**: R4 PASSED, đã push cả 2 repo (xem 2.1) |
| **3.5** | Viết **PREREG-G** theo bản sửa 05/12, freeze trước khi có dữ liệu | Gate R5 (mới) | 🟡 **ĐANG LÀM**: bản nháp 07/12; r2.1 ngày 08/12, Đạt chọn **Gói 3**; r2.2 ngày 08/12, khóa T3 và sửa theo Codex. Chờ Pai xác nhận (xem 2.4, 2.5) |
| **G** | **Gate Study 2, ngày 15/12** | Đủ 4 điều kiện (mục 2.2) | ⏳ |
| **4** | RQ4-VN: freeze bộ câu hỏi, rồi chạy | Khóa đáp án đã kiểm tra | ⏳ Freeze câu hỏi 12/12 |
| **5** | Chạy Study 2 + 2b (+ 2W thăm dò), auditor panel | Phân tích xong khoảng 20/01 | ⏳ Nếu gate GO |
| **6** | Study 3, model riêng (có điều kiện) | Gate Study 3 | ⏳ Chờ giảng viên quyết |
| **7** | Viết luận văn tiếng Anh 90–110 trang, rerun có người chứng kiến, bảo vệ | Chốt phạm vi 15/02 | ⏳ Bảo vệ tháng 5 (cần xác nhận) |

### 2.1 Step 3 còn những việc gì

| Việc | Trạng thái |
|---|---|
| Part D: test checker trên held-out | ✅ Xong (R1 PASS) |
| Pilot preparer (200 lượt gọi, $0,09) | ✅ Đã chạy, đã commit và push 07/12, Claude kiểm tra lại khớp. Zip dữ liệu thô đã chép lên Google Drive riêng 07/12 |
| C2: Đạt và Pai chấm 150 mục | ✅ **PASS 07/12**: 30/30 cả 5 nhóm (D-42 đã ghi, đủ 2 lời xác nhận) |
| Q11: rebuild 2 lần, full test suite, manifest | ✅ Xong 07/12: 1.183 hash khớp; 320 + 180 test pass; manifest 536 file |
| Báo cáo Step 3 run 2 | ✅ `SPIKE_P_GEN_1_REPORT.md` (phần số liệu). Phần chữ báo cáo Step 3: Đạt và Pai tự viết |
| Backup 3 zip ra ngoài máy; gửi Pai zip Part D | 🟡 Backup ✅ 07/12 (thư mục Drive riêng tư `THESIS_STEP3_HANDOFF_BACKUP_2026-12-07`; zip Part D chia 2 phần, cách ghép ở `GATES.md`). **Gửi Pai: Đạt** |
| **Gate R4** → đóng Step 3 | ✅ **PASSED 07/12** (Codex prompt 43, rồi Claude phiên mới review). Đã push 07/12 → **Step 3 đóng** |

### 2.1b Commit (07/12)

- `d4-spike`, nhánh `spike/p-gen-1-r2`: `1e893dd` (bằng chứng), `3bb02aa`, `12a3429` (sửa theo Codex), `28ba912` (R4 PASSED), `b325a23`. **Đã push 07/12.**
- Repo này (`main`): ruling T0-R40, prompt 43–44, roadmap, bản sửa 08, report Codex, HANDOFF. **Đã push 07/12** (`0f0ce37`).
- Cố ý **không** commit:
  - các CSV trong `c2_lock/`, vì đáp án đã đối soát trùng hết với key niêm phong (giữ local, có zip và hash);
  - `Submit/`;
  - `HOURS_LOG.md` (Đạt tự commit giờ của mình).

### 2.2 Bốn điều kiện của gate 15/12 (thiếu một là Study 2 không chạy)

| # | Điều kiện | Tình hình |
|---|---|---|
| G-a | Spike hợp lệ, audit C2 đã xong và chấm điểm | ✅ C2 30/30 cả 5 nhóm; R4 PASSED 07/12. (Nếu một nhóm trượt, nhóm đó chỉ bị loại khỏi pool theo PC-10, không chặn cả Study 2) |
| G-b | Dự báo ≥ 40 **binder** đủ điều kiện: có ≥ 1 nháp sai **và** ≥ 1 nháp đúng, trong các nhóm C2 đã nhận | Khoảng 117 (dải 69–150) với 180 ứng viên; TEST lấy tối đa 150 |
| G-c | Đợt T1 (chuẩn bị nháp, kiểm headroom DEV, Study 2 ẩn/hiện) nằm trong $8 | ⏳ **Kiểm tại gate** theo giá preflight của reviewer đã chọn. Pilot mới cho thấy phần preparer rẻ ($0,09), chưa đủ để kết luận |
| G-d | Mỗi người ≥ 11 giờ/tuần, **≥ 25 trang tự viết** có lịch sử phiên bản, **RQ4 và Study 1 đúng hạn** | Giờ: ✅ đang đạt (5 tuần đã xong: Đạt trung bình 17,4 giờ/tuần, Pai 17,1). ❗ **Rủi ro cao nhất bây giờ là 25 trang.** Lập kế hoạch theo cách hiểu an toàn **mỗi người 25 trang**, chờ giảng viên xác nhận (v4.1 gốc không ghi "mỗi người"). Bản midterm do AI soạn nên không tính |

> Nếu bảo vệ **tháng 3** thì gate là 01/12, tức đã qua. Cần chốt ngày bảo vệ với giảng viên ngay.

**Vì sao phải tự viết, không để AI viết rồi duyệt?**
1. **Luật của gate.** G-d tính chữ do sinh viên tự viết, có lịch sử phiên bản. Chữ AI soạn không tính, nên bản midterm đã không được tính. Hụt thì Study 2 không chạy.
2. **Trung thực học thuật.** Luận văn được chấm là bài của hai bạn, và hồ sơ Step 1 đã công bố vai trò của AI. Nộp chữ AI như chữ của mình trái với bản công bố đó. Lịch sử commit cũng cho thấy ai viết.
3. **Bảo vệ.** Hội đồng hỏi bất kỳ đoạn nào. Điểm phụ thuộc vào việc hai bạn giải thích được mọi quyết định, và tự viết là cách học để giải thích được.
4. **Duyệt không bắt được hết lỗi.** Ví dụ ngay hôm nay: AI viết "chỉ Gói 3 mới giữ được Study 3", một câu nghe hợp lý nhưng sai, và phải nhờ Codex soát mới thấy. Người tự viết từ nguồn sẽ tự gặp chỗ đó.
5. **AI vẫn giúp được:** dàn ý, số liệu, nguồn, giải thích khái niệm, góp ý và soát lỗi trên bản hai bạn đã viết. Câu chữ là của hai bạn.

### 2.4 Step 3.5: các bước còn lại (cập nhật 07/12)

**Mục tiêu:** PREREG-G được freeze (gate R5) **trước** khi sinh bất kỳ seed TEST nào của Study 2 và trước mọi lượt gọi reviewer trên DEV. Hạn chót là trước gate 15/12.

**A. Đóng nốt Step 3 (bắt buộc trước R5)**

| # | Việc | Ai | Ghi chú |
|---|---|---|---|
| A1 | Push cả 2 repo | Claude (Đạt nhờ) | ✅ 07/12: `b325a23`, `0f0ce37` |
| A2 | Chép 3 zip trong `d4-spike\_handoff\` ra ngoài máy: Part D, pilot raw, C2 lock. Gửi Pai zip Part D | Claude / Đạt | Chép: ✅ 07/12 lên Drive riêng tư. **Còn: Đạt gửi Pai zip Part D**, và tải về một lần để kiểm sha256 |
| A3 | Đọc lại key usage OpenRouter (`/api/v1/key`, $0) để đóng dòng "NOT VERIFIED" trong `PILOT_RESULT.md` | Đạt | ✅ 07/12: trang Activity cho thấy key `d4 spike` tiêu $0,094, khớp ledger ($0,09422). Chênh lệch ngày 25/11 là do bộ đếm cập nhật chậm |
| A4 | Ghi giao thức đo thời gian sinh binder (v4.1 A6, D-09). Đo trong lúc sinh TEST | Claude soạn, Đạt/Pai duyệt | 08 §7.1d. Bản nháp: PREREG-G §11 |
| A5 | Lưu xác nhận ngày 22/11 của giảng viên | Đạt | ✅ 07/12: giảng viên xác nhận **miệng** (một thành viên nhóm lên hỏi trực tiếp), không có tin nhắn hay ảnh. Đã ghi thành ghi chú cuộc trao đổi ở `DECISIONS_IN_FORCE.md` E-3 bước 6 (bước này cho phép) |
| A6 | Review R4 trong một **phiên Claude mới**, rồi Codex chạy **prompt 43**, rồi viết dòng `GATE R4 PASSED` | Claude (phiên mới), Codex | ✅ PASSED 07/12 |
| A7 | Viết phần chữ báo cáo Step 3, chia phần cho mỗi người | Đạt, Pai | Tính trang và giờ làm (G-d). Dàn ý và số liệu: `deliverables/team/STEP3_REPORT_OUTLINE_FOR_DAT_PAI_2026-12-07.md` |

**B. Chấp nhận bản sửa 05/12**

| # | Việc | Ai |
|---|---|---|
| B1 | Mỗi người ghi **một dòng có ngày** ở mục 6 bên dưới: đồng ý hoặc sửa gì. Bản 08 chỉ có hiệu lực khi đủ 2 dòng | Đạt, Pai |
| B2 | Ghi nhận PC-10: luật được viết ngày 05/12 (trước khi lock C2 ngày 07/12) nhưng commit sau. Cả 5 nhóm đều đạt 30/30, nên luật này nhận đủ 5 nhóm và không có lựa chọn nào phụ thuộc vào nó. Ghi một dòng trong PREREG-G | Claude soạn, hai bạn duyệt |
| B3 | Chốt ngày bảo vệ với giảng viên. Nếu bảo vệ tháng 3 thì gate là 01/12, tức đã qua | Đạt |

**C. Viết PREREG-G (Study 2, 2b, 2W)**

1. ✅ 07/12: Claude đã soạn **bản nháp r1**: `docs/plan/40_PREREG_G_STUDY2_2B_2W_DRAFT_2026-12-07.md`, từ v4.2, PC-1 đến PC-17 (file 08), CR-06 và E-3. Bản nháp gồm:
   - pool TEST 180 binder ứng viên (90 mỗi industry), lấy mọi binder đủ điều kiện, **tối đa 150** (theo thứ tự hash);
   - G-b tính trên **binder** (PC-8), chỉ trên các nhóm C2 đã nhận (PC-10, cả 5 nhóm);
   - chỉ số chính H, B, π*; MDE tính lại theo N thực tế (PC-9); luật diễn đạt đủ 3 trường hợp: CI không chứa 0 → có hiệu ứng; CI chứa 0 và nằm trọn trong ±5 điểm → "không có hiệu ứng đáng kể"; CI chứa 0 nhưng vượt ±5 điểm → "chưa kết luận", không bao giờ viết "không hại";
   - target đúng ghép cùng family với target sai (nếu không có thì lấy family khác và ghi lại; π* chỉ tính trên binder ghép được); phân loại lỗi tự nhiên (PC-11);
   - danh sách tối đa 3 reviewer ứng viên, chọn theo headroom, reviewer khác preparer, khai báo trước chế độ "khó hơn" (PC-12);
   - prompt parity giữa bản ẩn và bản hiện nháp, có hash; điều kiện nháp rỗng (PC-13);
   - hai mốc prevalence: (a) tỷ lệ lỗi preparer trên pool TEST, (b) 12,4% từ T0 (PC-14);
   - Study 2W, thăm dò, ≤ $8 (PC-15); preparer C, tùy chọn, ≤ $3 (PC-16);
   - claim contract và trích dẫn 2604.01029, 2602.04288, 2602.02416 (PC-17);
   - EIR arm dùng checker v2.1 nếu được hỗ trợ; claim ARITHMETIC tính là COMPUTED;
   - trần chi phí $40 (dừng chi mới ở $32), đợt đầu $8; thứ tự cắt đầy đủ ở mục 3.
   - ✅ 07/12 tối: **bản r2**, sau advisory review và kiểm tra của Claude ($0). Bảng xử lý từng ý nằm ở `evidence/ADVISORY_REVIEW_2026-12-07/DISPOSITION.md`. Những thay đổi chính:
     - power ghi dưới dạng dải theo giả định;
     - đo tỷ lệ reviewer chép giá trị sai của nháp;
     - thêm Liu et al. (2612.04452) vào related work: claim vẫn đứng;
     - đề xuất R+;
     - frontier row được ưu tiên hơn;
     - đề xuất option B cho §4.2;
     - thêm U1–U4.
   - ✅ 08/12: **bản r2.1**. Đạt chọn **Gói 3** (đủ: lõi + R+ + frontier row + preparer C + Study 2W). Thêm lựa chọn 9 (đặt tên preparer C) và lựa chọn 10 (frontier model). Thêm một dòng dự phòng ở §13.2: dù phần chạy preparer C trong Study 2 bị cắt, Study 3 vẫn dùng đúng model đó cho T3. Không đổi tham số †, trần tiền, mức dừng hay thứ tự cắt. Lý do ở mục 2.5.
   - ✅ 08/12 tối: **bản r2.2**. Codex review r2.1; Claude kiểm từng ý với file. Vẫn Gói 3, cùng trần và mức dừng. **Khóa T3**: C phải cùng hạng với A/B và khác hãng mọi ứng viên reviewer; vai trò T3 của C chỉ bị cắt khi cắt cả Study 3. Sửa câu chữ về chi phí và power. Hai mục [OPEN] mới (luật dữ liệu thưa §8.5, câu chữ §9.7). Chi tiết ở mục 2.5b.
2. **Đạt và Pai** đọc và sửa; Đạt viết §1, Pai viết §16 (để được tính trang); quyết **10 lựa chọn** ở bảng đầu file (§0). Quan trọng nhất:
   - §4.2: chọn 6 ô nào để preparer làm cho mỗi binder (đề xuất option B);
   - lựa chọn 8: có chạy R+ không;
   - lựa chọn 9: tên preparer C và khóa T3. **Phải chốt trước khi sinh seed TEST**, sau khi đã có danh sách ứng viên reviewer (lựa chọn 3). C phải khác hãng với **mọi** ứng viên, vì R1/R2 chỉ biết sau DEV;
   - hai mục [OPEN] mới của r2.2: luật dữ liệu thưa (§8.5) và câu chữ luật claim EIR (§9.7).
   - Trước khi freeze còn phải xây và test phần cài đặt trên DEV/mock (prompt, test parity, code rút target, code phân loại lỗi, parser 2b, bootstrap) rồi điền các mục **[FILL AT FREEZE]**. Không gọi reviewer thật.
3. Claude **phiên mới** review theo `docs/prompts/45_PROMPT_CLAUDE_R5_REVIEW_PREREG_G_2026-12-07.md`, sau đó Codex chạy `docs/prompts/46_PROMPT_CODEX_CROSSCHECK_PREREG_G_AND_PARTB_FIXES_2026-12-07.md` (kiểm luôn các bản sửa phần B ngày 07/12). Hai prompt đã có phụ lục r2 (07/12 tối). **Không mở thêm vòng review thiết kế nào khác**: chỉ mở lại thiết kế nếu 45/46 tìm ra lỗi ảnh hưởng trực tiếp tới tính đúng đắn khoa học.
4. Freeze: commit, ghi SHA-256 vào `GATES.md`, rồi viết dòng `GATE R5 PASSED`. **Từ lúc này mới được sinh seed TEST.**

**D. Song song (không chặn R5)**

| # | Việc | Hạn |
|---|---|---|
| D1 | 38b Part C: gõ `PART C` cho Codex, kèm `docs/rulings/T0_R40_…md`. Claude review `REPORT_38B`. Sau đó chạy Part D (phiên Codex mới). Hai bạn viết 2 lời xác nhận ở T0-R40 §6 | Sớm, trước khi trích dẫn 38b |
| D2 | RQ4-VN: freeze bộ câu hỏi | 12/12 |
| D3 | G-d: mỗi người ≥ 11 giờ/tuần trong `HOURS_LOG.md`, ≥ 25 trang tự viết có lịch sử phiên bản | Liên tục, kiểm tại gate 15/12 |
| D4 | Codex kiểm tra chéo bản sửa roadmap (prompt 43, phần B) | ✅ 07/12: PASS WITH ISSUES; Claude đã sửa 07/12 (file 08 §10). Codex kiểm lại cùng PREREG-G |

**E. Gate 15/12:** G-a (spike hợp lệ, C2 PASS, R4 PASSED), G-b (≥ 40 binder đủ điều kiện), G-c (đợt $8), G-d. Đủ 4 điều kiện thì GO và bắt đầu sinh pool TEST.

### 2.5 PREREG-G: vì sao Đạt chọn Gói 3 (08/12, cập nhật r2.2)

Các lựa chọn ở PREREG-G §0 gom lại thành 3 gói. Đạt chọn **Gói 3**; Pai xác nhận hoặc sửa trong buổi họp chung. Lựa chọn chỉ chính thức khi cả hai ghi vào file.

**So sánh 3 gói**

| | Gói 1: tối giản | Gói 2: lõi + R+ | **Gói 3: đầy đủ (Đạt chọn)** |
|---|---|---|---|
| Gồm | Lõi Study 2 + 2b, không R+, cắt mọi phần thêm | Gói 1 + R+ | Gói 2 + frontier row + preparer C + Study 2W |
| Ước tính mức trên ở N = 117 (mọi khâu chạm mức cao, +20% gọi lại; chưa biết giá reviewer) | ≈ $11 | ≈ $13,4 | ≈ $30,2. Ở N = 150 ≈ $33,4, vượt mức dừng $32, nên thứ tự cắt sẽ tỉa phần thêm |
| Trả lời được câu hỏi nào của hội đồng | Xem nháp có hại hay có lợi; EIR có hơn review thường không | Thêm: dặn reviewer tự tính lại trước thì có bằng EIR không? | Thêm: model mạnh thì sao? Preparer hãng khác thì sao? Cả workpaper 6 ô thì sao? |
| T3 của Study 3 (tiêu chí "gần bằng frontier") | Chỉ còn nếu đặt tên C (lựa chọn 9, $0). C và comparator chưa đo gì trước Study 3 | Như Gói 1 | **Khóa chắc**: C có tên, lỗi của C đã đo trong Study 2, comparator đã đo trên đúng bài này; vai trò T3 của C chỉ bị cắt khi cắt cả Study 3 |
| Rủi ro tiến độ | Thấp | Thấp | Trung bình, chủ yếu do 2W. 2W build sau gate 15/12 |

**Lý do chính: Gói 3 khóa chắc T3 cho Study 3**
1. Spike chốt nhãn **NARROW**, nên test T2 của Study 3 (template chưa thấy) bị bỏ (note 07 §5).
2. Tiêu chí "gần bằng frontier" phải đo trên test khó nhất còn lại: T2, không có thì T3. Không dùng T1 (note 07 §7).
3. T3 cần một preparer chưa thấy, chính là preparer C (file 08 PC-16 mục c). Không có T3 thì Study 3 chỉ còn nói được "tốt hơn model gốc".
4. **Mức tối thiểu** là đặt tên C trước khi sinh seed TEST ($0). Gói nào cũng làm được bước này. **Gói 3 làm chắc hơn ở 3 điểm:**
   - lượt chạy C trong Study 2 đo trước tỷ lệ và kiểu lỗi tự nhiên của C trên 180 binder. Study 3 biết C có đủ nháp sai không, và cần bao nhiêu binder cho T3, trước khi tốn GPU;
   - frontier row đo trước comparator (lựa chọn 10) trên đúng bài này, nên Study 3 biết sớm comparator có chạm trần không;
   - **khóa T3 (r2.2)**: vai trò T3 của C (nháp T3, cùng comparator chạy trên T3) chỉ bị cắt khi cắt cả Study 3. Ngân sách nằm trong Study 3; nháp của C rẻ, khoảng $0,5–1.
5. Lý do phụ: trả lời trước 3 câu phản biện (model mạnh, preparer khác hãng, cả workpaper).

**Mỗi phần thêm đem lại gì**

| Phần thêm | Số lần gọi | Trần | Trả lời câu hỏi | Công build |
|---|---:|---:|---|---|
| Frontier row (§13.1) | ≈ 160 | $3 | Hiệu ứng còn không khi reviewer là model mạnh? Đo trước comparator của Study 3 | Gần 0: dùng lại pipeline ẩn/hiện |
| Preparer C, lượt chạy trong Study 2 (§13.2) | 1.080 + ≤ 940 | $3 | Lỗi tự nhiên có phải chỉ của một model 8B? Hãng thứ ba có cũng không sai ô COPY? Đo trước lỗi của C cho T3 | Gần 0: dùng lại pipeline preparer |
| Study 2W (§10) | ≈ 470 + adjudication | $8 | Kết quả cấp ô có còn đúng khi review cả workpaper 6 ô? Hiệu ứng bối cảnh (chỉ ghép cặp ô có cùng nháp và cùng reviewer, khoảng một nửa số target) | Nhiều nhất: prompt, parser, scorer, mock test, gate riêng. **Build sau gate 15/12** |

**Rủi ro và cách chặn**

| Rủi ro | Cách chặn |
|---|---|
| Hết tiền | Mỗi phần có trần riêng; dừng chi mới ở $32; phần thêm chạy sau lõi và bị cắt trước. G-c tính T1 ở 150 binder theo **cặp reviewer đắt nhất có thể** được chọn |
| 2W làm trễ | Build 2W sau gate 15/12; 2W chạy sau cùng, có gate riêng. Không kịp thì 2W bị cắt |
| Bị chê "câu cá" | Mọi phần thêm đã đăng ký trước, gắn nhãn thăm dò, không có luật claim, không dùng để chọn gì |
| Mất T3 | Đặt tên C trong buổi họp, trước seed TEST; khóa T3 theo Study 3 trong thứ tự cắt |
| C quá mạnh, gần như không sai, nên T3 quá ít nháp sai | Luật mới: C phải cùng hạng với A/B (model nhỏ hoặc rẻ, không reasoning), xét từ thông tin công khai, trước khi thấy output nào của C |

**Gói 3 không làm được gì:** không tăng power cho H. Trong các lựa chọn, chỉ option B (thêm binder, N lớn hơn) có căn cứ để tăng power. Phần còn lại do độ nhiễu và độ giống nhau của reviewer quyết định. Nhắm 65–75% là để B đo được; temperature 0 là cấu hình chạy. Chưa có bằng chứng hai việc này tăng power.

**10 lựa chọn theo Gói 3** (chi tiết ở PREREG-G §0)

| # | Lựa chọn | Đề xuất |
|---|---|---|
| 1 | 6 ô mỗi binder | Option B, kèm 3 điều kiện |
| 2 | Repeat 10 × 2 × 2 | Giữ |
| 3 | Reviewer | ≤ 3 model cỡ trung, ≥ 2 hãng, nhắm khoảng 65–75% (để B đo được), chốt tên trước mọi lần gọi DEV |
| 4 | Ngưỡng hiệu ứng | ±5 điểm |
| 5 | Chính sách EIR | Giữ như bản nháp |
| 6 | Dòng exposure | Mỗi bạn tự viết |
| 7 | §1 và §16 | Đạt §1, Pai §16 |
| 8 | R+ | Có, nếu preflight ≤ $2 |
| 9 | Tên preparer C, khóa T3 | Chốt trong buổi họp, sau lựa chọn 3. Khác hãng DeepSeek, Mistral và **mọi** ứng viên reviewer; không phải Qwen (học sinh của Study 3), không phải preparer train hay teacher của Study 3; cùng hạng A/B, không reasoning; provider chính hãng; trong số model hợp lệ thì chọn theo giá và độ sẵn có. Chấp nhận khóa T3 |
| 10 | Frontier model | Trùng comparator của Study 3 (OD-S3-2) |

Thêm 2 mục [OPEN] ở r2.2 (hai bạn chốt cùng buổi họp): luật dữ liệu thưa ở §8.5 (dưới 10 binder có thay đổi thì dùng cận chính xác Clopper–Pearson) và câu chữ luật claim EIR ở §9.7 (khoảng của chênh lệch ghép cặp).

### 2.5b Thay đổi r2.2 so với bản gửi Pai tối 07/12

| Mục | Bản gửi Pai tối 07/12 | r2.2 (08/12) | Vì sao |
|---|---|---|---|
| Gói | Gói 3 | **Vẫn Gói 3**, cùng phần thêm, trần, mức dừng | — |
| Lý do chính | Preparer C giữ T3 | **Vẫn T3**, nói chính xác hơn: đặt tên C là mức tối thiểu; Gói 3 đo trước C và comparator, và khóa T3 | Bản cũ ngụ ý chỉ Gói 3 mới giữ được T3, mâu thuẫn với dòng dự phòng §13.2 |
| Vị trí của C trong thứ tự cắt | Cả C ở vị trí 3 (tên C giữ cho Study 3) | Chỉ lượt chạy C trong Study 2 ở vị trí 3. **Vai trò T3 của C đi cùng Study 3 (vị trí 7)** | T3 không thể mất vì một lần cắt sớm |
| Luật chọn C | Khác hãng DeepSeek, Mistral và "cả hai reviewer" | Khác hãng **mọi** ứng viên reviewer; không Qwen; không phải preparer train hay teacher của Study 3; **cùng hạng A/B** | Lúc họp chưa biết R1/R2; C phải đủ "yếu" để T3 có nháp sai |
| Chi phí | "Tối đa ≈ $30,2", "lõi không bao giờ rủi ro" | Ước tính ≈ $30,2 ở 117 binder, ≈ $33,4 ở 150; lõi được bảo vệ nhờ trần và thứ tự cắt | Giá reviewer chưa biết nên không gọi là "tối đa" |
| Power | Tăng nhờ option B, 65–75%, temperature 0 | Chỉ option B có căn cứ | Reviewer mạnh hơn mới có nhiều chỗ để bị hại; dải 65–75% là để B đo được |
| Đo nhiễu trên DEV (§6.7) | "Cận dưới" của độ nhiễu ẩn/hiện | Chỉ là độ ổn định của điều kiện ẩn | Nháp có thể làm reviewer ổn định hơn (chép theo), nên đó không phải cận dưới |
| Kết luận "không hại" khi dữ liệu thưa (§8.5) | Không có luật riêng | [OPEN] Dưới 10 binder có thay đổi thì dùng cận chính xác | Tránh viết "không hại" khi gần như không có bằng chứng |
| Luật claim EIR (§9.7) | "Khoảng tin cậy không chứa 0" | [OPEN] Khoảng của **U(E) − U(R)** ghép cặp | Tránh đọc nhầm thành hai khoảng riêng |
| Ghép cặp 2W (§10.5) | Mọi target | Chỉ ô cùng nháp, cùng reviewer; báo số cặp | 2W chọn một preparer cho cả binder |
| Build 2W | Ngay, song song | **Sau gate 15/12** | Dành thời gian viết 25 trang |
| HOURS_LOG | "Gần như trống" | Đạt 17,4, Pai 17,1 giờ/tuần | Số cũ đã lỗi thời |
| SHA Part D | Viết tắt | Đủ 64 ký tự (mục 2.6) | Để Pai kiểm đúng |

### 2.5c Tác động tới các bước sau

| Bước | Tác động của Gói 3 + r2.2 |
|---|---|
| Buổi họp 08–09/12 | 10 lựa chọn + 2 mục [OPEN]. Thứ tự: lựa chọn 3 (danh sách reviewer) → 9 (C) → 10 (frontier) |
| Codex build trước freeze (10–12/12) | Bớt việc: chỉ build bước rút 40 binder cho frontier và cấu hình C. Thêm 2 mock test: luật dữ liệu thưa (0/117, 0/40, 2/117) và bootstrap ghép cặp cho §9.7 |
| R5 (12–13/12) | Prompt 45 §6 và prompt 46 (phụ lục r2.2) kiểm từng sửa đổi của r2.2 |
| Gate 15/12 | G-c tính T1 ở 150 binder theo cặp reviewer đắt nhất có thể. G-d: giờ đang đạt; **25 trang là rủi ro chính** |
| Study 2/2b (16/12–20/01) | Thứ tự chạy giữ nguyên: T1 lõi → T2 (S, 2b, R+, frontier) → T3 (C, rồi 2W). Build 2W trong lúc lõi chạy |
| Study 3: đăng ký | Phải ghi: T3 dùng C; ngân sách T3 (nháp C, comparator trên T3); luật T3 chạy được bằng code (bootstrap ghép cặp cho cả hai biên, khoảng cắt biên thì "chưa kết luận"); cách chọn checkpoint trên VAL; mẫu số của *supported success* (OD-S3-3) |
| Study 3: chạy | Dùng tỷ lệ lỗi C đo được ở Study 2 để chọn cỡ T3. Có số liệu comparator sớm từ frontier row |
| Viết luận văn | Chương Study 3 có tiêu chí chính đo được trên T3; Discussion có thêm 3 điểm dữ liệu (model mạnh, preparer thứ ba, workpaper) |

### 2.6 Việc còn lại sau Step 3 (checklist, 08/12)

| # | Việc | Ai | Hạn | Chặn gì |
|---|---|---|---|---|
| 1 | Pai tải zip Part D (`PART_D_HELDOUT_R2_2026-11-25.zip`), kiểm SHA-256 `fcede2548611f7c200a94831d3d264f7235bcaf7d93e30617f77d9539e22e860`, báo kết quả. Đạt kiểm trước là Pai tải được đúng file | Pai | Sớm | Đóng hồ sơ R4 (không chặn R5) |
| 2 | Buổi họp chung: xác nhận Gói 3, chốt 10 lựa chọn và 2 mục [OPEN] của r2.2; tên ứng viên reviewer, rồi tên C (khóa T3), rồi tên frontier | Đạt, Pai | 08–09/12 | Mọi bước sau |
| 3 | Mỗi người một dòng exposure (PREREG §2); Đạt viết §1, Pai viết §16 | Đạt, Pai | 10/12 | R5 |
| 4 | Dòng chấp nhận bản sửa 05/12 (mục 6 file này) | Đạt, Pai | 10/12 | R5 |
| 5 | Claude điền các lựa chọn vào PREREG; viết prompt cho Codex build §17.2 trên DEV/mock (gồm power grid, script phân tích trên dữ liệu giả, dự báo option B, mock cho frontier và C, mock luật dữ liệu thưa và bootstrap ghép cặp). **2W build sau gate** | Claude, rồi Codex | 10–11/12 | R5 |
| 6 | Điền các mục [FILL AT FREEZE] (hash, giá preflight, seed bootstrap) | Codex, Claude kiểm | 11–12/12 | R5 |
| 7 | Review R5: Claude phiên mới (prompt 45), rồi Codex (prompt 46), rồi freeze | Claude, Codex, hai bạn duyệt | 12–13/12 | Seed TEST |
| 8 | Phần chữ báo cáo Step 3 | Đạt, Pai | Trước 15/12 | G-d |
| 9 | 38b Part C | Codex, Claude review, hai bạn xác nhận | Sớm | Trích dẫn 38b |
| 10 | Freeze bộ câu hỏi RQ4-VN | Pai dẫn | 12/12 | Step 4 |
| 11 | HOURS_LOG ≥ 11 giờ/tuần mỗi người (✅ đang đạt); **≥ 25 trang tự viết mỗi người** có lịch sử phiên bản (cách hiểu an toàn, chờ giảng viên xác nhận) | Đạt, Pai | Kiểm tại 15/12 | **G-d, rủi ro cao nhất** |
| 12 | Chốt ngày bảo vệ với giảng viên; hỏi giảng viên về Study 3 và cách hiểu "25 trang" (tổng hay mỗi người) | Đạt | Sớm | Lịch, Step 6, G-d |
| 13 | Gate 15/12: G-c tính T1 ở 150 binder theo giá preflight của cặp reviewer đắt nhất có thể được chọn | Đạt | 15/12 | Chạy Study 2 |

### 2.3 Lịch đề xuất

| Ngày | Việc |
|---|---|
| ✅ 07/12 | C2 xong, pilot commit, Q11, R4 PASSED, push → Step 3 đóng. 38b lock và đối soát xong |
| 08–10/12 | Buổi họp chung: Pai xác nhận Gói 3, chốt 10 lựa chọn ở PREREG-G §0 và 2 mục [OPEN] của r2.2. Hai bạn ghi dòng chấp nhận (mục 6), sửa bản nháp PREREG-G, mỗi người viết một phần. 38b Part C |
| ~10–13/12 | Claude phiên mới review PREREG-G, rồi Codex kiểm tra chéo, rồi freeze (R5). Freeze câu hỏi RQ4 (12/12). Ưu tiên số 1 song song: viết 25 trang |
| **15/12** | **Gate Study 2: GO hoặc NO-GO** |
| 16/12–20/01 | Chạy và phân tích Study 2 + 2b (+ 2W). Chạy RQ4 |
| 15/02 | Chốt phạm vi |
| Tháng 5 | Bảo vệ |

---

## 3. Bản sửa 05/12 cải tiến gì so với v4.2 cũ

| # | Cải tiến | Bản cũ | Bản mới | Lấp khoảng trống nào | Giá trị |
|---|---|---|---|---|---|
| 1 | **Đếm đúng đơn vị** | Pilot đếm số ô lỗi (ra 87,5) | Đếm **binder** có lỗi (pilot: manufacturing 9/10, staffing 4/10) | Gate quyết theo con số đúng | Tránh qua gate bằng một con số sai đơn vị |
| 2 | **Tăng cỡ mẫu** | 60 binder TEST (tối đa 120 ứng viên) | 180 ứng viên, lấy **mọi binder đủ điều kiện**, tối đa 150 (ước tính ~117, dải 69–150) | "Chỉ khoảng 60 đơn vị độc lập" | Phát hiện hiệu ứng 5 điểm %: cao hơn 60 binder ở mọi kịch bản; khoảng 80% nếu reviewer ổn định và độc lập, khoảng 25–65% nếu reviewer nhiễu hoặc trả lời giống nhau (sửa 07/12 tối: con số 82% cũ chỉ đúng với giả định thuận lợi nhất; `evidence/POWER_SENSITIVITY_2026-12-07/`). Tốn thêm khoảng $2–4 |
| 3 | **Không kết luận vội** | Không có luật cho kết quả null | Ghi trước MDE. CI chứa 0 nhưng vượt ±5 điểm → "chưa kết luận"; chỉ khi CI nằm trọn trong ±5 điểm mới được viết "không có hại đáng kể" | Chống phát biểu quá mức | Hội đồng khó bắt lỗi thống kê |
| 4 | **Chọn reviewer có headroom** | PC-5 chỉ có band 50–90% | Chọn ứng viên theo band từ trước, khai báo trước chế độ "khó hơn", reviewer ≠ preparer, thêm dòng tham chiếu model mạnh | Rủi ro Study 2 chạm trần (model flash đã đúng 96%) | Giữ được đóng góp mạnh nhất |
| 5 | **Ghép target cùng family** | Target đúng lấy ngẫu nhiên mọi family | Target đúng cùng family với target sai (thiếu thì lấy family khác, ghi lại; π* chỉ tính trên binder ghép được) | Lỗi chỉ có ở AGGREGATE/ARITHMETIC, không có COPY | π* (tỷ lệ hòa vốn) diễn giải được |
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
- nếu không reviewer nào có headroom thì báo cáo "chạm trần" như một kết quả;
- lỗi tự nhiên chỉ đến từ 2 (hoặc 3) model preparer rẻ, phần lớn từ một model (B: 17/21 lỗi), nên kết luận phụ thuộc vào các preparer này.

**Không đổi:** T0, Study 1, 38b, CR-06, luật C2, Part D, preparer A/B, chỉ số chính H, trần $40.

**Chi phí cả gói:** khoảng $5–28 (mức trên là khi mọi hạng mục cùng chạm mức cao nhất, cộng 20% gọi lại; đây là ước tính, không phải giới hạn). Từ PREREG-G r2 (07/12 tối): khoảng $5–30, vì thêm R+ (nếu chọn, ≤ $2) và 40 lần gọi đo nhiễu trên DEV. Gói 3 (08/12) nằm trong con số này: ước tính mức trên ≈ $30,2 ở 117 binder, ≈ $33,4 ở 150 binder (khi đó thứ tự cắt tỉa phần thêm). Đây là ước tính: giá reviewer chưa biết. Trần $40, dừng chi mới ở $32.

**Thứ tự cắt** (cắt từ trên xuống; theo PREREG-G r2 §14, đổi so với file 08 §4: 2W bị cắt trước frontier row, thêm R+):
1. Study 3 GRPO;
2. biến thể VN của Study 3 (đã gác lại);
3. lượt chạy preparer C trong Study 2 (tên C và vai trò T3 của C **không** bị cắt ở đây mà đi cùng mục 7; r2.2, PREREG §13.2);
4. Study 2W;
5. dòng tham chiếu model mạnh (frontier row);
6. R+;
7. Study 3 toàn bộ (gồm vai trò T3 của preparer C);
8. diagnostics của Study 2 (gồm điều kiện nháp rỗng; phần đo tỷ lệ chép nháp sai tốn $0 nên không bao giờ cắt);
9. Study 2/2b (vẫn giữ K4-D).

Không bao giờ cắt: tính đúng của đáp án, key độc lập, nhãn trung thực, phần tự viết của sinh viên.

---

## 4. Đóng góp của luận văn nếu chạy đủ

| Đóng góp | Từ đâu | Độ mạnh |
|---|---|---|
| Đo fix/break trên FAB, có người xác nhận | Study 1 | Nền tảng (đã có kết quả) |
| Môi trường có đáp án chính xác, không cần judge | Step 3 | Mạnh |
| Thí nghiệm nhân quả đối xứng: xem nháp hại bao nhiêu (H), lợi bao nhiêu (B), hòa vốn ở đâu (π*) | Study 2 | **Mạnh nhất** |
| Kiểm tra EIR không cần judge | Study 2b | Mạnh |
| Kết quả có còn đúng ở cấp workpaper không | Study 2W | Thăm dò |
| Hiệu ứng có còn với model mạnh, với preparer hãng thứ ba không (Gói 3) | Frontier row, preparer C | Mô tả / thăm dò |
| Checker trích dẫn có kiểu | K4-D (Part D) | Hỗ trợ |
| Bộ dữ liệu quy định kế toán VN 2026 | RQ4-VN | Hỗ trợ |

---

## 5. Nộp file chấm ở đâu (Đạt và Pai)

### 5.1 C2 (150 mục, thuộc Step 3): ✅ ĐÃ XONG 07/12

> Bảng dưới là quy trình dự kiến, giữ lại làm lịch sử. Thực tế ngày 07/12, thứ tự nộp không đúng như bảng (D-42, đã có 2 lời xác nhận). Đối soát làm **luân phiên, bắt đầu từ Pai** (`C2_PLAN.md` §7.2).

| | **Đạt (SV1)** | **Pai (SV2)** |
|---|---|---|
| Chấm bằng | `GRADER.html` trong zip `C2_PACKET_2026-11-22.zip`, nhập mã **SV1** | Cùng zip đó, nhập mã **SV2** |
| File tải về | `LABELS_C2_SV1.csv` (thường vào Downloads) | `LABELS_C2_SV2.csv` |
| Nộp | Trong `D:\GRADUATION_THESIS\d4-spike`, chạy:<br>`python -m d4s2.c2_audit handin --labeler SV1 <đường-dẫn>\LABELS_C2_SV1.csv` | **Không tự nộp.** Chờ thấy dòng `C2 SV1 hand-in: …` trên GitHub (file `build/spike/GATES.md`), rồi mới **gửi file cho Đạt** |
| Sau đó | Thêm một dòng **chỉ có hash** vào `build/spike/GATES.md`: `C2 SV1 hand-in: label sha256 <…>, receipt sha256 <…>, <giờ UTC>`. Commit và push | — |
| Bước Đạt làm tiếp | Nhận file của Pai, **không mở**, chạy `handin --labeler SV2 <file>`, rồi `lock --label-sv1 <file SV1> --label-sv2 <file SV2> --out-dir <thư mục>`. Gửi lock receipt cho Claude kiểm tra | — |
| Rồi | Hai người đối soát những mục bất đồng (luân phiên, bắt đầu từ Pai), sau đó chạy `score` để ra `C2_REPORT.md` | Như bên trái |

Môi trường chạy lệnh: `_upstream\fab\.venv\Scripts\python.exe`, đặt `PYTHONUTF8=1` và `PYTHONPATH=src`.

Quy tắc: mỗi người chấm một mình, không dùng AI, không bàn trước khi lock, không nộp file chấm dở.

### 5.2 38b (xác nhận break, thuộc Study 1): ✅ lock và đối soát xong 07/12 (24/24). Còn Part C (mục 2.4 D1)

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
