# Bản lưu position của Sol: chốt baseline và một required change J01

**Nguồn:** phản hồi của Sol trong cuộc trao đổi hiện tại, sau đề xuất owner đổi backbone sang luna. Bản lưu này giữ toàn bộ các quyết định và lập luận; `01_FINAL_ADVISOR_BRIEF.md` tổng hợp chúng để dùng cho plan tiếp theo.

Tôi chốt bộ baseline và chấp nhận đổi backbone chính sang gpt-6-luna. Có đúng một BLOCKER về độ tin cậy của phép đánh giá: X5 không nên tiếp tục là mở rộng tùy chọn. Sửa điểm này là đủ để đóng vòng tư vấn; không cần thêm một vòng tìm model hoặc thiết kế baseline.

Đây là quyết định về thiết kế. Mọi pha vẫn HOLD, kể cả PREP-1. Không sửa file hoặc mở thực nghiệm trong lượt review đó.

## BLOCKER duy nhất gửi Opus

**[J01] | BLOCKER | Thiết kế evaluator; X5 | Cùng backbone giữa M và baseline không bảo đảm thiên lệch của judge cùng họ triệt tiêu | Chuyển một bản X5 tối thiểu vào lõi: kiểm tra bằng judge khác họ trên tập con ghép cặp, lấy mẫu theo luật đăng ký trước, kết hợp human validation mù; khi các evaluator bất đồng đủ để thay đổi kết luận thì human adjudication hoặc INCONCLUSIVE | Nếu không sửa, lợi ích đo được của M có thể phản ánh cách judge ưu ái nội dung hoặc cách trình bày của một điều kiện, thay vì chất lượng sửa lỗi.**

B1 có thể giữ nhiều nội dung W0, còn M/FRESH có thể thay nhiều nội dung bằng bản luna tái dựng. Hai điều kiện vì vậy không tạo output có cùng đặc điểm, dù dùng cùng backbone:

`Delta_judge = Delta_true + (bias_M - bias_baseline)`

Cùng model sinh chưa chứng minh bias_M=bias_baseline. Ghi limitations cần thiết nhưng không thay kiểm tra.

X5 tối thiểu không phải chấm lại toàn bộ benchmark. Nó kiểm các contrast quyết định kết luận, với cùng tiêu chí và output giữa hai evaluator. Human validation che tên condition và verdict của judge, phủ correction/corruption; disagreement quan trọng xử lý theo luật đăng ký. Judge khác họ vẫn có thể sai; đó là robustness check, không phải gold judge.

## Bộ baseline cuối được chốt

| Điều kiện | Quyết định |
|---|---|
| M | EIR, method ứng viên; chưa mặc định hiệu quả |
| B0 | Giữ W0, offline |
| B1-NEW | Review chuẩn, baseline chính; same model/route/đợt với M |
| FRESH | Chung lượt reconstruction của M; hạch toán đủ fresh cost |
| B2 | Verify-then-revise, đối thủ prompt mạnh |
| B4E + NAIVE-MERGE | Shared fresh/Δ; forced-choice trước gate; NAIVE offline, không thêm run B4 |
| B5 | Budget-matched; báo token/call/tool và full M cost |
| B3 | Tất định trên numeric thuộc phạm vi public information |

Ablation preservation/escalation áp lại chính sách trên log đã freeze. OMP là chẩn đoán, không là upper bound workbook khả thi.

## Đồng ý dùng luna, với các giới hạn rõ

- E2 B1-NEW/FRESH chạy mới là hợp lý. Agent conditions lõi chạy mới loại PUB/NEW confound khỏi main contrast; W0 chính thức vẫn là input công bố cố định.
- Claim áp dụng cho luna trong FAB/ngân sách được kiểm; không khái quát mọi low-cost model hoặc frontier.
- Medium là effort model trong thí nghiệm, giữ nhất quán và ghi config thực.
- Luna không qua G2 -> mặc định dừng nhánh M. Terra là khoản đầu tư owner riêng, không automatic fallback. Thiếu validity/power -> BLOCKED/INCONCLUSIVE, không scientific failure.
- $25–60 vẫn INFERENCE. E0 đo feasibility/cost; E2 đo headroom. Giá/token thấp không tự bảo đảm tổng tiền thấp.

Đổi luna làm D01 nhẹ hơn, nhưng integrity/trust filtering vẫn tạo augmentation có điều kiện. W0 chính thức là main result; augmentation là mở rộng riêng.

## Lõi và mở rộng

Lõi gồm baseline, human validation và X5 tối thiểu bắt buộc. X1 causal exposure, X2 transfer, X3 K=2, X4 10-reviewer characterization là mở rộng. Transfer frontier ưu tiên đầu tiên nếu lõi rõ; không bắt buộc để báo kết quả giới hạn trung thực trên luna.

Claude đã nhận sáu điểm B01/B02/D01/S01/F01/C01, không mở lại chúng. Sau đưa J01 vào thiết kế có thể đóng advisor loop. Khi owner mở lại mới chuẩn bị thực thi. Bộ baseline chốt cho thesis; hiệu quả M và mức đủ cho tốt nghiệp phải đánh giá bằng kết quả và yêu cầu của thầy.

**APPROVE WITH ONE REQUIRED CHANGE — X5 tối thiểu vào lõi.**
