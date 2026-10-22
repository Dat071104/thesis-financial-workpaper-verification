# FAB D4 — bản tổng hợp cuối của advisor để Claude/Opus lập plan

**Ngày:** 2026-10-07, Asia/Bangkok. **Trạng thái:** DESIGN HANDOFF / EXECUTION HOLD.

**Vai trò:** Sol tổng hợp requirements và review; Claude/Opus viết plan, PREREG, registry và prompt; Luna chỉ thực thi khi owner mở pha; owner quyết tiền, quyền thực thi và bất đồng còn lại.

Đây là tài liệu mới trong thư mục handoff riêng. Không sửa hoặc thay thế trên đĩa bất kỳ governance, STATE, PREREG, dataset, receipt hay file frozen nào. Những thay đổi được mô tả dưới đây là yêu cầu cho bản plan tiếp theo, chưa phải amendment đã thực thi.

## 1. Quyết định và phạm vi hiện tại

1. Hướng #4 là hướng chính trong trao đổi này. EIR là method ứng viên, chưa có scientific result và chưa được khẳng định là thesis winner.
2. Backbone chính đã được owner chọn: `gpt-6-luna`. Effort `medium` áp dụng cho model trong thí nghiệm; không phải chỉ đạo hạ reasoning effort của Codex coordinator/executor.
3. Claim lõi giới hạn trên backbone, task và ngân sách thực sự được kiểm. Không gọi luna là yếu trước khi đo; cũng không suy ra hiệu quả trên mọi model giá thấp hoặc frontier.
4. Bộ baseline ở §5 được chốt. Không thêm điều kiện trả phí chỉ để giải đáp một câu hỏi mở rộng ngoài claim lõi.
5. J01: kiểm evaluator bằng judge khác họ trên tập con + human validation mù phải nằm trong lõi. Opus chưa có phản hồi riêng với J01 trong dữ liệu chuyển qua chat; đưa yêu cầu này vào plan mới để đóng điều kiện review.
6. X1–X4 vẫn là mở rộng. Transfer frontier là mở rộng ưu tiên đầu tiên nếu lõi đạt; không tự mở.
7. Mọi pha vẫn HOLD, kể cả PREP-1 $0. Không tự fallback sang terra; nếu luna không qua gate, dừng nhánh M và báo kết quả. Chuyển backbone là quyết định owner riêng.
8. Không nạp tiền, tạo key, đọc credentials/.env, gọi provider/judge, chạy Docker/replay/grading, mở FINAL hoặc tìm topic thay thế trong lượt lập plan.

## 2. Đích đến khoa học và bài toán CS

Cho workpaper tài chính do LLM sinh, tài liệu nguồn và thủ tục:

`V(W0, D, P; backbone, tools, budget) -> (F, W1, a)`

- `W0`: artifact đã điền, do LLM/agent sinh.
- `D`: binder bằng chứng được phép nhìn thấy.
- `P`: thủ tục/hướng dẫn công khai cho task.
- `F`: finding có vị trí, verdict, bằng chứng, quyết định và giá trị đề nghị sửa.
- `W1`: artifact sau sửa theo chính sách đã đăng ký.
- `a`: quyết định ACCEPT / REPAIR / ESCALATE ở đơn vị đã định nghĩa. Plan phải phân biệt action ở mức discrepancy với action tổng thể của workbook.

**Bài toán:** sửa lỗi dưới bằng chứng và compute hữu hạn, đồng thời kiểm soát việc làm hỏng nội dung đúng. Hai chuyển trạng thái chính là FAIL->PASS (correction) và PASS->FAIL (corruption).

**Đích đến lõi:** xác định liệu EIR tạo được lợi thế correction–corruption/chất lượng–chi phí so với các baseline mạnh trên luna và FAB hay không, với evaluator đã kiểm, trên FINAL không dùng phát triển. Câu trả lời có thể là POSITIVE, NEGATIVE, INCONCLUSIVE hoặc BLOCKED tùy bằng chứng. Không định sẵn kết quả dương.

Demo phục vụ kết quả này. Agentic-RAG/app rộng hơn là artifact sản phẩm; số module hoặc số agent không tự tạo scientific contribution.

## 3. Gap, novelty và giới hạn claim

**Gap làm việc:** chưa có kết quả được kiểm ở đây cho việc review biến đổi workpaper đa tài liệu ở mức tiêu chí như thế nào, và liệu tái dựng độc lập + adjudication có evidence + sửa có chọn lọc cải thiện trade-off dưới đối chứng model/ngân sách hay không. Collision audit có mục tiêu sẽ xác minh phần gap/novelty khi owner mở lại; không dùng các câu tuyệt đối “chưa ai làm”.

Không claim:

- independent verification là ý tưởng mới;
- CR/KR là metric mới do thesis phát minh;
- finance setting hoặc việc tích hợp các block tự chứng minh novelty;
- tương quan completion với review-minus-completion là bằng chứng anchoring;
- ablation một thành phần tự chứng minh interaction thống kê giữa nhiều thành phần;
- kết quả rubric PASS là chứng nhận toàn bộ workbook đúng hoặc đủ chuẩn sử dụng kiểm toán thật.

Contribution có thể bảo vệ nếu có bằng chứng:

1. Đặc tả verifier/policy đủ cụ thể để tái hiện.
2. Đánh giá chuyển trạng thái ở mức tiêu chí và audit evaluator trong setting FAB.
3. Lợi ích hoặc giới hạn của method so với các baseline hấp thụ đơn giản, trên dữ liệu không dùng phát triển.
4. Artifact tái hiện được và demo phản ánh kết quả thực.

Nếu muốn claim mỗi component chịu lực, cần contrast tương ứng. Một component không đổi CR/KR vẫn có thể ảnh hưởng coverage/escalation; phải đo đúng chức năng. Ablation offline đo chính sách trên log cố định, không mặc định đại diện cho toàn bộ agent nếu chạy lại với instruction khác.

## 4. Đặc tả M cần có trong plan/registry

EIR gồm:

1. Tái dựng từ template chính thức, D và P, không thấy giá trị W0.
2. Căn hàng W0 với W_fresh theo luật đã freeze -> discrepancy set Δ.
3. Phiên adjudication mới, ẩn provenance, thấy candidate A/B và D/P/tools theo quyền của M.
4. Sửa theo evidence và preservation policy; không đủ căn cứ thì giữ W0 và đánh dấu unresolved.
5. Escalation ở đơn vị đã định nghĩa; output F/W1/a.

Claude phải ghi được thuật toán/quy tắc, không chỉ sơ đồ module:

- row key, duplicate/missing row, added/deleted row, formula và tolerance;
- discrepancy block khi nhiều ô/phụ thuộc liên quan; xử lý candidate xung đột;
- quyền tạo giá trị thứ ba hay chỉ chọn A/B. Chọn một lớp phép sửa trước thí nghiệm;
- STRONG/WEAK/NONE hoặc schema evidence khác, cách kiểm citation và quyết định sửa;
- chính sách giữ nguyên, unresolved, severe corruption và retry/termination;
- cách apply patch và kiểm artifact hợp lệ;
- provenance masking, random seed A/B và thông tin còn có thể nhận diện nguồn.

Ẩn nhãn không bảo đảm loại hết self-preference. Không cung cấp rubric, gold, prior score, grader report, annotation hoặc rubric-derived map cho M/baseline/demo.

## 5. Registry baseline lõi đã chốt

Các ID dưới đây là ID của bản plan mới. Trong bản cũ B3 từng chỉ FRESH; từ bản này **FRESH có tên riêng, B3 là deterministic numeric**. Ghi migration rõ để không lẫn receipt.

| ID | Định nghĩa | Quyền/thông tin | Yêu cầu đối chứng |
|---|---|---|---|
| B0 | W1=W0 | Không chạy agent | Mốc PRE, offline |
| B1-NEW | Review chuẩn, sửa lỗi và giữ work đúng | W0,D,P; harness/tools chuẩn | Baseline chính, chạy mới |
| FRESH | Làm lại từ template trống | T,D,P; harness/tools chuẩn | Cùng run W_fresh dùng cho M; không best-of-N |
| B2 | Prompt verify-then-revise mạnh | W0,D,P; harness/tools chuẩn | Prompt build trên DEV; không cố ý làm yếu |
| B4E | Adjudication với cùng W_fresh,Δ,thứ tự A/B,P,schema | Không truy cập D/evidence/tool; phần khác được ghi rõ tương đương M | Contrast quyền truy cập evidence trong pipeline |
| NAIVE-MERGE | Áp mọi forced-choice A/B từ log B4E trước gate | Log B4E, offline | Đối thủ glue; không cần một run B4 riêng |
| B5 | Review chuẩn được thêm ngân sách deliberation/review round | W0,D,P; cùng backbone/route/effort | Budget-matched, tính đầy đủ chi phí M không chia sẻ |
| B3 | Footing, kiểm công thức, tham chiếu chéo theo quy tắc | Chỉ W0,D,P nhìn thấy được; không LLM | Bắt buộc cho tầng numeric thuộc phạm vi; xây trên DEV |
| M | EIR | Theo §4 | Method ứng viên |

**Fairness:**

- Cùng model, phiên bản/ID, effort, route/provider đã ghim, harness và đợt chạy cho các condition agent lõi. Randomize/interleave thứ tự theo plan.
- B4E và M dùng chung candidate/Δ và A/B. Log forced-choice ngay cả khi abstain. Evidence gate của B4E phải được mô tả; nếu nó giữ tất cả W0 do thiếu evidence, vẫn báo và dùng NAIVE-MERGE để giữ đối thủ merge đơn giản có khả năng sửa.
- B5 khớp ngân sách tiền theo plan (đề xuất dung sai ±20%), ghi thêm token/call/tool/time. Không gọi là exact compute-matched nếu chỉ khớp tiền.
- B5 bắt kịp M -> “chưa thể hiện lợi thế so với đối chứng ngân sách”; không tự suy ra compute là nguyên nhân duy nhất.
- Chi phí full M gồm fresh dù dùng lại artifact; không cho FRESH chi phí khoa học bằng $0 chỉ vì chia sẻ trong campaign. Báo incremental cash riêng.
- B3 chỉ so trên tập tiêu chí thuộc phạm vi công khai của nó; không gán lợi ích/không lợi ích numeric cho toàn bộ method.

**Offline:** ablation preservation/escalation và OMP là đầu ra bổ sung từ log với luật đã freeze. OMP=`max(z0,zF)` theo tiêu chí là proxy chẩn đoán; không phải trần workbook khả thi, không dùng làm hard gate strict.

## 6. X5 tối thiểu — J01 bắt buộc cho evaluator

Judge chính dự kiến cùng họ với backbone. Cùng backbone giữa conditions không chứng minh bias_M=bias_baseline: M/FRESH và B1 có thể giữ hoặc viết lại nội dung khác nhau.

X5 tối thiểu nằm trong lõi:

1. Chọn tập con ghép cặp theo luật đăng ký trước, phủ các contrast quyết định kết luận; không chỉ lấy những ca M thắng.
2. Cùng output/criterion/evidence packet được một judge khác họ đánh giá; che condition/model/provenance, prior verdict và prior score.
3. Human validation mù với hai coder độc lập trước reconciliation; không gọi sinh viên là expert gold. Expert chỉ được ghi khi thực sự tham gia.
4. Phủ correction, corruption và một mẫu no-transition; báo n, agreement, precision và phạm vi validation. Precision của predicted transitions không tự cho biết recall.
5. Khi disagreement đủ để đảo headline/claim an toàn, human adjudication hoặc INCONCLUSIVE; không chọn judge cho kết quả thuận lợi.

Không yêu cầu chấm lại toàn bộ dataset bằng judge thứ hai. Không coi judge khác họ là ground truth. Claude chốt sample rule, n/census rule và decision rule trong prereg; hạch toán chi phí thực, không mặc định X5 miễn phí.

## 7. Dataset, split và niêm phong

**Lõi K=1:** W0 chính thức của FAB. W0 do agent sinh có lỗi tự nhiên trong benchmark; không thêm corruption tổng hợp để cứu headroom.

Split metadata-only bằng luật/seed đã đề xuất, trước E2: 1 binder DEV (8 task), 2 PILOT (15), 3 FINAL (22). Counts và manifest phải được kiểm khi mở pha chuẩn bị; hiện chưa có split artifact được tạo trong lượt này.

- DEV: build/debug/schema/prompt/baseline deterministic.
- PILOT: E2/E3 và gate đầu tư; không nhập headline confirmatory nếu đã dùng phát triển.
- FINAL: không mở kết quả để chọn model/prompt/gate; run agent FINAL của luna thực hiện sau freeze v2-C.

Niêm phong cả score/report/annotation/transition table và trường outcome trong trajectory, không chỉ file chấm cuối. Chỉ metadata được phép phục vụ split/roster. Nhãn phân tầng rubric-derived chỉ dùng evaluator/analysis, không vào context build M.

Nếu E1 cần calibration toàn bộ W0, một evaluator tách biệt xử lý FINAL và chỉ trả số tổng hợp được cho phép trước; không xuất task-level outcome cho phiên phát triển. Hash/access log không chứng minh không có leakage: phải ghi quyền đọc và nội dung thực tế đã đọc.

Sau mở FINAL: không đổi method, model, prompt, gate, threshold, eligibility hoặc luật chọn run để cải thiện score. Sửa bug thực thi phải có policy fail-closed/amendment và báo phạm vi ảnh hưởng, không tuning trên FINAL.

## 8. Định nghĩa metric — sửa lỗi của bản GPT web

Với criterion (i,k), z0 là verdict PRE của W0, zR của B1, zF của fresh, zM của M. Tất cả contrast dùng cặp eligible chung theo luật đã đăng ký.

`CR_X = P(zX=1 | z0=0)`

`KR_X = P(zX=0 | z0=1)`

`FFP = P(zF=1 | z0=0)`

`FSRM_cond = P(zF=1 | z0=0, zR=0)`

`FSRM_count = #(z0=0,zR=0,zF=1)`

`H_CR = FFP - CR_B1`

Trên cùng tập lỗi W0 eligible:

`H_CR = [#(zF=1,zR=0) - #(zF=0,zR=1)] / #(z0=0)`

**FFP không phải FSRM_cond.** Không trừ hai rate khác mẫu số. Không gọi một lượt fresh thành công là bằng chứng model “biết nhưng bỏ qua”.

FFP/H_CR là chẩn đoán/gate đầu tư, không là trần chung của EIR khi tiêu chí đa ô hoặc phép sửa có thể tạo giá trị thứ ba. H_CR không dương không chứng minh mọi lợi ích preservation không tồn tại; không tự mở method preservation riêng.

Metric bắt buộc: CR/KR và số đếm/mẫu số, raw transition matrices, strict/partial theo eligibility chính thức, full/incremental cost và usage. Residual=1-CR chỉ trên cùng cohort eligible.

Metric theo claim: detection precision/recall chỉ khi matcher được định nghĩa/validation; risk–coverage khi claim selective decision; AURC khi ranking/tie handling hợp lệ; latency khi claim runtime/demo. Không thêm chi phí matcher chỉ để đủ một bảng metric.

Giữ CR/KR trên toàn cohort eligible kể cả ESCALATE. Risk–coverage là phân tích riêng; không loại phần khó để làm đẹp safety. UNSCORED, unstable PRE, replay invalid, provider/harness failures phải có counts, coverage và sensitivity; không biến chúng thành PASS/FAIL khoa học.

## 9. Gates: căn cứ cho plan, chưa freeze thực thi

Các ngưỡng dưới là gate đầu tư đã thảo luận; không phải scientific result hay power guarantee. Claude viết công thức/counts/CI/confidence level/retry rõ trong plan và prereg. Không giữ chỉ dẫn “dùng bản sửa nháp R...” thay cho luật thực thi.

### E0 — khả năng hạ tầng

Khi owner mở: smoke test hữu hạn cho exact model/effort/route/provider, usage ledger và sandbox. Agent không thấy rubric/gold/grader outcomes. Không chạy được -> BLOCKED_INFRASTRUCTURE. Route/effort không hỗ trợ -> không đổi âm thầm.

E0 đo khả năng chạy và cost sơ bộ, không chứng minh headroom hoặc method effectiveness.

### E1/G1 — evaluator

Repeated PRE/POST policy, request fingerprints, retry/vote rule, disagreement, grading coverage, aggregate calibration và human check. Dải [9,17]/44 và partial ±3 pp chỉ là calibration screen đề xuất; cần thống nhất eligibility/mẫu số trước freeze, không gọi là parity.

Flip rate >10% -> k=3 cho changed requests theo cùng chính sách mọi condition và ước tính lại tiền. Phiếu không hợp lệ/không đủ consensus -> trạng thái riêng. Noise không phải safety margin.

Không đủ evaluator validity -> BLOCKED_EVALUATOR, không scientific NO-GO của M. Không tự mở F-DET.

### E2/G2 — headroom trước build

B1-NEW + FRESH của luna trên DEV+PILOT: 23 task x 2 điều kiện = khoảng 46 run nếu roster hợp lệ, một fresh attempt cố định mỗi task. Repeat sensitivity chỉ khi được đăng ký/được owner mở; không chọn lượt tốt nhất.

Gate correction đề xuất:

- H_CR>=10 pp;
- cận dưới CI bootstrap task-cluster một phía 80% >0;
- ít nhất 5 FSRM criteria thuộc >=3 task; báo phân bố binder;
- human validation đạt tiêu chuẩn đã đăng ký và evaluator/trust đủ dùng.

Plan phải ghi precision threshold, confidence level và công thức CI; sample target khoảng 30/tầng/census đã thảo luận không tự bảo đảm PASS. Không sao chép số “17/20” nếu chưa ghi confidence level và phương pháp interval.

GO -> build trên DEV. Thiếu mẫu/coverage/validity -> INCONCLUSIVE/BLOCKED. Không qua gate đầu tư hợp lệ -> dừng nhánh M, không tự chuyển terra, không cứu bằng best-of-N hoặc topic khác.

### DEV / freeze v2-C

Build M, B2, B4E/B5, B3 và log trên DEV; đo cost thực; đóng mọi policy trước E3. Nếu không đủ tiền để giữ các đối chứng lõi và X5, owner có thể dừng hoặc điều chỉnh scope trước outcome liên quan; không bỏ âm thầm baseline để giữ claim.

### E3/G3 — pilot đầu tư

- CR(M)-CR(B1-NEW)>=10 pp và >=2 extra human-confirmed corrections thuộc >=2 task.
- Không tăng human-confirmed corruption để GO.
- Không bị baseline đơn giản thuộc phạm vi tương ứng Pareto-dominate ở cost hợp lý (dung sai 1.2x theo plan).
- Kiểm riêng numeric với B3; strict chỉ báo cáo, không hard gate trên pilot nhỏ.

Nếu dùng luật +1 corruption nhẹ -> GREY, phải định nghĩa nhẹ/nghiêm trọng trước và xác nhận mù; không cho ca đó trực tiếp GO. Không có severity codebook hợp lệ thì không dùng ngoại lệ. Tối đa một repeat đã đăng ký, đối xứng cho contrast cần giải quyết, gộp mọi lượt; không chọn best run, không sửa prompt để cứu pilot.

Gate pilot không chứng minh superiority/non-inferiority và NO-GO đầu tư không đồng nghĩa scientific NEGATIVE.

### E4 — kết quả xác nhận

FINAL sau freeze, K=1, các condition lõi và X5. Primary contrast M vs B1-NEW; các contrast với B2/FRESH/B4E/NAIVE/B5/B3 quyết định những claim thành phần/phạm vi tương ứng.

Report effect sizes và CI trên chênh lệch CR/KR, không chỉ CI riêng mỗi rate. “Không thấy corruption tăng” ở point estimate chưa chứng minh không tăng KR. Margin đề xuất cho claim no-increase là epsilon_KR=0; chỉ claim khi cận trên CI đáp ứng. Nếu không, ghi chưa xác định, không lấy noise làm margin.

Không gọi “thắng mọi baseline” nếu chỉ primary contrast đạt. Chọn primary/secondary và chính sách nhiều contrast trước; không chọn đối thủ hoặc subgroup có lợi trên FINAL.

## 10. Thống kê, human validation và reproducibility

Criterion không phải independent sample. Ghép cặp theo task và cùng W0; mọi additional W0/attempt nằm trong task cluster. Task-cluster bootstrap xử lý phụ thuộc trong task, chưa giải hết các task cùng binder. FINAL chỉ 3 binder: báo từng binder và độ nhạy; không tuyên bố precision cao cho khái quát toàn ngành.

Nếu chỉ một agent run mỗi task/condition, CI phản ánh biến thiên giữa các task trong thiết kế đó, không đầy đủ stochastic variation giữa runs. Nêu giới hạn; không tự thêm repeat chưa có ngân sách.

Human validation: hai coder độc lập trước reconciliation; blind condition/model/prior verdict; codebook và packet bằng chứng; counts/confusion/CI/agreement theo tầng. Nếu có expert, ghi phạm vi họ chấm; nếu không, gọi manually adjudicated subset. Outcome-based stratified sampling phải ghi weights/census rule để không diễn giải precision mẫu chọn thành population rate.

Reproducibility: exact prompt/spec/hash, task/run/source IDs, model/provider/effort/parameters, tools/version, inputs/outputs, Δ, forced-choice, evidence location, patch, evaluator votes/status, usage/cost/latency/error/retry. Không lưu/transmit credentials. Script/manifest hash chứng minh artifact identity; không chứng minh correctness.

## 11. Chi phí và fallback

$25–60 cho lõi luna là INFERENCE từ trao đổi, không phải quote giá hiện tại đã xác minh hoặc ngân sách owner đã duyệt. Chưa có run mới/cost measurement trong lượt này. Giá/token thấp không đảm bảo giá/run thấp.

Plan tính theo số run/request thực: E0/E1/E2/DEV/E3/E4, X5/human effort, retry cap, grading repeats, cache và overhead. Tách cash incremental, full equivalent fresh cost và thời gian người. Chỉ dùng batch nếu route/validity/availability được kiểm khi owner mở.

Owner mở tiền theo gate. Hết cap -> dừng, giữ receipt và trạng thái; không đổi provider/model/fallback để tiếp tục scored cohort. Luna trượt G2 -> dừng mặc định. Terra hoặc nhánh khác cần quyết định owner riêng và prereg tương ứng.

## 12. Mở rộng đã tách riêng

| Khối | Khi nào có ý nghĩa | Claim được phép nếu thực hiện hợp lệ |
|---|---|---|
| X1 masked/unmasked | Sau lõi/gate, owner mở riêng | Effect của W0 exposure trong pipeline; không mặc định chứng minh duy nhất cơ chế tâm lý anchoring |
| X2 transfer | Ưu tiên mở rộng đầu tiên nếu lõi đạt | Hiệu quả trên model cụ thể được kiểm; screen nhỏ không đủ claim phổ quát |
| X3 augmentation K=2 | Owner mở và đóng luật pool trước rút/chấm | Kết quả trên augmentation có kiểm soát, báo W0 chính thức riêng |
| X4 RQ1 10 reviewers | Có ngân sách cho characterization rộng | Bản đồ reviewer được kiểm, không thay claim lõi luna |

X5 tối thiểu là core; phần X5 lớn hơn vẫn có thể là mở rộng.

X1 phải contemporaneous, same model/route/tools/budget policy/instruction, chỉ treatment W0 exposure khác; không dùng published fresh cũ vs unmasked mới. X3 không còn cần loại terra/sol vì luna không ở published pool, nhưng integrity/trust filtering vẫn tạo điều kiện. Luật FAB chưa xác minh -> không gọi pool FAB-equivalent, không thay bằng default rồi giữ nhãn gốc.

## 13. Demo và mức điểm

Demo dùng actual observed artifacts, nguồn, vị trí, diff và quyết định. Có thể hiển thị ca M thắng nếu quan sát được, cùng ca baseline hấp thụ/M thất bại/escalation. Finding của baseline không có structured ACCEPT thì không tự gán ACCEPT chỉ vì nó không sửa.

Không dùng câu “không làm hỏng mọi nội dung đúng”. Chỉ mô tả phạm vi kiểm/patch đã chứng minh. FAB PASS không bảo đảm ngoài rubric. Escalation về missing/inconsistent evidence chưa chắc có gold thích hợp trong FAB; không suy ra năng lực xử lý mọi tình huống kiểm toán thực tế.

“9–10/10” là mục tiêu tham vọng của GPT web, không dự báo có căn cứ khi chưa có rubric trường/thầy và kết quả. Causal/transfer làm claim rộng/mạnh hơn; không tự động quyết điểm. Kết quả âm sạch có giá trị nhưng contribution method phải mô tả đúng, không giả vờ tương đương method positive.

## 14. Nguồn đã đối chiếu trong cuộc trao đổi

- [FAB paper](https://arxiv.org/html/2609.32835v1) — Table 1/4; rubric scope; completion/review setting. ρ=-0.8303 được tính lại từ 10 model chung, chỉ mô tả và có mathematical coupling.
- [FAB dataset](https://huggingface.co/datasets/modusaudit/FinancialAuditBench) — template completion và workpaper review; shared binder. Byte equality 45/45 và replay trust do package Claude báo, chưa được Sol tự replay ở đây.
- [CoVe, ACL](https://aclanthology.org/2024.findings-acl.212/) và [CoVe, arXiv](https://arxiv.org/html/2309.11495v2) — độc lập khỏi draft đã có precedent.
- [MT-Bench](https://arxiv.org/html/2306.05685v4) — independently generated reference before judging; prompt giải trong context có candidate là thiết kế khác.
- [Correction/Corruption](https://arxiv.org/html/2604.18245v3) — hai rate chuyển trạng thái, không là metric mới của thesis.
- [Anchoring](https://arxiv.org/abs/2608.25869) — prior-score metadata trong judge, không tự là nguyên nhân review workpaper.
- [Self-preference](https://arxiv.org/abs/2404.13076) — lý do không giả định source labels là toàn bộ tín hiệu nhận diện.
- [PCAOB AS 1105](https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105) — .19/.20 làm nền domain; không chứng nhận compliance EIR.

Nguồn được kiểm trong cuộc trao đổi ngày 2026-10-07. Đây không phải full collision audit và không thay PREP-1 sau này.

## 15. Đầu ra Opus cần giao để đóng vòng

Opus viết một bản plan nhất quán với brief này, registry và traceability checklist. Chốt chi tiết triển khai bình thường; đánh dấu các tham số chưa kiểm thay vì gọi VERIFIED. Có thể chuẩn bị PREREG/prompt DRAFT/HOLD; không thực thi hay tự ký scientific freeze.

Đối chiếu từng mục `05_CLOSURE_CHECKLIST.md`. Nếu đã áp dụng, kết “PLAN CONSOLIDATED / EXECUTION HOLD”. Nếu còn bất đồng thực chất ảnh hưởng validity, tối đa một BLOCKER kèm sửa tối thiểu để owner quyết. Không mở lại baseline, model search hoặc tất cả điều kiện mở rộng vì mục tiêu điểm cao.
