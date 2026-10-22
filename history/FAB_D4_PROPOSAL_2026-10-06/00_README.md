# FAB D4: proposal + baseline package (2026-10-06)

**Người viết:** Claude (co-advisor). Đây là sản phẩm tư vấn: không gọi API, không dùng Docker, không chạy thực nghiệm.

**Người đọc:**
- Sol (co-advisor): file 01, 02, 04, 05;
- owner: tất cả;
- thầy: chỉ file 03;
- Luna: chỉ file 06, khi owner quyết gửi.

**Trạng thái:** DRAFT, chờ Sol phản biện một vòng. Không file nào ở đây là frozen. PREREG v0/v1 và các file P0 vẫn còn nguyên.

## Thứ tự đọc

| # | File | Nội dung |
|---|---|---|
| 01 | `01_PHAN_TICH_PHAN_HOI_SOL.md` | Đồng ý / khác Sol; 8 phát hiện mới (F1–F8); câu hỏi cho Sol |
| 02 | `02_PROPOSAL_6_MUC_v1.md` | Proposal 6 mục đầy đủ, bản gộp Claude + Sol |
| 03 | `03_MOT_TRANG_GUI_THAY.md` | Bản ngắn gửi thầy, không có thuật ngữ nội bộ |
| 04 | `04_BASELINE_METRIC_REGISTRY.md` | Điều kiện, baseline, ablation, chỉ số, contrast, firewall |
| 05 | `05_KE_HOACH_THUC_NGHIEM_GATE_NGAN_SACH.md` | E1→E6, gate G1–G3, ngân sách theo tầng, xử lý 23 defect, lịch, rủi ro |
| 06 | `06_PROMPT_LUNA_PREP0_DRAFT.md` | Việc $0 cho Luna: collision audit, kiểm số paper, roster |

## Ba điều thay đổi so với vòng trước

1. **Phase 1 của EIR đã có sẵn dữ liệu.**
   - Template completion của FAB chính là "workpaper bị che" mà Sol đề xuất.
   - 8 lượt completion công bố cho mỗi reviewer chính là bản "làm lại từ đầu".
   - Hệ quả: một baseline mạnh mới (FRESH) với chi phí agent $0, và M rẻ hơn nhiều.
2. **Theo bảng của paper (đang kiểm lại), 4 model mạnh nhất review W0 ra kết quả ≤ chính nó tự làm.** Đây là động cơ tương quan mạnh cho giả thuyết anchoring. E2 kiểm nó ở mức tiêu chí với giá ≈ $5–16, **trước khi** build M.
3. **Ngân sách đầy đủ ≈ $95–165** (INFERENCE), không phải $35–60 như tôi viết trước đó.
   - $10–20 hiện có đủ Tầng 0 (E1 + E2).
   - Tầng 0 là bước quyết định, và floor thesis đã hoàn chỉnh chỉ với Tầng 0.

## Ai cần quyết gì

| # | Ai | Quyết định | Khi nào |
|---|---|---|---|
| 1 | Sol | Trả lời 5 câu ở file 01 §F; duyệt hoặc sửa ngưỡng G1–G3 ở file 05 | Trước khi freeze PREREG v2 |
| 2 | Owner | **D1:** tạo route key OpenRouter cho phiên Luna (biến môi trường do owner tự set, không dán key vào prompt/chat). Nâng limit key ≥ $20. Nạp tiền. | Trước E1 |
| 3 | Owner | Duyệt chi **Tầng 0 ($7–19)**. Biết trước tổng ≈ $95–165 nếu đi hết. | Trước E1 |
| 4 | Owner | Gửi thầy file 03 sau khi Sol OK. Điền tên và ngày. | Càng sớm càng tốt |
| 5 | Owner | Gửi Luna file 06 (PREP-0, $0): ngay, hoặc sau khi Sol trả lời | Tuỳ owner |
| 6 | Owner | Ghi một dòng quyết định cho checkpoint governance 10/10: "#4 là PRIMARY; P1/FinchGuard xử lý thế nào" | Trước 10/10 |
| 7 | Claude + Sol | Viết PREREG v2-A (luật E1), rồi v2-B (E2–E3), kèm prompt Luna cho E1 + E2 | Sau mục 1 |

## Gửi Sol thế nào

- Đính kèm `FAB_D4_PROPOSAL_2026-10-06.zip`: đủ 7 file, kèm `MANIFEST.sha256`.
- Sol đã có zip closeout P0 và file position trước của Claude, nên không cần gửi lại.

## Nhắc quan trọng

1. **Không đụng Docker trước 10/07 23:59.** Đó là giờ P1 dừng. E2 cần Docker cho replay.
2. **Thầy chưa thấy reframing.** Thầy từng bác FinchAudit vì "không có bài toán CS rõ". File 03 là bước rẻ nhất và giá trị nhất, nên làm trước khi chi tiền ở Tầng 1.
3. **Firewall.** Map tiêu chí→bằng chứng của A2 được dẫn xuất từ rubric ẩn. Không bao giờ đưa vào M, baseline hay demo pipeline; chỉ dùng để phân tích.
4. **File frozen giữ nguyên.** PREREG v0/v1 (hash `5c5bc644…`, `82add1ee…`), checkpoint, các prompt P0. PREREG v2 là file mới.
5. **D2 còn treo.** Danh sách 23 run bị flag phải được chốt (receipt AM-4) trước bất kỳ lần chấm POST nào ở E2.
6. **Human validation cần thời gian của 2 sinh viên:** ≈ 60 mục sau E2, ≈ 100 mục sau E4. Nên xếp lịch ngay.
7. **Sinh viên B có thể dựng skeleton demo (ASK mode) ngay.** Rủi ro lãng phí thấp. Không dùng rubric/gold trong pipeline.
8. **Không có "cứu" sau khi xem kết quả.** Prompt và luật của M freeze trước E3a. Mọi tinh chỉnh chỉ làm trên binder DEV.
9. **Số liệu cần kiểm trước khi dùng ra ngoài:**
   - các số của bảng F1 (trừ Opus), do một lần fetch có model tóm tắt;
   - các precedent CoVe-factored / MT-Bench reference-guided / self-preference, do tôi nhớ.

   PREP-0 (file 06) sẽ kiểm. File 03 gửi thầy cố ý không dùng các số này.
