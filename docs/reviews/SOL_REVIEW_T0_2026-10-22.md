Generated: 2026-10-22T17:09:58+07:00
Author: Sol (reviewer theo prompt 24; effort max)
Files produced:
- `docs/reviews/SOL_REVIEW_T0_2026-10-22.md`: sha256 ghi bên ngoài tại `docs/reviews/MANIFEST.sha256`, tránh tự nhúng hash của chính file.

# SOL REVIEW T0 — bàn giao Claude, co-advisor / plan owner

**Kết luận:** FREEZE SAU KHI SỬA. Có **0 FATAL, 10 MAJOR, 4 MINOR**. Đây là review thiết kế và khả năng thực thi, không phải kết quả thực nghiệm. Không có finding nào trong vòng này đòi bỏ đề tài.

**Phạm vi thực hiện:** một vòng review theo `24`; đọc lần lượt `22` → `23` → `25`, rồi đối chiếu `01` §5–§8, `02`, `12`, `14` §3 và `18` §2. Kiểm tĩnh các script được cho phép, PATH_MAP, các skill D4 và executor contract được `25` dẫn chiếu. Không mở `tests/`, `rubric.json`, `.env`, workbook/trajectory hay dữ liệu PILOT/FINAL. Không Docker, replay, chấm, API provider hoặc agent run. Chi phí provider **$0**, workers = **0**. Chỉ tính toán xác suất tổng hợp và parse cú pháp Python, không import/chạy toolchain.

**Quyền quyết định:** Claude phán quyết từng finding; owner xử lý tranh chấp. Review này không sửa `22`, `23`, `25`, không ký thay owner, không freeze và không phát hành executor.

## 1. Snapshot đã review

Hash được tính trên bytes của file. Đây là định danh bản DRAFT đã review, **không phải chữ ký freeze**.

| File | SHA-256 |
|---|---|
| `docs/prompts/24_PROMPT_SOL_REVIEW_T0.md` | `b8b9145c5e738c643fcd33392d2e0d53c646b5604ecd9572110eae61e1c7155a` |
| `docs/rulings/22_PHAN_QUYET_GO_THAY_A5_2026-10-19.md` | `96cc78a64f2690e8f927235941c6ec051daa9f24a0ea3aa1a48bd080d57aecec` |
| `docs/plan/23_PREREG_V2_T0_2026-10-19.md` | `a7e3bb41efd022e433865482cf6c2b3f333a29d130b77bdb494e69008c9ec1bf` |
| `docs/prompts/25_PROMPT_LUNA_T0.md` | `f464726c88d93db96ff41061923b1500190653bfd7f2c6f6fdb78b7cfbc46b9e` |

Các kiểm hash khác **khớp** giá trị đầy đủ trong `25`: executor contract `97c5438d…94b8a`, split tại đường dẫn mới `a0357c8c…7f97`, repo patch `e863e5e9…161f`, Harbor patch `11e04e0c…c554`, script sửa Dockerfile `27fa7ea5…7fc7`. Không kiểm nội dung dữ liệu bằng các phép hash này.

## 2. Findings — mỗi finding một dòng

[S3-01] | MAJOR | `23` §2, §3.3, §5.3; `25` S1/S4/S6 | `k1-seq` chọn dừng bằng cách so phiếu POST với PRE, nên còn cơ chế kéo POST về PRE dù đã tắt fingerprint gating; áp cùng thuật toán cho mọi cánh không bảo đảm cùng độ lệch khi phân bố độ khó và xác suất PASS khác nhau | Với mọi contrast quyết định và B0, chọn trước k POST cố định từ E1, rồi luôn thu k phiếu độc lập với giá trị PRE: k=3 là lựa chọn mạnh hơn; k=1 cố định là lựa chọn rẻ hơn nếu Claude chấp nhận nhiễu và kiểm người. Không dừng theo việc phiếu đầu khớp PRE; cập nhật worksheet chi phí. E1b gated vẫn có thể là số mô tả được gắn nhãn riêng | CR/KR, H_CR và G_R phụ thuộc cơ chế giữ PRE, có thể đổi quyết định G2; B0 không tự hiệu chỉnh được sai lệch này.

[S3-02] | MAJOR | `23` §3.1, §8; `25` §0, S1/S4/S11/S12 | Fallback “do that role yourself, sequentially” bao gồm R-EVAL, trái lệnh R0/R-AUDIT không đọc rubric; một context đã đọc FINAL không được làm sạch chỉ bằng đổi vai. Chỉ chuyển bảng điểm cuối vào SEALED_FINAL cũng chưa niêm phong request, cache, report, stdout và error log chứa nội dung FINAL | Cấm fallback tuần tự cho vai có dữ liệu ẩn; R-EVAL phải có context riêng không kế thừa nội dung ẩn sang R0/builder. FINAL PRE chạy bằng tiến trình tính toán có mọi request/cache/report/log tách dưới SEALED_FINAL; không đưa rubric/verdict FINAL vào context LLM. Chỉ xuất các trường aggregate đã đăng ký. Không tạo được ranh giới này thì BLOCKED_FIREWALL trước lần đọc ẩn đầu tiên | Có đường rò thông tin không thể thu hồi trước v2-C; việc đặt tên thư mục và hash không chứng minh FINAL còn kín.

[S3-03] | MAJOR | `22` A5-01/A5-05; `23` §6; `25` S5/S11 | S5 chia toàn bộ trajectory DEV cho builder ngay khi đủ 24 run, còn quét truy cập cấm tận S11; câu “No grades exist” cũng không đúng nếu S6 đã chấm các output đó. Người đã chấm PILOT vẫn có thể truyền lựa chọn method qua góp ý, duyệt/bác hoặc chọn lần sửa, dù không tự gõ prompt | Quét và quarantine trước từng lần export; chỉ chia allowlist artifact DEV sạch, kèm hash và receipt audit, vào context builder mới. Sửa câu trên thành “gói không chứa điểm”. Giữ phương án người (a), nhưng feedback/duyệt Track B phải theo checklist và bằng chứng DEV phía build được ghi trước, không kèm gói chấm, điểm, tiêu chí hoặc nhận xét PILOT; không cho người chấm chọn sửa đổi dựa vào thông tin đó | Builder có thể nhận rubric, nội dung verifier hoặc phản hồi tối ưu theo PILOT trước freeze; audit sau khi đã dùng dữ liệu không khôi phục tính kín.

[S3-04] | MAJOR | `23` §5.1, dòng 188–189; `25` S5, dòng 206–211 | `25` đổi tên hai run FRESH-type theo run nào đầu tiên nộp workbook hợp lệ. Nếu slot FRESH thất bại sau retry nhưng FRESH-s2 thành công, run thành công có thể được đưa vào G2 thay cho FRESH=INFRA_FAIL; đồng thời không khớp lịch xáo task×condition | Gán bất biến condition và seed_slot trước khi dispatch. “First valid” chỉ áp cho tối đa hai attempt của đúng slot đó; cạn retry thì slot giữ W0/INFRA_FAIL. FRESH-s2 không bao giờ thay FRESH và không vào G2. Lưu cả attempt thất bại, chi phí và thứ tự | G2 được hưởng chọn mẫu theo thành công của run; RQ1b không còn hai lượt đã định trước và kết quả không tái lập theo seed.

[S3-05] | MAJOR | `23` §4.1; `25` S7 | Ba điều kiện REPLAY_OK chỉ kiểm file tồn tại và exit code. Runner đã đặt W0 vào đường dẫn output từ đầu; exit 0 vẫn có thể tạo giá trị khác bản gốc do môi trường/thư viện. Luật mới không kiểm workbook đọc được, lệnh bị skip hay read-back; phát hiện ghi chỉ bằng wpdetect còn có thể bỏ sót ghi động | Thêm kiểm đầy đủ lệnh/không skip/container hoàn tất, workbook đọc được, nhận diện ghi bằng cả tĩnh và thay đổi hash, và đối chiếu stdout read-back sau lần ghi cuối nếu có. Tận dụng `04_tiers.py` đã có các kiểm này. Không có read-back thì gắn tầng “command-fidelity only”, báo riêng/sensitivity; lỗi ghi tái hiện cùng nonzero phải được gắn provenance riêng. Không loại một no-op hợp lệ chỉ vì workbook không đổi. Mọi kết quả vẫn gọi là đo trên output dựng lại, không gọi là điểm lịch sử đã khôi phục chính xác | Có thể chấm W0 còn sót hoặc workbook khác nội dung nhưng đạt exit-code fidelity, rồi quy “sửa/phá” sai cho reviewer đã công bố.

[S3-06] | MAJOR | `23` §4.1, luật loại run/LOW_FIDELITY và bảng theo model; `25` S7/S10/S12 | Các model được phép có tập task sống sót khác nhau, chỉ cần ≥50%; luna lại có đủ task. Dùng cùng luật gated chưa tạo cùng mẫu số. Khoảng CR/KR giữa model có thể chủ yếu phản ánh task nào replay được, không phải khác biệt reviewer | Bảng chính ghi rõ estimand có điều kiện trên replay thành công, task/criterion coverage và exclusions. Chỉ so trực tiếp/range như cùng quần thể trên giao task và eligibility chung, đồng thời tính luna trên đúng tập đó; nếu giao quá nhỏ thì bỏ xếp hạng/range so sánh và dùng bảng riêng có điều kiện. Báo sensitivity loại integrity flag và cận thiếu dữ liệu; giữ quy tắc cắt theo model đã đăng ký | RQ1a có so sánh lệch do missingness phụ thuộc model/task, và CI bootstrap trên phần còn lại không đo được sai lệch chọn mẫu.

[S3-07] | MAJOR | `23` §5.6–§5.7; `25` S8/S10 | §5.6 cho census dùng quyết định người khi khác judge, trong khi §5.7(4) lại đòi luật đó “không đổi quyết định”. Chỉ nêu Δ_hc chưa xác định đầy đủ G_R đã hiệu chỉnh, mẫu số khi PRE bị bác, CI, xử lý UNRESOLVED, trọng số của 20 controls và trường hợp một hướng không đủ 30 mục | Đóng băng thuật toán G2 theo cả hai route: census dùng counts/mẫu số người đã hiệu chỉnh và tính lại CI; mẫu làm đổi quyết định thì INCONCLUSIVE. Quy định xác suất chọn/weights cho từng tầng và controls, census tầng nhỏ và lấy tối đa phần có sẵn. Dùng correction estimator nhất quán cho numerator/denominator theo task; không cộng trọng số vào các mục chưa chấm lần nữa. Chỉ FSRM có đủ ba nhãn người đã hoà giải mới góp ≥5/≥3 task. Mục unresolved không được tạo bằng chứng GO; nếu các cách giải hợp lệ làm đổi gate thì INCONCLUSIVE. G_R cần luật riêng vì nó không có dấu để “đảo dấu Δ” | Hai executor có thể cho GO khác nhau từ cùng phiếu thô; census có thể vừa được yêu cầu thay quyết định vừa bị cấm thay quyết định.

[S3-08] | MAJOR | `23` §3.4; `25` S4/S9/S10 và §5 | Prompt tạo/phát CALIB, G1C rồi chờ mọi gói xong mới kiểm qualification; không bắt buộc tách item calibration khỏi G1C/G2, và retry calibration kết thúc bằng “then stop” nhưng chưa có nhánh tiếp tục/loại nhãn rõ | Phát và xử lý CALIB trước, sau ≥8/10 mới nhận nhãn chấm thật của người đó; loại item calibration và retry khỏi G1C/G2. Mỗi gói có manifest item_id và kiểm giao rỗng. Viết vòng WAIT/LABELS READY cho từng đợt, packet thiếu/sai schema, retry một lần; vẫn trượt thì BLOCKED_EVALUATOR và không dùng nhãn của người đó để cho GO | Người chưa đạt qualification hoặc đã học đáp án của item kiểm có thể quyết G1/G2; executor phải tự đoán cách tiếp tục sau retry.

[S3-09] | MAJOR | `23` §7; `25` §3, S4–S8 | R0 và R-EVAL chi đồng thời nhưng chỉ judge có “one spend wrapper”; before/after key delta quanh run agent sẽ gồm cả chi judge. Hơn nữa S7 E1b đứng trước S8 judge-2, ngược ưu tiên bảo toàn G2; tổng soft caps $34 không phải một phân bổ khả thi trong mốc dừng $26.40 | Dùng một reservation/spend ledger chung cho mọi paid attempt, gồm probes/retry và in-flight requests; khóa admission ở ngưỡng chung, reconcile bằng generation ID, key delta chỉ là tổng đối soát. Hoàn thành/dành reserve cho E1 → E2 → judge-2 trước khi mở E1b; E1b chỉ dùng phần còn lại và cắt theo luật đã chốt. Định nghĩa rõ “item đang chạy” và cách áp giới hạn hoàn tất ≤$3 | Có thể hết tiền trước kiểm người/judge-2 cần cho G2, vượt mốc stop bởi nhiều batch đã nhận, hoặc gán sai chi phí agent/run vì delta bị trộn.

[S3-10] | MAJOR | `23` §1; `25` Step 0/S1 và mọi đường dẫn tương đối nguồn | Sau gom repo 22/10, `PREP1/SPLIT/SPLIT_MANIFEST_DRAFT.json` không tồn tại tại repo root; file đúng ở `evidence/PREP1/SPLIT/…`. Các nguồn FAB_* lại ở `runs/` hoặc junction tuyệt đối, nhưng prompt chưa có bảng absolute source roots/cwd cố định; contract yêu cầu thiếu exact path thì STOP, không tự tìm file tương tự | Sửa cả `23` và `25` trước hash: dùng absolute source paths hoặc REPO_ROOT + bảng ánh xạ `evidence/PREP1`, `runs/FAB_GATE_M1_…`, `runs/FAB_P0_…`, `runs/FAB_D4_E0_…`. Mỗi lệnh ghi cwd và đường dẫn đã resolve; Step 0 kiểm existence/hash từ bảng này. Hash split không đổi | Executor đúng contract sẽ dừng ở Step 0, hoặc executor tự cứu đường dẫn sẽ vi phạm quyền dùng đúng input đã chỉ định.

[S3-11] | MINOR | `25` S1/S3; source `A3_JUDGE/scripts/run_step.py:50`, `regrade.py:193–228,269–294`, `grade_post.py:176–196` | Toolchain cần sửa nhiều hơn env loader và no-gating: run_step.py có SyntaxError; regrade chỉ đặt require_parameters, chưa pin order/fallback; không giữ generation ID; retry trong caller 3 attempt có thể lồng trong retry ngoài; JSON parse lỗi xảy ra trước settle nên meter nội bộ có thể bỏ phí phản hồi đã nhận | Thêm checklist preflight trong S1: ast/compile không import dữ liệu, pin/ID trên mọi call, một lớp retry tổng cộng tối đa 2 attempt, fatal HTTP truyền STOP toàn campaign, ghi nhận usage ngay khi nhận response kể cả parse lỗi. Nếu dùng FILE key, chỉ launcher đọc đúng file được owner chỉ định rồi truyền ENV; caller vẫn env-only. Verify bằng transport mock, sau đó các probe đã cho phép; không cần API mới cho review này | Nếu copy code theo giả định “đã proven offline” thì wrapper không chạy hoặc receipts sai; điều kiện S1 all-tests-pass vẫn phải chặn trước live. MINOR vì có thể thực hiện trong bước build toolchain đã được giao, không cần đổi thiết kế.

[S3-12] | MINOR | `22` §4; `23` §7 | Lịch 19–20/10 đã qua vào ngày review 22/10. Ước E2 agent phù hợp E0, nhưng ước T0 chưa chứng minh output/reasoning judge, số request POST và thời gian 230 replay trong trần container | Rebase lịch sau ngày freeze thực tế; ghi đây là target. Dùng E1 cập nhật request/vote/token worksheet và ETA trước batch tiếp theo; ưu tiên deliverable G1/G2 và bảng E1b DEV, PILOT là best-effort trong luật cắt đã có; báo coverage nếu cắt | Có thể hứa đủ 10 model/PILOT hoặc mốc 28/10 khi chưa biết nút thắt thật. Không cần tăng tiền hay nới trần để giải finding này.

[S3-13] | MINOR | `23` §0, §3.4; `25` S4 | §0 nói “một lượt PRE” trên FINAL, nhưng nhánh G1(a)/(b) cho thêm một lượt 45 W0; chưa đặt tên rõ pass nào trở thành baseline downstream sau retry | Nói rõ ngoại lệ PRE1-R đã được phép; giữ nguyên cả hai receipts. Định danh pass dùng cho calibration, cohort, δ_noise, chọn k và packet; nếu thay PRE-1 thì rebuild mọi dẫn xuất, không chọn pass có điểm tốt hơn ngoài luật retry đã đăng ký | Người kiểm có thể đối chiếu nhầm baseline, hoặc đọc scope như cấm chính nhánh retry đã được duyệt.

[S3-14] | MINOR | `23` §8–§9; `25` §0/S11/S12 | R-VERIFY bị cấm “judge outputs” nhưng phải đọc vote files; “raw votes + human CSV only” chưa bảo đảm có kết quả tất định, run status, eligibility, mapping A/B và inclusion weights cần để tái tính độc lập | Định nghĩa gói verifier DEV/PILOT đã khử rubric: raw votes có pass/request/rep/ID, kết quả tất định/judge-skipped, run ledger/status, cohort provenance, mapping version và sampling weights. Cho phép rõ gói này, cấm request text/reason/rubric và raw FINAL; verifier tính trước khi thấy gate evaluator | Có thể thiếu input cho recompute hoặc vô tình phải mở file ẩn để bổ sung; một bản sao con số evaluator không phải verification độc lập.

## 3. Lý do và kiểm chứng trọng yếu

### 3.1 T1 — Replay và số mô tả gated

**Replay rồi chấm là cách đo khả thi với release được mô tả ở `22`, nhưng phải đổi tên estimand cho đúng.** Không có workbook output gốc để đối chiếu, nên không thể xác minh byte/content parity với lịch sử. Đo hợp lệ ở đây là “chuyển trạng thái của workbook dựng lại từ trajectory, dưới môi trường replay hiện tại, có điều kiện trên fidelity/coverage đã báo”. Không phải kết quả FAB chính thức, và không phải hiệu ứng nhân quả của model reviewer.

Kiểm code nguồn được phép, không chạy replay:

- `A1_REPLAY/scripts/01_replay_all.py:31–37` copy W0 vào workspace trước mọi lệnh.
- `container_runner.py:31–52` giữ hash đầu/cuối, ghi trạng thái mỗi lệnh, và copy workbook ra nếu nó tồn tại. Do vậy file output tồn tại không chứng minh review đã tái hiện đúng.
- `wpdetect.py:22–30,53–116` là nhận diện tĩnh, có trường hợp target chưa resolve; không phải bộ chứng minh mọi ghi file.
- `04_tiers.py:46–64,67–118` đã có kiểm completeness/readability, bổ sung thay đổi hash, read-back và phân biệt failed-identically với successful write. Những kiểm này có thể tái dùng rẻ, không thêm judge call.

Phản ví dụ logic cho S3-05: một lệnh Python đọc dữ liệu bằng phiên bản thư viện khác, tính ra giá trị khác rồi save thành công. Exit code vẫn 0, workbook vẫn tồn tại và 100% exit code khớp; luật hiện tại nhận REPLAY_OK dù stdout đọc lại giá trị có thể bác nó. Đây là phản ví dụ tổng hợp, **không phải phát hiện đã quan sát trên một trajectory thật**.

**Gated E1b được chấp nhận về phạm vi**, vì A5-03 nói rõ đây là mô tả và A3-01 bắt buộc đối xứng cho E2/E3/E4. Fingerprint trùng nghĩa là input của phép chấm không đổi; có thể kế thừa để báo chuyển trạng thái theo nội dung được judge nhìn thấy. Cần báo số request kế thừa/đổi/UNSCORED và dùng cùng quy tắc cho luna. Không gọi đó là chấm POST độc lập, không trộn với bảng đối xứng, và không diễn giải “không thấy corruption” thành an toàn ngoài phạm vi rubric.

**Cách rẻ hơn mà đúng hơn:** trước hết sửa fidelity bằng kiểm offline sẵn có; tái dùng phiếu E2 của luna để tính gated; ưu tiên DEV. Không cần thêm model, rerun tác giả hay mở FINAL. Với model có missingness, paired table trên giao task/criteria tốt hơn range không cùng mẫu số. Nếu không có giao đủ dùng thì công bố riêng theo model, không cố tạo ranking. Có thể báo cận CR trên quần thể dự kiến: lower = C_observed/E_all, upper = (C_observed + E_missing)/E_all, khi các denominator đó đã xác định; KR làm tương tự trên cohort đúng. Cận rộng là thông tin trung thực, không phải lý do bỏ run khó.

### 3.2 T2 — k1-seq, B0 và gate R-MR

Đặt PRE=FAIL, q là xác suất một phiếu POST độc lập trả PASS; tạm giả định không có lỗi parse/transport. Luật hiện tại chỉ nhận chuyển sang PASS nếu phiếu đầu PASS và ít nhất một trong hai phiếu tiếp PASS:

`P_seq(POST=PASS) = q × [1 − (1−q)^2] = 2q² − q³`.

Với 3 phiếu cố định:

`P_k3(POST=PASS) = 3q² − 2q³`.

Chênh lệch = `−q²(1−q)`. Nếu PRE=PASS thì có độ kéo tương ứng về PASS. Đây là khác biệt do thuật toán, không cần dữ liệu thực nghiệm mới để thấy.

| q | k1-seq | k=3 cố định |
|---:|---:|---:|
| 0.10 | 0.019 | 0.028 |
| 0.50 | 0.375 | 0.500 |
| 0.90 | 0.891 | 0.972 |

**Vì vậy “áp như nhau” chưa đủ.** Cánh tạo nhiều nội dung đúng nhưng khó chấm có thể bị giữ FAIL nhiều hơn cánh tạo nội dung dễ chấm. Chỉ đo flip trên W0 cũng không bảo đảm phân bố nhiễu POST không đổi. `grade_post.py:83–94` thực ra đã mô tả false-transition và missed-transition của luật này; `:231–257` thực thi nhánh giữ PRE.

**B0-REJUDGE nên giữ**, trên đúng cohort, lịch phiếu và namespace độc lập với PRE. Nó đo pseudo-transition trên W0 không đổi; không phải ground truth, không sửa được sensitivity khi nội dung thật sự thay đổi, không loại judge bias hệ thống và không tự trừ khỏi effect. Báo B0 cạnh CR/KR là đúng. Không dùng δ_noise làm NIM; review giữ nguyên ràng buộc đó.

**R-MR: chấp nhận ngưỡng hiện tại như screen đầu tư, không yêu cầu nâng MME/δ*/NIM.** Với bootstrap 23 task và FSRM nằm trên 3 task, xác suất một resample không lấy task nào trong ba task đó là `(20/23)^23 ≈ 0.04017`. Với 2 task là `(21/23)^23 ≈ 0.12340`. Vì vậy cận percentile một phía 80% thường đã >0 khi chỉ có vài task mang số đếm dương, nếu denominator hợp lệ. Nó kiểm support có mặt trong resample, không phải chứng minh mức gain vượt noise.

Sức chặn của route là point estimate ≥0.05, ít nhất 5 FSRM do người xác nhận trên ít nhất 3 task, G1 và luật hiệu chỉnh người. Đề nghị giữ gate đó nhưng giải quyết S3-07 và không trình bày GO như kiểm định xác nhận. Không đổi sang một ngưỡng mới chỉ vì gate “dễ”; muốn nâng ngưỡng là quyết định đầu tư của owner, không phải kết luận bắt buộc của review.

Tính trực tiếp Clopper–Pearson một phía 80% bằng nghịch đảo đuôi nhị thức cho **24/30** cho lower bound khoảng **0.7131**, nên cách viết ≥24/30 ở G1(c) khớp hai điều kiện của plan. Review không báo sai số học ở điểm này. Với lấy mẫu phân tầng G2, cần phân biệt proportion trong từng tầng với estimand có trọng số; không đưa trọng số tùy ý vào công thức nhị thức rồi gọi là exact CP.

### 3.3 T3 — Firewall tối thiểu có thể thực hiện

Track B dùng output DEV **không kèm điểm** là hợp lý cho phát triển method và không tự làm mất FINAL. Nguy cơ nằm ở context kế thừa, raw trajectory chưa kiểm, feedback của người đã đọc rubric/PILOT, và đường ghi cache/log của FINAL.

Ranh giới tối thiểu đề nghị là: context builder sạch; một cổng export DEV có audit trước READY; các nhật ký/gói chấm ở phía evaluator; người chấm không truyền nội dung hay lựa chọn sửa method theo kết quả; FINAL raw chỉ đi qua tiến trình tính toán và khu lưu trữ niêm phong. Context separation là biện pháp quy trình, không được mô tả như đã chứng minh cách ly hệ điều hành. Nếu runtime không cung cấp vai evaluator riêng thì dừng trước dữ liệu ẩn, thay vì dùng fallback tuần tự rồi gọi FINAL “sealed”.

Hash cho biết bytes nào đã lưu; không chứng minh chưa ai đọc. ACCESS_LOG phải ghi cả request/cache/report, phạm vi context đã tiếp xúc và lần export, không chỉ file bảng điểm cuối. Việc một file không chứa từ “score” không chứng minh nó không chứa rubric hoặc verifier text.

### 3.4 T4 — Khả năng chạy và vòng chờ

Các lỗi S3-04, S3-07, S3-08 và S3-10 là chỗ executor phải tự quyết nội dung có thể đổi gate; phải giải trước freeze. S3-11 là việc hardening trong S1 đã được giao, không đòi viết lại plan hay trả phí trong vòng review.

Kết quả parse AST, **không import và không chạy script**:

| Script nguồn | Kết quả |
|---|---|
| `A3_JUDGE/scripts/run_step.py` | FAIL: `unterminated f-string literal`, dòng 50 |
| `A3_JUDGE/scripts/regrade.py` | PASS cú pháp; chưa phải xác nhận chạy được |
| `A3_JUDGE/scripts/grade_post.py` | PASS cú pháp; chưa phải xác nhận chạy được |
| `A1_REPLAY/scripts/01_replay_all.py` | PASS cú pháp; chưa phải xác nhận chạy được |

Nguồn `regrade.py:203` hiện chỉ có `provider.require_parameters`; `:215–227` có vòng tối đa 3 attempt; `grade_post.py:189` có vòng thêm tối đa 2 attempt. Nếu giữ cả hai sẽ có tới 6 HTTP attempt cho một vị trí phiếu, thay vì một retry. Việc này cần sửa/kiểm bằng transport mock ở S1, không đợi thấy hóa đơn.

Loader nguồn hiện tại còn trỏ `AUTO_69_R417_CODEX/.env` (`fab_env.py:61–76`), khác mô tả ở `22` nói shared_runtime. Cách sửa env-only đã yêu cầu vẫn đúng cho cả hai trường hợp; không có lý do mở một `.env` để kiểm lại. Không có credential nào được đọc trong review này.

T0 chưa được launch: ô SHA của `23`, key source, grader IDs và ngày output còn do owner/Claude hoàn thiện. Các ô này đang trống trong DRAFT **không phải finding**, vì launch block đã yêu cầu STOP nếu thiếu. Chưa có receipt chứng minh key đã tạo/nạp, image còn dùng được, provider hoạt động hay chấm người đã xong; review không suy ra các việc đó từ plan.

### 3.5 T5 — Chi phí và lịch

Từ median E0 trong `12` §2, phép ngoại suy đơn giản cho E2 là `23×$0.027 + 46×$0.038 ≈ $2.37`, phù hợp ước $2–3.5 và soft cap $5. Đây là **INFERENCE từ n=2 mỗi điều kiện**, không phải báo giá hay số đo cho 69 run.

Không có cơ sở trong vòng $0 này để xác nhận tổng T0 $19–30. Output/reasoning judge chưa đo, số request thay đổi theo output, lỗi parse/retry có phí, và sửa S3-01 có thể đổi vote count. Soft caps cộng $34 lớn hơn hard cap $33 không tự là lỗi: soft caps không nhất thiết tiêu hết. Nhưng chúng cũng không chứng minh đủ tiền; mốc vận hành $26.40 mới là constraint admission phải giải bằng ưu tiên/reserve.

Mốc 28/10 còn là mục tiêu khi review hoàn tất ngày 22/10. Không thể hứa thời gian replay từ “$0 API”: 230 trajectory, giới hạn hai container, task timeout và công kiểm fidelity vẫn dùng thời gian thật. T0 có thể thành công ở G1/G2 với E1b bị cắt đúng luật, miễn báo rõ coverage; không nên dùng thiếu E1b PILOT để phá ngân sách hoặc nới firewall.

## 4. Bàn giao cho Claude

Claude có thể phán quyết A / A-M / R / L cho từng ID; nếu bác một MAJOR, cần ghi lý do và counterexample được xử lý thế nào. Nhóm sửa tối thiểu trước freeze là: lịch phiếu độc lập PRE; ranh giới evaluator/FINAL và cổng DEV; slot FRESH cố định; fidelity/estimand replay; thuật toán G2 và lifecycle người chấm; admission ngân sách; đường dẫn nguồn chính xác. Không cần mở lại split, δ*, MME, NIM, ba họ kiểm định hay việc FINAL là tập xác nhận duy nhất.

Sau phán quyết, Claude cập nhật đúng những chỗ đã nhận ở `23` và `25`, lưu đối chiếu finding→thay đổi, hoàn tất chữ ký owner cần thiết, rồi tính SHA-256 **trên bytes cuối cùng** của `23` và điền vào `25`. Hash nên nằm ở receipt bên ngoài, tránh sửa lại `23` để nhúng hash của chính nó sau khi đã hash. Không coi SHA của DRAFT trong §1 là SHA freeze. Không sửa file đã freeze mà không có phiên bản/amendment mới. Review một vòng đã hoàn thành; báo cáo này không tự mở một vòng reviewer mới hay cho phép T0 chạy.

**Verdict: FREEZE SAU KHI SỬA.**

**FATAL/MAJOR phải giải quyết trước freeze:** S3-01, S3-02, S3-03, S3-04, S3-05, S3-06, S3-07, S3-08, S3-09, S3-10. Có 0 FATAL và 10 MAJOR; S3-11–S3-14 là MINOR, không chặn freeze.
