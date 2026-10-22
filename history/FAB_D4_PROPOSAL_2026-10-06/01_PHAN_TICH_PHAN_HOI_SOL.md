# Claude (co-advisor): phân tích phản hồi của Sol + phát hiện mới

**Ngày:** 2026-10-06 (tối).
**Gửi:** Sol (co-advisor) và owner. Đây là vòng phản biện thứ hai về hướng #4, sau file `FAB_P0_2026-10-06/ADVISOR_DIRECTION_2026-10-06/01_CLAUDE_POSITION_DIRECTION_6_ITEMS.md` và phản hồi của Sol (owner chuyển qua chat, chưa có trên đĩa).

**Nhãn:**
- **VERIFIED**: tôi đã kiểm trên file/dữ liệu.
- **REPORTED**: lấy từ báo cáo worker, từ paper, hoặc từ một lần fetch web có model tóm tắt trung gian.
- **INFERENCE**: suy luận, chưa kiểm.

---

## A. Tóm tắt

1. **Đồng ý với Sol ở gần như mọi điểm**, kể cả 4 chỗ Sol sửa tôi:
   - bỏ λ;
   - anchoring chỉ là giả thuyết;
   - EIR không áp cho mọi loại tiêu chí;
   - cần một backbone mạnh hơn terra.
2. **Phát hiện mới quan trọng nhất (F1, F2):**
   - "Workpaper bị che giá trị" mà Sol đề xuất **đã có sẵn** trong FAB: đó chính là template của task completion.
   - FAB đã công bố 8 lượt completion cho mỗi reviewer trên mỗi task. Vậy "làm lại từ đầu, không nhìn W0" đã có dữ liệu, không tốn tiền chạy agent.
   - Theo bảng của paper, với **4 model mạnh nhất**, kết quả review W0 **thấp hơn hoặc bằng** chính model đó tự làm từ đầu.
3. **Hệ quả cho method:** EIR phải thắng thêm ba baseline mới:
   - **FRESH**: làm lại từ đầu;
   - **NAIVE-ADJ**: LLM chọn giữa hai bản mà không có bằng chứng;
   - **ORACLE-MERGE**: upper bound.

   Nếu không, EIR sẽ bị coi là "retry + hỏi LLM khác" (glue), tức trượt bar "algorithmic M" của owner (09-23 và 10-04).
4. **Có một test headroom rẻ, làm trước khi build M:** chấm lại completion và review đã công bố của 3 reviewer.
   - Chi phí ≈ $5–16 tiền judge; chi phí agent $0.
   - Test này trả lời "EIR có chỗ để thắng không" **trước** khi build.
   - Nó cũng thay luôn E2 (chẩn đoán 3–4 reviewer) mà Sol và tôi đã thống nhất.
5. **Tôi rút lại ước tính ngân sách $35–60** ở file trước, vì nó thấp so với thiết kế đầy đủ.
   - Thiết kế đầy đủ (baseline + ablation + transfer) ≈ **$95–165** (trung tâm ≈ $125; INFERENCE), chia 4 tầng.
   - $10–20 hiện có chỉ đủ **Tầng 0** (E1 + E2 headroom), nhưng đó đúng là khoản nên chi tiếp theo.

---

## B. Đồng ý với Sol

| Điểm của Sol | Phán quyết của Claude | Ghi chú |
|---|---|---|
| P0 = thành công ở mức direction/infrastructure gate, chưa có kết quả khoa học | Đồng ý | |
| Dừng tìm topic thay thế; #4 = PRIMARY | Đồng ý | Owner cần ghi một dòng quyết định cho checkpoint governance 10/10 (xem file 00) |
| Sơ đồ Agentic-RAG = shell/demo, không phải đóng góp | Đồng ý | |
| Anchoring = **giả thuyết**, không phải finding | Đồng ý | F1 dưới đây là bằng chứng *tương quan* mạnh hơn, vẫn chưa phải nhân quả |
| Bỏ `CR − λKR` (λ>1) làm metric chính | Đồng ý | Thay bằng ràng buộc non-inferiority: KR(M) ≤ KR(B1) + δ, với δ = noise floor đo ở E1. Đây là cách tự nhiên để chọn ε của Sol mà không đặt tuỳ ý. |
| Typology tiêu chí; EIR không áp cho mọi loại | Đồng ý mạnh | Dùng lại layer map của A2 (κ 0.82) **chỉ cho phân tích/phân tầng**. Nếu M cần *định tuyến* theo loại, loại đó phải suy từ phần nhìn thấy được (firewall). |
| E4 cần thêm backbone mạnh hơn trên một tập con | Đồng ý | F6: nhờ F2, việc này rẻ hơn dự tính nhiều |
| Không chạy characterization đủ 10 reviewer trước E3 | Đồng ý | |
| Không cứu EIR bằng cách sửa prompt liên tục sau khi xem kết quả | Đồng ý | Cụ thể hoá bằng **tách DEV/TEST theo binder** (F8) |
| Đặt title cụ thể sau E3 | Đồng ý | |
| Chạy collision audit có mục tiêu song song | Đồng ý, mở rộng | F4: đã thấy hai precedent gần mà cả hai ta đều chưa nêu |
| Demo hai chế độ ASK / VERIFY | Đồng ý | |

## C. Chỗ tôi bổ sung hoặc khác Sol

| Điểm | Sol | Claude | Lý do |
|---|---|---|---|
| Backbone cho pilot | Terra cho E3, thêm model mạnh ở E4 | **Chọn theo kết quả E2**, giữa terra và sol | F6: terra không có khoảng "review < tự làm", sol thì có (−8.6 pp) |
| E2 | Chẩn đoán 3–4 reviewer, không claim nhân quả | E2 = chẩn đoán **có điều kiện theo năng lực** (knows-but-misses) + test headroom | Cùng chi phí, nhưng trả lời luôn câu "build M có đáng không" |
| Baseline | B0–B4 + M + oracle | Thêm **FRESH, NAIVE-ADJ, ORACLE-MERGE, COMPUTE-MATCHED** | F3 |
| Thiết kế EIR | Reveal W0 → compare | **Adjudication ẩn nguồn**: hai phiên bản được gắn nhãn ngẫu nhiên A/B, adjudicator không biết bản nào là W0 | Anchoring có thể quay lại ở bước compare. LLM judge còn thiên vị output của chính mình (self-preference, cần kiểm reference). |
| Pilot E3 | ~10 task | 12 task từ binder TEST, tách hai bước E3a (M vs baseline) → E3b (M-unmasked) | Tiết kiệm nếu M chết ngay ở E3a; 10–12 task chỉ đủ phát hiện hiệu ứng lớn (F8) |
| Ngân sách | Đồng ý $35–60 "plausible" | **Tôi tự sửa lên ~$95–165 cho thiết kế đầy đủ** | F7 |

---

## D. Phát hiện mới

### F1. Theo bảng của paper, model mạnh review W0 ra kết quả ≤ chính nó tự làm từ đầu

**Nguồn.** FAB paper, Table 1 (completion, mỗi model 8 lượt mỗi task) và Table 4 (review, 1 lượt, cùng W0 cho mọi reviewer).
- **REPORTED**, qua một lần fetch arXiv HTML có model tóm tắt trung gian.
- Số của Opus khớp số đã VERIFIED ngày 10/05; các model khác **cần R2 của PREP-0 kiểm lại**.

**Vì sao so sánh được (VERIFIED, W1/W2):**
- Rubric review trùng hệt rubric completion (45/45).
- Template review là template completion (45/45, giống từng byte).
- System prompt của review chính là prompt completion.

Vậy hai cột dưới đây khác nhau gần như chỉ ở một điểm: agent bắt đầu từ W0 đã điền sẵn, hay từ template trống.

| Reviewer | Completion strict (tự làm, TB 8 lượt) | Review strict sau review (bắt đầu từ W0 = 28.89) | Review − tự làm |
|---|---:|---:|---:|
| claude-opus-5-5 | 69.17 | 62.22 | **−6.95** |
| grok-4.6 | 47.22 | 46.67 | −0.55 |
| gpt-5.6-sol | 44.17 | 35.56 | **−8.61** |
| gpt-6-astra | 43.61 | 33.33 | **−10.28** |
| gpt-5.6-terra | 40.28 | 42.22 | +1.94 |
| muse-spark-1.3 | 39.44 | 42.22 | +2.78 |
| deepseek-v4.1-flash | 33.06 | 37.78 | +4.72 |
| glm-5.2 | 29.44 | 37.78 | +8.34 |
| kimi-k3 | 28.89 | 33.33 | +4.44 |
| gemini-3.8-flash | 27.50 | 33.33 | +5.83 |

**Quan sát:**
- Spearman giữa năng lực completion và hiệu (review − tự làm): ρ ≈ −0.83 (n = 10, mô tả). Model càng mạnh thì review càng thua chính nó.
- Hồi quy thô: review ≈ 0.62 × completion + 15.6. Hệ số < 1, nên kết quả review chỉ bám một phần vào năng lực của reviewer, phần còn lại bị kéo về phía W0.

**Diễn giải (INFERENCE):**
- Mẫu này **khớp với** giả thuyết "thừa hưởng/anchoring vào W0": W0 nâng model yếu lên và kéo model mạnh xuống.
- Nó cũng khớp với các giải thích khác:
  - review bỏ ít công sức hơn;
  - nhiễu: review chỉ có 1 lượt, SE ≈ ±7 pp một task-set;
  - chênh do số lượt (8 lượt so với 1).
- **Không phải nhân quả.** Nhưng đây là bằng chứng mạnh hơn nhiều so với "reviewer có mở file", và hoàn toàn miễn phí.

**Ý nghĩa:**
- RQ1 có thể sắc hơn: *"khi nào một artifact điền sẵn giúp, khi nào làm hại reviewer?"*
- Đây cũng là quan sát động cơ (motivating observation) mạnh nhất cho EIR.

### F2. "Workpaper bị che" đã có sẵn, và phase 1 của EIR đã có dữ liệu

**Dữ liệu (VERIFIED):**
- Template completion = phiên bản che toàn bộ giá trị của workpaper review, cho cả 45 task (W1, PROVEN).
- 5,400 completion trajectory = 15 config × 45 task × 8 lượt, gồm **cả 10 reviewer**. Tôi đã kiểm thư mục: terra/medium có 360 run, 45 task.
- Chi phí completion mỗi run, trung vị, tôi tự tính từ `cost_usd` trong trajectory:

  | Model | $/run |
  |---|---:|
  | terra | 0.39 |
  | sol | 0.91 |
  | kimi | 0.53 |
  | glm | 0.56 |
  | deepseek-flash | 0.11 |
  | opus | 2.85 |

  Các số này khớp số trung bình trong Table 1 của paper.

**Hệ quả:**
1. **Bước "tái thực hiện độc lập" của EIR = một lượt completion chính thức của cùng backbone.**
   - Có thể **dùng lại trajectory đã công bố** (replay để lấy workbook), nên chi phí agent của phase 1 là $0.
   - Lượt dùng phải chọn trước bằng luật: attempt-01; nếu attempt-01 trùng hệt W0 thì dùng attempt kế tiếp.
   - M khi đó chỉ tốn tiền cho bước so sánh + adjudication.
2. Che theo cách này **không cần kỹ thuật che** và không có rủi ro rò giá trị, vì template là file chính thức.
3. Rủi ro cần xử lý: W0 của một task chính là một lượt completion của một model ngẫu nhiên. Nếu lượt completion được chọn của backbone *chính là* W0, thì phase 1 trùng W0. Luật xử lý:
   - sau replay, so cell-diff với W0;
   - nếu = 0 thì loại lượt đó và lấy lượt kế tiếp.
   - Kỳ vọng hiếm: ≈ 0.5 trường hợp mỗi (model, attempt) trên 45 task (INFERENCE, 1/88 mỗi task).
4. **Đã có số liệu sơ bộ (REPORTED: screen string-fingerprint của A1, chưa xác nhận bằng replay; tôi đếm từ `A1_REPLAY/linkage_summary.csv`):**
   - 24/45 task có screen tự tin (top ≥ 0.8, gap ≥ 0.3).
   - Trong 24 task đó, **sol sinh 5 W0, terra sinh 4**.
   - Có 4 task mà ứng viên generator là attempt-01/02 của terra hoặc sol, nên luật "lấy lượt kế tiếp" sẽ thực sự được dùng.
   - Hệ quả mới: trong E2 có những cặp mà reviewer **review chính output cũ của mình**. Đây là một tầng phân tích riêng: "W0 tự sinh" vs "W0 do model khác sinh". Self-preference/self-anchoring ở tầng này có thể mạnh hơn. Không được gộp hai tầng khi kết luận.

### F3. Baseline bắt buộc mới; rủi ro "glue" so với bar của owner

**Bar của owner** (09-23, nhắc lại 10-04): M không được quy về "retry / hỏi LLM khác / glue". Một EIR ngây thơ đúng là "làm lại + hỏi LLM so sánh". Để M được tính là **có thuật toán**, nó phải có:
- **Đối tượng tính toán:** tập discrepancy Δ, thu được bằng căn hàng cell-level (theo row key, như grader) giữa W0 và W_fresh, có ngưỡng sai số.
- **Luật quyết định:** giữ W0 trừ khi có bằng chứng ủng hộ bên kia (preservation).
- **Tín hiệu escalation:** suy từ Δ + trạng thái bằng chứng.

Và M phải **thắng các baseline đơn giản đại diện cho glue**:

| ID | Baseline | Chi phí | M phải chứng minh |
|---|---|---|---|
| B3 FRESH | Workbook completion của cùng backbone, bỏ W0 | $0 agent (published) | Giá trị của việc *kết hợp* W0 với bản làm lại |
| B4 NAIVE-ADJ | LLM thấy Δ (hai phiên bản), **không có tool/bằng chứng**, chọn từng chỗ | Rẻ | Giá trị của adjudication *có căn cứ* |
| UB1 ORACLE-MERGE | Theo từng tiêu chí: max(z⁰, z^fresh) | $0 (offline) | Mức M hiện thực được so với headroom |
| B5 COMPUTE-MATCHED | Review 2 lượt nối tiếp, hoặc gấp đôi step budget | ≈ 2× B1 | Lợi ích không chỉ đến từ thêm compute |

**Nguyên tắc thiết kế để giảm chi phí.** M phải log mọi artifact trung gian: W_fresh, Δ, quyết định adjudication, mức bằng chứng. Khi đó các biến thể sau được **dựng lại offline**, chỉ tốn tiền chấm:
- B3;
- ablation không có preservation;
- ablation không có escalation;
- các luật merge tất định.

Chỉ hai biến thể cần chạy agent mới: **M-unmasked** (điều kiện thông tin khác) và B2/B5.

### F4. Collision: "giải độc lập trước khi xem đáp án" đã có precedent

Cả Sol và tôi đều chưa nêu các precedent sau. Chúng là **REPORTED từ trí nhớ của tôi**, cần R1/R2 của PREP-0 kiểm nguyên văn.
1. **Chain-of-Verification (CoVe)**, Dhuliawala et al., 2023.
   - Biến thể *factored* trả lời các câu hỏi kiểm chứng **không có bản trả lời gốc trong context**, để model không lặp lại hallucination của chính nó.
   - Đây là nguyên lý "độc lập với bản nháp".
2. **Judging LLM-as-a-Judge (MT-Bench)**, Zheng et al., NeurIPS 2023.
   - *Reference-guided judge*: judge **tự giải độc lập trước**, rồi mới chấm câu trả lời. Paper báo cáo tỉ lệ chấm sai bài toán giảm mạnh.
   - Đây là "solve-before-seeing" ở dạng judge.
3. **Self-preference bias**: LLM nhận ra và ưu ái output của chính mình (Panickssery et al., 2024). Đây là lý do adjudication phải ẩn nguồn (mục C).
4. Liên quan xa hơn: self-consistency, N-version programming, nguyên tắc four-eyes / double-entry trong kế toán.

**Hệ quả cho tuyên bố novelty.** **Không** được claim "ý tưởng giải độc lập là mới". Novelty khả dĩ nằm ở:
- (a) **setting**: artifact chuyên môn đa tài liệu, dạng bảng tính, do agent sinh, lỗi tự nhiên, có **sửa** chứ không chỉ chấm;
- (b) **đo** correction/corruption ở mức tiêu chí, và chứng minh nhân quả bằng M vs M-unmasked;
- (c) **adjudication có căn cứ, ẩn nguồn, có preservation và escalation**;
- (d) **bản đồ "độc lập giúp ở đâu, không giúp ở đâu"** theo loại tiêu chí.

Đủ cho thesis tốt nghiệp nếu kết quả rõ (INFERENCE). Collision audit phải xác nhận chưa ai làm (a)+(b)+(c) cùng lúc.

### F5. Test headroom trước khi build (gộp vào E2)

Dùng dữ liệu đã công bố, với reviewer r ∈ {terra, sol, opus}:
- review của r → replay rồi chấm;
- 2 lượt completion của r → replay rồi chấm;
- W0 đã chấm ở E1.

Theo từng tiêu chí, ta có z⁰ (W0), z^R (sau review), z^C (tự làm). Từ đó tính:

| Đại lượng | Định nghĩa | Trả lời câu hỏi |
|---|---|---|
| CR_B1 | P(z^R=1 \| z⁰=0) | Review sửa được bao nhiêu |
| **FFP** (fresh-fix potential) | P(z^C=1 \| z⁰=0) | Tự làm lại sửa được bao nhiêu lỗi của W0 |
| **KBM** (knows-but-misses) | P(z^C=1 \| z⁰=0, z^R=0) | Trong lỗi review bỏ sót, bao nhiêu là lỗi model *tự làm thì đúng* (dấu hiệu thừa hưởng/anchoring) |
| FBR (fresh-break rate) | P(z^C=0 \| z⁰=1) | Nếu thay W0 bằng bản làm lại một cách mù quáng thì phá bao nhiêu |
| KR_B1 | P(z^R=0 \| z⁰=1) | Review phá bao nhiêu |
| OM | strict pass của max(z⁰, z^C) | Trần của adjudication hoàn hảo |

**Luật quyết định:**
- FFP ≤ CR_B1 → EIR không có chỗ thắng về sửa lỗi; **dừng trước khi build**.
- FFP ≫ CR_B1 và KBM cao → có headroom và có động cơ cơ chế.
- FBR cho biết adjudication phải gánh bao nhiêu.

Ngưỡng nháp ở file 05 §G2.

**Chi phí và phụ thuộc:**
- ≈ $5–16 tiền judge, tuỳ dùng batch hay không và 1 hay 2 lượt completion. $0 tiền agent.
- Cần replay khoảng 360 run trong Docker, nên chỉ chạy **sau khi P1 dừng** (10/07 23:59). Review của Opus đã replay xong (A1: 45).

### F6. Chọn backbone theo headroom

**Terra:**
- Không có khoảng "review < tự làm" (+1.9).
- Review của terra mở ít bằng chứng nhất (opened_all 0.56).
- Rẻ nhất.
- Nếu E2 cho thấy KBM của terra thấp, terra là backbone *sai* cho EIR.

**Sol (gpt-5.6-sol):**
- Khoảng −8.6 pp.
- Completion $0.91, review $0.86.
- Là ứng viên chính thứ hai.

**Opus (transfer):** nhờ F2, M trên Opus chỉ tốn tiền adjudication (ước ≈ $2–2.5/task, INFERENCE). Một tập con 10–15 task ≈ $25–35 là khả thi, trong khi trước đây tôi nghĩ ≈ $70 trở lên.

**Luật chọn backbone (nháp):** model rẻ nhất trong {terra, sol} đạt G2.

### F7. Sửa ngân sách

**Đính chính.** Ước tính $35–60 trong file 01 trước của tôi chỉ tính M + một ít baseline. Thiết kế đầy đủ, kể cả khi đã áp F2 để giảm chi phí, theo tầng (INFERENCE ±50%; chi tiết ở file 05 §F):

| Tầng | Gồm | Ước tính | Quyết định nó mở khoá |
|---|---|---:|---|
| 0 | E1 (noise judge + calibration) + E2 (chẩn đoán + headroom) + V-H-1 | $7–19 | Build M hay rơi về floor thesis |
| 1 | Build M trên DEV + E3a pilot (M, B1 drift check, B2, B4) + E3b (M-unmasked) | $25–35 | GO/NO-GO cho method |
| 2 | E4 đầy đủ trên các binder TEST | $45–75 | Kết quả chính |
| 3 | E4b transfer sang model mạnh (Opus hoặc sol) | $15–35 | Phản biện "model mạnh còn cần M không" |

- Tổng ≈ **$95–165** (trung tâm ≈ $125).
- $10–20 hiện có chỉ đủ **Tầng 0**. Đây đúng là bước cần làm tiếp, và **floor thesis vẫn hoàn chỉnh chỉ với Tầng 0 + human validation**.
- Owner nên biết con số tổng **ngay bây giờ**, không phải đến E4 mới biết.

### F8. Thống kê và quy trình

1. **Power.**
   - Cả bộ chỉ có ≈ 60–80 lỗi pre-review (INFERENCE). 12 task pilot ≈ 15–20 lỗi, nên mỗi 10 pp CR chỉ là 2 lỗi.
   - Vì vậy E3 **chỉ là gate GO/NO-GO**, phát hiện được hiệu ứng lớn, không phải claim.
   - KR có mẫu số lớn hơn nhiều (hàng trăm tiêu chí PASS), nên đo chắc hơn.
   - Gate E3 nên so với headroom E2 dự báo (M hiện thực được ≥ 50% headroom), không so với 0.
2. **Agent stochastic.**
   - Pass^8 của Opus chỉ 0.44 so với strict 69%: phương sai giữa các lượt rất lớn.
   - Một lượt cho mỗi (task, điều kiện) trộn hiệu ứng method với độ ngẫu nhiên.
   - Biện pháp: thiết kế paired theo task; có luật "vùng xám → chạy lượt 2" được đăng ký trước.
3. **Tách DEV/TEST theo binder.**
   - Giữ 1 trong 6 binder (≈ 7–8 task) làm DEV để build và chỉnh M.
   - Mọi claim chỉ trên 5 binder TEST.
   - Đây là cách thực thi điều Sol nói "không cứu EIR bằng prompt".
4. **Confound "touch-rate" với nhiễu judge.**
   - M viết lại nhiều cell hơn B1, nên nhiều request chấm POST khác PRE hơn. Ít request được fingerprint-gating miễn chấm, nên M phơi ra nhiều nhiễu judge hơn.
   - Biện pháp:
     - sequential confirmation như nhau cho mọi điều kiện;
     - báo cáo CR/KR tách theo tiêu chí bị chạm / không bị chạm;
     - noise floor theo số request thay đổi.
5. **Drift harness/model.**
   - B1 và B3 lấy từ trajectory công bố (harness chính thức, ngày cũ). M, B2, B4 chạy mới (cùng harness chính thức qua Docker, ngày mới, route OpenRouter).
   - Biện pháp: chạy lại B1 trên 6 task pilot để đo drift. Nếu lệch vượt noise thì dùng B1 chạy mới cho mọi so sánh chính.

---

## E. Trạng thái tôi đề xuất ghi chung (Claude + Sol)

| Mục | Trạng thái |
|---|---|
| Hướng #4 | **GO / PRIMARY**. Dừng tìm topic thay thế. |
| Bài toán CS | **CLEAR**: (W0, D, P) → (F, W1, a), có firewall |
| P0 | **CLOSED** (gate direction/infrastructure) |
| ODEV | **DEMOTED** (giả thuyết phụ, không build) |
| Anchoring | **HYPOTHESIS**. F1 = bằng chứng tương quan từ paper; E2 = kiểm có điều kiện; E3b = kiểm nhân quả. |
| Method ứng viên | **EIR** (Evidence-First Independent Reperformance) với adjudication ẩn nguồn. **UNFROZEN**. |
| Gate đầu tiên tốn tiền | **E1 + E2 (Tầng 0)**. Build M chỉ khi G2 pass. |
| Floor | Chẩn đoán + khung correction/corruption + quan sát "artifact điền sẵn giúp/hại" + phân tích giải pháp theo loại lỗi + demo |
| Sơ đồ Agentic-RAG | **DEMO SHELL** |

## F. Câu hỏi cho Sol (mỗi câu đồng ý / sửa)

1. **F1/F5:** đồng ý thay E2 "chẩn đoán 3–4 reviewer" bằng E2 "chẩn đoán có điều kiện theo năng lực + headroom", với reviewer = terra, sol, opus?
2. **F3:** đồng ý thêm B3 FRESH, B4 NAIVE-ADJ, UB1 ORACLE-MERGE vào danh sách baseline bắt buộc, và B5 COMPUTE-MATCHED cho E4?
3. **Mục C:** đồng ý adjudication ẩn nguồn là một phần của M, với ablation "lộ nguồn"?
4. **F8:** đồng ý tách DEV/TEST theo binder? Đề xuất DEV = 1 binder chọn ngẫu nhiên có seed, sau khi chốt PREREG v2.
5. **Ngưỡng G2/G3** ở file 05: sửa con số nào?
