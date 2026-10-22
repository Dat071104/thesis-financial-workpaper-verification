# KIỂM KÊ VÀ TỐI ƯU NGÂN SÁCH D4: ba gói

**Ngày:** 2026-10-10. **Người viết:** Claude (plan owner).
**Người đọc:** owner (2 sinh viên), bạn của owner, thầy hướng dẫn.
**Căn cứ:**
- plan v3 + A2 (`01`, §9);
- registry (`02`);
- phán quyết PREP-1b (`07`);
- giá OpenRouter công khai ngày 10/07 (`PREP1/PRICES`);
- dry run judge của P0 A3.

**Nhãn:** mọi con số là **INFERENCE** trừ khi ghi VERIFIED. E0 sẽ thay $/run ước tính bằng số đo (§6).

---

## ★ Cập nhật sau E0 (2026-10-11): số nên dùng khi họp thầy

E0 đã đo $/run thật của gpt-6-luna (VERIFIED, n = 2; file `12`). Median:
- B1-NEW $0.027;
- FRESH $0.038;
- MERGE-AGENT $0.019.

Giá đã gồm phí cache. Tổng E0: **$0.17**. Từ đây **a ≈ $0.035 (giữa) – $0.05 (cao)**. Judge **j** vẫn là $0.03–0.10, chờ E1 đo.

| | Tối thiểu | **Chuẩn** | Mạnh (AUG-CHEAP) |
|---|---|---|---|
| $ (thấp – giữa – cao, đã +20%) | **≈ $52 / $69–80 / $113–132** | **≈ $67–77 / $86–100 / $141–165** | Chuẩn **+ ≈ $23–53** |
| Phần agent trong đó | ≈ $15–25 | ≈ $25–40 | +$6–8 |
| T0 (E0 + E1 + E2) | ≈ $11–19 | ≈ $11–19 | ≈ $11–19 |

**Hệ quả:**
- Agent rẻ hơn dự kiến. **Judge thành khoản chi lớn nhất,** nên E1 (đo flip rate, thử `:batch`) là chỗ tối ưu tiền quan trọng nhất.
- Kịch bản Cao của gói Chuẩn giờ ≤ $165, **vừa** tổng trần $175.
- Các bảng §2–§3 bên dưới là bản ước tính trước E0, giữ để đối chiếu.

---

## 0. Tóm tắt một đoạn

1. **Tiền không phải nút thắt.** Gói rẻ nhất và gói chuẩn chênh nhau khoảng **$10–50**. Nút thắt thật là:
   - **giờ người chấm:** ≈ 20–35 giờ mỗi người;
   - **power thống kê:** FINAL chỉ có 22 task, ≈ 34 lỗi.
2. **Rủi ro tiền bị chặn sớm.** Mọi gói dùng chung tầng T0 (E0 + E1 + E2, trần **$25**). Nếu gate G2 cho NO-GO, tổng chi dừng ở ≈ $10–25.
3. **Khuyến nghị:**
   - thầy duyệt **T0 ngay**;
   - gói được chọn trước, nhưng chỉ kích hoạt **sau khi G2 = GO**;
   - AUG chỉ chọn route rẻ (REPLAY hoặc CHEAP).

---

## 1. Tham số giá

| Tham số | Giá trị | Nguồn | Nhãn |
|---|---|---|---|
| Giá gpt-6-luna (backbone) | $0.10 / $0.50 / $0.01 mỗi M token (vào / ra / cache) | OpenRouter, 10/07 | VERIFIED |
| Giá gpt-5.6-luna (judge) | $0.20 / $1.20 mỗi M token; `:batch` $0.10 / $0.60 | OpenRouter, 10/07 | VERIFIED |
| **a** = $ mỗi run agent (quy đổi) | kịch bản **$0.02 / $0.06 / $0.10** | PREP-1 T7: profile FAB re-price theo giá luna, median $0.015–0.087 | INFERENCE → **E0 đo** |
| **j** = $ judge mỗi workbook mới | kịch bản **$0.03 / $0.05 / $0.10** | Một lượt PRE trên 45 W0 = 346 request, 6.08M token vào ≈ **$2.18**, tức ≈ $0.048 mỗi workbook mỗi lượt. Thấp hơn nếu `:batch` / fingerprint gating; cao hơn nếu flip rate > 10% buộc k = 3 | Số token VERIFIED (P0 A3); $ INFERENCE → **E1 đo** |
| Judge thứ hai X5 (Sonnet 5.5) | ≈ $1.2 mỗi contrast (≤ 80 mục × ~5k token) | Giá 10/07 | INFERENCE |
| Dự phòng | +20% | Plan §9 | — |

**Quy đổi run (plan §9):**
- 1 phiên adjudication ≈ 0.3 run;
- B2-LV ≈ 1.3–1.6 run (bị chặn ở 1.2 × cost của M);
- chain B5 = 3 run.

**Ba kịch bản:**
- **Thấp** = (a $0.02, j $0.03);
- **Giữa** = ($0.06, $0.05);
- **Cao** = ($0.10, $0.10).

---

## 2. Chi theo pha (gói Chuẩn, kịch bản Giữa)

| Pha | Việc | Run quy đổi | Workbook chấm | $ (Thấp / Giữa / Cao) | Trần | Khi nào |
|---|---|---:|---:|---|---|---|
| PREP-1, PREP-1b | Kiểm dữ liệu, giá, literature, khả thi | 0 | 0 | **$0, đã xong** | — | Xong |
| **E0 smoke** | Hạ tầng + $/run thật: 2 task DEV, 5 run, không chấm | 5 | 0 | $0.1 / $0.3 / $0.5 (đo thật) | **$5** cứng | **Trước họp** (owner cho phép) |
| E1 | Hiệu chuẩn judge: PRE k = 3 trên 45 W0 + chấm lại 23 W0 (δ_noise) | 0 | 68 × 3 | $5 / $7.5 / $10 | T0 | Sau họp |
| E2 | Headroom: B1-NEW + FRESH trên DEV + PILOT (23 task) | 46 | 46 | $5 / $8 / $12 (gồm X5) | T0 | Sau họp |
| **T0 cộng dồn** | | | | **≈ $10 / $16 / $23** | **$25** | → **gate G1, G2** |
| DEV | Build M/M_R, các đối thủ, audit, 3 vòng chỉnh | 216 | ≈ 190 | $10 / $23 / $41 | T1 | Chỉ khi G2 = GO |
| E3 | Pilot đầu tư (+ chạy lại nếu GREY) | 135 (+135) | 135 (+135) | $10 / $19 / $32 (GREY: thêm ≈ $7 / $15 / $27) | T1 | → gate G3 |
| **T1 cộng dồn** | | | | **$20–27 / $42–57 / $73–100** | **$80** | |
| E4 | Xác nhận trên FINAL, R = 2 cho bộ ba chính | 277 | ≈ 265 | $17 / $33 / $58 | **$70** (T2) | → kết luận |
| **Tổng gói Chuẩn (+20%)** | | ≈ 680–815 | ≈ 640–770 (+ E1) | **≈ $56–65 / $110–128 / $184–217** | $175 (T0 + T1 + T2) | |

- **Kịch bản Cao vượt tổng trần $175.** Nếu E0/E1 đo ra mức Cao, luật chi tiêu (dừng ở 80% trần) buộc phải lập kế hoạch lại **trước** DEV:
  - xin thêm tiền, hoặc
  - dùng núm ở §4.
- Đó là lý do E0 + E1 đi trước.

---

## 3. Ba gói

| | **A. Tối thiểu** | **B. Chuẩn** (khuyến nghị nếu đủ giờ người) | **C. Mạnh** |
|---|---|---|---|
| **Điều kiện** | M* (cánh qua G2), B1-NEW, FRESH, **B2-LV (cố định là S\*)**, MERGE-AGENT, B3, B0; B4E + 3 ablation offline. **Bỏ B5** | Toàn bộ A1 + A2: thêm B5 (chain 3 vòng); S* chọn trên PILOT trong {B2-LV, B5, MERGE-AGENT, FRESH} | = Chuẩn + **AUG K_aug = 2** (thêm 2 W0 mỗi task FINAL) |
| **Lượt** | R = 2 cho bộ ba chính (giữ, xem ghi chú) | R = 2 | R = 2; instance AUG R = 1 |
| **Núm giờ người** | X5 ở G3 20 + 20; không bấm giờ workload (chỉ đếm block); audit alignment 1 người | Đầy đủ | Đầy đủ |
| **$ (Thấp / Giữa / Cao, đã +20%)** | **≈ $45–52 / $87–101 / $145–170** | **≈ $56–65 / $110–128 / $184–217** | Chuẩn **+ $14–52** (hạ nguồn) **+ nguồn W0**: REPLAY $0 API; CHEAP ≈ $10–25; FAB ≥ $85 |
| **Giờ người mỗi sinh viên** | ≈ 18–24 h | ≈ 25–35 h | ≈ 28–39 h |
| **Lịch E0 → E4** | ≈ 2.5 tuần | ≈ 3 tuần | ≈ 3.5–4 tuần (+ pha kiểm replay nếu REPLAY) |
| **Power minh hoạ, ΔCR = 10 / 15 / 20 pp** (file `07` C-03) | ≈ 0.19 / 0.39 / 0.67 | ≈ 0.19 / 0.39 / 0.67 | ≈ 0.41 / 0.73 / 0.94 |
| **Claim được nếu đạt luật** | H1: M* hơn review chính thức. H2: M* hơn **B2-LV** (kiểm chứng cục bộ cùng gate và ngân sách) | H1; H2: M* hơn **đối thủ mạnh nhất cùng ngân sách** (S* chọn từ dữ liệu); họ Holm gồm cả B5; workload theo phút | Như Chuẩn, với power tốt hơn hẳn. Phân tích chính là bản gộp "controlled augmentation"; sensitivity là W0 chính thức |
| **Mất so với Chuẩn** | Không trả lời "review nhiều vòng cùng ngân sách có đủ không". H2 hẹp hơn (một đối thủ cố định). Claim chất lượng–chi phí chỉ còn số block | — | Thêm công (pha replay hoặc completion mới). AUG-CHEAP làm lệch quần thể W0 |

**Ghi chú:**
- **Vì sao gói Tối thiểu vẫn giữ R = 2:** handoff 10/09 ghi "R = 1". Claude sửa lại vì R = 2 chỉ tốn thêm ≈ $5–15, mà theo minh hoạ power ở 20 pp tăng từ 0.34 lên 0.67.
- **Gói Mạnh với route AUG-FAB** (≥ $85 chỉ cho nguồn W0) **không khuyến nghị**, trừ khi có thêm tiền.

---

## 4. Nếu bỏ X thì mất claim gì (kịch bản Giữa)

| Bỏ | Tiết kiệm | Mất | Claude khuyến nghị |
|---|---|---|---|
| B5 (chain 3 vòng) | ≈ $17; giờ người ≈ 0 | "Review nhiều vòng cùng ngân sách có đủ không" | Bỏ được (gói A) |
| R = 2 → R = 1 | ≈ $10–15 | Power giảm gần một nửa | **Không bỏ** |
| B2-LV | ≈ $15–20 | H2 mất ý nghĩa; novelty yếu hẳn | **Không bỏ** |
| MERGE-AGENT | ≈ $5 | Câu hội đồng chắc chắn hỏi: "sao không đưa cả hai bản cho một agent?" | **Không bỏ** |
| M_R (cánh kiểm lớp hai) | ≈ $2–4 | Cánh khai thác tính bổ sung giữa review và tái dựng | Không bỏ (rẻ) |
| B4E | ≈ $1–2 | Ablation "bằng chứng có cần không" | Không bỏ (rẻ) |
| X5 (judge thứ hai + người chấm) | ≈ $8–10 + 10–15 h | Kết luận chỉ dựa vào 1 judge LLM | **Không bỏ** |
| Workload bấm giờ | $0; ≈ 1.5 h mỗi người | Claim chất lượng–chi phí chỉ còn số block | Bỏ được (gói A) |
| X5 ở G3 30 + 30 → 20 + 20 | ≈ 3 h mỗi người | Gate G3 kém chắc hơn | Bỏ được (gói A) |
| Chạy lại GREY ở G3 | ≈ $10–20 (chỉ khi GREY) | GREY thành NO-GO, không còn đường cứu | Giữ |
| AUG | $25–75 (CHEAP, gồm hạ nguồn) | Power ≈ 0.2 thay vì ≈ 0.4 ở 10 pp | Quyết ở G-POWER |

---

## 5. Phân tầng chi: cái gì chạy khi nào

| Tầng | Gồm | Trần | Ai duyệt | Khi nào |
|---|---|---|---|---|
| $0 | PREP-1, PREP-1b, mọi việc viết plan/PREREG | $0 | — | Đã xong / liên tục |
| **≤ $5** | **E0 smoke** (file `10`) | **$5 cứng** (key riêng, có hạn mức) | Owner (đã cho phép 10/09) | **Trước họp** |
| T0 | E1 + E2 | $25 | **Thầy** | Sau họp → gate G1, G2 |
| T1 | DEV + E3 | $80 | Thầy (chọn gói trước, kích hoạt khi G2 = GO) | Sau G2 |
| T2 | E4 | $70 | Như T1 | Sau G3 + v2-C |
| T3 | AUG (chỉ gói C) | ≤ $60 (REPLAY/CHEAP); FAB cần > $85, ngoài trần hiện tại | Owner ở G-POWER | Trước khi mở FINAL |

**Luật tiêu tiền (plan §9):**
- mỗi tầng một key có hạn mức;
- chạm 80% trần → dừng và báo;
- hết trần → dừng hẳn;
- không đổi provider, model hay fallback để chạy tiếp.

**Chi phí không tính ở trên:** giờ máy/Docker, thuê bao Codex/ChatGPT của executor, giờ của owner để chuyển file.

---

## 6. Sau E0: cập nhật thế nào

- E0 trả về $/run thật của B1-NEW, FRESH, MERGE-AGENT, cùng tỉ lệ cache.
- Claude thay **a** ở §1–§3 bằng số đo (median và p90 của 5 run), rồi tính lại bảng gói.
- **j** (judge) chỉ chắc sau E1, khi biết flip rate. Trước đó vẫn dùng dải $0.03–0.10.
- Nếu số đo của E0 > $0.10 mỗi run: báo owner trước họp. Nút đầu tiên để kéo về là giảm vòng chỉnh trên DEV (3 → 2) **cho mọi điều kiện** (giữ công bằng). Không bỏ đối thủ.

---

## 7. Khuyến nghị gửi thầy

1. **Duyệt T0 ($25) ngay.** Đây là phép đo rẻ và quyết định nhất: judge có tin được không (G1), tái dựng có headroom không (G2).
2. **Chọn trước một gói mặc định** để kích hoạt khi G2 = GO:
   - **B. Chuẩn** nếu hai sinh viên cam kết được ≈ 30 giờ chấm mỗi người;
   - nếu không, chọn **A. Tối thiểu**.
3. **AUG** quyết ở G-POWER, chỉ route **REPLAY** hoặc **CHEAP**.
4. **Chấp nhận rủi ro power.** Nếu hiệu ứng thật < 15–20 pp, kết luận khả năng cao là INCONCLUSIVE. Đây không phải thất bại quy trình. Giá trị của kết quả âm ở `09_BRIEF_THAY` §5.
