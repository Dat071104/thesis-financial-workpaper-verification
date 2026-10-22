# Kế hoạch thực nghiệm, gate, ngân sách, rủi ro, delta cho PREREG v2

**Ngày:** 2026-10-06. **Trạng thái:** DRAFT. Mọi ngưỡng ở đây chờ Sol duyệt, rồi đóng băng trong PREREG v2 **trước** lần gọi judge đầu tiên.
**Gửi:** Sol và owner.
**Nhãn:** chi phí đều là INFERENCE, trừ khi ghi VERIFIED.

---

## A. Thứ tự và phụ thuộc

```
[now] PREP-0 ($0: collision audit + roster)  ─┐
      Sol duyệt 01–05 (1 vòng)               ─┼─► PREREG v2-A (luật E1) ─► E1 ─┐
      Owner: D1 key + quyết Tầng 0           ─┘                                │
      Owner → thầy: file 03                                                    │
[10/07 23:59] P1 dừng → Docker rảnh ─► replay ~360 run cho E2 ─────────────────┤
                                       PREREG v2-B (luật E2–E3) ───────────────┤
                                                                               ▼
                                       E2 (chẩn đoán + headroom) + V-H-1 ─► G2
                                       G2 GO   → build M trên binder DEV → E3a ─► G3 → E3b → E4 → E4b → E5
                                       G2 NO-GO→ floor thesis (O1+O2+O5) + quyết định của advisor
```

## B. Các bước

### E1: noise judge + calibration

**Chi phí:** $1.7 (batch) – $3.3 (standard). Không cần Docker; recalc cache của W1 đã có.

**Nội dung** (giữ PREREG v0 §3, đã sửa các defect R13, R15, R19, R21, R22):
- S0: 20 tiêu chí, chọn endpoint.
- PRE: k = 3 trên 340 request của 45 W0.
- Đo flip rate theo style.
- Calibration so với paper: 13/45 strict; 87.34 partial.

**Gate G1:**
- **PASS** khi strict theo đa số ∈ [9,17]/44 và partial lệch ≤ 3 pp.
- Ngược lại: **STOP**, escalate về parity.
- Flip rate một lượt > 10% trên tiêu chí ổn định → mọi request POST thay đổi được chấm k = 3. Chi phí tăng, nhưng không dừng.

### E2: chẩn đoán có điều kiện theo năng lực + headroom (RQ1)

**Chi phí:** $5–16. Cần Docker cho replay. Chi phí agent $0.

**Reviewer:** terra, sol, opus.

**Replay** (cohort và luật trust như PREREG v0 §2):

| Nhóm | Số run |
|---|---:|
| Review của terra | 45 |
| Review của sol | 45 |
| Review của opus | đã xong (A1: 45) |
| Completion attempt-01 + attempt-02 của 3 model | 270 |

**Chấm:**
- Review: POST với sequential confirmation như v0.
- Completion: lượt 1; nếu khác đa số PRE của W0 thì thêm 2 lượt và lấy đa số 3.

**Đầu ra:**
- CR_B1, KR_B1, FFP, KBM, FBR, OM, theo reviewer và theo layer;
- bảng "review vs tự làm" ở mức tiêu chí, đặt cạnh F1 của file 01.

**V-H-1** (2 sinh viên, ≈ 60 mục, chấm mù), lấy mẫu từ ba tầng:
- z⁰=0 ∧ z^C=1;
- z⁰=0 ∧ z^R=0;
- z⁰=1 ∧ z^R=0.

**Gate G2 (DRAFT)**, xét cho r ∈ {terra, sol}:
- **G2-a headroom:** FFP(r) − CR_B1(r) ≥ 0.10, và cận dưới bootstrap theo task-cluster (một phía, 80%) > 0.
  - Dùng 80% chứ không 95%: đây là quyết định "có chi tiền build không", không phải claim.
- **G2-b trần:** strict của OM(r) − strict của B1(r) ≥ 10 pp.
- **G2-c validity:** precision V-H-1 ≥ 70% trên hai tầng z⁰=0.
- **GO:** backbone r* = model rẻ nhất trong {terra, sol} pass cả a, b, c.
- **NO-GO:** floor thesis. Nếu KR_B1 ≥ 2δ, advisor xét thêm một method chỉ nhắm preservation (H-C), quyết định riêng.
- Opus: mô tả cho RQ1 và để lập kế hoạch E4b; không dùng để quyết G2.

### Build M (chỉ khi G2 GO)

**Chi phí:** $5–8.

**DEV/TEST:**
- 1 binder chọn bằng seed 20261007, sau khi freeze v2-B, làm **DEV**.
- 5 binder còn lại là **TEST**.

**Gỡ lỗi pipeline:**
- Debug bằng backbone rẻ (deepseek-flash: completion $0.11 VERIFIED).
- Kiểm lần cuối trên r* với DEV.

**Freeze trước E3a:**
- prompt M;
- luật căn hàng;
- luật preservation/escalation;
- schema log.

Chỉnh sửa sau thời điểm này đều phải ghi amendment và chạy lại toàn bộ E3a.

### E3a: pilot (RQ2)

**Chi phí:** $13–15.

**Task pilot:** 12 task TEST, stratified theo binder/loại workpaper, seed 20261008:
- 9 task W0 fail strict;
- 3 task W0 pass strict (clean negative, để đo KR / over-flagging).

**Điều kiện:**
- M (NEW, chỉ adjudication);
- B1 (PUB; thêm NEW trên 6 task để đo drift);
- B2 (NEW);
- B3 (PUB);
- B4 (NEW);
- A4 và A5 (OFF);
- UB1.

**Gate G3 (DRAFT)** trên 12 task:
- **GO** khi đạt cả bốn điều kiện:
  1. CR(M) − CR(B1) ≥ max(10 pp, 0.5 × [FFP − CR_B1] tính trên cùng 12 task);
  2. KR(M) ≤ KR(B1) + δ;
  3. Net(M) > Net(B4), tức không phải glue;
  4. strict(M) ≥ max(strict B1, B2, B3).
- **GREY:**
  - điều kiện 1 chỉ đạt ≥ 5 pp; hoặc
  - đúng một trong các điều kiện 2–4 trượt với biên ≤ 1 task hoặc ≤ 2 tiêu chí.

  Khi đó chạy lượt 2 cho M (completion attempt kế tiếp + adjudication mới) và cho B1 (NEW) trên cùng 12 task, rồi quyết trên dữ liệu gộp.
- **KILL:** các trường hợp còn lại. Kết quả âm vẫn được viết vào thesis (floor + "vì sao độc lập không giúp").
- Cảnh báo power: 12 task ≈ 15–20 lỗi. G3 chỉ là quyết định đi tiếp, không phải claim.

### E3b: test nhân quả cho anchoring

**Chi phí:** ≈ $9–10. Chỉ chạy khi G3 GO.

So A1 M-UNMASKED với M trên cùng 12 task. Không có gate. Kết quả thuộc C-MECH.

### E4: kết quả chính

**Chi phí:** $45–75.

**Trên mọi task TEST (≈ 37):**
- M, B2, B4 (NEW);
- B1, B3 (PUB; B1 NEW nếu drift vượt noise);
- A4 và A5 (OFF).

**Trên tập con 20 task:**
- A1 (nâng từ 12 lên 20);
- B5 compute-matched.

A2 (source-blind) là tuỳ chọn.

**V-H-2:** ≈ 100 mục, theo PREREG v0 §3, đã sửa R31/R32.

### E4b: transfer sang model mạnh

**Chi phí:** $15–35.

Opus hoặc sol, 10–15 task TEST. Bước 1 của M dùng completion PUB của chính model đó, bước 3 chạy NEW. B1 và B3 là PUB.

### E5: RQ3

**Chi phí:** ≈ $0.

Risk–coverage và AURC, offline, trên log của E4. Tín hiệu:
- |Δ|;
- mức bằng chứng;
- loại tiêu chí suy từ phần nhìn thấy được.

### E6: demo

**Chi phí:** $0 cho tới khi tích hợp.

Do sinh viên B làm. Gồm chế độ ASK và VERIFY trên binder FAB. Không dùng rubric trong pipeline.

## C. Ngân sách theo tầng

| Tầng | Bước | Ước tính | Mở khoá |
|---|---|---:|---|
| 0 | E1 + E2 + V-H-1 | **$7–19** | G2: build hay floor |
| 1 | Build M + E3a + E3b | **$25–35** | G3: method sống hay chết |
| 2 | E4 + V-H-2 | **$45–75** | Kết quả chính RQ2 |
| 3 | E4b | **$15–35** | Phản biện "model mạnh" |
| | **Tổng** | **≈ $95–165** (trung tâm ≈ $125) | |

**Cơ sở:**
- Judge (REPORTED, A3): ≈ $1.10 cho mỗi lượt chấm 45 workbook ở endpoint standard, giả định 1000 output token/call. Batch bằng một nửa.
- Chi phí agent (VERIFIED, tôi tự tính từ trajectory):

  | Model | Completion ($/run) | Review ($/run) |
  |---|---:|---:|
  | terra | 0.39 | 0.34 |
  | sol | 0.91 | 0.86 |
  | opus | 2.85 | 2.39 |
  | deepseek-flash | 0.11 | 0.31 |

- Chi phí adjudication của M ≈ 0.3–0.4 $/task với terra (INFERENCE, chưa đo).
- Giá OpenRouter hiện tại có thể khác giá FAB dùng.

**Cách cắt chi phí, theo thứ tự ưu tiên:**
1. dùng judge batch nếu S0 pass;
2. E2 dùng 1 lượt completion thay vì 2;
3. B5 và A1 chỉ chạy trên 20 task;
4. bỏ A2 và B6;
5. E4b chọn sol thay vì opus.

**Không bao giờ cắt:** E1, V-H, B3, B4. Đây là các baseline chống glue.

## D. Luật đăng ký trước mới cho PREREG v2 (ngoài file 04)

1. **Hai phần:**
   - **v2-A** (luật E1) có thể freeze ngay khi Sol đồng ý các sửa R13, R15, R19, R21, R22.
   - **v2-B** (E2–E4) freeze sau khi Sol trả lời file 01 §F.
2. Luật chọn lượt completion: file 04 §4.
3. DEV/TEST theo binder, seed 20261007. Pilot: 9 fail + 3 pass, seed 20261008.
4. Toàn bộ G1, G2, G3 như trên. Luật GREY → lượt 2.
5. Log bắt buộc của M (file 04 §2). A4 và A5 được dựng offline bằng luật đăng ký trước.
6. Hạch toán chi phí: tách PUB và NEW. Báo cáo cả "chi phí tương đương nếu chạy mới bước 1".
7. Giả thuyết mới, thay H-A, H-B, H-C cũ:
   - **H1 (KBM):** KBM(r) ≥ 0.30 cho ít nhất 2/3 reviewer. Mô tả, có CI.
   - **H2 (C-MECH):** CR(M) > CR(A1).
   - **H3 (C-PRES):** KR(M) < KR(A4).
   - H-A (inspection) giữ dạng phân tích phụ; không phải gate.
8. Nhiều điều kiện chạm nhiều cell (touch-rate) → báo cáo CR/KR tách theo touched / untouched.
9. **Tầng "W0 tự sinh":** task mà W0 do chính reviewer/backbone sinh ra được báo cáo tách riêng.
   - Linkage phải được xác nhận bằng replay (cell-diff = 0).
   - Screen của A1 chỉ là ứng viên: sol 5, terra 4 trên 24 screen tự tin.

## E. Xử lý 23 defect của PREREG v0/v1 (theo `PREREG_READINESS.md`)

| Rule | Xử lý trong v2 | Cần cho |
|---|---|---|
| R13 parity judge | Không có key Responses API chính thức → **không** đo parity trực tiếp. Calibration E1 là bằng chứng gián tiếp. Mọi verdict gắn nhãn "judge qua route OpenRouter". | E1 |
| R15 thời gian batch | Dùng bản sửa nháp của R2: tính từ lúc submit đến lúc assemble xong; không hoàn tất trong 900 s = fail | E1 |
| R19 retry và slot | Dùng bản sửa nháp: mỗi repeat = 1 verdict hợp lệ sau tối đa 1 retry; dưới 2 phiếu đồng ý thì không có đa số và báo cáo riêng | E1 |
| R21 style tag | Hai trục nhị phân: content style (numeric/date vs semantic, theo regex của W1) và shape (full_table vs cell). Layer của A2 là trục phân tầng thứ ba. | E1, E2 |
| R22 dải calibration | Giữ [9,17]/44 và ±3 pp. Ghi derivation: 13/45 → kỳ vọng 12.7/44; SD nhị thức ≈ 3.0, nên dải ≈ ±1.4 SD. | E1 |
| R26 FN dự phóng | Dùng bản sửa nháp: gắn nhãn model-based, viết công thức, không gọi là "đo được" | E2 |
| R31, R32 V-H | Dùng bản sửa nháp: gói bằng chứng mù, codebook, κ theo mục, precision = xác nhận / mẫu. Tách hai đợt V-H-1 (E2) và V-H-2 (E4). | E2 |
| R34, R35, R37, R38 mẫu số | Dùng bản sửa nháp: mẫu số = cặp đã chấm; UNSCORED báo cáo riêng; strict/partial có luật eligibility riêng | E2 |
| R43, R46 | Dùng bản sửa nháp (tier W2 bị thay thế; "khoảng proxy" thay cho "cận") | Phụ |
| R48, R50, R51 | Thay bằng H1, H2, H3 (§D7). H-A là phân tích phụ. | E2, E3 |
| R56, R59 absorption | Không còn là gate (ODEV đã hạ). Nếu báo cáo thì freeze tham số BM25. | Phụ |
| R62, R63, R64 codebook | Chỉ cần layer để phân tầng. Role tag và anchor độ tin cậy chỉ khi báo cáo phân tích mức file. | Phụ |
| R66 AM-3 | Bỏ khỏi critical path. Chỉ cần nếu báo cáo inspection. | Phụ |

Tổng 23 rule:
- **Thiết yếu cho E1–E2 (15 rule):** R13, R15, R19, R21, R22, R26, R31, R32, R34, R35, R37, R38, R48, R50, R51.
- **Phụ (8 rule):** R43, R46, R56, R59, R62, R63, R64, R66. Phụ vì phân tích inspection/ODEV đã hạ cấp.

## F. Lịch đề xuất (kế hoạch, chưa phải cam kết)

| Ngày | Việc |
|---|---|
| 10/07 | Sol trả lời. Owner xử lý D1 (key + limit), quyết Tầng 0, gửi thầy file 03 (sau khi Sol OK). Luna chạy PREP-0 ($0). |
| 10/07 23:59 | P1 dừng. **Không đụng Docker trước giờ này.** |
| 10/08 | Freeze v2-A → Luna chạy E1. Freeze v2-B. |
| 10/08–10/09 | Replay cho E2 (~2–3 giờ Docker) → chấm E2. Sinh viên làm V-H-1 (~2–3 giờ). |
| 10/10 | **G2.** Trùng checkpoint governance 10/10: owner ghi quyết định. |
| 10/10–10/13 | Nếu GO: build M (DEV) → E3a → G3 → E3b |
| ~10/14 | Chốt method/title. Lên kế hoạch E4 theo ngân sách. |

## G. Risk register

| # | Rủi ro | Mức | Giảm thiểu |
|---|---|---|---|
| 1 | Nhiễu judge ≥ hiệu ứng | Cao | E1, k=3, sequential confirmation, V-H, δ trong ràng buộc KR |
| 2 | Replay completion/review sai trạng thái (≈ 75% sạch ở Gate −1) | Cao | Trust tier; cohort chính; báo cáo coverage; luật chọn lượt kế tiếp |
| 3 | Docker hỏng / xung đột P1 | Trung bình | Chờ P1 dừng; image nhẹ; không restart daemon |
| 4 | Thiếu tiền sau Tầng 0 | Cao | Phân tầng; floor đã hoàn chỉnh ở Tầng 0 |
| 5 | Collision (CoVe factored, MT-Bench reference-guided, công trình 2026 chưa biết) | Trung bình | PREP-0; claim novelty theo F4 |
| 6 | Bị phê là "glue" | Trung bình | B3, B4, B5, UB1; Δ có cấu trúc; ablation offline |
| 7 | Overfit M vào dữ liệu | Trung bình | Tách DEV/TEST; freeze trước E3a |
| 8 | Power thấp (≈ 60–80 lỗi) | Cao | Paired, cluster bootstrap; pilot = go/no-go; E4 trên toàn TEST; KR có power hơn |
| 9 | Drift PUB vs NEW | Trung bình | B1 NEW trên 6 task |
| 10 | Căn hàng W0 vs W_fresh khó (agent thêm/bớt dòng) | Trung bình | Dùng luật row-key của grader; xử lý trên DEV |
| 11 | Bị scoop (tác giả FAB có sẵn dữ liệu) | Thấp–TB | Đi nhanh; kết quả E2 tự nó đã là một phát hiện viết được |
| 12 | Thời gian sinh viên cho V-H (≈ 160 mục) | Trung bình | Lên lịch sớm; codebook ngắn |
| 13 | Key / permission | Trung bình | Owner set biến môi trường cho phiên Luna; không dán key vào prompt/chat |
