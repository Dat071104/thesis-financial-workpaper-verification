# Kế hoạch thực thi cho executor (Luna): pha, điều kiện vào, vai trò, gate, trần, lịch

**Ngày:** 2026-10-07. **Người viết:** Claude (co-advisor). **Gửi:** owner và Sol. Luna nhận từng pha qua prompt riêng.
**Trạng thái:** KẾ HOẠCH, chưa phải lệnh chạy.
- Chỉ **PREP-1** (file 05, $0) là có thể gửi Luna ngay.
- Prompt cho E1 trở đi được viết **sau khi** PREREG v2 tương ứng được hai advisor ký và freeze.

**Luật chung cho mọi pha** (thêm vào executor contract `ADVISOR_DIRECTIVES_2026-09-23/06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`):
- Luna chạy `gpt-6-luna`, effort max. Mọi subagent cũng `gpt-6-luna` max; nếu không đảm bảo được thì Luna tự làm tuần tự.
- Tối đa 3 subagent chạy đồng thời. Mỗi thư mục có đúng một người viết. Không spawn đệ quy.
- Không đọc, in, chép `.env` hay credential. Key do owner đặt qua biến môi trường của phiên.
- Replay **chỉ trong container**. Không restart Docker daemon. Không build image nặng.
- Mọi call có tính tiền ghi vào `COST_LEDGER.csv` (file 03 §9). Chạm 80% trần thì dừng và báo.
- File đã freeze (PREREG v0/v1/v2-x, manifest, checkpoint) là READ-ONLY.
- Firewall:
  - rubric, gold và mọi thứ dẫn xuất từ rubric (A2 map) **không bao giờ** vào M, baseline hay demo;
  - chỉ dùng cho chấm điểm, phân tầng và phân tích.

---

## A. Sơ đồ phụ thuộc

```
[10/07] PREP-1 ($0) ───────────────┐
        Sol trả lời file 01 ───────┼─► Claude viết nháp PREREG v2-A, v2-B, REGISTRY v2, SPLIT ─► Sol duyệt ─► KÝ + FREEZE
        Owner: B-1, B-2, key T0 ───┘
[10/07 23:59] P1 dừng → Docker rảnh ─► E0 (1 run mới thử, ≈$1)
        v2-A ─► E1 ─► G1 ─┐
        v2-B ─────────────┴─► E2 (Docker replay + chấm) ─► V-H-1 (sinh viên) ─► G2
                                   G2 GO ─► owner duyệt T1 ─► DEV ─► ước tính lại chi phí ─► PREREG v2-C (freeze M) ─► E3 ─► G3
                                   G3 GO ─► owner duyệt T2 ─► MỞ NIÊM PHONG FINAL ─► E4 + RQ1-FULL ─► V-H-2 + chuyên gia
                                            ─► owner duyệt T3 ─► E4b ─► E5 ─► viết
        Song song: đối tác dựng demo ASK ngay; demo VERIFY chỉ sau v2-C.
```

---

## B. Các pha

### PREP-1: chuẩn bị, $0 (prompt ở file 05)

- **Vào:** owner đồng ý gửi. Không cần Docker, key hay PREREG.
- **Việc:**
  - T1: collision audit;
  - T2: kiểm số paper và luật tạo W0 của FAB;
  - T3: roster E2 + bảng chi phí (mean/p90/token);
  - T4: nháp split manifest theo luật;
  - T5: pool W0 tăng thêm (metadata);
  - T6: receipt danh sách 23 run bị cờ (AM-4);
  - T7: chụp giá OpenRouter + kiểm năng lực harness (ghim provider, caching, log chi phí).
- **Ra:** `FAB_D4_PREP1_2026-10-07/` + zip.
- **Không:** chấm điểm, replay, gọi LLM.

### E0: một run mới thử nghiệm (≈ $1)

- **Vào:** key T0; P1 đã dừng (agent chạy trong Docker); PREP-1 T7 đã báo cáo năng lực harness.
- **Việc:** 1 run review B1-NEW với terra trên 1 task DEV, qua đúng route sẽ dùng cho E3/E4. Nếu đã quyết dùng Opus thì thêm 1 run Opus. Đo:
  - harness có chạy hết không;
  - provider thực tế;
  - % cached so với FAB (terra 91%, Opus 96%);
  - $ của run so với mean của FAB;
  - ledger ghi đủ cột chưa;
  - danh sách file agent nhìn thấy trong container (không được có rubric/gold/trajectory).
- **Ra:** `E0_SMOKE.md`.
- **Advisor quyết:**
  - đi tiếp;
  - hoặc sửa harness bằng amendment chỉ để sửa caching/routing;
  - hoặc chờ key trực tiếp (B-6).
- **Vì sao trước G2:** nếu không chạy được run mới thì E3/E4 không khả thi. Phải biết điều này khi mới tiêu ≈ $17, không phải ≈ $78.

### E1: độ tin của judge (≈ $2–3.5)

- **Vào:** v2-A đã freeze; key T0; ledger khởi tạo.
- **Vai trò:**

  | Vai trò | Việc |
  |---|---|
  | R0 coordinator | Điều phối, báo cáo |
  | R2 JUDGE | Người viết duy nhất của output judge |
  | R5 AUDITOR | Tính lại độc lập các con số tổng hợp |

- **Việc:**
  - S0 smoke: 20 tiêu chí, chọn endpoint (batch nếu khớp);
  - PRE k = 3 trên 45 W0;
  - flip rate theo style;
  - calibration tổng hợp so với paper (13/45 strict, 87.34 partial);
  - sau khi chốt chính sách cuối: δ_noise và tỉ lệ pseudo-transition.
- **Niêm phong:**
  - kết quả từng task của FINAL → `SEALED_FINAL/`, có sha256 và log truy cập;
  - báo cáo chỉ in số tổng hợp.
- **Gate G1** (advisor quyết):
  - PASS = "không thấy lệch calibration lớn";
  - flip > 10% → chuyển sang k = 3;
  - nếu vẫn không dùng được → `BLOCKED_EVALUATOR`, rẽ sang F-DET (file 02 §E).

### E2: headroom + chẩn đoán (≈ $8–13)

- **Vào:**
  - G1 PASS;
  - v2-B đã freeze;
  - P1 đã dừng (Docker rảnh);
  - receipt AM-4 đã freeze.
- **Phạm vi:** **DEV + PILOT** (≈ 23 task).
  - Reviewer: terra, gpt-5.6-sol, Opus, kimi-k3.
  - Dữ liệu: review công bố + completion attempt-01 và attempt-02.
- **Vai trò:**

  | Vai trò | Việc |
  |---|---|
  | R1 REPLAY | Docker, container |
  | R2 JUDGE | Chấm điểm |
  | R3 ANALYST | CR_B1, KR_B1, FFP, H_CR, FSRM, FBR, OMP; bootstrap theo cluster task |
  | R4 V-H PACKETS | Gói mù cho sinh viên, codebook v2 |
  | R5 AUDITOR | Kiểm độc lập |

- **Luật lộ thông tin:**
  - kết quả từng task của **PILOT** chỉ R3 và advisor xem;
  - người build M ở pha DEV chỉ được xem **số tổng hợp** của PILOT, không xem từng task (file 01 §C1; chống tune M theo PILOT).
- **Gate G2** (advisor quyết):
  - H_CR ≥ 10 pp và cận dưới bootstrap 80% một phía > 0;
  - ≥ 5 tiêu chí FSRM trên ≥ 3 task (tốt nhất ≥ 2 binder);
  - V-H đạt (n ≈ 30 mỗi tầng);
  - backbone = model **rẻ nhất** trong {terra, gpt-5.6-sol} đạt G2.

### DEV: build M và các baseline (≈ $22–25)

- **Vào:** G2 GO; owner duyệt Tầng 1; backbone đã chọn.
- **Dữ liệu:** **chỉ binder DEV.**
- **Vai trò:**

  | Vai trò | Việc |
  |---|---|
  | R6 METHOD | Bước 1 (template FAB), căn hàng Δ theo row-key của grader, adjudicator ẩn nguồn có binder/tool, luật preservation/escalation trên log, schema log |
  | R7 BASELINES | Prompt B2, B4, B4E, B5; script B3 (recalculation, ≤ 1.5 ngày công) |
  | R8 SANDBOX & INTEGRITY | Liệt kê file nhìn thấy từ container (không có rubric/gold/trajectory); ghim provider; đo % cached so với FAB |
  | R0 | Bảng chi phí $ đo được cho từng điều kiện → **ước tính lại T1/T2/T3 cho owner** |

- **Ra:** gói M kèm hash → hai advisor freeze thành **PREREG v2-C**.
  - Sau v2-C, mọi chỉnh sửa M đều phải có amendment và làm mất hiệu lực các kết quả pilot dùng cho gate.

### E3: pilot quyết định đầu tư (≈ $39, +$11 nếu chạy MU exploratory)

- **Vào:** v2-C đã freeze; owner duyệt theo bảng chi phí mới.
- **Dữ liệu:** PILOT (15 task), K = 1.
- **Điều kiện:** B1-NEW, B2, M (bước 1 = FRESH), B4, B4E, B5, B3 (numeric), ablation offline, OMP.
  - Thứ tự chạy **xáo ngẫu nhiên và xen kẽ** theo task, trong cùng cửa sổ thời gian.
  - Provider đã ghim.
- **Vai trò:**

  | Vai trò | Việc |
  |---|---|
  | R9 RUNNER | Chạy các điều kiện |
  | R2 JUDGE | Chấm điểm |
  | R3 ANALYST | Phân tích |
  | R4 | Gói xác nhận cho người: mọi correction/corruption được gán cho M và B1 (census) |
  | R5 AUDITOR | Kiểm độc lập |

- **Gate G3** (advisor quyết, theo file 01 §C8):
  1. CR(M) − CR(B1-NEW) ≥ 10 pp, và ≥ 2 correction thêm đã được người xác nhận, trên ≥ 2 task;
  2. không thêm corruption đã xác nhận (đúng +1 corruption nhẹ → GREY);
  3. không bị baseline nào trong tập dominance Pareto-dominate ở chi phí ≤ 1.2×;
  4. luật tầng numeric;
  5. strict chỉ báo cáo.

### E4: xác nhận trên FINAL (≈ $125 + $6 W0 thêm + $18 RQ1-FULL)

- **Vào:** G3 GO; owner duyệt Tầng 2.
- **Mở niêm phong FINAL theo thủ tục:** ghi hash trước và sau khi mở, kèm thời điểm.
- **Dữ liệu:** FINAL (22 task), K = 2.
- **Điều kiện:**
  - đủ như E3;
  - **cộng M-UNMASKED trên W0 chính thức** (cặp nhân quả cho RQ3, chạy cùng đợt với M).
- **RQ1-FULL:** chấm phần còn lại của 450 review công bố.
- **Human validation:**
  - V-H-2 khoảng 180 mục;
  - tập con chuyên gia 30–40 mục.
- **Thống kê:**
  - ghép cặp theo task;
  - bootstrap theo cluster task;
  - ma trận chuyển trạng thái thô;
  - phân tầng theo loại tiêu chí;
  - kết luận POSITIVE / INCONCLUSIVE / NEGATIVE theo luật đã đăng ký.
- **Cấm:** không chỉnh M, ngưỡng hay prompt sau khi mở niêm phong.

### E4b: transfer (≈ $57)

- **Opus và kimi-k3, mỗi model 12 task FINAL:**
  - bước 1 dùng completion công bố attempt-01 (PUB);
  - adjudication chạy mới;
  - B1 dùng bản công bố, cộng 6 task B1-NEW để đo drift.
- **Judge kiểm tra khác họ** trên một tập con tiêu chí ngữ nghĩa.
- Kết quả được gắn nhãn **screen khái quát hoá**, không phải claim nhân quả.

### E5: risk–coverage ($0)

Tính offline trên log E4: ACCEPT / REPAIR / ESCALATE, AURC. Đây là RQ4, phụ.

### E6: demo (đối tác)

- **Chế độ ASK:** đối tác làm ngay được.
- **Chế độ VERIFY:**
  - dùng M đã freeze;
  - chọn ca demo bằng luật ghi trước, sau E4;
  - có cả một ca escalate hoặc thất bại.

---

## C. Ma trận độc lập (ai được thấy gì)

| Người / phiên | Kết quả từng task DEV | Kết quả từng task PILOT | Kết quả FINAL | Rubric / A2 map |
|---|---|---|---|---|
| Advisor (Claude, Sol) | ✓ | ✓ | chỉ sau v2-C | chỉ để phân tích |
| Phiên build M (DEV) | ✓ | chỉ số tổng hợp | ✗ | ✗ |
| Runner E3/E4 | ✗ (không cần) | ✓ khi chạy | ✓ sau khi mở niêm phong | ✗ |
| Judge / analyst | ✓ | ✓ | ✓ sau khi mở niêm phong | ✓ (là evaluator) |
| Sinh viên chấm V-H | gói mù | gói mù | gói mù | không có trong gói |

---

## D. Lịch dự kiến (INFERENCE; chưa biết ngày bảo vệ)

| Ngày | Việc | Ai |
|---|---|---|
| 10/07 | Owner gửi package này cho Sol; tuỳ chọn gửi PREP-1 cho Luna. **P1 dừng 23:59.** | Owner |
| 10/08 | Sol trả lời → Claude viết nháp v2-A/B, registry, split → Sol duyệt. PREP-1 xong. | Advisor, Luna |
| 10/09 | Freeze v2-A → **E1** (nửa ngày) → G1 | Luna, advisor |
| 10/09–10/10 | Freeze v2-B → **E2** (replay + chấm, 1–1.5 ngày). **10/10: checkpoint governance**, owner ghi một dòng quyết định. | Luna, owner |
| 10/11 | **V-H-1** (≈ 8 giờ mỗi sinh viên) → **G2** | Sinh viên, advisor |
| 10/12–10/14 | **DEV** + ước tính lại chi phí → freeze **v2-C** | Luna, advisor |
| 10/15–10/17 | **E3** + xác nhận bằng người → **G3** | Luna, sinh viên, advisor |
| 10/18–10/23 | **E4** + RQ1-FULL + V-H-2 + chuyên gia | Luna, sinh viên, chuyên gia |
| 10/23–10/25 | **E4b** + E5 | Luna |
| Song song | Demo ASK ngay; demo VERIFY sau 10/14; viết dần chương 1–3 | Đối tác, sinh viên |

**Ghi chú về lịch:**
- Cả chuỗi khoảng 18 ngày nếu không bị chặn.
- Rủi ro trễ lớn nhất:
  - Docker (đã chết 2 lần ngày 10/05);
  - thời gian chấm tay của sinh viên;
  - vòng trả lời giữa các advisor.
- **Owner cần cho biết hạn nộp/bảo vệ** để chọn kịch bản (file 03 §4).
