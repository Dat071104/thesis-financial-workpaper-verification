# Step 3, đóng việc: nhiệm vụ, checklist và các quyết định đang áp dụng (P-GEN-1 run 2)

**Ngày:** 16/11/2026.
**Người viết:** Claude (plan owner), dựa trên review ngày 16/11, cross-check của Codex (`_handoff/SPIKE_CROSSCHECK_2026-11-16.zip`, sha256 `12f63ca2…`) và quyết định của Dat.
**Bản chính:** `build/spike/DECISIONS_IN_FORCE.md` trên nhánh `spike/p-gen-1-r2`. Bản trên `main` (`deliverables/team/STEP3_CLOSEOUT_TASKS_2026-11-16.md`) chỉ là bản sao để tham khảo.
**Ngôn ngữ:** tiếng Việt, theo yêu cầu của Dat ngày 16/11. Tên file, lệnh và mã giữ nguyên tiếng Anh.
**Thay thế:** `handoff_spike/README_PAI.md` cũ và prompt 37 của Pai, cho mọi việc từ Part D trở đi.

## 0. Luật bắt buộc (mọi người và mọi agent AI phải đọc)

1. **Đọc hết file này trước khi làm bất cứ việc gì.** Với agent AI: dán **nguyên văn** cả file vào tin nhắn đầu tiên, không tóm tắt. Run 1 mất yêu cầu chính vì spec bị tóm tắt (§2).
2. **Mọi mục checklist phải được tick, kèm đường dẫn bằng chứng.** Còn mục chưa tick thì Step 3 chưa xong. Mục nào không làm được thì ghi lý do vào `build/spike/DEVIATIONS.md` và đánh dấu `PARTIAL`. Không bao giờ tick cho qua.
3. **File này thắng mọi file cũ** (prompt 37, README_PAI cũ, mục "Owner conditions" trong DEVIATIONS). Cụ thể: **CR-06 là selection chính** cho mọi việc sau Part C (§3, A2).
4. `D:\GRADUATION_THESIS\AGENTS.md` (Groq, xoay vòng key) **không áp dụng** cho project này.
5. **Cấm:**
   - đọc, in hoặc commit `.env` hay key;
   - mở các file đáp án trong `private/` nếu bạn sẽ là người gán nhãn;
   - sinh seed ngoài các dải ở §4;
   - sửa `src/d4/`;
   - gọi API trả phí khi chưa có GO bằng chữ của Dat;
   - force-push hoặc xóa commit.
6. **Gate review R1–R4 (§7) là điểm dừng cứng.** Chỉ đi tiếp khi Claude đã ghi "GATE Rn PASSED" vào `build/spike/GATES.md`.

## 1. Step 3 để làm gì, và khi nào là xong

Step 3 trả lời hai câu hỏi:
- Generator FAB có tạo được bài với đáp án chính xác mà bằng chứng hiển thị đủ để ra đáp án không?
- Checker của chúng ta có bắt được trích dẫn sai không?

Study 2, 2b và 3 phụ thuộc vào câu trả lời này. Gate Study 2 ngày 15/12 cần:
- (a) spike hợp lệ;
- (b) dự báo ≥ 40 target dùng được, từ pilot trả phí;
- (c) chi phí nằm trong đợt ngân sách đầu $8.

**Step 3 xong khi:**
- Part D và E đã làm lại trên CR-06.
- Held-out run 2 đã chạy đúng một lần, sau khi lock và freeze.
- Pilot đã chạy và chấm xong.
- Audit C2 đã được hai người gán nhãn, lock và đối chiếu.
- Báo cáo cuối đã qua gate R4.

## 2. Chuyện gì đã xảy ra ở run 1 (không quy lỗi cho ai)

Pai nộp Part D, E và W6 ngày 14/11 (nhánh `spike/p-gen-1` @ `1576a8c`, tag `spike-p-gen-1-run1`). Review của Claude và cross-check độc lập của Codex thống nhất các phát hiện dưới đây. Sau đó máy của Pai bị hỏng, nên các file cục bộ (không có trong git) có thể đã mất.

**Bốn nguyên nhân gốc, tìm thấy trong git:**
1. *Spec bị tóm tắt làm rơi yêu cầu.* Prompt 37 (10/11) được rút gọn thành README_PAI (`f4dc246`), rồi rút gọn thêm thành prompt riêng của Pai (`d356a21`). Nhiều yêu cầu rơi mất trên đường đi.
2. *Quyết định không tới được nhánh làm việc.* Các quyết định ngày 13/11 chỉ nằm trên `main`, trong khi nhánh spike vẫn ghi "selection gốc là primary". Part E làm **đúng theo luật của nhánh**.
3. *Không có review trước bước chỉ làm được một lần.* Dựng DEV → freeze → chạy held-out mất khoảng 10 phút, trong một lượt agent duy nhất.
4. *Cùng một tác giả viết checker và đề kiểm tra checker.*

**Run 1 được giữ trong lịch sử.** Các con số đã commit được báo cáo là "run 1, đã bị thay", không bao giờ xóa:

| Checker | Chấp nhận claim sai | Từ chối claim đúng |
|---|---|---|
| v1 | 376/594 | 0/158 |
| v1.5 | 0/594 | 49/158 |
| v2 | 0/594 | 0/158 |

**Các lỗi cần sửa:**

| ID | Mức | Lỗi | Vì sao quan trọng | Thuộc Q |
|---|---|---|---|---|
| P1 | BLOCKER | Pilot và forecast dùng selection gốc thay vì CR-06; thiếu tầng staffing COPY và ARITHMETIC; không có `PILOT_ESTIMATE.md` | Pilot sẽ đo một quần thể mà Study 2 không dùng | Q3, Q5 |
| P2 | BLOCKER | C2 chưa rút lại mẫu; W6 vẫn dựng lại bộ audit cũ, mà đáp án của bộ cũ đọc được trong lịch sử git | Audit người chấm không còn mù | Q6 |
| P3 | BLOCKER | Runner: không chạy tiếp được; cap tính theo từng lần chạy, không cộng dồn; phần tiền dự trù chỉ lưu trong RAM; lượt đã trả tiền chỉ được ghi sau khi gọi xong; `content: null` hoặc thiếu trường thì crash | Có thể tốn tiền mà không có ghi chép, hoặc trả tiền hai lần | Q4 |
| P4 | MAJOR | Không có `PART_D_LOCK.md` trước held-out | Phân tích không được chốt trước | Q1 |
| P5 | MAJOR | Decoy `wrong_column`: v1 không nhận trường được hỏi, nên case trông như case đúng đối với v1 (237/237 cặp DEV) | Tỷ lệ 63% của v1 bị thổi phồng; bỏ loại decoy này còn khoảng 55% | Q1 |
| P6 | MAJOR | 13 pack AMBIGUOUS tạo 78 case DEV; pack held-out không chạy qua solver | Trái luật "chỉ SOLVED_MATCH" | Q1 |
| P7 | MAJOR | v1.5 bị tính lỗi ở COMPUTED dù không hỗ trợ loại này; thiếu bảng tách VALUE/COMPUTED và original/CR-06 | Phóng đại lợi thế của v2 | Q1 |
| P8 | MAJOR | v2 thiếu ARITHMETIC; thiếu sibling rule; thiếu 10 phản ví dụ mỗi checker; thiếu chỗ cho 20 case viết tay | Thiếu các mục W4 của prompt 37; Study 2b cần ARITHMETIC dưới CR-06 | Q2, Q1 |
| P9 | MINOR | `MANIFEST_SPIKE.sha256` hash theo CRLF (260/460 lỗi trên máy LF); log pytest ở UTF-16 | Máy khác không kiểm lại được | Q7 |
| P10 | MINOR | ACCESS_LOG dừng ở 12/11; chưa khai báo dùng AI cho E và W6; thiếu bản ghi có ngày cho các xác nhận của Pai | Nguồn gốc và phụ lục AI-use | Q7 |
| P11 | QUY TRÌNH | Bốn nguyên nhân gốc ở trên | Sẽ lặp lại ở Study 2 và 3 | Q11 |

**Run 1 làm đúng những gì, và phần nào được tái sử dụng:**
- `src/d4` không bị sửa.
- Không commit bí mật hay đáp án nào.
- Freeze được commit trước báo cáo held-out.
- Chế độ trả phí có bảo vệ (`--live --paid-go`, key chỉ đọc từ biến môi trường).
- Ý tưởng replay của W6 (1.185 hash bằng nhau).

Code runner, scorer, capacity và rebuild W6 của Pai được **giữ lại làm điểm xuất phát** (ghi rõ nguồn) và sửa tiếp.

## 3. Các quyết định đang áp dụng

| # | Quyết định | Ai quyết | Ngày |
|---|---|---|---|
| A2 | CR-06 là luật chọn ô cho Study 2/2b/3 và là **primary** cho Part D và E. Nhãn Phase C của spike vẫn là NARROW. Nếu thầy bác CR-06 thì dùng A1 (selection gốc, COPY + AGGREGATE) | Dat | 13/11 |
| B1 | Giữ lịch sử git, không viết lại, không force-push. Ai làm thì commit bằng tên mình; có AI giúp thì thêm `Co-Authored-By` | Dat | 13/11 |
| C2 | Rút lại mẫu audit 150 câu từ seed DEV mới | Dat | 13/11 |
| 38b | Xác nhận break của Study 1, phương án (a). Không thuộc Step 3 | Dat | 13/11 |
| Q0 | Nhánh mới `spike/p-gen-1-r2` từ `42d81ee`. Nhánh cũ giữ nguyên, tag `spike-p-gen-1-run1`. Không xóa gì | Claude đề xuất, Dat chọn | 16/11 |
| Q1 | **Held-out run 2:** lock mới, case builder mới, seed mới 7.100.230–7.100.259, chạy một lần. Run 1 giữ làm bản đã bị thay (deviation D-36) | Dat | 16/11 |
| Q2 | **Checker v2.1** có ARITHMETIC và sibling rule. Kiểm trong run 2 cùng với v1, v1.5, v2 đã freeze | Dat | 16/11 |
| Q3 | Pilot theo CR-06, 5 tầng × 20 pack. Giữ manifest selection gốc làm dự phòng A1. Chỉ chạy một trong hai, chọn sau khi thầy trả lời về CR-06 | Dat | 16/11 |
| Q4 | Sửa runner và scorer. Scorer chấm chặt; INVALID và ABSTAIN tính riêng, không bao giờ tính là draft sai dùng được, nhưng vẫn nằm trong mẫu số số lượt gọi | Dat; luật chấm do Claude | 16/11 |
| Q5 | Preparer: `deepseek/deepseek-v4.1-flash-1017` và `z-ai/glm-5.3-flash` trên OpenRouter, khóa provider chính hãng. Giá đọc ngày 16/11: DeepSeek $0,30 vào / $1,20 ra; Z.ai $0,15 / $0,50 (USD trên 1 triệu token). Reasoning cố định, giống nhau cho cả hai. Key riêng, giới hạn cứng $5. **Dat trả bằng key của Dat; GO chỉ sau gate R2** | Dat; khóa provider và reasoning do Claude | 16/11 |
| Q6 | C2: 150 câu (5 tầng family × industry, mỗi tầng 30). Một tầng đạt nếu ≥ 27/30 câu được người xác nhận là pack đủ để ra đáp án. Luật này chốt trước khi gán nhãn. Dat dựng packet trên máy Dat rồi gửi Pai **như T0 (Step 2)** | Claude đề xuất, Dat chọn cách làm | 16/11 |
| Q7 | Hồ sơ: deviation D-32→D-36; người thực hiện tự khai báo dùng AI; ghi lại kèm ngày các xác nhận Pai đã đưa; không hỏi lại Pai | Claude đề xuất | 16/11 |
| Q8 | Không merge vào `main` (ruling 30 §6.1: chưa được trước `V2C_INPUT_PACKAGE`) | Claude đề xuất | 16/11 |
| Q10 | Cross-check của Codex: chỉ commit script, JSON và manifest. `inputs/` và `REVIEW_VI.md` để trong zip | Claude đề xuất | 16/11 |
| Q11 | File này là spec duy nhất trên nhánh làm việc. Có review trước mọi bước chỉ làm được một lần. Case builder do một phiên AI khác với phiên viết checker | Claude đề xuất | 16/11 |
| **Chia việc** | **Pai: Q1–Q4. Dat: Q5–Q11. Q6 gán nhãn chung. Claude: Q0 và các gate** | Dat | 16/11 |

## 4. Seed, nhánh, tiền

**Seed:**

| Dải | Dùng cho |
|---|---|
| DEV 7.100.000–7.100.199 | Chỉ dùng seed chưa từng sinh. Seed đã dùng được liệt kê trong các manifest. Mọi seed mới phải ghi log |
| Held-out run 1: 7.100.200–7.100.211 | **Đã dùng, không bao giờ dùng lại** |
| Held-out run 2: 7.100.230–7.100.259 | Dùng **một lần**, sau gate R1 |
| Dải của Study 2 và Study 3 | Không sinh trong Step 3 |

**Nhánh:** cả hai làm trên `spike/p-gen-1-r2`.
- Pai sở hữu:
  - `src/d4s2/checker_*`, `src/d4s2/case_*`;
  - `src/d4s2/part_e_runner.py`, `src/d4s2/part_e_scorer.py`, `src/d4s2/part_e_trial.py`;
  - các test tương ứng;
  - `build/spike/trial/TRIAL_MANIFEST*.json`, `build/spike/PART_D_*`, `build/spike/CHECKER_*`.
- Dat sở hữu phần còn lại.
- Luôn `git pull` trước khi làm, commit nhỏ, không force-push.

**Tiền:** chỉ pilot tốn tiền, ước khoảng $0,15–0,40 cho 200 lượt (cap trong code $3, key giới hạn $5). Dat trả. Mọi việc khác đều $0.

## 5. Phân công

| Người | Việc | Ước tính |
|---|---|---|
| **Pai** | P-0 (khôi phục, dựng môi trường), **Q3 → Q4 → Q2 → Q1** theo đúng thứ tự này, cộng gán nhãn C2 | khoảng 23–33 giờ, cộng 3–4 giờ gán nhãn |
| **Dat** | **Q5 → Q11**: config model, ước tính chi phí, capacity, chạy và chấm pilot; dựng packet C2 và gửi Pai; hồ sơ; W6; báo cáo cuối; cộng gán nhãn C2 | khoảng 17–23 giờ, cộng 3–4 giờ gán nhãn |
| **Claude** | Q0 (đã làm: tạo nhánh, đưa file này lên), các gate R1–R4, kiểm dữ liệu nhãn sau khi lock (**không bao giờ gán nhãn**) | ≤ 24 giờ mỗi gate |

Pai làm Q3 và Q4 **trước**, vì pilot của Dat (Q5) cần hai phần này. Q2 phải xong trước Q1, vì run 2 kiểm cả v2.1.

## 6. Checklist

### Pai

**P-0. Khôi phục và môi trường (làm ngay)**
- [ ] Báo từng thư mục trên máy cũ còn hay mất: `spike_out/checker/heldout/`, `private/`, `spike_out/part_e/`, binder held-out. Chỉ trả lời có/không, **không mở** file trong `private/`.
- [ ] Dựng lại môi trường FAB (`uv sync --frozen --python 3.12` trong `_upstream/fab`). Chạy `python -m d4s2.rebuild_spike replay --label pai_restore`. Ghi kết quả vào `build/spike/ENV_PAI_SETUP_<ngày>.json`.
- [ ] So hash pack DEV CR-06 với `build/spike/PACKS_DEV_CR06_HASHES.csv`. Phải khớp 100% thì máy Pai và máy Dat mới dùng chung manifest được.

**Q3. Manifest pilot theo CR-06** (sửa P1) · khoảng 2–3 giờ
- [ ] `part_e_trial.py` chọn 5 tầng × 20 từ CR-06 DEV, chỉ lấy SOLVED_MATCH không suy biến: SX COPY, SX AGGREGATE, SX ARITHMETIC, staffing COPY, staffing AGGREGATE. Cố định seed chọn.
- [ ] Giữ manifest selection gốc thành `TRIAL_MANIFEST_A1_FALLBACK.json`.
- [ ] Manifest ghi sha256 của từng pack, không có đáp án. Test kiểm payload không chứa gold.

**Q4. Runner và scorer** (sửa P3) · khoảng 5–7 giờ
- [ ] Ledger bền vững `ledger.jsonl`: ghi phần tiền dự trù **trước** mỗi lượt gọi; ghi response và usage **ngay sau** khi nhận.
- [ ] Cap cộng dồn qua các lần chạy, đọc từ ledger.
- [ ] Chạy tiếp được: bỏ qua các cặp (trial_id, model) đã xong, không gọi trùng.
- [ ] Retry tối đa 1 lần mỗi lượt, có tính vào cap.
- [ ] `content` là `null` hoặc thiếu thì ghi INVALID, không crash. Luôn ghi `RUN_SUMMARY.json`, kể cả khi lỗi.
- [ ] Hỗ trợ trường `provider` (order, `allow_fallbacks: false`) và `reasoning` trong config. Giá trị cụ thể do Dat điền ở Q5.
- [ ] Viết `trial/SCORING_RULES.md` trước khi chạy:
  - chấm chặt theo prompt;
  - 5 loại kết quả;
  - chỉ "sai giá trị" mới tính là draft sai dùng được;
  - ABSTAIN và INVALID vẫn nằm trong mẫu số.
- [ ] Mock test các trường hợp:
  - ANSWER đúng, ANSWER sai, đúng giá trị nhưng sai trích dẫn;
  - INVALID: `null`, thiếu trường, JSON hỏng;
  - lỗi HTTP rồi retry;
  - crash rồi chạy tiếp mà không gọi trùng;
  - chạm cap.
- [ ] Tất cả pass. Log lưu **UTF-8**.
- [ ] Ghi yêu cầu **gate R2 (phần Pai)** vào `GATES.md`.

**Q2. Checker v2.1** (sửa P8) · khoảng 4–6 giờ · **phiên AI A**
- [ ] `src/d4s2/checker_v21.py`: v2, cộng ARITHMETIC (bind mọi toán hạng, tính lại công thức cố định), cộng sibling rule (từ chối nếu cùng dòng hoặc header có nhãn của tài khoản khác).
- [ ] v1, v1.5, v2 giữ nguyên từng byte (`.gitattributes -text`).
- [ ] Unit test cho ARITHMETIC và sibling rule.

**Q1. Held-out run 2** (sửa P4–P7) · khoảng 10–14 giờ · **case builder do phiên AI B viết, phiên B không được thấy code checker**
- [ ] **Case builder mới**:
  - chỉ dùng pack SOLVED_MATCH (chạy solver đã freeze trên mọi pack, kể cả held-out);
  - mỗi claim mang theo trường được hỏi, và **v1 cũng nhận trường đó**;
  - decoy `wrong_column` thật: trích sang cột khác có cùng giá trị;
  - gắn tag `original`/`cr06` và `VALUE`/`COMPUTED`;
  - có ARITHMETIC.
- [ ] Ghi vào `build/spike/CASE_BUILDER_PROVENANCE.md`: phiên B được đưa những gì.
- [ ] Bộ DEV: bảng checker × loại decoy × VALUE/COMPUTED × tag, cả số đếm và tỷ lệ.
  - v1.5 với COMPUTED ghi **"không hỗ trợ"**.
  - 10 phản ví dụ mỗi checker.
  - `build/spike/handwritten_cases/README.md`: chỗ và định dạng cho 20 case viết tay.
- [ ] `PART_D_LOCK.md`: selection, các loại case, số case mỗi ô, bảng báo cáo, dải seed 7.100.230–259, cách xử lý run 1, deviation D-36.
- [ ] → Yêu cầu **gate R1** → khi PASS thì freeze (commit code, rồi `CHECKER_FREEZE_R2.json` chứa hash các file **và** sha256 của lock).
- [ ] Held-out run 2: sinh 10 binder từ seed 7.100.230 trở đi, chạy v1, v1.5, v2, v2.1 **một lần**. Seed nào sinh lỗi thì ghi lại rồi dùng seed kế tiếp. Sau đó không sửa gì nữa.
- [ ] Đóng zip case và kết quả held-out, **commit sha256 của zip vào git** và gửi zip cho Dat, để mất máy không làm mất dữ liệu nữa.
- [ ] `CHECKER_PART_D_REPORT_R2.md`: bảng run 2; run 1 ghi là bản đã bị thay; giới hạn (decoy tự dựng, không phải tỷ lệ lỗi thực tế).

**Gán nhãn C2** · khoảng 3–4 giờ
- [ ] Nhận zip từ Dat, gán nhãn 150 câu **một mình**, nộp CSV. Lock xong mới đối chiếu với Dat.

### Dat

**Q5. Pilot** (sửa P1) · khoảng 6–8 giờ
- [ ] Điền config: 2 model, provider chính hãng, `allow_fallbacks: false`, reasoning cố định, temperature 0, key đọc từ `PART_E_OPENROUTER_API_KEY`. Kiểm lại giá vào ngày chạy.
- [ ] `build/spike/PILOT_ESTIMATE.md`:
  - token mỗi lượt (mean, p95, max) từ 100 payload thật;
  - chi phí 100 × 2 lượt cộng 20%, ghi giá, ngày và provider;
  - so với ngân sách $8 / $32 / $40.
- [ ] Capacity theo CR-06: yield SOLVED_MATCH khi bỏ cap (chạy solver trên mọi ô map được); forecast TEST và TRAIN (CR-06 là chính, selection gốc là sensitivity).
- [ ] → Yêu cầu **gate R2**. Smoke test 2 lượt (dưới $0,01) nằm trong lần GO.
- [ ] Dat GO bằng chữ → chạy pilot bằng key riêng giới hạn $5 → chấm → `trial/PILOT_RESULT.md` có dự báo cho gate (b).

**Q6. C2** (sửa P2) · dựng packet 4–6 giờ, gán nhãn 3–4 giờ, đối chiếu khoảng 1 giờ
- [ ] `build/spike/C2_PLAN.md` viết **trước** khi dựng: 5 tầng × 30, tag PRIMARY/CR06_ONLY, danh sách seed DEV mới, luật đạt ≥ 27/30 mỗi tầng, quy trình như T0-R35.
- [ ] Dựng packet trên máy Dat. Key và output solver chỉ để trong `private/`. Có test báo lỗi nếu key bị track. Sửa `rebuild_spike.py` để không dựng bộ audit cũ nữa.
- [ ] **Phiên agent dựng packet không được cho Dat hay Pai xem đáp án.**
- [ ] **Bỏ cột `minutes`** khỏi template, GRADER và SUBMIT_LABELS (quyết định của Dat ngày 16/11). Giờ chấm chỉ ghi vào hours log. Test lại tool trước khi gửi.
- [ ] Đóng zip cho Pai **như T0 Step 2**: ITEMS.html, GRADER, codebook, template CSV, hướng dẫn. → Yêu cầu **gate R3** → gửi Pai.
- [ ] Hai người gán nhãn độc lập → lock → đối chiếu → báo cáo PRIMARY và CR06_ONLY riêng. Dat gửi Claude dữ liệu nhãn đã lock để kiểm (Claude không gán nhãn).

**Q7. Hồ sơ** (sửa P9, P10) · khoảng 2 giờ
- [ ] DEVIATIONS:
  - D-32: đáp án audit cũ lộ trong lịch sử git;
  - D-33: Part D run 1 thiếu lock;
  - D-34: Part E chuyển sang CR-06;
  - D-35: lỗi case builder ở run 1;
  - D-36: held-out run 2 và lý do.
- [ ] Ghi lại kèm ngày các xác nhận cũ của Pai (`CONFIRMATIONS_PAI.md`); khai báo dùng AI cho E/W6 (Pai trả lời một dòng); ACCESS_LOG.
- [ ] `MANIFEST_SPIKE.sha256` hash trên byte đã chuẩn hóa LF; log pytest UTF-8.

**Q8 + Q10.** · khoảng 30 phút
- [ ] Không merge vào `main`.
- [ ] Commit phần cross-check của Codex: chỉ script, JSON và manifest.

**Q11 + W6 + báo cáo cuối.** · khoảng 4–5 giờ
- [ ] Rebuild 2 lần, hash bằng nhau (held-out run 2 kiểm bằng hash, không sinh lại).
- [ ] Spike suite và full suite đều pass; `src/d4` giống `199f7e6` từng byte.
- [ ] `SPIKE_P_GEN_1_REPORT.md` cập nhật:
  - nhãn NARROW (Phase C, không đổi);
  - Part D run 2;
  - kết quả pilot;
  - kết quả C2;
  - mọi mục checklist ghi PASS/PARTIAL kèm bằng chứng;
  - run 1 ghi là bản đã bị thay.
- [ ] → Yêu cầu **gate R4** (Claude review, rồi Codex cross-check) → push → **Step 3 đóng**.

## 7. Gate review

| Gate | Trước bước | Claude kiểm | Chặn |
|---|---|---|---|
| R1 | Freeze Part D, held-out run 2 | Bộ DEV, lock, tính độc lập của case builder (phiên A và B), dải seed | Sinh bất kỳ seed held-out nào |
| R2 | Pilot trả phí | Q3, Q4, config Q5, ước tính chi phí, log mock test | Mọi lượt gọi trả phí |
| R3 | Gửi packet C2 | Packet không có đáp án, đủ tầng, key được niêm phong | Gán nhãn |
| R4 | Đóng Step 3 | Mọi mục checklist có bằng chứng | Đóng Step 3, bắt đầu PREREG-G |

Cách yêu cầu một gate: ghi hash commit và danh sách đường dẫn bằng chứng vào `build/spike/GATES.md`, rồi báo Dat. Claude trả lời trong 24 giờ.

## 8. Lịch

| Ngày | Pai | Dat |
|---|---|---|
| 16–17/11 | P-0 | C2_PLAN, dựng packet C2 |
| 17–19/11 | Q3, Q4 → gate R2 (phần Pai) | Config Q5, PILOT_ESTIMATE, capacity |
| ~20/11 | Q2 | Gate R2 → GO → pilot (khoảng $0,15–0,40) |
| 20–22/11 | Q1 bộ DEV và lock → gate R1 | Gate R3 → gửi packet C2 cho Pai; chấm pilot |
| 23–24/11 | Held-out run 2 | Q7, Q10 |
| 24/11–6/12 | Gán nhãn C2 | Gán nhãn C2, đối chiếu, W6, báo cáo cuối |
| ~6/12 | — | Gate R4 → **Step 3 đóng** → PREREG-G trước 10/12 |

Song song, ngoài Step 3:
- log giờ làm hằng tuần (cả hai);
- answer key RQ4-VN (Pai; corpus freeze 30/11);
- nhãn 38b (cả hai, khoảng 10/12).
