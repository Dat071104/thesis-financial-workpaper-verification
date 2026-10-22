# Sol (gpt-6.1-sol, max thinking): review of the core plan after PREP-1

**Provenance:** the owner pasted this in the Claude chat on 2026-10-09; Claude saved it verbatim (body below). Claude's decisions on it: `04_PHAN_QUYET_PREP1_SOL61_AMENDMENT_A1.md` §2 (codes S1–S7 = sections 1–7 below).

---

**Tôi chưa có căn cứ kết luận D4 “chết”. Nhưng nếu ngồi hội đồng khó tính, tôi sẽ chưa coi bản hiện tại đủ vững để nhắm 10/10.** Rủi ro lớn nhất nằm ở phép kết luận, độ mạnh của baseline và lượng bằng chứng xác nhận.

Tôi đã đọc plan lõi, registry, báo cáo PREP-1 và Sol review, rồi đối chiếu nguồn nghiên cứu trên web. Trạng thái đúng hiện nay là **PREP-1 PASS WITH ISSUES**; chưa có bằng chứng thực nghiệm rằng M hiệu quả.

Các ví dụ số dưới đây chỉ minh hoạ lỗi thiết kế, không phải kết quả của D4. Tôi chỉ đọc và đề xuất, chưa sửa file hay chạy thử nghiệm.

**1. Điểm tôi bắt đầu tiên: E4 có thể đưa ra kết luận mâu thuẫn**

Trong §7.5:
- `POSITIVE`: cận dưới ΔCR > 0 và cận dưới ΔKR ≤ 0.
- `NEGATIVE — no meaningful gain`: cận trên ΔCR < 5 pp.

Giả sử CI của ΔCR là **[1, 4] pp**, và điều kiện ΔKR đạt. Kết quả này đồng thời thoả cả hai nhãn.

Một vấn đề nữa: CI của ΔKR là **[−2, +8] pp** vẫn có thể được gọi `POSITIVE`. Khi đó dữ liệu chưa loại trừ khả năng M làm tăng corruption tới 8 pp.

Plan đã ghi đúng rằng muốn nói “không tăng corruption” phải có **cận trên ΔKR ≤ 0**. Nhưng nhãn `POSITIVE` hiện tại chưa thể hiện rõ giới hạn đó.

**Đề xuất:** tách ba kết luận:
1. Có lợi ích correction có ý nghĩa hay chưa?
2. Đã loại trừ mức tăng corruption không chấp nhận được hay chưa?
3. Lợi ích đó còn tồn tại trước baseline mạnh và ngân sách tương đương hay chưa?

Đăng ký luật để các nhãn loại trừ nhau, với harm được ưu tiên xử lý. Nếu 5 pp thực sự là mức lợi ích tối thiểu có ý nghĩa, kết luận phải nhất quán với mức đó.

**Đây là lỗi cần sửa trước prereg; một kết quả chạy tốt cũng không chữa được luật kết luận mâu thuẫn.**

**2. Bộ baseline đông, nhưng đối thủ có thể “giết” M vẫn chưa đủ mạnh**

| Baseline | Đánh giá của hội đồng khó tính | Đề xuất |
|---|---|---|
| **B0** | Cần thiết để thấy sửa được gì và phá thêm gì | Giữ |
| **B1-NEW** | Baseline chính thức hợp lệ, nhưng thắng nó chưa đủ bảo vệ một phương pháp nhiều bước | Giữ; bổ sung vai trò xác nhận của đối thủ mạnh |
| **FRESH** | Đối chứng quan trọng cho “làm lại đã đủ chưa?” | Giữ, tính đủ chi phí như plan |
| **B2** | Một prompt verify-then-revise có thể yếu hơn M vì thiếu phân tách phiên và gate bảo toàn tương đương | Nâng thành kiểm chứng trực tiếp W0 bằng D, có bước kiểm độc lập và gate sửa rõ ràng |
| **B5** | Kiểm soát thêm tiền, nhưng review lặp không bao phủ mọi cách dùng ngân sách tốt | Freeze luật khớp ngân sách; báo mức lệch thực tế theo task |
| **B4E** | Hữu ích như ablation; thiếu D và tool khiến nó chưa phải đối thủ thực dụng mạnh | Diễn giải contrast đúng phạm vi |
| **NAIVE-MERGE** | Lấy lựa chọn từ B4E không có bằng chứng: đối thủ merge này khá dễ bị đánh bại | Thêm hoặc thay bằng merge đơn giản **có D**, cùng hai candidate và ngân sách |
| **B3** | Baseline cổ điển cần thiết, nhưng phạm vi hiện tại khá hẹp | Kiểm tra chất lượng triển khai và những đối chiếu số tất định thực sự khả thi từ T/D |

Đối thủ tôi muốn nhìn thấy nhất là:

> **Kiểm chứng trực tiếp W0 từ bằng chứng, chỉ sửa khi đủ hỗ trợ, giữ phần còn lại, với ngân sách tương đương M.**

Nó kiểm tra câu hỏi chịu lực: **tái dựng toàn bộ workbook có tạo giá trị vượt quá một quy trình kiểm chứng và sửa cục bộ tốt hay không?**

Tìm kiếm lần này cho thấy hai nguồn gần mà danh sách PREP-1 chưa đưa vào:
- **RARR** tìm bằng chứng rồi sửa phần không được hỗ trợ, đồng thời giữ nội dung ban đầu tối đa. (https://aclanthology.org/2023.acl-long.910/)
- **CRITIC** dùng công cụ để kiểm rồi sửa đầu ra. (https://arxiv.org/abs/2305.11738)

CoVe cũng đã có bước trả lời câu hỏi kiểm chứng trong context không chứa câu trả lời gốc. (https://arxiv.org/html/2309.11495)

Tôi chưa thấy các nguồn này chứng minh D4 trùng hoàn toàn. Tuy nhiên, quy tắc collision hiện tại yêu cầu **một paper chứa đủ mọi bước của M** quá dễ cho một tổ hợp mới vượt qua. Chưa tìm được tổ hợp giống hệt chưa chứng minh rằng tổ hợp đó có đóng góp đáng kể.

**Điều kiện có thể làm claim ưu thế của M chết hẳn:** baseline kiểm chứng cục bộ đạt CR/KR tương đương hoặc tốt hơn, với chi phí thấp hơn. Khi đó phần “reconstruction + adjudication” phải chứng minh giá trị riêng hoặc thu hẹp claim.

Tôi sẽ chọn một baseline mạnh trên DEV, trước khi mở FINAL, và đưa contrast với nó vào kết luận xác nhận quan trọng hơn hiện tại.

**3. FINAL hiện tại có nguy cơ không đủ sức trả lời câu hỏi mà thesis đặt ra**

Plan có **22 task, 3 binder, một run mỗi điều kiện** trong FINAL. Chính §8 ước tính khoảng 34 lỗi và MDE khoảng **19–24 pp**, trong khi E4 dùng MME **5 pp**.

MDE đó vẫn là **INFERENCE**, nhưng sự lệch nhau đáng kể cần được giải quyết trước khi đầu tư cả campaign.

Hội đồng có thể hỏi:

> Em thiết kế nghiên cứu để nhận ra lợi ích nhỏ có ý nghĩa, hay chỉ đủ sức nhận ra một lợi ích rất lớn?

Bootstrap 10.000 lần không tạo thêm task hoặc engagement độc lập. Leave-one-binder-out giúp nhìn độ nhạy; nó không bổ sung lượng thông tin còn thiếu. Nghiên cứu về suy luận theo cluster cũng cảnh báo các khó khăn khi số cluster rất ít. (Cameron & Miller: https://cameron.econ.ucdavis.edu/research/Cameron_Miller_JHR_2015.pdf)

**Đề xuất:**
- Làm phân tích power theo thiết kế ghép cặp và cấu trúc task/binder trước khi ký FINAL.
- Phân biệt hai nhu cầu: repeat để đo ngẫu nhiên của agent; thêm engagement để tăng độ rộng dữ liệu.
- Nếu không đủ thời gian hoặc dữ liệu, giữ claim là nghiên cứu thực nghiệm giới hạn trên bộ artifact này.

Đây có thể là **giới hạn cứng của claim rộng**, dù implementation rất tốt. Ghi limitation trung thực là cần thiết, nhưng không làm thiết kế có thêm power.

**4. G2 đang có thể loại nhầm một phương pháp khai thác tính bổ sung**

G2 yêu cầu FRESH có CR cao hơn B1 ít nhất 10 pp.

Nhưng M có thể hữu ích nhờ FRESH sửa **những lỗi khác** với B1.

Ví dụ minh hoạ trên 100 lỗi ban đầu:
- B1 sửa 40 lỗi.
- FRESH sửa 35 lỗi.
- Hai bên cùng sửa 15 lỗi.

Khi đó:
- `H_CR = −5 pp`: G2 loại.
- FRESH vẫn sửa được **20 lỗi mà B1 bỏ sót**.

Chưa thể suy ra M sẽ lấy được 20 correction đó một cách an toàn. Nhưng ví dụ chứng minh **tổng CR của FRESH thấp hơn không loại trừ headroom cho một hệ kết hợp**.

Plan đã nói H_CR không phải trần của M; điều đó đúng. Vấn đề là gate vẫn dùng nó làm điều kiện bắt buộc để tiếp tục.

**Đề xuất:** đặt trọng tâm vào correction riêng của FRESH đã được xác nhận, phân bố qua task, khả năng chọn đúng bằng bằng chứng và chi phí. Chốt luật này **trước E2**, tránh thay gate sau khi thấy kết quả.

**5. Citation gate hiện tại chưa đủ bảo vệ chữ “STRONG”**

Trong §2.3, kiểm tất định xác nhận đoạn trích tồn tại và con số xuất hiện trong đoạn đó.

Hai trường hợp có thể đánh gục cách diễn giải:
- Số **100** xuất hiện đúng trong tài liệu, nhưng thuộc **sai năm, sai đối tượng hoặc sai đơn vị**.
- Kết quả đúng là **70 + 30 = 100**, nhưng nguồn chỉ chứa 70 và 30; yêu cầu 100 xuất hiện nguyên văn có thể loại một repair đúng.

Gate hiện tại mới kiểm được tính tồn tại của citation. Việc bằng chứng có hỗ trợ **đúng claim đang sửa** vẫn phụ thuộc đáng kể vào adjudicator. Các nghiên cứu như ALCE đánh giá riêng mức hỗ trợ của citation đối với nội dung. (https://aclanthology.org/2023.emnlp-main.398/)

**Đề xuất:** định nghĩa bằng chứng có cấu trúc theo loại claim:
- Đối tượng, kỳ, đơn vị và assertion.
- Vị trí nguồn.
- Với phép tính: operands và phép tính có thể tái hiện.
- Với kết luận ngữ nghĩa: tiêu chuẩn hỗ trợ và kiểm tra mù trên một tập giới hạn.

Đây là nơi đáng đầu tư engineering: biến “STRONG” thành một hợp đồng có thể kiểm tra, thay vì một nhãn LLM tự khai cộng kiểm tra chuỗi.

**6. M có điểm mù ngay ở tầng phát hiện; hai ablation hiện tại còn trùng nhau**

M chỉ xem discrepancy giữa W0 và W_fresh. Vì vậy:
- Hai bản cùng sai một giá trị → không có discrepancy.
- Hai công thức khác nhau nhưng cho cùng giá trị hiện tại → plan bỏ qua.
- Workbook không có discrepancy có thể được `ACCEPT` dù còn lỗi chung.

Đó là giới hạn của lớp phương pháp. Vì vậy `ACCEPT` cần được hiểu trong **phạm vi đã kiểm**, tránh tạo cảm giác workbook đã được xác minh toàn diện. FAB cũng chỉ chấm một mẫu tiêu chí và nói rõ PASS không bảo đảm toàn workbook sạch lỗi. (https://arxiv.org/html/2609.32835)

Tầng alignment còn cần đặc tả chắc cho khoá trùng, hàng thêm/xoá, tham chiếu công thức, phần trăm và định dạng số có scaling. Nếu tầng này sai, câu chuyện phía trên sẽ khó diễn giải.

Một lỗi cụ thể khác nằm ở hai ablation:
- `ABL-PRES`: áp mọi forced choice.
- `ABL-ESC`: áp forced choice ở mọi UNRESOLVED.

Trong M, ACCEPT đã chọn W0; REPAIR đã áp lựa chọn fresh. Do đó, **nếu dùng cùng luật kiểm patch, hai ablation tạo cùng W1**. Chúng chưa đo hai đóng góp tách biệt.

**Đề xuất:** gộp thành một ablation bỏ gate, hoặc định nghĩa hai can thiệp thực sự khác nhau. Đánh giá escalation bằng coverage, lỗi còn lại ở phần được accept và khối lượng công việc chuyển cho người.

Nếu gần như workbook nào cũng ESCALATE, hệ vẫn có thể hữu ích như công cụ hỗ trợ. Nhưng claim “chất lượng–chi phí” phải tính cả gánh nặng xử lý đó.

**7. Evaluator và thống kê vẫn có những chỗ dễ bị phản biện**

Sol review đã nêu các blocker thực tế: mẫu số strict 44 chưa được xác nhận, route/voting chưa triển khai đúng plan, và runtime mounts chưa được kiểm. Đây là **blocker đánh giá/hạ tầng**, chưa phải thất bại khoa học của M.

Về thiết kế đánh giá:
- Khớp aggregate score với paper chưa xác nhận độ đúng của từng transition.
- Hai sinh viên chấm mù tạo được một manually adjudicated subset; chất lượng kết luận kế toán nghiêm trọng còn phụ thuộc năng lực và codebook.
- X5 có đối chứng đồng thuận, nhưng việc kiểm tra PRE của các mục quyết định gate cũng cần rõ ràng, vì PRE xác định mẫu số CR/KR.

Ngoài ra, công thức `p bootstrap = tỷ lệ Δ ≤ 0` cần một đặc tả kiểm định rõ hơn. Không nên mặc định phần đuôi của bootstrap dùng cho CI là p-value đã được hiệu chuẩn dưới H0. Holm chỉ có ý nghĩa khi p-value đầu vào hợp lệ. (https://www150.statcan.gc.ca/n1/pub/12-001-x/2009001/article/10882-eng.pdf)

**Đề xuất:** review thống kê trước freeze; dành kiểm tra chuyên môn giới hạn cho các corruption nghiêm trọng và các mục quyết định kết luận.

**Nếu nhắm 10/10, tôi ưu tiên sửa theo thứ tự này**

| Thời điểm | Việc đề xuất | Lợi ích / chi phí / rủi ro |
|---|---|---|
| **Trước prereg tiếp theo** | Sửa luật E4, G2 và ablation trùng | Chi phí chủ yếu là đặc tả; giảm nguy cơ kết luận sai hoặc dừng nhầm |
| **Trên DEV, trước freeze** | Làm B2 thực sự mạnh; có merge dùng bằng chứng; chốt đối thủ xác nhận | Thêm công xây dựng và calls; có thể làm M bị loại sớm, nhưng tăng giá trị khoa học |
| **Trước FINAL** | Giải quyết power và biến thiên giữa các run | Có thể tăng thời gian/ngân sách đáng kể; quyết định claim nào dữ liệu đủ sức bảo vệ |
| **Trước claim hữu ích thực tế** | Kiểm citation hỗ trợ claim, false acceptance và workload escalation | Tốn công kiểm chứng và người chấm; làm rõ hệ có giúp người dùng hay chỉ chuyển việc |

**Tôi sẽ giữ D4 để tiếp tục đánh giá, nhưng chưa bảo vệ nó như một phương pháp đã có ưu thế.** Điều làm tôi đổi đánh giá là M thắng được một baseline kiểm chứng cục bộ mạnh, với ngân sách tương đương, lợi ích lặp lại và giới hạn corruption đủ chặt.

Một thesis có kết quả âm vẫn có thể được đánh giá rất cao nếu câu hỏi, phép so, implementation và bằng chứng đều tốt. Tôi không thể hứa 10/10 khi chưa có rubric của trường; hướng cải thiện mạnh nhất lúc này là làm cho kết luận khó bị bác bỏ, kể cả khi M không thắng.
