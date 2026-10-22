# Proposal v1: hướng #4, đầy đủ 6 mục (bản gộp Claude + Sol)

**Ngày:** 2026-10-06. **Trạng thái:** DRAFT, chờ Sol duyệt một vòng. Bản ngắn gửi thầy nằm ở file 03.
**Gửi:** Sol và owner. Đây là nền cho proposal chính thức và chương 1–3 của thesis.
**Nhãn:** VERIFIED / REPORTED / INFERENCE, như file 01.

**Đề tài (umbrella, theo hướng 4 của thầy):** *Nghiên cứu kỹ thuật kiểm chứng và kiểm soát rủi ro đầu ra của LLM trong tài chính.*

**Tên làm việc:**
- **EN:** *Evidence-Grounded Verification and Risk-Controlled Repair of LLM-Generated Financial Work Products.*
- **VN:** *Kiểm chứng có căn cứ và sửa lỗi có kiểm soát rủi ro cho sản phẩm tài chính do LLM sinh ra.*

Tên cụ thể hơn (ví dụ "Evidence-First Independent Reperformance…") chỉ chốt sau khi E3 cho kết quả.

---

## 1. Bài toán Computer Science

**Bài toán.** Cho một sản phẩm tài chính do LLM/agent sinh ra, bộ tài liệu nguồn và thủ tục, hãy:
- phát hiện nội dung sai;
- sửa những chỗ có bằng chứng ủng hộ;
- **giữ nguyên nội dung vốn đúng**;
- chuyển người (escalate) khi bằng chứng không đủ.

**Input.** X = (W0, D, P):
- **W0**: artifact do agent sinh. Trên FAB đó là audit workpaper `.xlsx` gồm số liệu, công thức, ghi chú, kết luận. Trong demo, đó là câu trả lời của trợ lý Agentic-RAG.
- **D**: tài liệu nguồn nội bộ (sao kê, xác nhận bên thứ ba, hợp đồng, hóa đơn, sổ cái, planning).
- **P**: thủ tục / hướng dẫn.

**Output.** (F, W1, a):
- **F**: danh sách finding. Mỗi finding gồm vị trí, verdict ∈ {SUPPORTED, CONTRADICTED, UNVERIFIABLE}, trích dẫn bằng chứng, giá trị sửa, độ tin cậy.
- **W1**: artifact đã kiểm/sửa.
- **a** ∈ {ACCEPT, REPAIR, ESCALATE}.

**Ràng buộc firewall.** Verifier không bao giờ thấy rubric hay đáp án dùng để chấm.

**Vì sao là bài toán khoa học.** Review không phải phép nhị phân "phát hiện đúng/sai". Đó là một **phép biến đổi trạng thái** với hai rủi ro ngược nhau:
- sửa lỗi: FAIL → PASS;
- phá nội dung đúng: PASS → FAIL.

Văn liệu chung đã cho thấy hai luồng này cần đo riêng (Correction & Corruption, 2604.18245) và LLM bị neo vào đáp án có sẵn (2608.25869; 2606.01637).

Trên FAB, theo bảng của paper (REPORTED, đang kiểm lại):
- 4 model mạnh nhất (Opus, Grok, Sol, Astra) khi review một workpaper điền sẵn cho kết quả **thấp hơn hoặc bằng** chính model đó tự làm từ đầu;
- model yếu thì ngược lại;
- hiệu (review − tự làm) tương quan ρ ≈ −0.83 với năng lực.

Đây là quan sát tương quan, chưa phải nhân quả. Nhưng nó cho thấy artifact điền sẵn có thể *kéo* reviewer, tức là có một vấn đề cơ chế đáng nghiên cứu.

**Vì sao có ý nghĩa thực tiễn.**
- Sai sót tài chính/kiểm toán có chi phí cao.
- Chuẩn kiểm toán yêu cầu bằng chứng đủ và phù hợp, và phân biệt rõ *recalculation* (AS 1105.19) với *reperformance* là thực hiện lại độc lập (AS 1105.20).
- Doanh nghiệp đưa trợ lý LLM vào dùng cần một lớp kiểm chứng trước khi output đến người dùng.

**Domain và người dùng.** Kiểm toán, tài chính doanh nghiệp. Người dùng gồm kiểm toán viên/reviewer, kế toán, nhân viên và quản lý tài chính.

## 2. Câu hỏi nghiên cứu, mục tiêu, phạm vi, gap

### Câu hỏi nghiên cứu

**RQ1 (characterization).** Khi LLM review workpaper tài chính:
- tiêu chí nào được sửa, tiêu chí nào còn sai, nội dung đúng nào bị làm sai?
- Bao nhiêu lỗi bị bỏ sót là lỗi **chính reviewer đó tự làm thì đúng** ("knows-but-misses")?
- Khi nào artifact điền sẵn giúp, khi nào nó làm hại so với tự làm từ đầu?

**RQ2 (method, câu hỏi chính về đóng góp AI).** Với cùng backbone và chi phí tương đương, pipeline sau:
1. tái thực hiện độc lập từ bằng chứng **trước khi** nhìn W0;
2. tạo tập discrepancy có cấu trúc;
3. adjudication có căn cứ, ẩn nguồn;
4. preservation;

có cải thiện đánh đổi correction–corruption so với các baseline sau không?
- review chuẩn;
- verify-then-revise ở mức prompt;
- làm lại từ đầu;
- chọn ngây thơ giữa hai bản.

**Câu hỏi con về cơ chế:** lợi ích có biến mất khi W0 hiện ra ngay trong bước tái thực hiện không (M vs M-unmasked)?

**RQ3 (kiểm soát rủi ro; phụ cho đến khi RQ2 qua gate).** Tín hiệu bất đồng giữa hai bản và trạng thái bằng chứng có cho phép một chính sách ACCEPT/REPAIR/ESCALATE được hiệu chỉnh tốt không (risk–coverage)?

### Mục tiêu

| ID | Mục tiêu | Tính chất |
|---|---|---|
| O1 | Khung đánh giá mức tiêu chí: CR / KR / residual, có protocol đo nhiễu judge | Luôn đạt |
| O2 | Phân tích thực nghiệm RQ1, gồm phân tích có điều kiện theo năng lực | Luôn đạt sau Tầng 0 |
| O3 | Method EIR + ablation | Có điều kiện: gate E2, E3 |
| O4 | Chính sách escalation | Có điều kiện |
| O5 | Hệ thống demo Agentic-RAG có chế độ VERIFY | Luôn đạt |

### Phạm vi

**Trong phạm vi:**
- FAB: 45 review task, 6 binder, 2 ngành, US-GAAP/PCAOB, tiếng Anh, dữ liệu tổng hợp.
- LLM dùng qua API, không fine-tune.

**Ngoài phạm vi:**
- dữ liệu doanh nghiệp thật;
- chuẩn mực Việt Nam;
- nghiên cứu phân quyền/bảo mật;
- retrieval tổng quát.

### Gap

Viết theo dạng mà Sol đề xuất và tôi đồng ý.

**Đã có:**
- FAB cho thấy agent làm và review được workpaper kiểm toán, nhưng chủ yếu báo cáo số tổng hợp.
- FinED-Bench đo phát hiện lỗi trên tài liệu tài chính, không có artifact do agent sinh, không có bước sửa.
- AUDITFLOW kiểm chứng ký hiệu trên XBRL, không review workpaper điền sẵn.
- Văn liệu chung cho thấy LLM bị neo vào đánh giá có sẵn.
- Các kỹ thuật "giải độc lập trước khi xem đáp án" đã có trong QA/judge: CoVe factored, reference-guided judge của MT-Bench.

**Chưa rõ:**
- (i) Review của LLM biến đổi một workpaper chuyên môn ở mức tiêu chí như thế nào: sửa gì, bỏ gì, phá gì.
- (ii) Artifact điền sẵn có làm reviewer thua chính năng lực của nó không.
- (iii) Tái thực hiện độc lập kết hợp adjudication có căn cứ và preservation có cải thiện đánh đổi correction–corruption trên artifact đa tài liệu, dạng bảng, do agent sinh, với lỗi tự nhiên không.

Ba tầng của gap:
- **evaluation**: chưa có phân tích mức tiêu chí;
- **mechanism**: thừa hưởng/anchoring chưa được kiểm;
- **method**: EIR chưa được kiểm so với các baseline mạnh.

**Không claim** rằng "giải độc lập" là ý tưởng mới (xem file 01, F4).

## 3. Formulate bài toán

**Task i.** x_i = (W_i⁰, D_i, P_i).

**Bộ chấm ẩn.** G_i = {g_ik}, k = 1..m_i, với g_ik(W) ∈ {0,1}. Bộ chấm **chỉ dùng để đánh giá**: V_θ ∌ G_i.

**Verifier.** V_θ(W⁰, D, P) → (F, W¹, a), với backbone f, tools T, ngân sách B.

**Trạng thái và chuyển trạng thái.** Đặt z⁰_ik = g_ik(W⁰_i) và z¹_ik = g_ik(W¹_i). Chỉ tính các tiêu chí có PRE ổn định (đa số 3/3).

| Chỉ số | Định nghĩa |
|---|---|
| CR | Σ1[z⁰=0, z¹=1] / Σ1[z⁰=0] |
| KR | Σ1[z⁰=1, z¹=0] / Σ1[z⁰=1] |
| Residual | 1 − CR |

**Bài toán tối ưu.** Ràng buộc non-inferiority thay cho λ:

max_θ CR(V_θ)  s.t.  KR(V_θ) ≤ KR(B1) + δ,  Cost(V_θ) ≤ B

δ = noise floor của judge, đo ở E1 và đăng ký trước. Báo cáo kèm theo **frontier CR–KR** và **frontier chất lượng–chi phí**.

**Chỉ số phụ:**
- strict / partial chính thức của FAB;
- detection P/R của F, chỉ với điều kiện có output finding có cấu trúc;
- risk–coverage / AURC cho RQ3;
- $, token, số call;
- touch-rate (số cell bị sửa).

**Đại lượng chẩn đoán cho RQ1.** z^C là verdict trên bản tự làm từ đầu của cùng model.

| Đại lượng | Định nghĩa |
|---|---|
| FFP | P(z^C=1 \| z⁰=0) |
| KBM | P(z^C=1 \| z⁰=0, z^R=0) |
| FBR | P(z^C=0 \| z⁰=1) |
| OM | strict pass của max(z⁰, z^C) |

**Đơn vị và thống kê:**
- Đơn vị là cặp (lỗi × điều kiện), gom cụm theo task.
- CI bằng task-cluster bootstrap B = 2000.
- So sánh paired theo task.
- Mọi phân tích phân tầng theo loại tiêu chí (typology, mục 5).

## 4. Literature

Chia theo 6 dòng nghiên cứu.

| Dòng | Vai trò trong thesis | Bài chính |
|---|---|---|
| Benchmark agent tài chính | Chứng minh vấn đề có thật; substrate | FinancialAuditBench (2609.32835); FinanceBench; FinQA; TAT-QA |
| Kiểm chứng / phát hiện lỗi tài chính | Lời giải gần nhất trong domain | FinED-Bench (2608.12342); FinVerBench (2605.29586); AUDITFLOW (2606.03031) |
| Critique / self-correction / verification | Baseline B2 và collision | CoVe (factored); RARR; CRITIC; Self-Refine; Huang et al. ICLR'24; Kamoi et al. TACL'24 |
| Correction vs corruption | Lý thuyết đánh giá | Correction & Corruption (2604.18245); overcorrection của code reviewer (2603.00539) |
| Bias khi review / judge | Giả thuyết cơ chế | Anchoring LLM-as-a-Judge (2608.25869); Easier to Mislead (2606.01637); MT-Bench reference-guided judge; self-preference (Panickssery et al.); Alharbi (2608.28626) |
| Lý thuyết kiểm toán | Nền domain | PCAOB AS 1105 (.15, .19, .20), AS 1101, AS 1215 |

**Cần làm:** một lượt collision audit có mục tiêu, bằng prompt PREP-0 (file 06). Trọng tâm:
- blind/independent re-derivation;
- reference-guided judging;
- reperformance;
- anti-anchoring;
- repair preservation;
- spreadsheet/workpaper verification.

Kèm một lượt tìm có hệ thống trên ACL Anthology, NeurIPS/ICML/ICLR, AAAI, EMNLP, FinNLP, ICAIF.

## 5. Dataset, baseline, tiêu chí đánh giá

### Dataset chính: FinancialAuditBench

HF `modusaudit/FinancialAuditBench`, MIT.
- 45 review task và 45 completion task trên 6 binder; rubric giống hệt nhau; template giống từng byte (VERIFIED).
- 533 tiêu chí: 346 chấm bằng LLM judge, 187 programmatic.
- 450 review trajectory (10 model × 1 lượt).
- 5,400 completion trajectory (15 config × 45 task × 8 lượt), gồm cả 10 reviewer (VERIFIED).

### Typology tiêu chí (chỉ cho phân tích)

Dùng layer map của P0 (A2, κ 0.82 với coder độc lập; dẫn xuất từ rubric, nên chỉ dùng phân tích).

| Loại (theo Sol) | Layer tương ứng | Kỳ vọng với EIR |
|---|---|---|
| Recomputable | NUMERIC | Cao |
| Source-reconstructable / evidence-verifiable | EVIDENCE | Cao đến khá |
| Procedure-dependent | PROCEDURE | Trung bình |
| Judgment-heavy | CONCLUSION | Thấp hơn |
| — | DISCLOSURE | Kiểm tra riêng |
| — | DOCUMENTATION (gồm 121 `notes_have_context`) | EIR không nhắm; chỉ cần preservation |

### Baseline

Đầy đủ trong file 04. Tóm tắt:
- B0 không review;
- B1 review chuẩn của FAB;
- B2 verify-then-revise ở mức prompt;
- **B3 FRESH** (làm lại từ đầu);
- **B4 NAIVE-ADJ** (LLM chọn giữa hai bản, không có bằng chứng);
- B5 compute-matched;
- B6 tất định (Source Index / kiểm tính toán, không LLM);
- UB1 ORACLE-MERGE và UB2 ORACLE-EVIDENCE: chỉ để phân tích.

### Chỉ số

- CR, KR, residual;
- strict / partial;
- detection P/R;
- risk–coverage / AURC;
- chi phí;
- noise floor của judge;
- **human validation**: 2 sinh viên chấm mù một mẫu chuyển trạng thái. Headline về corruption chỉ được đưa ra nếu precision của PASS→FAIL ≥ 70%.

**Biểu đồ chính:**
- frontier CR vs KR;
- risk vs coverage;
- chất lượng vs chi phí;
- FFP / KBM theo reviewer và theo loại tiêu chí.

## 6. Phương pháp và kế hoạch thực nghiệm

### Method ứng viên: EIR (Evidence-First Independent Reperformance)

Chưa freeze.

1. **Tái thực hiện độc lập.**
   - Backbone làm lại workpaper từ **template trống** (bản che chính thức của FAB) cùng bộ tài liệu nguồn, bằng tool. Kết quả là W_fresh.
   - Với 10 model đã có trajectory completion công bố, bước này dùng lại trajectory (replay): chi phí agent $0, lượt được chọn theo luật đăng ký trước.
2. **Discrepancy có cấu trúc.**
   - Căn hàng W0 với W_fresh theo row key / cell, có ngưỡng sai số.
   - Kết quả là tập Δ.
   - Nơi hai bản khớp: giữ W0 (preservation mặc định).
3. **Adjudication có căn cứ, ẩn nguồn.**
   - Với mỗi δ ∈ Δ, agent thấy hai phiên bản gắn nhãn ngẫu nhiên A/B, **không biết bản nào là W0**.
   - Agent phải mở bằng chứng và tính lại bằng tool rồi mới chọn A, chọn B, hoặc UNVERIFIABLE.
4. **Preservation gate.**
   - Chỉ sửa W0 khi bằng chứng ủng hộ bên kia với mức đủ.
   - Còn lại giữ W0.
5. **Escalation.**
   - δ là UNVERIFIABLE, hoặc bằng chứng mâu thuẫn, thì gắn cờ ESCALATE và không tự sửa.
6. **Output.** W1 + F (finding có trích dẫn) + a.

### Ablation

| Ablation | Nội dung | Cách làm |
|---|---|---|
| **M-unmasked** | Bước 1 thấy W0. Đây là test nhân quả cho anchoring. | Run mới |
| M − source-blind | Lộ nhãn W0 ở bước 3 | Run adjudication mới, rẻ |
| M − evidence | = B4 NAIVE-ADJ | — |
| M − preservation | Áp mọi thay đổi | Offline |
| M − escalation | Buộc quyết định | Offline |

### Kế hoạch

Chi tiết ở file 05.

| Bước | Nội dung | Gate |
|---|---|---|
| E1 | Noise judge + calibration với paper | STOP nếu lệch |
| E2 | Chẩn đoán có điều kiện theo năng lực + headroom, trên dữ liệu công bố (terra, sol, opus) | G2: build M hay rơi về floor |
| E3a | Pilot M vs B1/B2/B3/B4 trên 12 task TEST | G3 |
| E3b | M-unmasked | — |
| E4 | Đầy đủ trên 5 binder TEST + ablation + compute-matched | — |
| E4b | Transfer sang model mạnh, 10–15 task | — |
| E5 | RQ3, offline | — |
| E6 | Demo | — |

### Demo

**Chế độ ASK.** Trợ lý Agentic-RAG trên binder FAB, trả lời có trích dẫn.

**Chế độ VERIFY.** Nạp một workpaper. Màn hình hiển thị:
- review chuẩn so với EIR;
- giá trị tự tính, giá trị cũ, bằng chứng, verdict, hành động;
- diff trước/sau;
- "không làm hỏng mục nào đang đúng".

Sinh viên B làm phần này song song. Không dùng rubric trong pipeline, chỉ dùng trong tab đánh giá.

### Kết quả tối thiểu đảm bảo (floor) nếu EIR không qua gate

O1 + O2 + O5, cộng phân tích giải pháp theo từng loại lỗi. Khớp đúng mô tả "kết quả hướng tới là một khung đánh giá" trong hướng 4 của thầy.
