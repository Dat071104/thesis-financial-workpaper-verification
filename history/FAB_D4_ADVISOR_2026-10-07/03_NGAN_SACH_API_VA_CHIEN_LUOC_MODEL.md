# Báo cáo ngân sách: API call, tiền đi đâu, phân bổ tối ưu, chọn model Mỹ / Trung Quốc

**Ngày:** 2026-10-07. **Người viết:** Claude (co-advisor). **Gửi:** owner (chính), Sol, và Luna (khi đã có PREREG v2).
**Nhãn:**
- **VERIFIED**: tôi tự tính hôm nay từ `FAB_GATE_M1_2026-10-05\W2\review_inspection.csv` (450 run review công bố, cột `cost_usd`, token, cached token) và từ số completion đã tính hôm 10/06.
- **REPORTED**: từ báo cáo worker.
- **INFERENCE**: ước tính, sai số có thể ±50%. Mô hình chi phí nằm ở `costmodel.py` trong scratchpad của Claude, và được tóm tắt đủ ở đây để kiểm lại.

---

## 0. Tóm tắt

1. **Khuyến nghị: kịch bản Standard với backbone gpt-5.6-terra** ≈ **$285**, cộng 20% dự phòng ≈ **$340**.
   - Lean ≈ $200.
   - Full ≈ $475.
2. **Không phải chi hết một lần.** Tiền được mở theo gate:
   - trước G2 tối đa ≈ **$17**;
   - trước G3 cộng dồn tối đa ≈ **$78**.

   Nếu EIR chết ở G2 hoặc G3, tổng thiệt hại ≤ $78, và thesis vẫn còn sàn khoảng 7.5–8.5 (file 02 §F).
3. **Biến số đắt nhất là backbone, không phải số thí nghiệm.** Nếu G2 buộc dùng gpt-5.6-sol thay terra, Standard thành ≈ $545, hay ≈ $655 kể cả dự phòng. Owner nên quyết chính sách cho trường hợp này **trước** G2 (§10, B-3).
4. **Tiền đi đâu:** khoảng 75% là agent chạy mới, khoảng 25% là judge chấm điểm.
   - Theo mục đích: 27% mua quyết định (gate), 53% mua bằng chứng xác nhận (E4), 20% mua độ bền (transfer, judge khác họ).
5. **So sánh Mỹ / Trung Quốc gần như miễn phí ở tầng mô tả.** Chấm lại review đã công bố của cả 10 reviewer chỉ tốn tiền judge (≈ $18 phần còn lại sau E2). Phần method transfer:
   - Opus (Mỹ) ≈ $43;
   - kimi-k3 (Trung Quốc) ≈ $10.
6. **Số dư hiện tại không đủ cho Tầng 0.** REPORTED 10/06: còn ≈ $5.70, giới hạn key $4. Owner phải nạp tiền và đặt key trước E1.

---

## 1. Tiền đi đâu: bốn loại chi

| Loại | Gồm | Tốn API? | Tỉ trọng (Standard) |
|---|---|---|---:|
| **(a) Agent chạy mới (NEW)** | Các run của B1-NEW, B2, M (fresh + adjudication), B4, B4E, B5, M-UNMASKED, transfer. Chạy trong harness chính thức của FAB (Docker) qua OpenRouter. | Có | ≈ 75% |
| **(b) Judge chấm điểm** | gpt-5.6-luna chấm từng workbook: PRE (W0), POST (mọi điều kiện), PUB đã replay | Có | ≈ 25% |
| **(c) Không tốn API** | Replay trajectory công bố (Docker local); ablation offline từ log; B3 script; OMP; human validation; executor Luna | Không | 0 |
| **(d) Dự phòng** | Lỗi provider, chạy lại theo luật, giá thay đổi, ước tính sai | — | +15–20% |

**Ghi chú:**
- Executor Luna (gpt-6-luna trên Codex) **không tính** vào ngân sách API này, nếu Codex chạy bằng gói của owner (INFERENCE, owner xác nhận).
- Chi phí thời gian người làm được tính riêng ở §3.

---

## 2. Đơn giá

### 2.1 Chi phí một run review trong FAB (VERIFIED, 45 run mỗi model)

| Model | Hãng / khu vực | Median $ | **Mean $** | p90 $ | Cached % | Thời gian median | Cờ integrity |
|---|---|---:|---:|---:|---:|---:|---:|
| gpt-5.6-terra | OpenAI / Mỹ | 0.34 | **0.35** | 0.45 | 91% | 1.8 phút | 0 |
| deepseek-v4.1-flash | DeepSeek / Trung Quốc | 0.31 | **0.33** | 0.47 | 86% | 22.3 phút | **15** |
| kimi-k3 | Moonshot / Trung Quốc | 0.51 | **0.55** | 0.84 | 92% | 4.5 phút | 0 |
| glm-5.2 (effort high) | Zhipu (Z.ai) / Trung Quốc | 0.68 | **0.73** | 1.09 | 90% | 11.9 phút | 0 |
| gpt-5.6-sol | OpenAI / Mỹ | 0.86 | **0.95** | 1.37 | 92% | 3.6 phút | 0 |
| grok-4.6 | xAI / Mỹ | 1.79 | **1.90** | 2.61 | 90% | 8.7 phút | 2 |
| gemini-3.8-flash | Google / Mỹ | 2.04 | **2.21** | 3.73 | 79% | 26.0 phút | 6 |
| claude-opus-5-5 | Anthropic / Mỹ | 2.39 | **2.73** | 4.24 | 96% | 8.2 phút | 0 |
| gpt-6-astra | OpenAI / Mỹ | 2.84 | **2.98** | 4.09 | 93% | 7.0 phút | 0 |
| muse-spark-1.3 | Meta / Mỹ | không có giá trong trajectory | — | — | 62% | 5.1 phút | 0 |

**Chi phí một run completion (median, VERIFIED 10/06):**

| Model | $/run |
|---|---:|
| terra | 0.39 |
| gpt-5.6-sol | 0.91 |
| opus | 2.85 |
| kimi | 0.53 |
| glm | 0.56 |
| deepseek-flash | 0.11 |

PREP-1 sẽ tính mean và p90 cho completion.

**Ba điều rút ra:**
1. **Lập ngân sách bằng mean, không bằng median.** Mean cao hơn median 3–15% (đuôi dài). Ước tính 10/06 dùng median nên đã thấp.
2. **Caching đã nằm sẵn trong giá FAB:** 86–96% prompt token là cached.
   - Run mới **bắt buộc giữ caching**. Nếu provider hoặc route không cache, chi phí agent có thể tăng nhiều lần, vì một review của terra có khoảng 600k prompt token.
   - DEV phải đo tỉ lệ cached trước E3. Đây là **rủi ro ngân sách số 1** (INFERENCE).
   - **Lỗ hổng cụ thể (VERIFIED trong code harness `llms.py`):**
     - FAB gọi `gpt-*` và `claude-*` trực tiếp từ nhà cung cấp.
     - `cache_control` chỉ được bật khi tên model bắt đầu bằng `claude-` hoặc `anthropic/`.
     - Gọi Opus qua `openrouter/anthropic/…` sẽ **không có cache**, trừ khi sửa harness hoặc dùng key Anthropic trực tiếp.
     - Con số ≈ $43 cho transfer Opus ở dưới **giả định đã xử lý được caching**.
     - **E0** (một run thử ≈ $1, file 04) phải kiểm việc này trước khi tiêu tiền thật.
3. **Đơn giá là giá thời FAB chạy (tháng 9).** PREP-1 chụp giá OpenRouter hiện tại. Nếu chênh > 20%, ước tính lại.

### 2.2 Judge

- **Giá:** gpt-5.6-luna ≈ **$0.024 cho mỗi lượt chấm một workbook** (REPORTED A3: ≈ $1.10 cho 45 workbook ở endpoint standard, giả định khoảng 1000 output token/call).
- **Chi phí trung bình mỗi workbook mới:** ≈ **$0.05**. Gồm 1 lượt chấm, cộng k = 3 cho các request ngữ nghĩa có thay đổi, trừ phần được fingerprint miễn chấm (INFERENCE).
- Endpoint batch, nếu dùng được (smoke test S0 ở E1), giảm khoảng 40–50% phần judge.

### 2.3 Hệ số cho các điều kiện chưa từng chạy (INFERENCE; DEV sẽ đo lại)

| Điều kiện | Chi phí so với một run review của cùng backbone |
|---|---|
| B2 verify-then-revise | ≈ 1.2× |
| M adjudication (có binder + tool) | ≈ 0.75× (khoảng 0.5–1.0) |
| B4 NAIVE-ADJ (một call, không tool) | ≈ 0.08× |
| B4E (pipeline của M, không bằng chứng) | ≈ 0.25× |
| B5 compute-matched | 2× |
| M bước 1 (= FRESH) | = 1 run completion |
| M-UNMASKED | 1 run completion + 0.75× |

**Hệ quả với terra:** M không chia sẻ ≈ 0.42 + 0.26 = **$0.68**, tức ≈ 1.9 × B1 ($0.35). Vì vậy B5 phải vào ngay E3.

---

## 3. Bản đồ API call theo pha (Standard, backbone terra)

"Run" là một phiên agent nhiều lượt. Theo FAB, một run review gọi model 18–46 lần (median: terra 18, kimi 26, glm 46).

| Pha | Việc | Agent run mới | LLM call (xấp xỉ) | Judge call (xấp xỉ) | $ |
|---|---|---:|---:|---:|---:|
| PREP-1 | Collision audit, roster, split, giá | 0 | 0 | 0 | **0** |
| E1 | S0 (20 tiêu chí) + PRE k=3 trên 45 W0 | 0 | 0 | ≈ 1,050 | **2–3.5** |
| E0 | Một run mới thử nghiệm (terra, 1 task DEV): harness chạy được không, route, % cached, ledger | 1–2 | ≈ 40 | ≈ 10 | **≈ 1** |
| E2 | Replay ≈ 250 run công bố (Docker, $0) + chấm ≈ 276 workbook (4 reviewer × 23 task × [review + 2 completion]) | 0 | 0 | ≈ 2,000–2,700 | **8–14** |
| DEV | Build M, B2, B4, B4E, B5, B3 trên 8 task; debug đường ống bằng deepseek-flash | ≈ 60 | ≈ 1,500 | ≈ 400 | **22–25** |
| E3 | PILOT 15 task × 8 run (B1, B2, M-fresh, M-adj, B4, B4E, B5 ×2) | ≈ 120 (+30 nếu chạy MU) | ≈ 2,500 | ≈ 1,000 | **39** (+11) |
| E4 | FINAL 22 task, K = 2 → 44 W0 × 7 run + 22 fresh + 44 run MU (trên W0 chính thức) | ≈ 375 | ≈ 7,500 | ≈ 3,500 | **≈ 125** |
| W0 tăng thêm | Chấm PRE k=3 cho W0 thêm của PILOT + FINAL | 0 | 0 | ≈ 230 | **≈ 6** |
| RQ1-FULL | Chấm phần còn lại của 450 review công bố (10 reviewer) | 0 | 0 | ≈ 2,800 | **≈ 18** |
| E4b | Opus: 12 adjudication mới + 6 B1-NEW đo drift. kimi: như vậy. Judge khác họ trên một tập con. | ≈ 36 | ≈ 1,200 | ≈ 400 | **≈ 57** |
| E5 | Risk–coverage offline | 0 | 0 | 0 | **0** |

**Tổng Standard ≈ $285. Cộng 20% dự phòng ≈ $340.**

**Thời gian người làm (không phải tiền nhưng là chi phí thật):**
- V-H-1 (sau E2): khoảng 120 mục.
- Xác nhận E3: khoảng 40 mục.
- V-H-2 (sau E4): khoảng 180 mục.
- Tính khoảng 4 phút/mục, có 2 người chấm: **khoảng 23 giờ mỗi sinh viên**.
- Chuyên gia: 30–40 mục, khoảng 3 giờ.

---

## 4. Ba kịch bản × hai backbone

| Tầng | Lean | **Standard (khuyên)** | Full |
|---|---:|---:|---:|
| T0: E0 + E1 + E2 (E0 ≈ $1 tính vào dự phòng) | 10 (judge batch) | 17 | 17 |
| T1: DEV + E3 | 61 (không MU) | 61 (không MU) | 72 (có MU exploratory) |
| T2: E4 + W0 thêm + RQ1-FULL | 95 (K = 1, không tăng W0) | 150 (K = 2, MU trên K = 1) | 234 (K = 3, MU trên K = 3) |
| T3: transfer + judge khác họ (+ external) | 10 (chỉ kimi) | 57 (Opus + kimi + judge kiểm tra) | 72 (+ external validation nhỏ) |
| **Tổng, backbone terra** | **≈ 176** | **≈ 285** | **≈ 395** |
| Cộng dự phòng | ≈ 200 | **≈ 340** | ≈ 475 |
| **Tổng nếu backbone = gpt-5.6-sol** | ≈ 365 | ≈ 545 | ≈ 790 |
| Cộng dự phòng (gpt-5.6-sol) | ≈ 420 | ≈ 655 | ≈ 950 |

**Kịch bản nào mua được gì (INFERENCE, xem MDE ở file 02 §D2):**
- **Lean:** E4 chỉ thấy được hiệu ứng CR ≥ 20 pp. Không có transfer sang model mạnh. Mức ước 8.5–9 nếu kết quả dương.
- **Standard:** MDE khoảng 13–17 pp. Transfer sang 2 họ model. Có judge khác họ. Mức ước 9–10 nếu kết quả dương.
- **Full:** MDE khoảng 11–14 pp. RQ3 có power tốt hơn. Có external validation.
  - Chỉ đáng chi nếu E3 cho thấy hiệu ứng nằm quanh 10–15 pp (vùng mà Standard dễ ra INCONCLUSIVE).

---

## 5. Cơ cấu chi của Standard (terra, ≈ $285)

**Theo mục đích:**

| Mục đích | $ | % |
|---|---:|---:|
| Mua quyết định: T0 + T1 (G1, G2, G3) | ≈ 78 | 27% |
| Mua bằng chứng xác nhận: T2 (E4, RQ1-FULL) | ≈ 150 | 53% |
| Mua độ bền / khái quát hoá: T3 | ≈ 57 | 20% |

**Theo loại:**

| Loại | $ | % |
|---|---:|---:|
| Agent chạy mới | ≈ 213 | ≈ 75% |
| Judge | ≈ 72 | ≈ 25% |

**Theo họ model:**

| Họ | Vai trò | $ |
|---|---|---:|
| OpenAI terra | backbone | ≈ 160 |
| OpenAI gpt-5.6-luna | judge chính thức | ≈ 68 |
| Anthropic Opus | transfer frontier | ≈ 41 |
| Trung Quốc: kimi-k3 | transfer | ≈ 8 |
| Trung Quốc: deepseek-flash | debug DEV | ≈ 2–5 |
| Judge khác họ | kiểm thiên lệch | ≈ 4 |

---

## 6. Chiến lược model Mỹ / Trung Quốc

### 6.1 Nguyên tắc

**"Mỹ vs Trung Quốc" không phải câu hỏi nghiên cứu.** Nếu biến nó thành câu hỏi chính, thesis trôi thành "benchmark model" và mất trọng tâm CS. Nó là **trục khái quát hoá và chi phí**, phục vụ ba claim:
1. **RQ1 (mô tả):** hành vi review (sửa / để sót / làm hỏng) khác nhau thế nào giữa các họ model. Dùng 10 reviewer công bố; chỉ tốn tiền judge.
2. **C7 (khái quát hoá method):** EIR có còn giúp khi đổi sang họ model khác, kể cả model mạnh nhất?
3. **Đánh đổi chất lượng–chi phí** (hình H3, file 02 §G): "EIR trên model rẻ có tiến gần review chuẩn của model đắt không?"
   - Đây đúng định nghĩa frontier-resistance (b) của owner ngày 09-23: chất lượng tương đương với chi phí thấp hơn đáng kể.
   - Nếu kết quả dương, đây là kết quả thực tiễn mạnh nhất của thesis.

### 6.2 Danh sách vai trò

| Vai trò | Model | Vì sao | Rủi ro / cách xử lý |
|---|---|---|---|
| **Backbone, ứng viên 1** | gpt-5.6-terra (Mỹ) | Rẻ nhất nhóm Mỹ, nhanh nhất (1.8 phút), 0 cờ. Kiểm tra bằng chứng nông nhất (opened_all 0.56, REPORTED A2), nên còn nhiều chỗ cho M. | Paper: review ≥ lượt tự làm (mô tả), nên headroom có thể thấp. G2 quyết. |
| **Backbone, ứng viên 2** | gpt-5.6-sol (Mỹ) | Mạnh hơn. Paper: review < lượt tự làm 8.6 pp (mô tả, không phải bằng chứng cơ chế). | Chi phí gấp khoảng 2.5 lần. Luật chọn: lấy model **rẻ nhất** đạt G2. |
| **Transfer frontier** | claude-opus-5-5 (Mỹ) | Mạnh nhất FAB. Khác họ với judge (OpenAI), nên đồng thời kiểm thiên lệch họ judge. | Đắt ($2.73/review). Dùng completion công bố làm bước 1 (PUB) + adjudication mới: ≈ $43 thay vì ≈ $96 nếu chạy mới toàn bộ. |
| **Trung Quốc chính (E2 + transfer)** | kimi-k3 | 0 cờ; effort medium như các model khác nên không confound effort; rẻ ($0.55). | Provider trôi → ghim provider. PREP-1 kiểm license/mở trọng số. |
| **Trung Quốc dự phòng** | glm-5.2 | 0 cờ; trong nhóm Trung Quốc, review tốt nhất theo paper. | Chạy effort high (confound); chậm (11.9 phút). |
| **Chỉ để debug DEV** | deepseek-v4.1-flash | Rẻ nhất: completion $0.11. | **15/45 run review công bố dò rubric/trajectory.** Không dùng cho đo khoa học. Sandbox của run debug phải được kiểm không lộ rubric. |
| **Judge chính thức** | gpt-5.6-luna | Cố định để so được với paper | Cùng họ với backbone. Bù bằng judge kiểm tra. |
| **Judge kiểm tra** (tập con) | Một model **không phải OpenAI** (chọn trong PREREG v2) | Đo thiên lệch họ judge | ≈ $4 |

**Không dùng làm điều kiện chạy mới** (vẫn có mặt trong RQ1-FULL qua dữ liệu công bố, chỉ tốn tiền judge):

| Model | Lý do |
|---|---|
| gpt-6-astra | Đắt nhất ($2.98) nhưng completion thấp hơn Opus (43.6 so với 69.2, REPORTED), nên bị Opus vượt về mọi mặt |
| grok-4.6 | $1.90, 2 cờ |
| gemini-3.8-flash | $2.21, 6 cờ, chậm |
| muse-spark-1.3 | Không có giá, nên không ước được chi phí |
| claude-fable-5-1 | Chỉ có completion, không có review |

**Nếu sau này muốn thêm model ngoài FAB** (một model Trung Quốc mới, hoặc Qwen):
- Không có dữ liệu công bố, nên mọi điều kiện đều phải chạy mới.
- Không khuyên trước E4.

---

## 7. Sáu nguyên tắc phân bổ

1. **Chi theo giá trị thông tin.** Đồng đầu tiên mua câu trả lời "có nên chi tiếp không": T0 ≈ $17 quyết định ≈ $270 phía sau.
2. **Dùng dữ liệu công bố trước, chạy mới sau.** Câu hỏi nào không cần claim nhân quả (headroom E2, RQ1-FULL, transfer screen) thì dùng PUB và chỉ trả tiền judge. Run mới dành cho các contrast xác nhận và nhân quả, đúng như Sol yêu cầu.
3. **Một lượt rút, nhiều điều kiện.** FRESH = bước 1 của M; B4, B4E và M dùng chung Δ; ablation dựng offline. Vừa rẻ hơn vừa ghép cặp chặt hơn.
4. **Backbone rẻ để phát triển, model đắt chỉ để kiểm chuyển giao.** Opus chiếm khoảng 15% ngân sách, không phải 60%.
5. **Thiếu tiền thì cắt số W0 hoặc số task, không cắt điều kiện** trên các W0 đã chọn. Thiếu một baseline là mất một claim; thiếu một W0 chỉ là CI rộng hơn.
6. **Đo trước khi tin.** Sau DEV, thay mọi hệ số INFERENCE ở §2.3 bằng số đo thật, rồi gửi owner ước tính mới **trước** E3.

---

## 8. Đòn bẩy tiết kiệm và cái giá về độ chặt

| # | Đòn bẩy | Tiết kiệm (Standard) | Cái giá về độ chặt |
|---|---|---:|---|
| 1 | Judge batch (nếu S0 cho kết quả khớp) | ≈ $25–35 | Không có, nếu S0 đạt |
| 2 | Một lượt rút cho nhiều điều kiện | ≈ $6–15 | Không có; còn tăng ghép cặp |
| 3 | Backbone terra thay vì gpt-5.6-sol | ≈ $260 | Không có, nếu terra đạt G2 |
| 4 | Transfer bằng PUB fresh + adjudication mới (thay vì chạy mới toàn bộ) | ≈ $55–65 | Có drift; đo drift trên 6 task. Transfer chỉ là claim phụ. |
| 5 | MU chỉ trên W0 chính thức (K = 1) | ≈ $17 | Power của RQ3 |
| 6 | K = 2 thay vì K = 3 | ≈ $60–80 | MDE 13–17 pp thay vì 11–14 pp |
| 7 | Bỏ MU exploratory ở E3 | ≈ $11 | Không có (cặp xác nhận nằm ở E4) |
| 8 | Debug đường ống bằng deepseek-flash | ≈ $5–10 | Không có (chỉ DEV; kiểm sandbox) |
| 9 | Bỏ UB oracle-evidence | ≈ $10 | Không có (map của A2 không đáng tin ở mức file) |

**Không bao giờ cắt:**
- E1;
- human validation;
- B1-NEW, B2, B3, B4E;
- B5 trên ít nhất các W0 chính thức;
- ghép cặp theo task;
- dự phòng.

---

## 9. Kiểm soát chi tiêu (executor phải làm đúng)

1. **Một ledger duy nhất `COST_LEDGER.csv`** cho mọi call có tính tiền. Cột:
   - ts, phase, condition, task, w0_id;
   - model, provider thực tế, generation_id;
   - prompt_tokens, cached_tokens, completion_tokens, usd (theo usage accounting của OpenRouter);
   - status ∈ {ok, provider_error, harness_error, invalid_integrity};
   - counted_in_analysis.
2. **Trần mỗi pha** = ước tính × 1.25.
   - Chạm 80%: tạm dừng, báo cáo.
   - Chạm 100%: dừng hẳn.
3. **Mỗi tầng một key OpenRouter**, có hạn mức cứng = trần của tầng.
   - Owner tự tạo key và đặt biến môi trường cho phiên Luna.
   - Không bao giờ dán key vào prompt hay chat.
   - Không ai đọc `.env`.
4. **Lỗi provider không phải output.** Run lỗi được chạy lại **một lần** theo luật. Tiền của run lỗi vẫn ghi vào ledger. Run lỗi bị loại khỏi phân tích, có log lý do.
5. **Ghim provider và giữ caching.** Mỗi model chạy mới dùng một provider cố định, không fallback. DEV báo cáo tỉ lệ cached so với FAB.
6. **Điểm ước tính lại sau DEV.** Executor nộp bảng "$ đo được trên mỗi điều kiện", và owner duyệt E3/E4 theo số mới.
7. **Chụp giá** ở PREP-1 và ở đầu E4. Chênh > 20% thì ước tính lại.
8. **Thứ tự cắt khi vượt trần:**
   1. W0 tăng thêm;
   2. MU ngoài W0 chính thức;
   3. external validation;
   4. judge kiểm tra.

   Không cắt điều kiện bắt buộc.

---

## 10. Owner cần quyết về tiền

| # | Quyết định | Khuyến nghị của Claude | Khi nào |
|---|---|---|---|
| B-1 | Trần ngân sách cả dự án | **Standard ≈ $340** (terra, đã gồm dự phòng), mở tiền theo tầng | Trước E1 |
| B-2 | Duyệt Tầng 0 | **≈ $20**. Nạp tiền; tạo key Tầng 0 với hạn mức $20; đặt biến môi trường cho phiên Luna. | Ngay |
| B-3 | Nếu terra trượt G2 mà gpt-5.6-sol đạt | Chọn trước một trong ba: **(a)** Standard-sol ≈ $655; **(b)** Standard-sol với K = 1 ≈ $500; **(c)** dừng ở thesis sàn F-FLOOR. Tôi nghiêng về (b) nếu ngân sách cho phép, không thì (c). | Trước G2 (≈ 10/11) |
| B-4 | Có làm Full không | Chỉ quyết sau G3, khi đã biết độ lớn hiệu ứng ở pilot | Sau G3 |
| B-5 | Người chấm chuyên gia (≈ 3 giờ) | Có. Đây là đòn bẩy rẻ nhất để lên 10/10. | Trước E2 |
| B-6 | Có mở được **key OpenAI trực tiếp** (và Anthropic cho Opus) không? | **Có, nếu được.** Tiền gần như không đổi, nhưng: judge đúng route chính thức (giải R13, tức parity), run mới đi cùng route với FAB, và Opus giữ được caching. Nếu không mở được: OpenRouter + amendment harness chỉ để sửa caching + E0 kiểm. | Trước E1 |
