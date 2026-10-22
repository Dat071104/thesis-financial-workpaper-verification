Generated: 2026-10-08T02:40:47+07:00
Author: controller/advisor (gpt-6.1-sol, effort max)
Files produced: toàn bộ checksum, gồm self-hash của báo cáo, nằm trong PREP1/MANIFEST.sha256.
- LIT/collision_table.csv sha256=5abdbdc1fe4eaa2d14074faec51dec1f3212b15ee1632a80bb3e5208b4121828
- LIT/queries.csv sha256=a83c9c2229326dd587f08779dc150165ecbb409f42e7f3a9fca07318e80029aa
- VERIFY/VERIFY.md sha256=f96820ee01a48b66c516113132262ddee4d85992880f34cac4fa031d7788e531
- DATA/pairing.csv sha256=cf9390c26a331fa4d36cb8aef5a89f75a41ba8420b02f659fe84b4e5ab23fb6d
- DATA/binders.csv sha256=ca11c1476c5f92e11faeae148894ace7231db36f949e897c01fe82892cd0fa36
- DATA/criteria_counts.csv sha256=c0223fca9e97ddd513d7df6931930b6a8f2286f4b6052ebdb21a0cece9e6587a
- SPLIT/SPLIT_MANIFEST_DRAFT.json sha256=a0357c8c93aab8e19f40b990f984b7d02f977003e100da636e61318e76817f97
- PRICES/prices_snapshot.json sha256=99dbbf1d0b794306e274156e55312d8d81243e48896ad0e883e4431163a67a6b
- HARNESS/HARNESS_CAPS.md sha256=9df9e18429ba7afb576c31b7fdfdb23a278092555170ab4174b6bdfe7428e133
- COST/token_profile.csv sha256=0df4e34a5b35bb1a0b8138bf5b5b9406282b9de49fbc7155515a7c554db06880

# 00 — D4 PREP-1 report

**Verdict: PREP-1 PASS WITH ISSUES.** V: T1–T7 đã được thực hiện và kiểm tra độc lập; các lỗi đầu ra được trả lại đúng một lần mỗi task và đã sửa. Kết luận này xác nhận gói chuẩn bị, không mở E0/E1 và không xác nhận method hiệu quả.

V: Owner đã cho phép chạy toàn bộ PREP-1, commit repo, và bỏ riêng kiểm tra AGENTS neutral V2. Không có memory_summary được kế thừa trong context; không dùng memory tool. Cài đặt persistent-memory của app không được tools này hiển thị nên không có một xác nhận UI riêng. Không gọi inference/judge API, Docker, replay, grading hoặc benchmark agent; không đọc raw credentials/.env. Git transport dùng credential helper sẵn có để thực hiện yêu cầu repo; không hiển thị credentials.

## T1 — Collision

V: **KILL-LEVEL: NO — không tìm thấy trong phạm vi đã kiểm**, không phải chứng minh không tồn tại. 15 primary-source rows, 36 search queries: SAME-OBJECT 1, SAME-METHOD 4, PREMISE 3, BASELINE-SOURCE 7. Worker thực hiện 35 page retrievals và 40 find trên trang đã mở. Controller thực hiện thêm 20 page opens cho T1, tổng 55/80; các find trên trang đã mở được theo dõi riêng. Không vượt cap 50 queries; các PDF opens bổ sung cho T2 cũng không làm vượt 80 nếu tính chung một cách bảo thủ.

V: [FinancialAuditBench](https://arxiv.org/html/2609.32835), §3, §6.5, Appendix D.2, là collision cùng object rõ nhất: agent hoàn thành/review workpaper spreadsheet từ template và bằng chứng nhiều tài liệu. CoVe cung cấp factored verification; MT-Bench cung cấp independent reference trước grading; AuditFlow có evidence/tool adjudication; code-review filter có kiểm chứng bằng thực thi. Các primitive này đã có trước. Không nguồn đơn lẻ được kiểm chứng đồng thời có reconstruction, cell-discrepancy blocks, provenance-blinded forced A/B, citation-gated preservation, và correction/corruption evaluation trên artifact agent tài chính/spreadsheet.

V: CoVe chỉ ẩn baseline response ở bước trả lời câu hỏi factored; bước lập câu hỏi vẫn thấy draft, và bước revise lại dùng thông tin draft/verification. Đó không phải bảo đảm hoàn toàn không phụ thuộc draft. Code-review filter sửa verdict về conformance bằng tests; nó là analogue của deterministic gating, không phải workbook patch pipeline.

V: Controller đã mở lại toàn bộ 8 nguồn ban đầu được gắn SAME-OBJECT/SAME-METHOD, kiểm tra lại 5 rows ngẫu nhiên từ population cuối bằng seed 20261008 (T1_RANDOM_SAMPLE.json), và xác nhận sửa phân loại. Metric decomposition, financial-statement baseline và JSON patch baseline không được gọi là cùng mechanism chỉ vì có chung một bước chung chung. Chi tiết: LIT/COLLISION.md và source_receipts.md.

## T2 — FAB paper, W0 và judge

V-pdf: Primary [arXiv v1 PDF](https://arxiv.org/pdf/2609.32835v1), 22 trang; page numbers dưới đây là trang in, one-based. Exact short quotation anchors của từng claim nằm trong VERIFY/VERIFY.md, đã được controller đối chiếu trực tiếp với PDF.

| Claim | Verdict | Evidence / giới hạn |
|---|---|---|
| Completion strict / 8 attempts | MATCH | V-pdf: p.7, lines260–283: strict là all-applicable-rubric success của từng run; Table1 lấy mean qua tasks và 8 runs, khác pass^8. |
| Review attempts/model | MATCH | V-pdf: p.7 lines262–263, p.15 lines671–678: một run/model/task, 10 reviewers ×45 tasks. |
| FAB W0 rule | MATCH cho rule công bố; NOT FOUND cho exact sampling protocol | V-pdf: Appendix D.2 p.15 lines674–678 nói một workbook completion từ “randomly chosen model” trong main experiments làm W0 chung cho mọi reviewer của task. Model/effort/attempt cụ thể, seed, weights/exclusions và outcome conditioning không được ghi. |
| Before-review strict / partial | MATCH percentages | V-pdf: Table4 p.16 lines696–709: 28.89% /87.34%. Không coi 13/45 là một count được in trong paper; paper in phần trăm. Không chấm/recompute local outcomes. |
| 44 strict-eligible tasks / JE-risk W0 UNDETERMINED | NOT FOUND | NOT VERIFIED từ paper; không mở rubric statuses hoặc local scores để lấp khoảng trống. |
| Rubric scope | MATCH | V-pdf: p.4 lines146–155: rubric kiểm một sample tiêu chí; pass không bảo đảm toàn workbook đúng. |
| Judge model / effort | MATCH | V-pdf: p.19 lines816–818 và V: judge_request.py:12–13: gpt-5.6-luna /medium. |

V: Không thấy explicit W0 source model/effort/attempt/seed trong 135 task metadata files hoặc Parquet schema. Vì không có field được tìm thấy, không tạo w0_provenance.csv. Parquet chỉ kiểm schema: không có engine row-reader trong runtime được dùng; khả năng provenance nằm trong unstructured values vẫn NOT VERIFIED. Không mở LIT trong worker T2; VERIFY được hash trước khi gửi về controller. Không tìm metadata khác từ lịch sử benchmark ngoài inputs của prompt.

V: Exact eligible model sampling rules không được xác nhận; paper gọi nguồn là main completion experiments. Đây không phải bằng chứng rằng W0 là một unconditional random draw qua mọi effort/attempt. Thiếu provenance làm yếu reproduction/sampling claims; bản thân nó không làm mất giá trị một paired comparison dùng cùng các W0 release cố định.

V: Current judge có một call cho mỗi supplied uncached request, không vote aggregation. Temperature bị bỏ qua (SDK/provider default), 20-worker concurrency không phải 20 votes. JSON response được validate về IDs, Boolean, reason và evidence-cell membership. Bare gpt-* với api_base=None gọi OpenAI Responses; không có fallback khi thiếu OpenAI key. Ba exact template-string hashes được controller recompute bằng AST, không import grader hay in prompt text: xem T2_PROMPT_HASH_CHECK.json. Proposed k=3 và OpenRouter route trong plan chưa có trong stock invocation.

## T3 — Pairing và evaluator metadata

**HIDDEN-RUBRIC-DERIVED — evaluator metadata only.** V: 45/45 blank-template byte hashes bằng nhau; 45/45 rubric hashes bằng nhau sau khi bỏ riêng root task_id và canonicalize JSON (sorted keys, compact separators, UTF-8, ensure_ascii=False). Exceptions: **none**. Controller rehash 5 pairs ngẫu nhiên, tất cả PASS. Không đọc hoặc so workbook values.

V: Review blank template là review_tasks/<id>/tests/template.xlsx; completion template là tasks/<base>/environment/workspace/<artifact>. Review environment workbook là W0, không được đánh tráo thành blank template. build.py:51–54 xác định hai nguồn trên; binder inputs là bằng chứng (build.py:28–31).

V: binders.csv có binder ×workpaper_type ×setting; manufacturing có8 workpapers/binder, staffing có7. pairing.csv có explicit review_task_id và base_task, setting riêng với workpaper_type.

**HIDDEN-RUBRIC-DERIVED.** V: Review catalog có 533 criteria, 346 LLM-declared và 187 deterministic. criteria_counts.csv giữ cả hai catalogs (90 rows); mỗi setting có45 rows. 346 là upper bound số stock judge requests cho một pass của45 review workbooks, không phải số billable requests được đo. Extraction có thể bỏ request khi không có answer/đủ điều kiện. k=3, retry, repeat-calibration và fingerprint gating phải được budget riêng trong prereg. Không có grade/score/transition được tạo.

## T4 — Draft split

| Split | Binders | Review pairs |
|---|---|---:|
| DEV | manufacturing_v1_01 | 8 |
| PILOT | manufacturing_v1_03, staffing_v1_01 | 15 |
| FINAL | manufacturing_v1_02, staffing_v1_02, staffing_v1_03 | 22 |

V: Exact seed20261007 draw được lưu riêng trong SPLIT_DRAW.py, SHA256 006337b7421da4cd26be08b9e9bf94fc6d5c24bcbf3065371bfa13a15dacb766; worker Python3.12.14, controller independent rerun Python3.14.4 cho cùng binders và mọi task IDs. Manifest giữ completion/review IDs riêng; 90 task records là hai settings của45 pairs, không phải90 independent core units. Status giữ **DRAFT — requires Claude + Sol signatures**; không ký/freeze bằng PREP-1 verdict.

## T5 — Price/route snapshot

V: Public keyless [models endpoint](https://openrouter.ai/api/v1/models), snapshot lúc2026-10-08 theo Bangkok (UTC receipt trong JSON), 10/20 GET fetches; không auth header. Controller re-fetch Luna/Sonnet: complete price dictionaries khớp.

| Exact model | Input USD/M | Output USD/M | Cache-read USD/M | Context |
|---|---:|---:|---:|---:|
| openai/gpt-6-luna | 0.10 | 0.50 | 0.01 | 1050000 |
| openai/gpt-5.6-luna | 0.20 | 1.20 | 0.02 | 1050000 |
| openai/gpt-5.6-luna:batch | 0.10 | 0.60 | 0.01 | 1050000 |
| anthropic/claude-sonnet-5.5 | 2.00 | 10.00 | 0.20 | 1000000 |

V: Raw public endpoint listings preserve provider/tag, quantization, caching and reasoning_effort fields in provider_routes.csv. Request fee chưa được listed là NOT VERIFIED. Reasoning support quảng cáo không kiểm chứng medium đã hoạt động trong harness. Cache tariff không chứng minh hit rate. Exact :batch endpoint GET200; bundled script ban đầu strip suffix nên audit root đã fetch đúng variant riêng. Không đồng nhất :batch suffix với một asynchronous batch API.

V: Luna có tariff override từ272000 prompt tokens; provider entries có flex/standard/priority với giá khác nhau. Provider name riêng chưa freeze tier. Gpt-6-luna input/output đều thấp hơn controller exact ID gpt-6.1-sol ($2/$10), verified ở cùng public catalog trước delegation; đây là public provider pricing, không phải xác nhận phí subscription allocation của Codex.

## T6 — Harness answers a–h

V: Controller mở mọi cited source span (41 refs). File prefixes dưới đây là repo/src/financial_audit_bench/; full absolute paths và SHA256 trong HARNESS/references.json.

| Item | Static answer / runtime boundary | Source |
|---|---|---|
| a | Bare gpt-* và no api_base → direct Responses. Claude-* cũng qua LiteLLM, không direct Anthropic SDK branch. openrouter/openai/gpt-6-luna giữ nguyên và đi LiteLLM; chạy thực tế NOT VERIFIED. | llms.py:56–87 |
| b | medium đi CLI model_kwargs → agent → LiteLLM kwargs; direct Responses chuyển sang reasoning.effort. Public route quảng cáo reasoning_effort; actual acceptance NOT VERIFIED. | cli.py:58,104–111; agent.py:114–116; llms.py:90–122,187–188 |
| c | model_kwargs là injection seam cho provider.order/allow_fallbacks; stock CLI không có flags này. LiteLLM forwarding/enforcement NOT VERIFIED. | cli.py:104–111; llms.py:113–122 |
| d | explicit ephemeral cache_control chỉ cho claude-/anthropic/ prefix; OpenRouter Luna không có cache_control này. Automatic provider caching/hit rate chưa đo. | llms.py:105–107 |
| e | max_model_calls default200. Không thấy default max_tokens128000 trong current CLI/agent; usage/cost/latency được lưu mỗi step. Một unpriced call làm aggregate cost unknown. | defaults.py:2; agent.py:97–131 |
| f | Sample image COPY workspace →/workspace, compose không khai mount tests/gold/logs. Harbor-injected mounts và /logs/agent visibility chưa biết; không kết luận sạch từ Dockerfile alone. | build.py:45–54; sample Dockerfile:12–14; agent.py:95–108 |
| g | Judge helpers nhận explicit model. openrouter/openai/gpt-5.6-luna:batch tránh bare-gpt Responses và đi LiteLLM; second Sonnet có thể build từ cùng request/messages. Stock CLI không expose judge override/vote control; described change only, không code edit/call. | judge.py:37–116; judge_request.py:210–216,325–355; llms.py:64–74 |
| h | Custom task dùng instruction.md và environment/workspace/<workbook>, artifact /workspace/<output>; --tasks-dir/--task/--binder/--review chọn dataset/task; builder copy task tree và binder evidence. Exact Harbor runtime resolution chưa được chạy. | sample instruction.md:1–3; cli.py:52–119; build.py:16–54 |

## T7 — Token profile và Luna inference

V: 450 review runs +5400 completion runs =5850 projected runs, 25 workload/model/setting groups. Chỉ usage/cost metadata đi vào output; trajectory messages, grader outcomes và workbook contents không được đưa vào agent context. Có360 completion runs không có giá, được giữ unknown, không điền0. P90 dùng linear interpolation. Controller recompute5 medians/model cho Terra/Sol từ CSV gốc:10/10 khớp.

**INFERENCE:** Re-price observed Terra/Sol/Opus profiles ở Luna base tariff, không dự đoán Luna sẽ dùng cùng tokens/calls:

| Profile | Review median USD/run | Completion median USD/run |
|---|---:|---:|
| gpt-5.6-terra | 0.014944 | 0.016962 |
| gpt-5.6-sol | 0.019593 | 0.021061 |
| claude-opus-5-5 | 0.076871 | 0.087122 |

INFERENCE: Median scenario range khoảng$0.015–$0.087/run; selected individual-run base span$0.009626–$0.248333. Đây không phải confidence interval hoặc budget cap. Completion được repriced per-call cả long-context tier; review source chỉ có aggregates nên base scenario không xác nhận actual tariff. 19 review/160 completion profiles có max prompt≥272000. E0 phải đo provider/tier, tokens, cache, calls, fee và cost thật. Xem COST/luna_estimate.md.

## Blockers / handoff boundary

V/NOT VERIFIED: G1 eligible44/JE-risk status chưa có nguồn xác nhận; actual provider/tier/effort/pinning chưa chạy; Harbor mounts chưa được kiểm; judge route/k=3/second-model invocation chưa được freeze/implement; split và spend tranches chưa ký. W0 sampling provenance là limitation quan trọng cần truy nguồn hoặc ghi giới hạn, không được tự điền.

V: Chi tiết và concrete fixes trong 01_SOL_REVIEW.md. Không sửa method, baselines, gates, thresholds, frozen plan files hoặc FAB code. Repo initial LICENSE/history được giữ từ origin/main theo quyền commit của owner. _handoff ZIP được git-ignore; chỉ text outputs ≤5MB được commit. PREP-1 dừng ở đây; owner chuyển ZIP cho Claude để viết PREREG v2.
