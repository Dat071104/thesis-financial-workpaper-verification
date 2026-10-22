# Đề xuất hướng luận văn: hướng 4

**Kiểm chứng có căn cứ và sửa lỗi có kiểm soát rủi ro cho sản phẩm tài chính do LLM sinh ra**

*(Evidence-Grounded Verification and Risk-Controlled Repair of LLM-Generated Financial Work Products)*

Nhóm: [tên 2 sinh viên]. Ngày: [điền]. Hướng của thầy: *Nghiên cứu kỹ thuật kiểm chứng và kiểm soát rủi ro đầu ra của LLM trong tài chính.*

---

## 1. Bài toán Computer Science

**Input.**
- Một sản phẩm tài chính do tác nhân LLM tạo ra. Ví dụ: một giấy làm việc kiểm toán dạng bảng tính (số liệu, công thức, ghi chú, kết luận).
- Bộ tài liệu nguồn của doanh nghiệp (sao kê, xác nhận bên thứ ba, hợp đồng, hóa đơn, sổ cái).
- Thủ tục cần thực hiện.

**Output.**
- Danh sách phát hiện. Mỗi phát hiện có vị trí, kết luận (đúng / sai / không đủ căn cứ) và trích dẫn bằng chứng.
- Bản đã sửa.
- Quyết định *chấp nhận / đã sửa / chuyển người kiểm tra*.

**Ràng buộc.** Hệ thống kiểm chứng không được thấy đáp án hay tiêu chí chấm.

**Vì sao khó.**
- Kiểm chứng không chỉ là tìm lỗi. Người review (kể cả LLM mạnh) vừa có thể **sửa lỗi**, vừa có thể **làm hỏng phần vốn đúng**.
- Văn liệu gần đây cho thấy LLM dễ bị "neo" vào đáp án có sẵn.

**Ý nghĩa thực tiễn.** Doanh nghiệp đưa trợ lý LLM vào tài chính/kiểm toán cần một lớp kiểm chứng độc lập, có bằng chứng, trước khi kết quả đến tay người dùng.

## 2. Câu hỏi nghiên cứu, mục tiêu, phạm vi, khoảng trống

**Câu hỏi nghiên cứu:**
- **RQ1.** Khi LLM review sản phẩm tài chính do agent khác tạo ra, lỗi nào được sửa, lỗi nào bị bỏ sót, phần đúng nào bị làm sai? Bản có sẵn giúp hay cản reviewer, so với việc reviewer tự làm lại từ đầu?
- **RQ2.** Một phương pháp **tái thực hiện độc lập từ bằng chứng trước khi xem bản cũ**, rồi so sánh, đối chiếu bằng chứng và chỉ sửa khi có căn cứ: phương pháp này có sửa được nhiều lỗi hơn và phá ít hơn cách review thông thường, với cùng mô hình và chi phí tương đương không?
- **RQ3.** Tín hiệu kiểm chứng có giúp quyết định khi nào nên chuyển người kiểm tra không?

**Mục tiêu:**
- (1) Một khung đánh giá ở mức từng tiêu chí: tỉ lệ sửa đúng và tỉ lệ làm hỏng.
- (2) Phương pháp kiểm chứng mới cùng các thí nghiệm loại bỏ thành phần.
- (3) Hệ thống demo trợ lý tài chính có lớp kiểm chứng.

**Phạm vi.**
- Bộ dữ liệu kiểm toán công khai FinancialAuditBench (2026): dữ liệu tổng hợp, chuẩn Mỹ, tiếng Anh.
- Dùng LLM qua API, không huấn luyện lại.

**Khoảng trống.**
- Các benchmark tài chính hiện có chỉ báo cáo điểm tổng.
- Các kỹ thuật kiểm chứng hiện có chủ yếu nhắm câu trả lời văn bản ngắn.
- Chưa có nghiên cứu nào phân tích ở mức tiêu chí việc LLM review một sản phẩm tài chính đa tài liệu, và kiểm xem tái thực hiện độc lập có cải thiện được đánh đổi giữa "sửa lỗi" và "làm hỏng" hay không.

## 3. Phát biểu hình thức

Verifier V: (W₀, D, P) → (F, W₁, a), không truy cập bộ chấm g.

Với mỗi tiêu chí k:
- **Tỉ lệ sửa:** CR = P(g_k(W₁)=1 | g_k(W₀)=0).
- **Tỉ lệ làm hỏng:** KR = P(g_k(W₁)=0 | g_k(W₀)=1).

**Mục tiêu:** tối đa CR, với điều kiện KR không vượt mức của review chuẩn cộng sai số đo, và chi phí ≤ B.

Đánh giá thống kê theo cặp trên từng task, khoảng tin cậy bootstrap theo task.

## 4. Tài liệu chính

- **Benchmark tài chính:** FinancialAuditBench, FinED-Bench, FinVerBench, AUDITFLOW, FinQA, FinanceBench.
- **Kiểm chứng / tự sửa:** Chain-of-Verification, RARR, CRITIC, Self-Refine, Huang et al. (ICLR 2024).
- **Sửa và phá:** Correction & Corruption (2026).
- **Thiên lệch khi đánh giá:** Anchoring in LLM-as-a-Judge (2026), MT-Bench reference-guided judge.
- **Chuẩn kiểm toán PCAOB:** AS 1105 (phân biệt *tính lại* với *thực hiện lại độc lập*), AS 1215.

## 5. Dữ liệu, baseline, đánh giá

**Dữ liệu.** FinancialAuditBench:
- 45 bài review + 45 bài làm mới;
- 533 tiêu chí chấm;
- kèm các lượt chạy công khai của 10–11 mô hình.

**Baseline (cùng mô hình nền, chi phí tương đương):**
- không review;
- review chuẩn;
- review có hướng dẫn tự kiểm;
- làm lại từ đầu;
- LLM chọn giữa hai bản mà không xem bằng chứng;
- quy tắc tất định;
- cận trên "oracle", chỉ để phân tích.

**Chỉ số:**
- tỉ lệ sửa / làm hỏng;
- điểm strict / partial chính thức;
- độ chính xác phát hiện;
- đường risk–coverage;
- chi phí.

Nhóm sẽ đo độ nhiễu của bộ chấm, và hai sinh viên chấm tay một mẫu để kiểm chứng.

## 6. Phương pháp và kế hoạch

**Phương pháp đề xuất.** Bốn bước:
1. Tái thực hiện độc lập từ tài liệu nguồn, không nhìn bản cũ.
2. So sánh tự động với bản cũ để tìm các điểm lệch.
3. Đối chiếu bằng chứng cho từng điểm lệch. Người đối chiếu không biết bản nào là bản cũ.
4. Chỉ sửa khi có bằng chứng. Thiếu căn cứ thì chuyển người.

**Kế hoạch theo giai đoạn, mỗi giai đoạn có điểm quyết định:**
1. Đo độ tin cậy bộ chấm.
2. Phân tích các lượt review công khai để xem phương pháp có dư địa cải thiện không, **trước khi xây**.
3. Thử nghiệm nhỏ.
4. Thí nghiệm đầy đủ, kèm thí nghiệm loại bỏ thành phần và kiểm tra trên mô hình mạnh hơn.
5. Hiệu chỉnh quyết định chuyển người.
6. Demo.

**Kết quả tối thiểu đảm bảo.** Nếu phương pháp không vượt baseline, luận văn vẫn có:
- khung đánh giá;
- phân tích thực nghiệm (đúng tinh thần "khung đánh giá" của hướng 4);
- demo.

**Demo.** Trợ lý tài chính hai chế độ:
- **Hỏi đáp có trích dẫn** trên tài liệu nội bộ.
- **Kiểm chứng giấy làm việc**: hiển thị giá trị tự tính, giá trị cũ, bằng chứng, hành động sửa hoặc chuyển người.

---

**Xin thầy góp ý:** (1) bài toán và phạm vi như trên đã đủ rõ chưa; (2) dùng benchmark kiểm toán tổng hợp tiếng Anh có được không; (3) mức "kết quả tối thiểu" như trên có chấp nhận được không.
