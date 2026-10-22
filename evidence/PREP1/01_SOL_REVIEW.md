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
