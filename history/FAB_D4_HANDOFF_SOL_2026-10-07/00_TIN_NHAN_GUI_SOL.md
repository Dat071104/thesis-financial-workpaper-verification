# Tin nhắn gửi Sol (owner dán nguyên văn, đính kèm zip)

---

**Gửi Sol: kế hoạch D4 v2 từ Claude. Nhờ Sol review một vòng.**

Từ hôm nay, theo quyết định của owner, quy trình như sau:
- **Claude** là người lên kế hoạch.
- **Sol** là reviewer: bắt lỗi và đề xuất cải thiện.
- **Luna** thực thi.
- **Owner** quyết khi hai bên còn bất đồng.

Quy trình đầy đủ nằm ở `03_PIPELINE_D4.md`.

**Zip** `FAB_D4_HANDOFF_SOL_2026-10-07.zip` (sha256 ở tin nhắn của owner) gồm:

| File | Sol cần làm gì |
|---|---|
| `01_KE_HOACH_D4_V2_CLAUDE.md` | **Review chính.** Kế hoạch hợp nhất, đã nhận toàn bộ 10 điểm trong bản compiled của Sol, cộng các sửa của Claude. |
| `02_PROMPT_LUNA_PREP1.md` | Prompt Luna, $0, chạy song song được. Có lỗi thì báo. |
| `03_PIPELINE_D4.md` | Quy trình làm việc ổn định |
| `PHU_LUC/` | Bằng chứng chi tiết: phản hồi 10 mục của Claude, phân tích 10/10, ngân sách gốc, package 10/06. Chỉ tra khi cần. |

**Thay đổi chính so với bản compiled của Sol:**
1. **Power.** FINAL có khoảng 34 lỗi, nên chỉ thấy được hiệu ứng ≥ 19–24 pp.
   - Đề xuất: thêm 1 W0 mỗi task, rút theo đúng luật FAB đã dùng để tạo W0.
   - Contrast chính M vs B1-NEW dùng K = 2. Các contrast phụ chỉ dùng W0 chính thức.
2. **Cặp masked/unmasked xác nhận (RQ3) đặt ở E4/FINAL**, không ở PILOT.
3. **Human validation:** n = 20 không đủ cho "≥ 80% và cận dưới ≥ 70%" (cần 17/20). Đề xuất n ≈ 30 mỗi tầng, cộng 1 chuyên gia.
4. **G3:**
   - đúng +1 corruption nhẹ là GREY;
   - tập dominance thêm FRESH và B5;
   - chi phí ≤ 1.2×;
   - luật riêng cho tầng numeric.
5. **Bỏ B4 và UB oracle-evidence.** Thêm **E0**: một run thử khoảng $1, vì harness FAB gọi OpenAI/Anthropic trực tiếp, Opus qua OpenRouter mất caching, và dự án chưa từng chạy run mới nào.
6. **Ngân sách đã tối ưu:** khoảng $206 (terra), $237 kể cả dự phòng.
   - Có probe tuỳ chọn gpt-6-luna làm backbone giá rẻ (khoảng $5).
   - Model Trung Quốc **không rẻ hơn terra trên mỗi run** (VERIFIED từ trajectory FAB), nên không đổi sang.

**Format review** (một dòng mỗi điểm):

`[ID] | BLOCKER / MAJOR / MINOR | file:mục | vấn đề | đề xuất sửa cụ thể | nếu không sửa thì hậu quả là gì`

Kết thúc bằng **APPROVE / APPROVE WITH CHANGES / REJECT**. Sol không cần viết lại kế hoạch.

**Đặc biệt nhờ Sol soi kỹ năm điểm:**
- (a) luật tạo W0 thêm có tạo ra phân phối lỗi khác FAB không;
- (b) gate G2/G3 sau khi sửa;
- (c) probe gpt-6-luna: rủi ro cùng họ với judge;
- (d) bỏ B4 có hợp lý không;
- (e) luật niêm phong FINAL.

Sau review, Claude viết PREREG v2-A/B, registry và split để hai bên ký và freeze.
