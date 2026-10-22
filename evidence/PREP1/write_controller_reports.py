"""Integrate accepted PREP-1 evidence and controller decisions, never run a benchmark."""
import csv,hashlib,json
from datetime import datetime,timezone,timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'PREP1'
stamp=datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
pairing=readcsv(OUT/'DATA'/'pairing.csv')
criteria=[r for r in readcsv(OUT/'DATA'/'criteria_counts.csv') if r['setting']=='review']
lit=readcsv(OUT/'LIT'/'collision_table.csv')
levels={k:sum(x['level']==k for x in lit) for k in ['SAME-OBJECT','SAME-METHOD','PREMISE','BASELINE-SOURCE']}
split=json.loads((OUT/'SPLIT'/'SPLIT_MANIFEST_DRAFT.json').read_text(encoding='utf-8'))
assert len(pairing)==45 and all(r['template_equal']=='true' and r['rubric_equal_mod_task_id']=='true' for r in pairing)
assert json.loads((OUT/'INDEPENDENT_OFFLINE_CHECKS.json').read_text(encoding='utf-8'))['T4']['status']=='PASS'
assert json.loads((OUT/'T7_INDEPENDENT_CHECKS.json').read_text(encoding='utf-8'))['status']=='PASS'
receipts=['LIT/collision_table.csv','LIT/queries.csv','VERIFY/VERIFY.md','DATA/pairing.csv','DATA/binders.csv','DATA/criteria_counts.csv','SPLIT/SPLIT_MANIFEST_DRAFT.json','PRICES/prices_snapshot.json','HARNESS/HARNESS_CAPS.md','COST/token_profile.csv']
header=f'Generated: {stamp}\nAuthor: controller/advisor (gpt-6.1-sol, effort max)\nFiles produced: toàn bộ checksum, gồm self-hash của báo cáo, nằm trong PREP1/MANIFEST.sha256.\n'
for rel in receipts:header+=f'- {rel} sha256={sha(OUT/rel)}\n'

report=header+f'''
# 00 — D4 PREP-1 report

**Verdict: PREP-1 PASS WITH ISSUES.** V: T1–T7 đã được thực hiện và kiểm tra độc lập; các lỗi đầu ra được trả lại đúng một lần mỗi task và đã sửa. Kết luận này xác nhận gói chuẩn bị, không mở E0/E1 và không xác nhận method hiệu quả.

V: Owner đã cho phép chạy toàn bộ PREP-1, commit repo, và bỏ riêng kiểm tra AGENTS neutral V2. Không có memory_summary được kế thừa trong context; không dùng memory tool. Cài đặt persistent-memory của app không được tools này hiển thị nên không có một xác nhận UI riêng. Không gọi inference/judge API, Docker, replay, grading hoặc benchmark agent; không đọc raw credentials/.env. Git transport dùng credential helper sẵn có để thực hiện yêu cầu repo; không hiển thị credentials.

## T1 — Collision

V: **KILL-LEVEL: NO — không tìm thấy trong phạm vi đã kiểm**, không phải chứng minh không tồn tại. {len(lit)} primary-source rows, 36 search queries: SAME-OBJECT {levels['SAME-OBJECT']}, SAME-METHOD {levels['SAME-METHOD']}, PREMISE {levels['PREMISE']}, BASELINE-SOURCE {levels['BASELINE-SOURCE']}. Worker thực hiện 35 page retrievals và 40 find trên trang đã mở. Controller thực hiện thêm 20 page opens cho T1, tổng 55/80; các find trên trang đã mở được theo dõi riêng. Không vượt cap 50 queries; các PDF opens bổ sung cho T2 cũng không làm vượt 80 nếu tính chung một cách bảo thủ.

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

**HIDDEN-RUBRIC-DERIVED.** V: Review catalog có {sum(int(r['criterion_count']) for r in criteria)} criteria, {sum(int(r['llm_count']) for r in criteria)} LLM-declared và {sum(int(r['deterministic_count']) for r in criteria)} deterministic. criteria_counts.csv giữ cả hai catalogs (90 rows); mỗi setting có45 rows. {sum(int(r['llm_count']) for r in criteria)} là upper bound số stock judge requests cho một pass của45 review workbooks, không phải số billable requests được đo. Extraction có thể bỏ request khi không có answer/đủ điều kiện. k=3, retry, repeat-calibration và fingerprint gating phải được budget riêng trong prereg. Không có grade/score/transition được tạo.

## T4 — Draft split

| Split | Binders | Review pairs |
|---|---|---:|
| DEV | manufacturing_v1_01 | 8 |
| PILOT | manufacturing_v1_03, staffing_v1_01 | 15 |
| FINAL | manufacturing_v1_02, staffing_v1_02, staffing_v1_03 | 22 |

V: Exact seed20261007 draw được lưu riêng trong SPLIT_DRAW.py, SHA256 {split['split_draw_code_sha256']}; worker Python3.12.14, controller independent rerun Python3.14.4 cho cùng binders và mọi task IDs. Manifest giữ completion/review IDs riêng; 90 task records là hai settings của45 pairs, không phải90 independent core units. Status giữ **DRAFT — requires Claude + Sol signatures**; không ký/freeze bằng PREP-1 verdict.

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
'''
(OUT/'00_PREP1_REPORT.md').write_text(report,encoding='utf-8')

review=header+'''
# 01 — Sol review for Claude and owner

V: Findings dưới đây là source/implementation gaps và đầu vào prereg; không phải một redesign hoặc amendment đã được áp dụng. Frozen plan và FAB code giữ nguyên.

| ID | Severity | File:section | Issue | Concrete fix | Consequence if not fixed |
|---|---|---|---|---|---|
| R01 | BLOCKER | 01_PLAN_LOI_D4.md:6.2 | NOT VERIFIED: denominator44 và JE-risk UNDETERMINED không được paper xác nhận; reference28.89% dùng45 review tasks | Trong prereg evaluator, ghi exact eligibility rule và reconciliation với paper; xác minh evaluator-only khi được mở, hoặc xin upstream clarification. Không tune ngưỡng bằng outcomes | G1 có thể so các population khác nhau; calibration verdict không diễn giải được |
| R02 | BLOCKER | HARNESS/HARNESS_CAPS.md:f | NOT VERIFIED: Harbor runtime mounts và agent-readable logs/tests/gold | Định nghĩa E0 mount/access audit riêng, kiểm exact injected paths và permission trước main agent calls | Hidden evaluator/own trajectory có thể rò vào benchmark agent |
| R03 | BLOCKER | HARNESS/HARNESS_CAPS.md:a–c; PRICES/PRICES_AUDIT.md | NOT VERIFIED: provider/order/fallback/effort medium thực sự được áp dụng; provider tier chưa freeze | Ghi exact model slug, provider/tag/tier, config serialization, allow_fallbacks policy; E0 xác minh returned route và effort | Điều kiện so sánh có thể lệch configuration và cost |
| R04 | BLOCKER | VERIFY/VERIFY.md:judge; 01_PLAN_LOI_D4.md:6.1 | V: stock judge dùng bare gpt direct Responses, single call/request; plan cần OpenRouter và k=3 | Freeze judge override/caller và vote/retry/fingerprint receipts trong v2-A; chuẩn bị implementation chỉ ở pha được mở | E1 có thể fail khi không có OpenAI key hoặc không đo đúng noise/consensus |
| R05 | MAJOR | VERIFY/VERIFY.md:W0 provenance | V: chỉ biết random completion model trong main experiments; không explicit source model/attempt/seed/conditioning | Xin mapping/protocol upstream hoặc register released W0 files as fixed artifacts cùng limitation; không gọi là unconditional all-attempt sampling | Reproduction/sampling và transfer claims bị quá mức |
| R06 | MAJOR | HARNESS/HARNESS_CAPS.md:e | V: current source không có default max_tokens128000 dù facts skill nói có | Owner/Claude xác định token limit cần freeze và ghi exact transmitted config ở E0; cập nhật facts trong pha được cho phép | Budget/reproducibility dựa vào một cap không thực sự được đặt |
| R07 | MAJOR | PRICES/PRICES_AUDIT.md; COST/luna_estimate.md | V: flex/standard/priority và long-context override khác giá; request fee missing không phải0 | Budget đúng provider tag/tier; E0 đo cache-write/tool/search/request fees và complete usage/cost | Cost-quality claim và spend cap có thể thiếu phí hoặc tariff |
| R08 | MAJOR | LIT/COLLISION.md:closest collision | V: FAB đã có same-object completion/review; primitive verification/gating và CR/KR cũng có prior art | Viết prior-work contrast trên mechanism/evaluation cụ thể; giữ bounded absence wording, không claim first financial-workpaper verification | Novelty claim quá rộng và dễ bị phản biện |
| R09 | MAJOR | PRICES/audit_public_snapshot.py; HARNESS/HARNESS_CAPS.md:g | V: original skill strips :batch endpoint; public variant có listing nhưng runtime batch semantics chưa test | Dùng exact suffix receipt; E0/E1 ghi actual request mechanism, legality/availability, parsing và billing trước khi chọn :batch | Batch cost/latency assumption không chứng minh được |
| R10 | BLOCKER | SPLIT/SPLIT_MANIFEST_DRAFT.json; 01_PLAN_LOI_D4.md:9 | V: split còn DRAFT; spend tranches là đề xuất chưa signed | Claude + Sol ký split/prereg; owner ký cap và E0/E1 allocation, duy trì80% stop rule của plan | PREP-1 PASS có thể bị hiểu nhầm là quyền chạy hoặc freeze |
| R11 | MINOR | .agents/skills/d4-fab-harness-facts/SKILL.md:routing | V: mô tả direct Anthropic khác current source dùng LiteLLM | Chủ skill cập nhật sau review; không sửa frozen skill trong PREP-1 | Các pha sau dùng sai route assumptions |
| R12 | MINOR | 01_PLAN_LOI_D4.md:11 | V: task numbering/roster instruction còn cách gọi cũ, khác current superseding PREP-1 prompt | Claude đồng bộ references khi viết prereg; current PREP-1 prompt là phase authority | Handoff dễ đọc nhầm task phạm vi |
| R13 | MAJOR | VERIFY/VERIFY.md:Parquet limitation | V: schema-only search không xác minh unstructured provenance values | Nếu upstream không có mapping, prereg nêu rõ limitation; bổ sung safe metadata projection ở pha được cho phép và có reader, không đọc rubric/outcome columns | Không được diễn giải schema absence thành proof không có bất kỳ provenance nào |

## Controller verification checks (§4)

| Check | First result | Retry / independent evidence | Final |
|---|---|---|---|
| T1 all SAME and seeded5 others | FAIL — broad SAME-METHOD classifications | Reopened all8 original same-level sources plus final random5;3 metric/edit/domain baseline rows reclassified. Code filter gating paragraph checked independently | PASS |
| T2 each quoted passage | FAIL — PDF page indexes/one anchor | Printed page pointers and exact short anchors corrected once; controller PDF checks and3 AST hashes agree | PASS |
| T3 rehash5 pairing rows / output schema | FAIL — setting was called workpaper type | Workpaper_type +setting +review_task_id fixed once; controller5 byte/rubric-canonical hashes all match | PASS |
| T4 rerun exact split | PASS draw; FAIL receipt verbatim claim | Exact standalone code receipt corrected once; same binders and every ID on Python3.14.4 vs worker3.12.14 | PASS |
| T5 two direct model price checks | PASS | Keyless independent Luna/Sonnet re-fetch unchanged; exact batch endpoint audit preserved | PASS |
| T6 every cited span | FAIL — batch/instruction/request detail missing | One correction pass; controller read original34+additional7 refs, exact route/instruction and request wording verified | PASS |
| T7 two model medians | PASS | Recompute from original review CSV: Terra/Sol ×5 metrics =10 matching medians | PASS |
| Rules / frozen inputs / output hygiene | PASS with owner-authorized exceptions | No inference/Docker/replay/grade/benchmark agent; no raw credentials/env; rubric only hashes/counts; source14-file manifest unchanged. Only Git metadata and upstream LICENSE materialization are outside phase outputs under explicit repo commit authority | PASS |

V: Receipt files: INDEPENDENT_OFFLINE_CHECKS.json, T7_INDEPENDENT_CHECKS.json, T2_PROMPT_HASH_CHECK.json, T1_RANDOM_SAMPLE.json, PRICES/independent_checks.json, SESSION_RECEIPTS.json. A checksum proves identity, not correctness; static checks do not substitute runtime tests. No task required a second failed verification, so none is marked UNVERIFIED. Missing source/runtime information is explicitly NOT VERIFIED/NOT FOUND rather than fabricated.

## PREREG v2-A (E0 + E1) readiness

V: Available now: exact release/pairing receipts,6-binder roster and8/15/22 draft split, current public prices/routes, source-confirmed judge templates/parsing, criterion/request upper bounds, numerical cost profiles, bounded collision audit.

Required decisions or evidence still lacking:

- V/NOT VERIFIED: signatures for split and v2-A; owner-approved T0 allocation/cap (plan proposes$25 for E0+E1+E2, not an executed authorization).
- NOT VERIFIED: exact E0 DEV task ID, model slug/provider tag/tier, provider pinning/fallback enforcement, transmitted medium effort, temperature/output-token policy and timeout/retry receipts.
- NOT VERIFIED: explicit allowed/denied runtime paths and logs access; evaluator separation/FINAL sealing/read log design before agent execution.
- NOT VERIFIED: reconciled strict eligibility denominator and JE-risk handling for G1, without reading hidden outcomes into method context.
- NOT VERIFIED: judge route/caller implementation, k=3 independent vote/retry/consensus receipt schema, fingerprint gating and pseudo-transition repeat semantics; exact :batch adoption requires its declared validity check.
- NOT VERIFIED: exact prompt/source/config hashes to freeze, parser/error policy and accounting ledger fields for all per-call usage, missing prices, tier/cache fees, and actual returned provider.
- V/NOT VERIFIED: names/availability of two blind human raters, sampling seed and concrete30-item annotation packet/codebook process; plan's agreement thresholds remain unchanged.
- NOT VERIFIED: W0 producer mapping/exact selection protocol, or an explicit scope limitation for using release-fixed W0. This is separate from the common-W0 paired design.

V: No method, baseline, gate, metric or threshold was modified. No E0 or later phase has started. Owner relays the handoff ZIP; Claude writes PREREG v2.

**PREP-1 PASS WITH ISSUES.**
'''
(OUT/'01_SOL_REVIEW.md').write_text(review,encoding='utf-8')
session=json.loads((OUT/'SESSION_RECEIPTS.json').read_text(encoding='utf-8'))
session.update(completed_preparation_at=stamp,wall_time_cap_hours=6,start_reference_utc='2026-10-07T19:11:17+00:00',public_T1_queries=36,public_T1_page_opens_worker=35,public_T1_page_opens_controller=20,public_T5_fetches=10,authorized_git_operations='init/fetch parent history; preserve initial LICENSE; commit/push requested repository. Git credential helper abstraction only; no manual secret/header access.',git_remote_initial_commit='3d6403c7473b72ac03d3f75bc6b4cc2f6b26fb95',git_remote='https://github.com/Dat071104/thesis-financial-workpaper-verification.git')
session['git_metadata_exception']='Owner explicitly authorized repo commits. .git metadata and restored existing upstream LICENSE are necessary repository integration; phase/frozen source files remain unchanged.'
for check in session['frozen_source_checks']:
    actual=sha(ROOT/check['path']);check['current_sha256']=actual;check['status']='PASS' if actual==check['original_sha256'] else 'FAIL'
assert all(c['status']=='PASS' for c in session['frozen_source_checks'])
(OUT/'SESSION_RECEIPTS.json').write_text(json.dumps(session,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'report':'00_PREP1_REPORT.md','review':'01_SOL_REVIEW.md','verdict':'PREP-1 PASS WITH ISSUES','collision_levels':levels,'frozen_files_unchanged':14}))
