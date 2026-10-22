# Kế hoạch D4 v2: bản hợp nhất, đã tối ưu chi phí

**Ngày:** 2026-10-07. **Chủ kế hoạch:** Claude.
**Sol:** reviewer, bắt lỗi và đề xuất cải thiện.
**Luna:** executor.
**Owner:** người quyết.

**Trạng thái:** DRAFT chờ Sol review một vòng. Sau đó file này thành nguồn để viết PREREG v2 (A: E1, B: E2–E3, C: freeze M). Không gì ở đây là frozen.

**File này thay thế,** với vai trò bản kế hoạch, cho:
- `FAB_D4_PROPOSAL_2026-10-06/`;
- `FAB_D4_ADVISOR_2026-10-07/`.

Hai package đó vẫn là phụ lục bằng chứng (zip đính kèm).

**Nhãn:**
- **VERIFIED**: tính từ file local, hoặc từ giá công khai OpenRouter đọc ngày 10/07 (không dùng key).
- **REPORTED**: lấy từ báo cáo worker hoặc paper, chưa kiểm lại.
- **INFERENCE**: ước tính.

---

## 1. Bài toán, RQ, claim

**Bài toán.** V(W0, D, P) → (F, W1, a), với a ∈ {ACCEPT, REPAIR, ESCALATE}.
- W0: workpaper do LLM sinh;
- D: binder bằng chứng;
- P: thủ tục.

Rubric của FAB chỉ dùng để đánh giá, không bao giờ là input của V.

**Kết quả chính.** Báo cáo tách riêng, kiểu Pareto, **không** gộp thành một điểm duy nhất:
- **CR** = P(PASS sau | FAIL trước);
- **KR** = P(FAIL sau | PASS trước).

**Câu hỏi nghiên cứu:**

| RQ | Nội dung |
|---|---|
| RQ1 | Review của LLM frontier sửa / bỏ sót / làm hỏng những tiêu chí nào? |
| RQ2 | EIR có tăng CR mà không tăng KR, so với review chuẩn, prompt mạnh, tất định, naive và compute-matched không? |
| RQ3 | Che W0 khi tái dựng có *gây ra* cải thiện không (cặp masked/unmasked chạy mới)? |
| RQ4 | (phụ) Tín hiệu của verifier có hỗ trợ ACCEPT / REPAIR / ESCALATE với risk–coverage hữu ích không? |

**Không claim:**
- ρ ≈ −0.83 là bằng chứng anchoring (chỉ là mô tả, có thành phần âm do cấu trúc phép tính);
- "giải độc lập là ý tưởng mới";
- khái quát hoá sang loại tài liệu hoặc ngành mới (FINAL chỉ là engagement mới cùng template).

---

## 2. Method và các điều kiện

**EIR (UNFROZEN):**
1. Tái dựng độc lập từ template chính thức của FAB.
2. Căn hàng W0 với W_fresh → tập chênh lệch Δ.
3. Adjudication ẩn nguồn, có binder và tool.
4. Chỉ sửa chỗ có bằng chứng ủng hộ.
5. Giữ nguyên phần đúng.
6. Escalate khi không đủ bằng chứng.

**Điều kiện.** Một lượt rút dùng chung: FRESH = bước 1 của M; B4E và M dùng chung Δ.

| ID | Vai trò (bị bỏ thì mất claim nào) | W0 chính thức | W0 thêm |
|---|---|:-:|:-:|
| B1-NEW | Baseline chính | ✓ | ✓ |
| M | Method | ✓ | ✓ |
| FRESH | "Làm lại là đủ?" | ✓ | ✓ (cùng một lượt bước 1) |
| B4E | "Bằng chứng có cần không?" | ✓ | ✓ |
| B2 verify-then-revise | "Chỉ cần prompt tốt?" | ✓ | — |
| B5 compute-matched (review 2 lượt) | "Chỉ là thêm compute?" | ✓ | — |
| B3 tất định (recalculation) | "Chỉ là tính lại số?" (tầng numeric) | ✓ | ✓ |
| M-UNMASKED | RQ3 nhân quả (chỉ ở E4) | ✓ | — |
| Ablation preservation / escalation | Dựng offline từ log | ✓ | ✓ |
| OMP | Chẩn đoán, không phải trần | ✓ | ✓ |

**Đã bỏ:**
- B4 NAIVE-ADJ: B4E đã trả lời câu hỏi về bằng chứng một cách sạch hơn.
- UB oracle-evidence: map của A2 chỉ đáng tin ở mức nhị phân, không ở mức file.

**Luật chi tiết:**
- **Fresh attempt.** Dùng attempt-01. Chỉ thay khi provenance (metadata, quyết trước khi chấm) cho thấy đó là run sinh ra W0; khi đó lấy attempt-02, rồi attempt-03. attempt-02 chỉ là sensitivity. Không bao giờ best-of-N.
- **Instruction parity.** M và M-UNMASKED nhận cùng văn bản hướng dẫn; chỉ workbook đầu vào khác nhau.
- **B5.** Khớp chi phí $ với M không chia sẻ, sai lệch ±20%.
- **B3.** Chỉ footing, công thức và tham chiếu chéo. Dựng trên DEV, giới hạn 1.5 ngày công.

---

## 3. Dữ liệu: split, niêm phong, W0 thêm

**Cấu trúc (VERIFIED):** 6 binder = 2 ngành × 3 engagement. Trong cùng ngành, mọi binder có cùng bộ loại task.

**Split.** Rút bằng seed 20261007, chỉ dùng metadata; luật nằm ở PREP-1 T4.

| Split | Gồm | Số task | Dùng cho |
|---|---|---:|---|
| DEV | 1 manufacturing | 8 | Build, debug |
| PILOT | 1 manufacturing + 1 staffing | 15 | E2, E3, gate |
| FINAL | 1 manufacturing + 2 staffing | 22 | Xác nhận |

**Niêm phong.**
- Hiện chưa có kết quả chấm nào ở mức task (VERIFIED trong closeout P0).
- Từ E1 trở đi, kết quả từng task của FINAL ghi vào `SEALED_FINAL/`, kèm hash và log truy cập.
- Chỉ mở sau khi freeze M (v2-C).
- Phiên build M chỉ xem số tổng hợp của PILOT, không xem từng task.

**W0 thêm (vì power).**
- FINAL có khoảng 34 lỗi, nên chỉ phát hiện được hiệu ứng ≥ 19–24 pp. Thêm 1 W0 mỗi task (K = 2) thì còn khoảng 13–17 pp (INFERENCE).
- W0 thêm được rút từ completion đã công bố, theo đúng luật FAB đã dùng để tạo W0 (PREP-1 xác minh).
- Loại khỏi pool rút:
  - terra và gpt-5.6-sol;
  - run sinh W0 chính thức;
  - run bị cờ integrity;
  - run có replay không TRUSTED.
- **Claim chính** (M vs B1-NEW) dùng K = 2. Các contrast phụ (B2, B5, RQ3) chỉ dùng W0 chính thức.

---

## 4. Các pha và gate

| Pha | Việc | Gate / đầu ra |
|---|---|---|
| **PREP-1** ($0) | Collision audit; kiểm paper và luật W0; roster; chi phí; nháp split; pool W0 thêm; receipt cờ; giá và năng lực harness | Báo cáo + zip |
| **E0** (≈ $1) | 1–2 run mới thử nghiệm: harness chạy được không, route, % cached, ledger, sandbox không lộ rubric | GO / sửa harness (amendment chỉ cho caching/routing) / chờ key trực tiếp |
| **E1** (≈ $2) | Judge: S0 (chọn endpoint, batch nếu khớp); PRE k=3 trên 45 W0; flip rate; calibration tổng hợp; δ_noise | **G1:** strict ∈ [9,17]/44 và partial lệch ≤ 3 pp → "không thấy lệch calibration lớn". Flip > 10% → k = 3. Không dùng được → BLOCKED_EVALUATOR, rẽ F-DET. |
| **E2** (≈ $7, + probe ≈ $5) | DEV + PILOT: review công bố + completion attempt-01/02 của terra, gpt-5.6-sol, Opus, kimi-k3. Tuỳ chọn: **probe gpt-6-luna chạy mới** (§6). V-H-1. | **G2:** H_CR = FFP − CR_B1 ≥ 10 pp; cận dưới bootstrap theo cluster task, 80% một phía, > 0; ≥ 5 tiêu chí FSRM trên ≥ 3 task; V-H đạt. Backbone = model **rẻ nhất** đạt G2 và đạt E0. NO-GO → F-PRES (chỉ khi ≥ 10 corruption đã xác nhận trên ≥ 4 task, có mini-prereg) hoặc F-FLOOR. |
| **DEV** (≈ $24) | Build M, B2, B4E, B5, B3 trên DEV; kiểm sandbox; đo $ thật từng điều kiện → ước tính lại cho owner | Freeze **v2-C** |
| **E3** (≈ $36) | PILOT, K = 1. Thứ tự chạy xáo ngẫu nhiên, xen kẽ; provider đã ghim. | **G3:** (1) CR(M) − CR(B1-NEW) ≥ 10 pp và ≥ 2 correction thêm đã được người xác nhận trên ≥ 2 task; (2) không thêm corruption đã xác nhận (đúng +1 corruption nhẹ → GREY; ≥ 2, hoặc có corruption nghiêm trọng → NO-GO); (3) không bị baseline nào trong {B1-NEW, B2, B3, B4E, FRESH, B5} Pareto-dominate ở chi phí ≤ 1.2×; (4) luật tầng numeric; strict chỉ báo cáo. GREY → đúng một lượt lặp đã đăng ký. |
| **E4** (≈ $96) | Mở niêm phong FINAL: điều kiện như §2, M-UNMASKED trên W0 chính thức. RQ1-FULL: chấm cả 10 reviewer công bố. V-H-2 + tập con chuyên gia. | POSITIVE / INCONCLUSIVE / NEGATIVE theo CI. Không chỉnh gì sau khi mở. |
| **E4b** (≈ $41) | Transfer: Opus 8 task + kimi-k3 12 task (bước 1 dùng PUB, adjudication chạy mới, đo drift). Judge khác họ kiểm một tập con. | Screen khái quát hoá; không phải claim nhân quả |
| **E5 / E6** ($0) | Risk–coverage offline; demo của đối tác (VERIFY dùng M đã freeze, có cả một ca escalate hoặc thất bại) | — |

**Human validation:**
- n ≈ 30 mỗi tầng (n = 20 đòi 17/20 mới qua cận dưới 70%); census nếu tầng có dưới 30 mục.
- 2 sinh viên chấm, có bước hoà giải; thêm 1 chuyên gia chấm 30–40 mục.
- Thiếu mẫu → `SAMPLE_INCONCLUSIVE`.

**Thống kê:**
- ghép cặp theo task;
- bootstrap theo cluster task;
- ma trận chuyển trạng thái thô;
- phân tầng theo loại tiêu chí và theo touched / untouched;
- noise của judge chỉ là sai số đo, **không** phải biên an toàn. Ràng buộc an toàn là KR_M ≤ KR_B1, kèm CI.

---

## 5. Vì sao cần nhiều điều kiện như vậy

Mỗi điều kiện chặn đúng một câu phản biện của hội đồng. Bỏ điều kiện nào thì mất claim tương ứng:

| Bỏ | Mất |
|---|---|
| B2 | Không chứng minh được M hơn "một prompt tốt" |
| B5 | Không chứng minh được M hơn "chỉ thêm compute" |
| B4E | Không chứng minh được "bằng chứng là thành phần chịu lực" |
| B3 | Không chứng minh được M hơn "tính lại số bằng Python" |
| M-UNMASKED | Mất RQ3 (nhân quả), tức mất C5 |

**Phần đã cắt so với bản 10/07 sáng:**
- B4;
- UB oracle-evidence;
- B2, B5 và MU trên W0 thêm;
- Opus giảm từ 12 xuống 8 task;
- MU exploratory ở E3;
- judge chuyển sang batch.

Tổng giảm khoảng **28%** mà không mất claim nào, chỉ mất một phần power của các contrast phụ.

---

## 6. Model: đổi sang model Trung Quốc hoặc model mới có rẻ hơn không?

### 6.1 Giá một run, không phải giá một token, mới là thứ quyết định (VERIFIED)

| Model | Giá in / out / cache ($ / 1M token) | $/run review trong FAB (mean) | Prompt token mỗi run |
|---|---|---:|---:|
| gpt-5.6-terra | 2 / 12 / 0.2 | **0.35** | 0.6M |
| deepseek-v4.1-flash | 0.05 / 0.6 / 0.005 | 0.33 | **10.9M** |
| kimi-k3 | 0.62 / **15** / 0.43 | 0.55 | 0.9M |
| glm-5.2 | 0.17 / 7.2 / 0.16 | 0.73 | 2.9M |
| gpt-5.6-sol | 2 / 10 / 0.2 | 0.95 | 0.8M |
| claude-opus-5-5 | 4 / 20 / 0.2 | 2.73 | 4.0M |

**Kết luận:**
- Model Trung Quốc rẻ hơn **trên mỗi token**, nhưng dùng nhiều token hơn rất nhiều. Ví dụ deepseek-flash đọc gấp 18 lần terra.
- **Trên mỗi run, không model Trung Quốc nào trong FAB rẻ hơn terra đáng kể.**
- deepseek còn có thêm hai vấn đề:
  - 15/45 run review công bố của nó dò rubric;
  - mỗi run mất khoảng 22 phút.

### 6.2 Model mới

- **"v4.1 pro":** không có trên OpenRouter (VERIFIED 10/07). Chỉ có `deepseek-v4-pro(-0813)` và alias `~deepseek-pro-latest`.
- **gpt-6.1-sol:** cùng giá in/out với gpt-5.6-sol, chỉ cache rẻ hơn ($0.1 so với $0.2). Có thể rẻ hơn khoảng 10–20% mỗi run (INFERENCE).
- **Opus 5.5:** rẻ hơn Opus 5 khoảng 20% ($4/$20 so với $5/$25), nhưng kế hoạch **đã dùng sẵn** Opus 5.5, nên không có thêm khoản tiết kiệm nào.

**Cái giá chung khi đổi sang model ngoài FAB:**
- mất dữ liệu công bố: E2 phải chạy mới;
- không còn so được với paper;
- token behaviour chưa biết.

### 6.3 Khoản tiết kiệm lớn thật sự có thể có: probe gpt-6-luna làm backbone (tuỳ chọn)

- **Giá:** $0.10 / $0.50 / $0.01, khoảng 1/20 giá terra trên mỗi token.
- **Probe:** ở E2, chạy mới review + completion trên DEV + PILOT, khoảng 46 run, ≈ $3–6 (INFERENCE).
- **Nếu nó đạt G2 và E0,** chi phí agent của E3/E4 có thể giảm khoảng 70–90%.
- **Rủi ro:**
  - cùng họ với judge gpt-5.6-luna, nên judge khác họ trở thành bắt buộc;
  - không phải model trong FAB;
  - có thể quá yếu, khi đó không có headroom.
- **Luật:** backbone = model rẻ nhất trong {gpt-6-luna (probe), terra, gpt-5.6-sol} đạt G2. Nếu chọn gpt-6-luna thì E4b (transfer sang Opus) là bắt buộc, để chứng minh method còn giá trị trên model frontier.

### 6.4 Roster cuối

| Vai trò | Model |
|---|---|
| Backbone | Theo G2 (ở trên) |
| Transfer frontier (Mỹ) | Opus 5.5 |
| Transfer Trung Quốc | kimi-k3 (0 cờ, effort medium); dự phòng glm-5.2 |
| Debug đường ống DEV | deepseek-v4.1-flash, chỉ để debug |
| Judge | gpt-5.6-luna (dùng `:batch` nếu S0 khớp) |
| Judge kiểm tra | 1 model không phải OpenAI |

Trục Mỹ / Trung Quốc chỉ phục vụ khái quát hoá và chi phí (RQ1-FULL + hình Performance vs Cost). Nó **không** là câu hỏi nghiên cứu.

---

## 7. Ngân sách đã tối ưu (INFERENCE, ±50%)

| Tầng | Gồm | Backbone terra | Backbone gpt-5.6-sol |
|---|---|---:|---:|
| T0 | E0 + E1 + E2 (+ probe luna ≈ $5) | ≈ 10 (+5) | ≈ 10 (+5) |
| T1 | DEV + E3 | ≈ 59 | ≈ 140 |
| T2 | E4 + W0 thêm + RQ1-FULL | ≈ 96 | ≈ 226 |
| T3 | Opus 8 + kimi 12 + judge kiểm tra | ≈ 41 | ≈ 41 |
| **Tổng** | | **≈ 206** | **≈ 417** |
| **Cộng 15% dự phòng** | | **≈ 237** | **≈ 480** |

**Ghi chú:**
- Nếu judge không dùng được batch: cộng khoảng $20.
- Nếu gpt-6-luna đạt G2: tổng có thể còn khoảng $90–120.
- Tiền mở theo gate. Phần chi trước khi biết EIR sống hay chết (T0 + T1, backbone terra) khoảng **$69**.

**Kiểm soát chi:**
- một `COST_LEDGER.csv` duy nhất;
- trần mỗi pha = ước tính × 1.25; dừng ở 80% để báo;
- mỗi tầng một key có hạn mức cứng, owner đặt qua biến môi trường;
- ghim provider;
- giữ caching (sửa lỗ hổng Opus qua OpenRouter);
- lỗi provider: chạy lại một lần;
- sau DEV, ước tính lại toàn bộ bằng số đo thật;
- thiếu tiền thì cắt W0 thêm trước, không bao giờ cắt điều kiện bắt buộc.

---

## 8. Owner cần quyết

| # | Quyết định | Khuyến nghị |
|---|---|---|
| 1 | Trần ngân sách | ≈ $240 (terra, đã gồm dự phòng), mở theo tầng |
| 2 | Nạp tiền, tạo key Tầng 0 với hạn mức $20 | Ngay. Số dư cũ ≈ $5.7. |
| 3 | Key OpenAI/Anthropic trực tiếp | Nên có: giải parity của judge (R13), cùng route với FAB, Opus giữ caching |
| 4 | Probe gpt-6-luna (≈ $5) | Có |
| 5 | Nếu chỉ gpt-5.6-sol đạt G2 | Chọn trước: (a) ≈ $480; (b) K = 1 ≈ $430; (c) dừng ở thesis sàn |
| 6 | Người chấm chuyên gia (≈ 3 giờ) | Có |
| 7 | Ngày bảo vệ | Cần biết để chốt lịch (chuỗi khoảng 18 ngày) |
| 8 | Gửi thầy bản một trang | Trước khi chi T1 |
| 9 | Một dòng cho checkpoint 10/10 | "#4 PRIMARY; FinchAudit là backup" |

---

## 9. Sau khi Sol review

Claude viết, mỗi file một người viết:
- `PREREG_V2_A_E1.md`;
- `PREREG_V2_B_E2.md`;
- `BASELINE_REGISTRY_V2.md`;
- `SPLIT_MANIFEST_DEV_PILOT_FINAL.json` (từ nháp của PREP-1).

Sol bắt lỗi một vòng → hai bên ký → freeze → Claude viết prompt Luna cho E0/E1/E2. Toàn bộ theo pipeline ở `D:\GRADUATION_THESIS\FAB_D4_PIPELINE\00_PIPELINE_D4.md`.
