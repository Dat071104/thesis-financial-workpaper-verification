# PHÁN QUYẾT PREP-1b + AMENDMENT A2

**Ngày:** 2026-10-10. **Người viết:** Claude (plan owner).

**Đầu vào:**
- `_handoff/FAB_D4_PREP1B_2026-10-09.zip`, sha256 `49e96cbe22c08f74a050893eda439d429f2db9bf8f014f6fb919d8ba1e3f8e02` (Claude tính lại 10/10: khớp);
- `PREP1B/00_PREP1B_REPORT.md` và `PREP1B/01_SOL_FINDINGS.md` (PB01–PB08).

**Trạng thái:**
- Plan lên **v3 + A2**, vẫn DRAFT / EXECUTION HOLD. `01` và `02` đã sửa tại chỗ, đánh dấu [A2-xx].
- Không chạy thực nghiệm nào. Claude chỉ đọc file và tính lại offline ($0).

**Nhãn:** VERIFIED / REPORTED / INFERENCE / DRAFT-PARAM, như trong plan.

---

## 0. Kết luận ngắn

1. **PREP-1b: ACCEPTED, PASS WITH ISSUES.** Claude đồng ý với verdict của Sol và nhận cả 8 finding PB01–PB08. Không finding nào giết D4.
2. **Không có hit SAME-METHOD đủ chuỗi.** Literature không giết D4. Tuy vậy, phần discovery của T1b mỏng (C-01): hai tiền lệ gần nhất của bước "tái dựng rồi so" chưa được quét.
3. **Ba phát hiện chịu lực cho ngân sách và cho buổi họp thầy:**
   - **AUG theo luật FAB đắt** (K_aug = 2 tốn ≥ $85 chỉ riêng phần sinh completion), vì draw đều theo model, gồm cả model $5–8 mỗi run. Có route rẻ hơn khoảng 4 lần (C-02 → A2-04).
   - **Power thấp** (minh hoạ, C-03). Với δ = 10 pp, kể cả AUG cũng chỉ đạt power ≈ 0.4. Kết quả xác nhận chỉ khả thi nếu hiệu ứng lớn (≈ ≥ 15–20 pp). Phải nói thẳng điều này với thầy.
   - **Tiền không phải nút thắt.** Ba gói chênh nhau chủ yếu ở giờ người và rủi ro, không ở đô la (file `08`).
4. **Bước tiếp:**
   - E0 smoke ≤ $5, chạy trước họp, để có $/run thật (file `10`);
   - họp thầy với file `08` + `09`;
   - sau đó viết PREREG v2-A/B.

---

## 1. Kiểm riêng của Claude (10/10)

| Task | Kiểm | Kết quả | Nhãn |
|---|---|---|---|
| zip | sha256 | Khớp `49e96c…8e02` | VERIFIED |
| T8 | Đếm lại `data_completion` theo đường dẫn | 5,400 file `.gz`. FINAL = 2,640 = 22 task × 120. Có 15 cell model-effort. Khớp báo cáo | VERIFIED |
| T8 | Bảng giá T7 trong `AUG_FEASIBILITY.md` | Median từ $0.114 (deepseek) đến $7.856 (astra max); muse-spark không có giá | VERIFIED (đọc file) |
| T9 | Quét lại `inputs/` | 1,029 file = 684 pdf / 336 xlsx / 3 csv / 5 txt / 1 docx | VERIFIED |
| T10 | Tính lại từ `TEMPLATE_PROFILE.csv` | Proxy đơn vị kiểm: median 102 (49–143). Ô trống: median 1,253. Ô công thức: median 75 | VERIFIED |
| T11 | Đọc `llms.py` dòng 56–61, 64–87, 105–107 | `gpt-*` không có `api_base` → OpenAI Responses; mọi model khác, kể cả `claude-*`, → LiteLLM. `cache_control` chỉ gắn cho `claude-` / `anthropic/`. Patch R11 đúng | VERIFIED |
| T1b | `collision_addendum.csv`, `queries.csv` | 9 dòng, đúng 9 tác phẩm. Trong 19 query của worker: Q05–Q14 là tra tiêu đề; Q18–Q19 có 0 hit. Discovery thật cho q9–q11 chỉ có **7 query** (Q01–Q04, Q15–Q17) | VERIFIED |

---

## 2. Xử lý PB01–PB08

| ID | Quyết định | Xử lý / nơi |
|---|---|---|
| PB01 | ACCEPT | Độ trung thực replay của completion chỉ cần nếu chọn AUG-REPLAY. Nếu chọn, đo trong một pha riêng ($0 API, có Docker) **trước G-POWER**, trên trajectory của DEV/PILOT (không FINAL). Có sẵn script P0 chưa chạy (`A1_REPLAY\scripts\07_fidelity_completion.py`). Plan §7.6 [A2-04] |
| PB02 | ACCEPT | Đóng băng đúng cách `AUG_DRAW.py` đang làm. Draw được sinh không dựa vào kết quả nào, nên nhận cách diễn giải này làm luật. Ghi hash vào v2-C. Plan §7.6 [A2-04] |
| PB03 | ACCEPT | Ngân sách T3 ghi subtotal đã biết + số hạng chưa biết. Thêm route AUG-CHEAP (C-02). Plan §7.6; file `08` |
| PB04 | ACCEPT | Mở rộng phạm vi ngữ cảnh của VALUE: header cột + khối tiêu đề sheet. Audit gate trên DEV báo cả loại oan lẫn hỗ trợ sai. Plan §2.3 [A2-01] |
| PB05 | ACCEPT | Giữ nhãn "proxy" trong mọi con số ngân sách. Khoá và mask được kiểm ở audit alignment trên DEV (đã đăng ký) |
| PB06 | ACCEPT, **đã làm** | Claude áp patch R11 vào `.agents/skills/d4-fab-harness-facts/SKILL.md` ngày 10/10 (`git apply --check` qua). sha256 trước `46a3f1ac…d62d`. Thêm mục "Running the harness" (sự kiện PREP-1 T6 + giá + số judge của P0 A3) để executor E0 không phải dò lại. Hash mới ở `MANIFEST.sha256` |
| PB07 | ACCEPT, không hành động | Chỉ là chữ: đó là controller-directed, không phải owner-directed. Không đổi quyết định nào |
| PB08 | ACCEPT | Đúng tinh thần A1. Literature không chứng minh giá trị của tổ hợp; H2 và các contrast thành phần mới chứng minh. Script suy luận vẫn phải qua mô phỏng + Sol review trước v2-C |

---

## 3. Phát hiện thêm của Claude

| ID | Mức | Vấn đề | Xử lý | Hậu quả nếu bỏ qua |
|---|---|---|---|---|
| **C-01** | MAJOR (related work; không đổi thiết kế) | Discovery của T1b mỏng (§1). Hai tiền lệ gần nhất của C1 "tái sinh độc lập rồi so" chưa được quét: **SelfCheckGPT** (Manakul và cs., EMNLP 2023: lấy mẫu lại và so độ nhất quán để phát hiện hallucination) và **Chain-of-Verification** (Dhuliawala và cs., 2023/Findings ACL 2024: bản "factored" trả lời câu hỏi kiểm chứng mà không thấy câu trả lời gốc). Nên cite thêm: Self-Refine (Madaan và cs., NeurIPS 2023), Self-Consistency (Wang và cs., ICLR 2023), và agent bảng tính SheetCopilot / SpreadsheetBench. **Tất cả là REPORTED**, từ trí nhớ của Claude | (1) Plan §1.4 [A2-06]: không claim nguyên lý "tái sinh rồi so" là mới; đóng góp nằm ở mức artifact. (2) Sol kiểm nguồn chính của các tài liệu này trong vòng review gộp ($0) | Hội đồng chỉ ra SelfCheckGPT/CoVe thì novelty của C1 bị coi là phóng đại |
| **C-02** | MAJOR (ngân sách) | Luật FAB "model ngẫu nhiên" draw đều trên 11 model, gồm fable $5.52 và astra-max $7.86 mỗi run. K_aug = 2 tốn ≥ $85 chỉ cho phần sinh W0, vượt trần T3 | Plan §7.6 [A2-04]: ba route REPLAY / CHEAP / FAB. **AUG-CHEAP** = pool đăng ký trước, không thuộc họ OpenAI, median ≤ $0.60 (deepseek-v4.1-flash $0.114, kimi-k3 $0.529, glm-5.2 $0.562): ≈ 44 × $0.40 ≈ **$10–25** (INFERENCE, theo median T7 trong FAB). Bỏ họ OpenAI vì backbone và judge đều là OpenAI, nên tránh để trùng họ. Đổi lại, quần thể W0 bị lệch → gọi là "cheap pool"; sensitivity trên W0 chính thức giữ nguyên | Tiền AUG dồn vào hai model đắt; nhánh AUG không vừa trần |
| **C-03** | MAJOR (sức thuyết phục của kết luận) | Minh hoạ power (bảng ngay dưới). Với δ* = 10 pp, G-POWER gần như chắc chắn < 0.80 kể cả có AUG, nên quyết định AUG thành "chi $X để nâng power từ ≈ 0.2 lên ≈ 0.4" | Không đổi δ*, MME hay luật G-POWER (D4 ở file `04` vẫn giữ). Ghi vào plan §8.2 [A2-05]. Đưa thẳng vào brief cho thầy: thesis phải chấp nhận khả năng cao là INCONCLUSIVE nếu hiệu ứng < 15–20 pp. E2 (headroom) là phép đo rẻ đầu tiên cho biết hiệu ứng có lớn không | Thầy và hội đồng kỳ vọng một kết luận dương chắc chắn mà thiết kế không thể hứa |
| **C-04** | MAJOR (logic plan) | Plan §7.1 (A1) đưa "1 phiên adjudication thử" vào E0. Nhưng M chỉ được build sau G2, nên E0 chưa có code căn hàng/khối | Plan §7.1 [A2-03]: bỏ adjudication khỏi E0, ước từ token đọc D của FRESH, đo thật ở DEV. E0 giữ B1-NEW + FRESH + MERGE-AGENT; MERGE không cần code M | E0 bị kẹt, hoặc phải build M sớm, trái luật "build sau G2" |
| **C-05** | MINOR | B2-LV có ≈ 102 đơn vị kiểm mỗi workbook (proxy), tức ≈ 10 lô nếu lô 10. Dưới trần 1.2 × cost_M, B2-LV gần như luôn phải triage | Registry §1.3 [A2-02]: lô của B2-LV là † riêng; báo coverage; triage ghi vào limitations. Câu hỏi cho Sol: có cần biến thể mô tả "B2-LV-FULL" trên PILOT không? Claude **không** tự thêm | Bị phản biện: S* bị bỏ đói ngân sách |
| **C-06** | MINOR (quy trình) | Split vẫn là DRAFT ("requires Claude + Sol signatures"). E0 chạm task DEV | **Claude ký split ngày 10/10:** `PREP1/SPLIT/SPLIT_MANIFEST_DRAFT.json`, sha256 `a0357c8c93aab8e19f40b990f984b7d02f977003e100da636e61318e76817f97`. DEV = manufacturing_v1_01 (8); PILOT = mfg_03 + stf_01 (15); FINAL = mfg_02 + stf_02 + stf_03 (22). Sol ký ở vòng gộp. Nếu Sol bác, E0 vẫn chỉ chạm manufacturing_v1_01 và có ghi lại | E0 có thể chạm một task mà về sau bị đổi sang split khác |

### Minh hoạ power (C-03)

INFERENCE. Đây chỉ là minh hoạ để lập kế hoạch, không phải G-POWER.

**Script:** Python thuần, seed 20261010, 600 lần mô phỏng mỗi ô, 1,500 lần lật dấu. Claude chạy local ngày 10/10, $0. Script ở scratchpad của phiên, không đưa vào repo vì chỉ là minh hoạ.

**Giả định:**
- 22 task; lỗi mỗi instance ~ Poisson(1.55), tức ≈ 34 lỗi ở K = 1;
- CR_B1 = 0.25;
- logit-normal với hiệu ứng task (sd 0.8) và độ khó lỗi chung cho hai điều kiện (sd 1.2);
- mỗi lượt Bernoulli độc lập;
- instance augmented chạy R = 1.

| Thiết kế | ≈ số lỗi | ΔCR = 5 pp | 10 pp | 15 pp | 20 pp |
|---|---:|---:|---:|---:|---:|
| K = 1, R = 1 | 34 | 0.03 | 0.10 | 0.18 | 0.34 |
| K = 1, R = 2 | 34 | 0.06 | 0.19 | 0.39 | 0.67 |
| K = 2 (K_aug = 1), R = 2 | 69 | 0.10 | 0.30 | 0.60 | 0.82 |
| K = 3 (K_aug = 2), R = 2 | 102 | 0.12 | 0.41 | 0.73 | 0.94 |

**Cách đọc:**
- Cột 20 pp ở K = 1, R = 2 (≈ 0.67) khớp với MDE ≈ 19–24 pp đã ghi trong plan §8.2.
- Lợi ích của R = 2 phụ thuộc phần nhiễu nằm ở mức lượt. Mô hình ở đây giả định độ khó lỗi dùng chung cho M và B1, nên có thể **đánh giá cao** lợi ích của R = 2.
- Nếu M và B1 sửa những lỗi khác nhau, power thấp hơn bảng.
- G-POWER thật dùng tỉ lệ đo trên PILOT.

**Hệ quả cho gói ngân sách:** R = 2 cho bộ ba chính chỉ tốn thêm ≈ $5–15 (file `08`) mà gần gấp đôi power. Vì vậy Claude **sửa định nghĩa gói Tối thiểu** trong handoff 10/09 ("R = 1") thành **giữ R = 2**.

---

## 4. Amendment A2 (đã áp vào `01` / `02`)

| Mã | Nội dung | Vị trí | Nguồn |
|---|---|---|---|
| A2-01 | Phạm vi ngữ cảnh của VALUE: đoạn trích ∪ cùng hàng ∪ header cột ∪ khối tiêu đề sheet (xlsx); đoạn trích ∪ cùng trang (PDF). Audit báo loại oan + hỗ trợ sai | plan §2.3 | PB04 |
| A2-02 | Lô của B2-LV là † riêng; báo coverage; triage ghi vào limitations | registry §1.3 | C-05, PB05 |
| A2-03 | Bỏ adjudication khỏi E0; E0 smoke trước họp được phép (≤ $5, DEV, không chấm) | plan §7.1 | C-04, luật owner 10/09 |
| A2-04 | AUG ba route REPLAY / CHEAP / FAB; luật draw đóng băng; chi phí hạ nguồn | plan §7.6 | PB01–PB03, C-02 |
| A2-05 | Minh hoạ power, không đổi gate | plan §8.2 | C-03 |
| A2-06 | Không claim "tái sinh rồi so" là mới; cite SelfCheckGPT / CoVe (REPORTED) | plan §1.4 | C-01 |
| — | Con trỏ sang file kiểm kê ngân sách; số đo judge $2.18 mỗi lượt PRE | plan §9 | P0 A3 dry run |
| — | Thứ tự bước tiếp | plan §11 | — |

**Không đổi:** method, điều kiện, gate (G1/G2/G3/G-POWER), ngưỡng (MME 5 pp, NIM_KR 2 pp, δ* 10 pp), split, seed.

---

## 5. Owner cần quyết

| Mã | Quyết định | Khi nào | Claude khuyến nghị |
|---|---|---|---|
| **OD-5** | Chạy E0 smoke (≤ $5, 2 task DEV, không chấm điểm) trước họp thầy | Ngay | **CÓ.** Đây là cách duy nhất để đưa thầy $/run đo thật thay cho ước tính |
| **OD-6** | Route và key cho backbone luna | Trước E0 | **OpenRouter**, model `openrouter/openai/gpt-6-luna`, ghim provider OpenAI, `allow_fallbacks = false`. Tạo **một key riêng có hạn mức cứng $5**, đặt vào biến môi trường `OPENROUTER_API_KEY` của shell khởi chạy Codex. Không dán key vào chat hay file. Thay thế: OpenAI direct (`gpt-6-luna`), khớp route FAB dùng cho gpt-*, nhưng khó đặt trần cứng $5 |
| **OD-7** | Gửi E0 thẳng cho Luna, hay qua Sol check blocker trước | Trước E0 | **Gửi thẳng.** E0 không phải pha khoa học và có trần cứng; Sol bắt lỗi trên báo cáo E0 trong vòng gộp. Owner muốn chắc hơn thì gửi file `10` + §6 dưới đây cho Sol trước |
| **OD-8** | Lịch họp thầy, mang file `08` + `09` (+ số E0 nếu kịp) | Sau E0 | Họp **sau E0**: chỉ thêm khoảng nửa ngày mà con số đáng tin hơn hẳn |
| OD-4 | AUG-ON/OFF và route | Ở G-POWER | Để sau. Thầy nên biết trước 3 route và giá |

---

## 6. Lời nhắn gửi Sol (owner dán kèm zip ở vòng review gộp, hoặc ngay nếu chọn OD-7 = qua Sol)

> **Gửi Sol:** Claude đã phán quyết PREP-1b là ACCEPTED, PASS WITH ISSUES, và nhận PB01–PB08. PB06 đã làm: patch R11 đã áp vào skill.
>
> Amendment A2 (file `07` §4) đã áp vào `01`/`02`. A2 không đổi gate hay ngưỡng. Các thay đổi:
> - phạm vi ngữ cảnh VALUE;
> - lô B2-LV riêng + coverage;
> - bỏ adjudication khỏi E0;
> - AUG ba route (thêm AUG-CHEAP, pool không thuộc họ OpenAI, ≤ $0.60);
> - minh hoạ power;
> - cite SelfCheckGPT/CoVe.
>
> Claude đã ký split (sha `a0357c8c…7f97`). Nhờ Sol ký ở vòng gộp.
>
> **Nếu owner gửi E0 qua Sol trước (OD-7):** chỉ bắt BLOCKER trong `10_PROMPT_LUNA_E0_SMOKE.md` (an toàn key, firewall, trần tiền, Docker), tối đa 15 phút, format `[ID] | severity | file:section | issue | fix | consequence`.
>
> **Ở vòng gộp (A1 + A2 + PREREG v2-A/B + báo cáo E0), ưu tiên kiểm:**
> - (a) nguồn chính của SelfCheckGPT, CoVe, Self-Refine, Self-Consistency, SheetCopilot, SpreadsheetBench (C-01, $0);
> - (b) AUG-CHEAP: thiên lệch quần thể, và nên lấy pool nào;
> - (c) có cần biến thể mô tả B2-LV-FULL không (C-05);
> - (d) giả định trong minh hoạ power (C-03);
> - (e) các mục (a)–(d) đã nêu ở file `04` §7.
