# Bản lưu review góp ý GPT web — must-have, scope và sửa lỗi

**Nguồn:** review của Sol trên attachment GPT web trong cuộc trao đổi hiện tại. Đây là bản tổng hợp đầy đủ các sửa và bổ sung đã nêu; nguyên văn GPT web nằm ở `04_GPT_WEB_ORIGINAL.txt`. Dùng `01` làm brief thống nhất, không lấy nguyên văn GPT web làm protocol.

## 1. Phán quyết

Bản GPT web đúng về định hướng khoa học nhưng trộn yêu cầu để kết quả đáng tin, điều kiện để claim rộng và mục tiêu để thesis nổi bật. Không dùng nguyên văn làm must-have, không mở lại bộ baseline.

“Ceiling 9–10/10” chỉ là nhận định tham vọng; chưa có rubric trường, scientific result hoặc xác nhận thầy để dự báo điểm. Không dùng điểm này quyết ngân sách hoặc buộc mọi mở rộng thành lõi.

## 2. Lỗi cần sửa ngay: FFP và headroom

GPT web viết H_CR=FFP-CR_B1 nhưng gọi FFP là fresh-success among review misses. Đây là sai định nghĩa/mẫu số.

- FFP=P(zF=1 | z0=0).
- CR_B1=P(zR=1 | z0=0).
- FSRM_cond=P(zF=1 | z0=0,zR=0).
- H_CR=FFP-CR_B1 trên cùng error cohort eligible.

H_CR bằng fresh-only successes trừ review-only successes, chia số W0 errors eligible. FSRM cho biết fresh có bổ sung cho review misses; H_CR cho lợi thế correction tổng thể. Hai đại lượng không thay nhau. Không sửa có thể làm G2 quyết sai.

## 3. Phần giữ và nguồn đã kiểm

Formulation V(W0,D,P)->(F,W1,a), separate correction/corruption, strong baselines, FINAL sealing, human validation và negative-result policy đều đúng hướng.

- [CoVe](https://aclanthology.org/2024.findings-acl.212/) đã có independent verification khỏi draft. Không claim nguyên lý độc lập là mới.
- [Correction/Corruption](https://arxiv.org/html/2604.18245v3) hỗ trợ đo hai rate chuyển trạng thái. Metric được kế thừa; contribution nằm ở setting, operationalization và finding.
- [PCAOB .19/.20](https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105) phân biệt mathematical checking với independent procedure execution. Nền domain, không chứng nhận EIR compliance.
- [Anchoring paper](https://arxiv.org/abs/2608.25869) nghiên cứu prior-score metadata ảnh hưởng judge; không là bằng chứng nhân quả review FAB.

## 4. Những diễn giải cần hạ mức

1. Masked/unmasked và stronger-model transfer không là core must-have. Chúng cần khi claim causal/generalization. Lõi luna vẫn tạo được kết quả khoa học có phạm vi hợp lệ.
2. Ablation bỏ từng block chưa chứng minh interaction thống kê. Không mở factorial suite chỉ để dùng chữ interaction.
3. Escalation có thể không đổi W1/CR/KR nhưng đổi coverage/risk hoặc quyết định chuyển người. Đánh giá theo chức năng. Offline ablation giới hạn trên log cố định.
4. B5 bắt kịp M -> chưa có lợi thế vượt đối chứng budget, chưa chứng minh compute là nguyên nhân duy nhất.
5. Đề xuất M trước thí nghiệm là bình thường. Cấm post-FINAL tuning rồi gọi là preregistered hypothesis; không cấm hypothesis-led design.
6. Không ép empirical finding trên frontier reviewers thành core khi main experiment là luna. Wider characterization và transfer là mở rộng.
7. Không thêm một run B4 riêng: B4E forced-choice dựng NAIVE-MERGE offline giữ đối thủ glue.

## 5. Core must-have

| Mục | Bằng chứng cuối cần có |
|---|---|
| Problem/scope | Formal input/output, visible information, budget, claim trên backbone/setting được kiểm |
| Executable M | Alignment/Δ/evidence/repair/preservation/escalation rules đủ tái hiện |
| Evaluator | Disagreement/coverage/calibration, blind human validation, core X5 minimal |
| Baselines | B0/B1-NEW/FRESH/B2/B4E+NAIVE/B5/B3 numeric |
| Clean split | DEV/PILOT/FINAL binder; freeze trước mở; no PILOT headline confirmatory |
| Measurement/stats | CR/KR counts/denominators/CI, transitions, full cost, pairing/clustering |
| Traceable repairs | Location/before-after/source/decision, cả right/wrong/no-op |
| Honest conclusions | POSITIVE/NEGATIVE/INCONCLUSIVE/BLOCKED theo rule, no rescue |
| Demo | Actual observed cases, evidence->decision->diff, limitation/failure/escalate |

Đây là validity requirements, chưa bảo đảm điểm hoặc điều kiện tốt nghiệp của trường.

## 6. Bốn ranh giới bổ sung

**Không có observed corruption chưa chứng minh no increase.** Pilot safety counts để quyết đầu tư; final no-increase claim cần paired difference và CI/margin đã đăng ký. Insufficient evidence -> chưa xác định.

**Task clustering chưa xử lý toàn bộ binder dependence.** FINAL ba binder cần per-binder results/sensitivity. Nhiều criteria không tạo nhiều independent engagements.

**Rubric PASS không bảo đảm whole-workbook correctness.** [FAB](https://arxiv.org/html/2609.32835v1) nói rõ rubric chỉ lấy một tập checks. Demo không nói giữ nguyên mọi correct content hoặc không còn lỗi ngoài rubric.

**Không dùng escalation/missingness làm đẹp score.** CR/KR trên whole eligible cohort; risk–coverage riêng. UNSCORED và infra errors cần counts/coverage/rules. Mẫu chỉ predicted transitions không tự cho detection recall.

## 7. Đích đến viết lại

Thesis nghiên cứu sửa workpaper tài chính do LLM sinh bằng independent reconstruction, evidence-grounded adjudication và selective repair. Trên luna/FAB/tasks đăng ký trước, đo CR/KR riêng và so với strong review/prompt/fresh/naive/budget/deterministic baselines. FINAL không dùng phát triển, evaluator được kiểm và human validation hỗ trợ. Kết quả có thể có lợi ích, không có lợi ích đủ rõ hoặc chưa đủ dữ liệu. Causal exposure/anchoring và cross-model transfer chỉ claim khi mở rộng tương ứng được thực hiện hợp lệ.

Giữ backbone và baseline đã chốt. GPT web là quality/claim map, không là lệnh mở một experimental campaign lớn hơn. Sửa FFP là bắt buộc; các bổ sung chủ yếu làm rõ measurement và conclusion boundaries.
