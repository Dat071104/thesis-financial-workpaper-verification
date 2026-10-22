# PIPELINE D4: quy trình ổn định cho thesis hướng #4

**Hiệu lực:** từ 2026-10-07, theo chỉ đạo của owner. Chỉ owner được sửa file này, hoặc Claude sửa khi owner yêu cầu rõ.
**Phạm vi:** mọi việc thuộc thesis "Evidence-grounded verification and risk-controlled repair of LLM-generated financial work products" (FAB).
**Trạng thái hiện tại:** xem `STATE.md` (trước 10/22 là `01_STATE_D4.md`), file này cập nhật sau mỗi bước.

---

## 1. Vai trò

| Vai trò | Ai | Làm | Không làm |
|---|---|---|---|
| **Owner** | Hai sinh viên | Quyết: tiền, key, gửi thầy, ký gate cuối. Chuyển file giữa các bên. | — |
| **Plan owner** | Claude | Viết kế hoạch, PREREG, registry, prompt executor, lời nhắn. Ra phán quyết gate dựa trên báo cáo. Cập nhật `STATE.md`. | Không tự chạy thực nghiệm, API hay Docker, trừ khi owner bảo rõ trong phiên đó |
| **Reviewer** | Sol (GPT) | Bắt lỗi, phản biện, đề xuất cải thiện trên bản của Claude, **một vòng mỗi artifact**, theo format ở §5 | Không viết lại kế hoạch từ đầu. Không phải người viết chính của artifact nào. |
| **Executor** | Luna (`gpt-6-luna`, effort max; subagent cũng vậy) | Chạy đúng prompt, ghi receipt/hash, dừng ở gate | Không đề xuất hay chọn method. Không sửa file đã freeze. |
| **Người chấm** | 2 sinh viên + 1 chuyên gia (tập con) | Human validation theo codebook, chấm mù | — |

Mâu thuẫn giữa Claude và Sol:
- Claude ghi rõ chấp nhận hay bác từng điểm, kèm lý do.
- Điểm nào còn bất đồng sau một vòng thì **owner quyết**.

---

## 2. Vòng làm việc chuẩn (mỗi pha)

```
Claude: kế hoạch / PREREG nháp + prompt Luna + lời nhắn cho Sol
   → [owner chuyển] → Sol review (format §5, một vòng)
   → Claude sửa, ghi bảng chấp nhận/bác → hai bên ký → FREEZE (sha256)
   → owner: duyệt tiền tầng đó + đặt key (biến môi trường, không dán key)
   → Luna chạy → báo cáo + zip + hash → DỪNG ở gate
   → Claude ra phán quyết gate (Sol bắt lỗi nếu cần) → cập nhật 01_STATE_D4.md → pha sau
```

---

## 3. Chuỗi pha và gate (chi tiết trong kế hoạch v2)

PREP-1 → E0 → E1 [G1] → E2 [G2] → DEV → freeze v2-C → E3 [G3] → mở niêm phong FINAL → E4 → E4b → E5 → E6 (demo) → viết.

**Nhánh thất bại đã định sẵn:**
- **F-DET:** judge không dùng được.
- **F-PRES:** không có headroom sửa lỗi nhưng có corruption đáng kể. Cần mini-prereg.
- **F-FLOOR:** characterization + khung đánh giá.

Không được sinh nhánh mới sau khi đã xem kết quả.

---

## 4. Luật bất biến

1. **Firewall.** Rubric, gold và mọi thứ dẫn xuất từ rubric (A2 map) không bao giờ vào M, baseline hay demo.
2. **Freeze.** Mọi gate, ngưỡng, prompt, seed và split được freeze bằng sha256 **trước** khi có dữ liệu liên quan. Sửa sau freeze phải có amendment. Không bao giờ sửa trên FINAL.
3. **Niêm phong FINAL.**
   - Kết quả từng task của FINAL nằm trong `SEALED_FINAL/` cho tới v2-C.
   - Phiên build M chỉ xem số tổng hợp của PILOT.
4. **Tiền:**
   - một `COST_LEDGER.csv`;
   - trần mỗi pha = ước tính × 1.25; dừng ở 80% để báo;
   - mỗi tầng một key có hạn mức;
   - cắt W0 thêm trước, không cắt điều kiện bắt buộc;
   - ước tính lại sau DEV.
5. **An toàn:**
   - không đọc hay in `.env`;
   - replay chỉ trong container;
   - không restart Docker daemon;
   - sandbox của run mới không được lộ rubric/gold/trajectory.
6. **Trung thực:**
   - nhãn VERIFIED / REPORTED / INFERENCE;
   - lỗi provider không phải output;
   - kết quả âm hoặc INCONCLUSIVE vẫn được báo cáo, không "cứu" method.
7. **Tên gọi:** "Sol" là reviewer; model là "gpt-5.6-sol" hoặc "gpt-6.1-sol".

---

## 5. Format review của Sol (bắt buộc, để vòng review ngắn)

Mỗi điểm một dòng:

`[ID] | BLOCKER / MAJOR / MINOR | file:mục | vấn đề | đề xuất sửa cụ thể | nếu không sửa thì hậu quả là gì`

- Cuối bản review: **APPROVE / APPROVE WITH CHANGES / REJECT**.
- Không gửi kèm bản kế hoạch viết lại.

---

## 6. Quy ước thư mục

Từ 2026-10-22 mọi thứ của D4 nằm trong một repo: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\` (GitHub private `Dat071104/thesis-financial-workpaper-verification`). Bản đồ đường dẫn cũ → mới: `PATH_MAP.md`.

| Thư mục (trong repo) | Nội dung | Ai viết |
|---|---|---|
| `PIPELINE.md`, `STATE.md`, `HANDOFF.md` | Quy trình, trạng thái, điểm vào phiên sau | Claude |
| `docs\plan\` | Plan, registry, ngân sách, PREREG (freeze kèm `.sha256` cạnh file) | Claude; Sol ký |
| `docs\rulings\`, `docs\prompts\`, `docs\handoffs\` | Phán quyết, prompt cho Sol/Luna, handoff cũ | Claude |
| `docs\reviews\` | Review của Sol | Sol |
| `deliverables\{advisor,partner,expert,slides}\` | Bản gửi thầy / partner / chuyên gia, slide | Claude + nhóm |
| `evidence\` | Output đã nhận của PREP-1, PREP-1b, red team | Luna/agent (read-only sau khi nhận) |
| `runs\FAB_D4_<PHA>_<ngày>\` | Output của Luna cho từng pha (git-ignore; chỉ package/zip được nhận vào `evidence\`) | Luna (mỗi thư mục con một người viết) |
| `_handoff\` | Zip gửi Sol/thầy (git-ignore) | Claude |

Các thư mục cũ `runs\FAB_GATE_M1_*`, `runs\FAB_P0_*`, `runs\FAB_D4_E0_*` và mọi thứ trong `history\` là READ-ONLY, chỉ để tra bằng chứng. Đường dẫn cũ `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05` v.v. vẫn chạy qua junction.
