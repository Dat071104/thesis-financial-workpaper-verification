KHÔNG FREEZE

Generated: 2026-10-22T18:01:37+07:00
Author: Sol (reviewer theo prompt 27, effort max)
Files produced: `docs/reviews/SOL_CLOSURE_T0_2026-10-22.md`; SHA-256 ghi bên ngoài tại `docs/reviews/MANIFEST.sha256`.

Đây là kiểm đóng bản sửa T0, không phải review thiết kế mới. Kết quả: **10 CLOSED, 4 PARTIAL, 0 OPEN**; bản sửa có **0 FATAL, 3 MAJOR, 3 MINOR** nêu dưới đây. Ba MAJOR mới S4-01–S4-03 chặn freeze theo prompt 27. Không dùng nhãn PARTIAL tự nó để chặn freeze, và không đếm hai lần cùng một vấn đề khi nó xuất hiện cả ở bảng closure lẫn bảng lỗi mới.

Claude phán quyết; owner xử lý tranh chấp. Báo cáo này không sửa `23`/`25`/`22d`, không freeze và không phát hành executor. Không đề nghị một vòng review mới: Claude có thể sửa các điểm cụ thể dưới đây và lưu phán quyết/đối chiếu trước khi freeze.

## 1. Phạm vi và định danh đầu vào

Đã đọc theo thứ tự `26` → `23` r2 → `25` r2 → `22d` §3; sau đó đối chiếu review S3, prompt `24` và diff `bef058e..160a96d` của `23`/`25`. HEAD lúc kiểm là `19befca0c3c30854598d9f2e0fee785952257708` (thêm prompt 27); bốn tài liệu `26`, `23`, `25`, `22d` không khác commit `160a96d`. Working tree sạch trước khi ghi báo cáo.

**Đã kiểm SHA-256 trên bytes trước khi đọc `23` và `25`: cả hai KHỚP giá trị prompt 27.** Đây là định danh DRAFT r2, không phải chữ ký freeze.

| File | SHA-256 đã tính | So với prompt 27 |
|---|---|---|
| `docs/plan/23_PREREG_V2_T0_2026-10-19.md` | `b79df5a928ea67e40ec5ff908bc7f8c365566f07a63e973c127d94ed6ef4eb85` | KHỚP |
| `docs/prompts/25_PROMPT_LUNA_T0.md` | `9b71384cc27556c6959cc51b69ac165af302945df8662badf7847804df5ee639` | KHỚP |

Chỉ kiểm tĩnh tài liệu và diff. Không mở `tests/`, `rubric.json`, `.env`, workbook, trajectory hay dữ liệu PILOT/FINAL; không chạy script/toolchain, API, Docker hoặc agent run. Provider cost **$0**, workers **0**. Các phản ví dụ dưới đây là suy luận tổng hợp, không phải số đo của dữ liệu T0. Đã đọc skill repo `d4-workspace-rules` và `d4-receipts-manifest`; dùng phép hash ngoài file theo yêu cầu riêng của prompt 27, không chạy script tạo manifest/zip.

## 2. Kiểm đóng S3-01–S3-14

| ID (mức cũ) | Trạng thái | Lý do | Sửa tối thiểu nếu còn thiếu |
|---|---|---|---|
| S3-01 (MAJOR) | CLOSED | `23` §2/§3.1/§5.3 và `25` S1/S4/S6 cố định k=3 POST độc lập cho E2/B0; gated k=1 tách riêng, luna dùng repeat-index 0 đã chỉ định. | — |
| S3-02 (MAJOR) | CLOSED | R-EVAL bắt buộc context riêng; FINAL đi qua script với request/cache/report/stdout/stderr/log niêm phong; thiếu khả năng thì BLOCKED_FIREWALL trước đọc ẩn (`23` §8.1; `25` Step 0.10/S4). | — |
| S3-03 (MAJOR) | CLOSED | Export được quét/quarantine trước từng lần, allowlist+hash+receipt, builder context mới; a-strict có snapshot trước cả CALIB và Luna soạn sửa tham số/prompt; `22d` §3 phản chiếu đúng. | —; câu tuyệt đối về người chấm có lỗi biên tập riêng S4-06. |
| S3-04 (MAJOR) | CLOSED | Slot/condition/seed_slot bất biến trước dispatch; tối đa hai attempt trong cùng slot, W0/INFRA_FAIL khi cạn; FRESH-s2 không thay FRESH (`23` §5.1; `25` S5). | — |
| S3-05 (MAJOR) | CLOSED | Fidelity thêm completeness/readability/hash/read-back, tầng COMMAND_FIDELITY_ONLY, provenance lỗi ghi, ngoại lệ no-op và estimand replay đúng phạm vi (`23` §4.1; `25` S7). | — |
| S3-06 (MAJOR) | PARTIAL | Giao quần thể, coverage, cận missing và sensitivity đã có; điều kiện tối thiểu G trong `23` không khớp C4 của `26`. | Đồng nhất toán tử OR/AND theo S4-04; không đổi luật cắt model ≥50%. |
| S3-07 (MAJOR) | PARTIAL | Đã có ba tầng, HT theo task, CI, PRE rời mẫu số, FSRM ba nhãn và luật riêng G_R; nhưng frame sau loại gói và phép tính R+/R− còn thiếu kết nối xác định. | S4-01/S4-02: khoá cùng quần thể cho counts/weights/gate; ghi công thức estimator cho từng kịch bản, giữ FSRM xác nhận tách biệt. |
| S3-08 (MAJOR) | PARTIAL | CALIB trước, ≥8/10, retry, schema/resubmission và BLOCKED đã rõ; luật giao rỗng mở rộng sang G1C–G2 chưa tương thích census/frame G2. | S4-01: chỉ rõ các cặp cần rời nhau và thứ tự khoá frame/manifest; không dựng lại tuỳ ý để né giao. |
| S3-09 (MAJOR) | PARTIAL | Đã có ledger chung, generation-ID reconciliation, ưu tiên E1→E2→judge-2 trước E1b và định nghĩa in-flight; admission/reserve còn thiếu giao dịch nhất quán và E1 soft cap lệch reserve. | S4-03/S4-05: projected-total guard nguyên tử, một writer, hạch toán hold; làm E1 cap khớp reserve. |
| S3-10 (MAJOR) | CLOSED | P01–P12 được ánh xạ REPO_ROOT/absolute, hash split giữ nguyên, Step 0 kiểm đường dẫn/hash và STOP nếu thiếu; các lệnh thực thi chính có cwd (`23` §1.2; `25` §1.1/S1). | —; closure xác nhận đặc tả đường dẫn, không chứng nhận môi trường sẵn sàng launch. |
| S3-11 (MINOR) | CLOSED | S1 có parse/compile, pin/fallback/ID, một retry layer, fatal STOP, usage trước parse, env-only và transport mock trước probe. | —; đây là yêu cầu preflight, chưa phải receipt test đã PASS. |
| S3-12 (MINOR) | CLOSED | `23` §7.3–§7.4 dùng D/ngày nạp tiền, D+6 là mục tiêu, cập nhật worksheet/ETA trước batch tiếp; G1/G2/DEV ưu tiên, PILOT best-effort. | — |
| S3-13 (MINOR) | CLOSED | PRE1-R được nêu ngoại lệ, thay PRE-1 downstream, rebuild dẫn xuất và giữ cả receipts; không chọn pass theo điểm (`23` §0/§3; `25` S4). | —; xem cách đọc C1 ở §4 dưới đây. |
| S3-14 (MINOR) | CLOSED | VERIFY_IN cho phép votes khử rubric, deterministic/skipped, status/eligibility/provenance/mapping/weights; cấm request text/reasons/raw FINAL; recompute trước gate evaluator (`23` §8.3; `25` S11). | — |

## 3. Lỗi do bản sửa gây ra

Vị trí dòng tính theo đúng hai hash ở §1. Các MAJOR ở đây là lỗi của luật mới được viết để đóng S3, không phải yêu cầu mở lại split, δ*, MME, NIM, ba họ kiểm định, FINAL, ngưỡng R-MR hoặc judge-3.

| ID | Mức | Vị trí | Lỗi | Sửa tối thiểu | Hậu quả nếu không sửa |
|---|---|---|---|---|---|
| S4-01 | MAJOR | `23` §3.4 dòng 151–153 và §5.6 dòng 287–317; `25` S4.7 dòng 249–250, S8 dòng 291 | Luật mới đòi giao rỗng giữa cả CALIB, CALIB-R, G1C và G2, trong khi G1C rút từ cohort đối xứng và G2 census tầng nhỏ trên chính cohort lỗi; không có bước định nghĩa lại frame/counts khi loại các item đó. “Giao khác rỗng → dựng lại gói” không xác định gói nào được đổi và không bảo đảm vừa rời nhau vừa đúng census/π. | Nêu chính xác các cặp phải rời nhau; khoá ID calibration/retry và frame G2 trước khi rút/phát gói. Nếu loại item khỏi quần thể G2 thì cùng phép loại phải áp cho judge, human, N_s, tử/mẫu số và CI, ghi rõ trong `23`; nếu giữ quần thể gốc thì phần không kiểm được phải có xử lý thiếu/biên bảo thủ, không được âm thầm bỏ. G1C–G2 có bắt buộc rời nhau hay không do Claude chốt một lần; thiếu mục đáp ứng luật → INCONCLUSIVE, không lặp dựng gói tuỳ ý. | Executor có thể đổi cohort hoặc xác suất chọn sau khi thấy item/giao gói, gọi một phần quần thể là census hoặc cho G2 khác nhau từ cùng dữ liệu. |
| S4-02 | MAJOR | `23` §5.6 công thức dòng 313, dòng 316 và bước 3 dòng 323; `25` S10.3 dòng 309 | Công thức mới chỉ cộng mục “đã có nhãn người đủ”, còn bước R+/R− chỉ nói gán nhãn cho UNRESOLVED. Chưa định nghĩa công thức dùng các nhãn giả định đó hay vẫn bỏ chúng như công thức chính; thiếu nhãn cũng chưa có phép tính tương ứng. Hai cách thực thi làm khác cả mẫu số và ngưỡng 0.05. | Định nghĩa rõ z_i^(R+)/z_i^(R−) giữ nguyên mọi nhãn thành phần đã xác định, chỉ điền phần còn thiếu bằng trạng thái hợp lệ; trong từng kịch bản, tính lại Q̂_t trên cùng sample/frame, cùng trọng số cố định, gồm cả nhãn giả định. Tính lại đầy đủ gate/CI, không chỉ point estimate. FSRM ≥5/≥3 task vẫn chỉ dùng item thực sự có ba nhãn người hoà giải, không dùng nhãn điền. Thiếu nhãn xử lý cùng cơ chế hoặc INCONCLUSIVE. | Một implementation loại UNRESOLVED có thể báo GO trong khi implementation thật sự tính R− phải báo INCONCLUSIVE; luật fail-closed chưa được mã hoá thành phép tính duy nhất. |
| S4-03 | MAJOR | `23` §7.1 dòng 412–415, §7.2 dòng 433–437; `25` §0 bảng vai dòng 48–49, §3 dòng 136–140 và §6 dòng 379 | Admission mới chỉ nói không mở reservation khi tổng hiện tại ≥26.40, chưa kiểm tổng sau khi thêm khoản mới. R-EVAL được yêu cầu ghi trực tiếp ledger thuộc T0_STATE của R0, thiếu single-writer/atomic check. Các reserve theo giai đoạn ở §7.2 cũng chưa phân biệt hold còn lại với reservation request, nên E1b “chỉ dùng phần dư” chưa có phép hạch toán duy nhất. | Chỉ một dịch vụ/writer (R0) thực hiện check-and-reserve/settle nguyên tử cho cả hai vai. Kiểm S+R+r_new ≤26.40 trước dispatch; tính cả hold còn lại của E1/E2/judge-2 trước khi cho E1b. Khi request thuộc giai đoạn đã có hold thì chuyển hold sang in-flight, không tính đôi; retry cũng qua cùng giao dịch. Ghi rõ schema/receipt cho hold và giải phóng/cập nhật theo worksheet, không coi ước tính là trần request đã bảo đảm. | Hai vai có thể cùng tiêu phần dư hoặc admission vượt ngưỡng; E1b có thể dùng phần tiền tưởng đã bảo vệ cho G2. Key hard cap $33 không sửa được lỗi ưu tiên/admission này. |
| S4-04 | MINOR | `26` phụ lục C4; `23` §4.1 dòng 219; `25` S7.5 dòng 285 | C4 chốt đủ nếu ≥8 task **hoặc** ≥40 tiêu chí lỗi. `23` viết loại nếu <8 task **hoặc** <40 tiêu chí, tương đương cần đủ **cả hai**. | Đồng nhất logic ở hai nơi. Nếu giữ đúng C4, viết loại khi `(n_task < 8) AND (n_error < 40)`; nếu Claude muốn cả hai tối thiểu thì sửa rõ C4 thành AND trước freeze. | Giao 7 task/50 tiêu chí được C4 cho so sánh nhưng `23` cấm; executor phải chọn cách công bố. Không đổi gate G2. |
| S4-05 | MINOR | `23` §7.2 dòng 425–426; `25` §3 dòng 139 | Reserve E1 có retry là $8.2+$4.1=$12.3, cao hơn soft cap E1 $12 trong khi prompt yêu cầu chạm soft cap thì dừng. | Tăng riêng soft cap E1 tối thiểu bằng $12.30 và phản chiếu `25`, hoặc chứng minh/cập nhật reserve E1 thực tế ≤$12 trước dispatch; giữ nguyên hard cap $33, admission $26.40 và thứ tự ưu tiên. | Có thể dừng E1/PRE1-R ngay trong ngân sách đã dành cho nó; hai luật vận hành không khớp. |
| S4-06 | MINOR | `23` §6.2 dòng 395 và dòng 400; `25` S10/§5 | Câu mới “Không ai khác chấm CALIB, G1(c), G2” cấm chính điều kiện CALIB bắt buộc để ý kiến thứ ba được dùng. Ý định ngoại lệ đã rõ ở `26`/`25`, nhưng câu tuyệt đối trong tài liệu có thẩm quyền chưa khớp. | Viết “hai người chấm chính”; thêm ngoại lệ người thứ ba được CALIB chỉ để phân giải UNRESOLVED DEV/PILOT sau đạt chuẩn, không thành người chấm chính và không FINAL. | Executor có thể chặn CALIB của người thứ ba hoặc dùng ngoại lệ trái câu cấm trong `23`; không làm mất hiệu lực phương án mặc định hai người. |

### Căn cứ kiểm tĩnh cho ba MAJOR

**S4-01:** phản ví dụ tổng hợp: một tiêu chí lỗi được rút vào G1C đồng thời nằm trong tầng FB có N_FB=5. Luật census đòi lấy cả năm ở G2; luật giao rỗng cấm lấy tiêu chí ấy. Loại nó rồi vẫn dùng N_FB=5/π=1 hoặc đổi G1C sau khi thấy trạng thái FB đều không được đặc tả. Tương tự với calibration rơi vào cohort G2. Chưa đọc dữ liệu nên không khẳng định giao này đã xảy ra; đây là nhánh hợp lệ mà protocol hiện chưa giải được. Đổi prefix item_id giữa gói không giải việc lặp lại cùng task/criterion; cần khoá định danh nội dung cơ sở.

**S4-02:** ví dụ tổng hợp với tổng các đóng góp có trọng số đã hoà giải là ê=99, d̂=5: bỏ một mục chưa rõ cho Ĥ=5/99≈0.0505. Nếu mục chưa rõ có trọng số 1, PRE=FAIL và cách giải hợp lệ là BF thì R− phải cho ê=100, d̂=4, Ĥ=0.04. Vì vậy “bỏ mục” và “gán nhãn rồi tính lại” có thể khác ngay điều kiện point estimate. Không khẳng định ví dụ này tự nó thoả mọi điều kiện GO. Phát hiện ở đây là thiếu phép nối giữa công thức và kịch bản; không yêu cầu đổi sign-flip/bootstrap hoặc ngưỡng. Khi nói R+/R−, phải tối ưu trên nhãn còn hợp lệ, giữ nhãn đã biết và tính toàn bộ gate; không được biến nhãn giả định thành FSRM người xác nhận.

**S4-03:** tổng hiện tại $25.80 chưa chạm $26.40; reservation run mới $1.50 được câu guard hiện tại cho mở, tạo tổng $27.30. Với hai caller đồng thời, cùng một số dư còn có thể được đọc và tiêu hai lần nếu check/append tách rời. Đây là lỗi đặc tả giao dịch reservation mới, không phải claim đã có chi vượt trần. Các ô worksheet/reserve $3.5 cho E2 agent là forecast, còn $1.50/attempt là hold cho dispatch; hai loại phải được chuyển/hạch toán rõ, không thể ngầm coi là cùng một số.

## 4. Kiểm C1–C8 và các điểm tự chốt

| Điểm | Kết quả kiểm |
|---|---|
| C1 — PRE1-R | Đạt về thay baseline, giữ receipts và rebuild. Đọc theo định nghĩa G1(a)/(b) còn nguyên ở `23` §3.4: strict/partial trên **45 W0 của PRE1-R**; cặp PRE1-R/PRE-2 chỉ có 23 task DEV/PILOT chung để tính cohort/δ_noise. Không gộp PRE-1 cũ, không mở thêm PRE trên FINAL và không lấy trung bình hai pass cho G1(a)/(b). |
| C2 — wpdetect/hash lệch | Đạt: `23` dòng 188 đưa vào COMMAND_FIDELITY_ONLY+WRITE_SIGNAL_MISMATCH, sensitivity. Đây là ngoại lệ cụ thể với bảng fidelity, không cho vào FULL. |
| C3 — một phiếu luna gated | Đạt: repeat-index 0 của E2 cố định trước, không chọn phiếu hợp PRE hay phiếu thành công khác để thay thế. |
| C4 — giao G tối thiểu | Chưa khớp logic; S4-04. Không đề nghị thay ngưỡng 8/40, chỉ đồng nhất phép nối. |
| C5 — LOW_FIDELITY | Đạt: cắt chính theo FULL ≥50%; FULL+COMMAND chỉ quyết có báo sensitivity theo tầng, không phục hồi vào bảng chính. |
| C6 — G_R cả hai trượt | Đạt: bước 6 cho cả judge và human trượt là route trượt; chỉ một đạt là INCONCLUSIVE. Đọc đây là **luật riêng G_R**, kể cả khi census; không dùng câu census chung để cho riêng G_R vượt qua judge không đạt. |
| C7 — R+/R− | Chưa đủ đặc tả tính toán; S4-02. Đã có ý định lấy hai cực trị và không cho UNRESOLVED kiếm FSRM, nhưng công thức chưa tiếp nhận nhãn giả định/thiếu. |
| C8 — ngày freeze | Đạt: để điền khi freeze. Các placeholder launch/hash/grader ID chưa điền trong DRAFT không phải lỗi closure, vì launch đã bị chặn nếu thiếu. |

**G2 census/mẫu:** việc CTRL là tầng riêng khiến N_CTRL>20 đưa toàn bộ quyết định vào route mẫu, dù FB/BF đã census. Đây là hệ quả được ghi rõ, **không phải lỗi mới**. HT `N_s/n_s` theo task, dùng cùng trọng số cho d/e/f và CI theo task, là nhất quán trên một frame cố định khi đủ nhãn. PRE bị bác rời cả tử và mẫu. Phần còn thiếu là frame/gói ở S4-01 và kịch bản nhãn ở S4-02. Route mẫu vẫn chịu precision thô FB/BF, n≥25 và CP theo §5.7; không biến estimator có trọng số thành CP exact. Không đề nghị nới các điều kiện này khi CTRL làm route mẫu thường gặp.

**a-strict:** đã phản chiếu đúng ở `23` §6.2, `25` S4.6 và `22d` §3: SV1+SV2 chấm; SV2 là builder; snapshot/hash/receipt trước **bất kỳ gói nào**, gồm CALIB; sau đó thay tham số/prompt do builder Luna trên DEV build-side soạn, con người chỉ duyệt checklist viết sẵn. Ngoại lệ người thứ ba chỉ UNRESOLVED DEV/PILOT và cần CALIB; chỉnh câu tuyệt đối theo S4-06. Không coi hash là bằng chứng chưa từng đọc rubric; đây vẫn là firewall quy trình.

**Ngân sách:** số workbook-vòng phiếu 273/135/207 và cộng reserve $20.9/$25.0, phần dư $5.5/$1.4 khớp số làm tròn trong bảng. Tổng ước tính có E1b $13.6–27.8/$15.6–31.9 là INFERENCE, không chứng minh đủ tiền hoặc cho phép vượt admission. Thứ tự E1→E2→judge-2 trước E1b, k=3 cho E2/B0, hard cap $33 và admission $26.40 đều đã ghi đúng. Cần sửa cơ chế hạch toán/admission S4-03 và lệch soft cap E1 S4-05; không tăng hard cap hay đưa judge-3 trở lại.

## 5. Điểm đóng và quyền tiếp theo

**Chặn freeze hiện tại: S4-01, S4-02, S4-03 (MAJOR mới); không có OPEN của MAJOR cũ.** S4-04–S4-06 là MINOR. Các PARTIAL được đóng bằng sửa cụ thể trong cùng bộ tài liệu, không tự phát sinh một vòng reviewer mới. Claude ghi phán quyết và áp dụng sửa; sau đó mới tính hash trên bytes cuối cùng của `23`, ghi file hash ngoài và cập nhật launch block `25`. Báo cáo này không xác nhận readiness hạ tầng, qualification người chấm, kết quả G1/G2 hay chi phí thực nghiệm.
