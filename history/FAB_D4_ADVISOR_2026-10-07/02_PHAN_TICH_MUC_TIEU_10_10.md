# Phân tích mục tiêu 10/10: đánh giá nhận xét của Sol, lỗ hổng còn lại, cây quyết định

**Ngày:** 2026-10-07. **Người viết:** Claude (co-advisor). **Gửi:** owner và Sol.
**Nhãn:** VERIFIED / REPORTED / INFERENCE như file 01. Mọi "mức điểm" ở đây là **ý kiến của advisor** (INFERENCE), không phải lời hứa.

---

## A. Nhận xét 10/10 của Sol: tôi đồng ý phần lõi

**Đồng ý hoàn toàn với câu trung tâm của Sol:** *"App/demo có thể rộng; claim khoa học phải hẹp, falsifiable, chứng minh cực sạch."*

Tôi cũng đồng ý với:
- câu chuyện 8 bước (real failure → … → demo);
- cách đóng bài toán CS;
- gap ba lớp (evaluation, mechanism, method);
- bảng đóng góp C1–C8;
- 12 kiểu bị trừ điểm.

**Điểm quyết định cũng giữ nguyên:** EIR có tạo được lợi thế correction–corruption thật không, trên một evaluator đáng tin, so với strong prompt + tất định + naive + compute-matched, và hiệu ứng có còn trên dữ liệu chưa động tới và trên reviewer mạnh hơn không.

**Tôi bổ sung (§C):** 7 mối đe doạ **đặc thù FAB** mà nhận xét của Sol chưa nêu. Mỗi mối đều đủ sức kéo bài từ 9–10 xuống 7–8 nếu bỏ qua.

---

## B. Bản đồ đóng góp C1–C8: hiện trạng và đường tới 10/10

| C | Mức 10/10 cần (theo Sol) | Hiện trạng (10/07) | Bằng chứng sẽ đến từ | Pha | Rủi ro chính |
|---|---|---|---|---|---|
| C1 Bài toán CS | Input/output/ràng buộc hình thức | **Có bản nháp tốt:** X = (W0, D, P) → (F, W1, a); rubric chỉ dùng để đánh giá | Thầy duyệt bản một trang | Ngay | Thầy chưa thấy reframing |
| C2 Phát hiện thực nghiệm | Bản đồ correction / residual / corruption theo tiêu chí, nhiều reviewer | **Chưa có số nào.** Chưa có lần chấm nào (VERIFIED) | E2 (4 reviewer, DEV+PILOT) + RQ1-FULL (10 reviewer, sau khi freeze M) | E2, E4 | Nhiễu judge; replay ≈ 75% sạch |
| C3 Method | M do dữ liệu chọn, không bịa trước | EIR là ứng viên, UNFROZEN | G2 (headroom), G3 (pilot) | E2–E3 | Không có headroom → NO-GO |
| C4 Phương pháp đánh giá | CR / KR / residual / risk–coverage / cost | Đã định nghĩa | Ma trận chuyển trạng thái + ledger chi phí | Mọi pha | Confound touch-rate (file 01 §C6) |
| C5 Bằng chứng nhân quả | Cặp masked/unmasked | Đã thiết kế | M vs M-UNMASKED trên FINAL | E4 | Thiếu power → "NOT RESOLVED" |
| C6 Baseline chặt | Prompt, tất định, naive, fresh, compute-matched | Đã đăng ký: B1-NEW, B2, B3, B4, B4E, B5, FRESH | E3, E4 | E3, E4 | Công build B3; chi phí B5 |
| C7 Khái quát hoá | Model mạnh hơn và/hoặc external | Chưa có | Transfer: Opus (Mỹ) + kimi-k3 (Trung Quốc); FINAL = engagement mới | E4b | **FINAL cùng template với DEV/PILOT** (§C2) |
| C8 Artifact/demo | Lỗi thật → bằng chứng → quyết định → sửa/escalate | Đối tác dựng shell | VERIFY mode dùng M đã freeze | E6 | Bị coi là chọn ca đẹp (§F) |

**Cái thiếu lớn nhất hiện nay** là C2 (chưa có một số đo nào). Toàn bộ C3–C8 phụ thuộc E1 + E2. Đây là lý do Tầng 0 (≈ $10–17) là khoản chi có giá trị trên mỗi đô la cao nhất của cả dự án.

---

## C. Bảy mối đe doạ đặc thù FAB

### C1. Power

- Khoảng 67 tiêu chí sai trong 45 W0; FINAL khoảng 34 (INFERENCE, §D).
- Với số đó, hiệu ứng nhỏ nhất phát hiện được là **19–24 pp**.
- Một thesis claim "M tăng CR 10 pp" trên dữ liệu này sẽ bị hội đồng hỏi ngay: "CI của em rộng bao nhiêu?"
- **Giảm thiểu:** tăng W0 theo luật FAB (file 01 §N1), K = 2–3. Đăng ký trước MDE và loại kết luận INCONCLUSIVE.

### C2. Các binder cùng template

- Trong cùng một ngành, mọi binder có cùng bộ 7–8 loại workpaper (VERIFIED).
- FINAL vì vậy chỉ kiểm khái quát hoá sang **engagement mới cùng template**.
- **Giảm thiểu:**
  - ghi đúng phạm vi claim;
  - transfer sang 2 họ model;
  - external validation nhỏ, tuỳ chọn ở Tầng 3.
- Không được viết "khái quát hoá sang loại tài liệu tài chính mới".

### C3. Judge cùng họ với backbone

- Judge là gpt-5.6-luna (OpenAI). Backbone dự kiến cũng là OpenAI.
- So sánh giữa các họ model (Mỹ vs Trung Quốc, OpenAI vs Anthropic) có thể bị lệch.
- **Giảm thiểu:** một judge kiểm tra khác họ, chấm một tập con (khoảng $4); báo cáo độ đồng thuận.

### C4. Người chấm không phải chuyên gia

- Hai sinh viên không phải kiểm toán viên.
- **Giảm thiểu:**
  - 1 người có chuyên môn kế toán/kiểm toán (giảng viên khoa kế toán, hoặc người đi làm audit) chấm 30–40 mục, khoảng 3 giờ;
  - gọi đúng tên: "expert-checked subset".
- **Đòn bẩy rẻ nhất để lên 10/10.** Owner cần quyết người.

### C5. Run mới bị trôi hoặc gian lận

- **Provider:** model mở trọng số trên OpenRouter có thể chạy ở nhiều provider khác nhau. Phải ghim provider và log provider thực tế.
- **Caching:** chi phí FAB đã gồm 86–96% token được cache (VERIFIED). Nếu run mới mất cache thì vừa đắt vừa khác điều kiện.
- **Integrity:** 23 run review công bố đã dò rubric hoặc trajectory, trong đó deepseek chiếm 15/45 (VERIFIED). Sandbox của run mới phải chứng minh **không có** rubric, gold hay trajectory nào agent đọc được. Kiểm bằng liệt kê file nhìn thấy từ trong container ở DEV.
- **Replay:** từng thoát sandbox (`os.walk('/')`). Chỉ replay trong container.
- **Route khác FAB (VERIFIED trong code):**
  - FAB gọi OpenAI và Anthropic trực tiếp; ta hiện chỉ có OpenRouter.
  - Run mới vì vậy chắc chắn khác điều kiện của dữ liệu công bố.
  - Với Opus qua OpenRouter, harness còn **không bật caching**.
  - Đây là lý do E0 (một run thử nghiệm ≈ $1) phải chạy trước G2, và là lý do nên hỏi owner về key trực tiếp (file 03, B-6).
- **Chưa từng chạy run agent mới nào trong dự án này** (P0 chỉ replay). Toàn bộ E3/E4 dựa trên giả định harness chạy được. E0 kiểm giả định đó khi mới tiêu khoảng $1.

### C6. Bị scoop

- Tác giả FAB có đủ dữ liệu để tự viết "review vs completion" hoặc một verifier.
- **Giảm thiểu:**
  - đi nhanh qua Tầng 0;
  - kết quả E2 tự nó viết thành một phát hiện được;
  - PREP-1 kiểm các công trình bên thứ ba về FAB sau 2026-09-24.

### C7. Thời gian so với phạm vi

- Toàn bộ thiết kế cần khoảng 2.5 tuần thực thi, cộng khoảng 25 giờ chấm tay mỗi sinh viên (INFERENCE, file 04).
- **Owner cần cho biết ngày bảo vệ / nộp.** Nếu dưới 4 tuần, phải chọn kịch bản Lean hoặc Standard ở file 03, không phải Full.

---

## D. Hai phép tính thống kê đằng sau các con số

### D1. Cận dưới một phía 80% (Clopper–Pearson) cho human validation

| n | Số đúng tối thiểu để cận dưới ≥ 0.70 | Cận dưới khi đúng đúng 80% |
|---:|---:|---:|
| 10 | 9 (90%) | 0.619 |
| 15 | 13 (87%) | 0.663 |
| 20 | 17 (85%) | 0.687 |
| 25 | 20 (80%) | 0.702 |
| 30 | 24 (80%) | 0.713 |
| 40 | 31 (78%) | 0.728 |

**Kết luận:** muốn "điểm ≥ 80% và cận dưới ≥ 70%" có ý nghĩa thì cần n ≥ 25. Đề xuất n = 30.

### D2. Hiệu ứng nhỏ nhất phát hiện được (MDE) cho chênh CR ghép cặp

Xấp xỉ, chưa tính cluster theo task (cluster còn làm rộng thêm khoảng 10–30%). Power 80%, α = 0.05 một phía. "Tỉ lệ bất đồng" là tỉ lệ tiêu chí mà hai điều kiện cho kết quả khác nhau.

| Số lỗi pre-review | Tỉ lệ bất đồng 0.2 | Tỉ lệ bất đồng 0.3 | Tương ứng |
|---:|---:|---:|---|
| 25 | 22 pp | 27 pp | PILOT, K = 1 |
| 33 | 19 pp | 24 pp | FINAL, K = 1 |
| 50 | 16 pp | 19 pp | |
| 75 | 13 pp | 16 pp | FINAL, K ≈ 2 |
| 100 | 11 pp | 14 pp | FINAL, K = 3 |

**Kết luận:**
- Kể cả K = 3, E4 cũng chỉ xác nhận chắc chắn được hiệu ứng **≥ 12–15 pp**.
- Thesis phải báo cáo **CI** và có loại kết luận INCONCLUSIVE.
- Không được viết "M không giúp" khi CI còn chứa hiệu ứng có nghĩa.
- KR có mẫu số lớn (hàng trăm tiêu chí PASS) nên đo chắc hơn nhiều. Phần "không phá" có thể khẳng định mạnh hơn phần "sửa được nhiều hơn".

---

## E. Cây quyết định, đăng ký trước kể cả nhánh thất bại

Mục đích là tránh lỗi số 12 trong danh sách của Sol: đổi mục tiêu mỗi lần một gate trượt. Mọi nhánh rẽ được **viết ra từ bây giờ**. Khi rẽ, chỉ cần một mini-prereg ngắn cho nhánh mới; không bịa nhánh sau khi đã xem kết quả.

```
G1 (E1: judge)
├─ PASS ──────────────► E2
└─ FAIL (sau k=3) ────► BLOCKED_EVALUATOR
                         Nhánh dự phòng F-DET: chỉ phân tích các tiêu chí chấm bằng code
                         (≈35% trong 533; REPORTED Gate −1: 346/533 dùng LLM judge).
                         Thesis = characterization trên tiêu chí tất định + báo cáo độ tin của judge.

G2 (E2: headroom, DEV+PILOT, terra / gpt-5.6-sol)
├─ GO (H_CR ≥ 10 pp, cận dưới > 0, ≥ 5 tiêu chí FSRM / ≥ 3 task, V-H đạt)
│     → backbone = model rẻ nhất đạt G2 → build M trên DEV → freeze v2-C → E3
├─ NO-GO correction ──► Nhánh F-PRES chỉ được xét nếu KR_B1 đáng kể
│                         (đề xuất: ≥ 10 corruption đã người xác nhận trên ≥ 4 task ở DEV+PILOT;
│                          Sol xác nhận ngưỡng). Cần mini-prereg riêng.
│                       Nếu không đủ → F-FLOOR: characterization + khung đánh giá + phân tích
│                         "vì sao làm lại độc lập không có chỗ thắng".
└─ SAMPLE_INCONCLUSIVE ► thêm mẫu V-H (không tốn API) rồi quyết lại một lần.

G3 (E3: pilot, PILOT)
├─ GO ────► E4 (FINAL, đồng thời, K = 2) → E4b → E5 → E6
├─ GREY ──► đúng một lượt lặp đã đăng ký → quyết trên dữ liệu gộp
└─ NO-GO ─► không cứu M. Thesis = C2 + C4 + kết quả âm sạch của M trên PILOT + demo.

E4 (FINAL)
├─ POSITIVE: CI của chênh CR loại 0, KR không tệ hơn, không bị Pareto-dominate
├─ INCONCLUSIVE: báo cáo CI, không claim
└─ NEGATIVE: báo cáo; không chỉnh M trên FINAL
```

---

## F. Bản đồ điểm trung thực (INFERENCE, giả định thực thi sạch)

| Kịch bản | Thesis chứa gì | Mức tôi ước |
|---|---|---|
| G1 trượt, rẽ sang F-DET | Characterization trên tiêu chí tất định + nghiên cứu độ tin của judge | 7–7.5 |
| G2 NO-GO, rẽ F-FLOOR | C1, C2, C4 đầy đủ + headroom âm có giải thích + demo | 7.5–8.5 |
| G3 NO-GO | Như trên + kết quả âm có kiểm soát của EIR trên PILOT | 8–8.5 |
| E4 INCONCLUSIVE | Method + baseline đầy đủ, CI chứa 0 | 8.5–9 |
| E4 POSITIVE, chỉ backbone terra | C1–C6 | 9–9.5 |
| E4 POSITIVE + transfer Opus/Trung Quốc + expert subset (+ external) | C1–C8 | **9.5–10** |

**Hai nhận xét:**
1. **Sàn của thesis này cao hơn mọi phương án trước đây** (≈ 7.5–8.5), vì C1, C2 và C4 không phụ thuộc vào việc EIR thắng.
2. **Từ 9 lên 10 không chủ yếu nhờ tiền.** Nó nhờ ba thứ gần như $0:
   - tập con có chuyên gia chấm;
   - kỷ luật DEV/PILOT/FINAL cộng phong bì niêm phong;
   - báo cáo trung thực những chỗ M **không** giúp (theo loại tiêu chí).

   Tiền chỉ mua power (K) và transfer.

---

## G. Những gì hội đồng sẽ thấy trong quyển thesis

| # | Hình / bảng | Nguồn | Trả lời |
|---|---|---|---|
| H1 | Ma trận chuyển trạng thái (FAIL/PASS → FAIL/PASS) theo điều kiện | E3, E4 | RQ1, RQ2 |
| H2 | **Correction vs Corruption**: mỗi điều kiện là một điểm, có CI | E4 | RQ2 (Pareto) |
| H3 | **Performance vs Cost**: 10 reviewer B1 + M(terra) + M(Opus) + M(kimi) | RQ1-FULL, E4, E4b | So sánh Mỹ / Trung Quốc, đánh đổi chất lượng–chi phí |
| H4 | Hiệu ứng theo loại tiêu chí (numeric / source / evidence / procedure / judgment) | E4 | "EIR giúp ở đâu, không giúp ở đâu" |
| H5 | Masked vs Unmasked | E4 | RQ3 |
| H6 | Risk–coverage (ACCEPT/REPAIR/ESCALATE) | E5 | RQ4 |
| B1 | Registry điều kiện + ablation | PREREG v2 | Độ chặt baseline |
| B2 | Human validation: κ, precision, cận dưới, tập con chuyên gia | V-H-1, V-H-2 | Độ tin evaluator |
| B3 | Ledger chi phí: $ / token / call cho mỗi điều kiện | Mọi pha | Công bằng compute |

**Demo (C8):**
- Chọn ca demo từ FINAL **sau E4**, bằng luật đã ghi trước. Ví dụ: ca có |Δ| lớn nhất mà người đã xác nhận là sửa đúng.
- Demo **cả một ca M escalate hoặc thất bại**.
- Một demo có cả ca thất bại thuyết phục hơn hẳn một demo toàn ca đẹp.

---

## H. Việc cần làm với tài liệu của đối tác và của thầy

1. `DIRECTION_4_PARTNER_ROADMAP_SIMPLE_2026-10-07.docx` đang ghi:
   - E3 "khoảng 10 task";
   - E4 "scale lên 45 task".

   Cả hai **mâu thuẫn** với split DEV/PILOT/FINAL. Cần sửa sau khi Sol trả lời.
2. `THESIS_PROPOSAL_FREEZE_AND_EXPERIMENT_ROADMAP_2026-10-06.docx` ghi "maximize CR s.t. KR ≤ ε". Cần đổi sang cách báo cáo Pareto CR/KR, và chỉ còn ràng buộc an toàn KR_M ≤ KR_B1.
3. **Bản một trang gửi thầy** (file 03 của package 10/06) chưa gửi, nếu tôi hiểu đúng.
   - Nên gửi **trước khi chi Tầng 1** (≈ $60).
   - Thầy từng bác FinchAudit vì "không có bài toán CS rõ". Bước rẻ nhất để tránh lặp lại là để thầy thấy C1 sớm.
