Generated: 2026-10-08T02:25:49+07:00
Author: harness inspection worker (gpt-6-luna, effort max)
Files produced:
- references.json sha256=3B404E1218D8D7420D0DC980BC89BFB981C65E9504680180D1BA7338C7D1AB0B
- HARNESS_CAPS.md self-hash is recorded in the adjacent MANIFEST.sha256 receipt.

# D4 PREP-1 T6 OFFLINE Harness Inspection

Scope: static, read-only inspection of the FAB harness source and three task-environment samples. No tests, rubrics, gold files, trajectory/outcome files, credentials, or .env files were opened. No Docker, agent, judge, replay, grading, provider/API, web, or experiment was run. The required executor contract was read; no inherited memory summary was present in this task context, and the neutral-V2 AGENTS check was waived by the owner.

Evidence labels follow the workspace rule: V = directly present in source; INFERENCE = code-level implication; NOT VERIFIED = requires runtime/provider evidence.

## a. Model routing and openrouter/openai/gpt-6-luna

V: routed_litellm_model leaves openrouter/, openai/, gpt-, and claude- prefixes unchanged; other names receive openrouter/. For the async agent path, only a model string beginning gpt- with api_base unset calls AsyncOpenAI Responses. All other strings, including claude-* and openrouter/openai/gpt-6-luna, go through LiteLLM acompletion. Therefore the requested OpenRouter model string is preserved and follows the existing LiteLLM code route unchanged.

Correction to the facts skill: this harness has no direct Anthropic SDK branch. Claude-prefixed requests are routed through LiteLLM. NOT VERIFIED: whether the OpenRouter model exists, accepts the supplied parameters, or works with the runtime credentials; no provider request was made.

Evidence V: llms.py:6-8, 56-61, 77-87; sha256=7D86F87F811136592DDB092D3C4FB985A302234FDB4A54AD5DCC1279576217F9.

## b. reasoning_effort=medium forwarding

V: fab run defaults --reasoning-effort to medium, builds model_kwargs with that value, and the AuditAgent forwards model_kwargs to acomplete. The generic request builder preserves it as a LiteLLM kwarg. For a direct gpt-* route it is converted to Responses API reasoning.effort. For openrouter/openai/gpt-6-luna, it remains a LiteLLM kwarg because the whole string does not begin gpt-. NOT VERIFIED: acceptance of reasoning_effort by this exact OpenRouter route/model.

Evidence V: cli.py:52-65, 104-111; sha256=79AACC81CEC00190EA5B32FFBB564F4BFC5BA3B39E5E697B57FCAE46414F655A. agent.py:68-76, 112-116; sha256=B8289B13184F11CEAFCE669FBD0DD9EE164046E9FCD5CB9EEC2D3CBB2C97B446. llms.py:90-122, 187-188; sha256=7D86F87F811136592DDB092D3C4FB985A302234FDB4A54AD5DCC1279576217F9.

## c. OpenRouter provider order and allow_fallbacks=false

V: the fab CLI currently constructs model_kwargs only from reasoning_effort and optional temperature; it has no provider-order or fallback CLI flags. AuditAgent accepts model_kwargs and passes them to acomplete, and _request spreads remaining kwargs into the LiteLLM request.

INFERENCE: the code-level injection point is the agent/job config's model_kwargs mapping. A candidate mapping is {"provider":{"order":["<provider-name>"],"allow_fallbacks":false}}. This identifies only where the values can enter the harness. NOT VERIFIED: whether this installed LiteLLM/OpenRouter combination forwards that object as intended or enforces either setting.

Evidence V: cli.py:104-111; sha256=79AACC81CEC00190EA5B32FFBB564F4BFC5BA3B39E5E697B57FCAE46414F655A. agent.py:68-76, 112-116; sha256=B8289B13184F11CEAFCE669FBD0DD9EE164046E9FCD5CB9EEC2D3CBB2C97B446. llms.py:90-122; sha256=7D86F87F811136592DDB092D3C4FB985A302234FDB4A54AD5DCC1279576217F9.

## d. Prompt caching

V: _request adds cache_control={type:ephemeral} only when the model begins claude- or anthropic/. openrouter/anthropic/... does not satisfy either prefix; openrouter/openai/gpt-6-luna does not receive cache_control. The code attaches a request field; cache effectiveness is NOT VERIFIED.

Evidence V: llms.py:77-87, 105-122; sha256=7D86F87F811136592DDB092D3C4FB985A302234FDB4A54AD5DCC1279576217F9.

## e. Call/token limits and per-call accounting

V: DEFAULT_MAX_MODEL_CALLS is 200; fab run exposes --max-model-calls and the agent loop stops after that many model calls. No fixed max_tokens=128000 or other hard output-token cap appears in the reviewed agent/CLI source. The CLI does not expose --max-tokens, though a custom model_kwargs mapping can carry arbitrary request kwargs; provider acceptance is NOT VERIFIED.

V: each agent response records prompt/input, completion/output, cached-token counts, cost_usd, usage, and latency in the trajectory step metrics. Aggregate cost becomes null after any unpriced call; per-call cost remains recorded as null for that step.

Discrepancy from the facts skill: the current source stores max_model_calls and model_kwargs in agent.extra; it does not store top-level reasoning_effort or a 128000-token max_tokens value by default.

Evidence V: defaults.py:1-2; sha256=DD01A8723CC3730B8E90A065E8D6D7E40A6531CF8F52C3D7C3BEBF0447B10B4D. cli.py:52-67, 104-110; sha256=79AACC81CEC00190EA5B32FFBB564F4BFC5BA3B39E5E697B57FCAE46414F655A. agent.py:68-76, 97-131; sha256=B8289B13184F11CEAFCE669FBD0DD9EE164046E9FCD5CB9EEC2D3CBB2C97B446.

## f. Agent-visible paths, tests/rubric/gold, and /logs/agent

V: the manufacturing completion and review task.toml samples set workdir to /workspace and declare the workbook artifact there. Both sampled Dockerfiles copy workspace/ into /workspace and set that as WORKDIR. Both sampled docker-compose files declare network/security settings but no explicit bind mounts for tests, rubric, gold, or /logs.

V: build.py recursively copies the source task folder into its prepared Harbor artifact and copies binder input folders under environment/workspace. The Dockerfile instruction itself copies only workspace/ into the image's /workspace. This establishes that test/rubric material exists in the prepared task tree and that the shown image-copy step is limited to workspace; it does not establish Harbor's full runtime mounts.

V: the agent writes trajectory.json under self.logs_dir. NOT VERIFIED: whether Harbor mounts that logs directory at /logs/agent inside the shell environment, or whether tests/rubric/gold are otherwise exposed at runtime. No Docker/container inspection was allowed or run, so treat these runtime visibility questions as an execution blocker. No gold file or test/rubric content was read.

Evidence V: build.py:16-25, 45-54; sha256=52302757FCD3E2B714AFC5A699ACA01233F8E45E797C1EA60DBAC9BD6CCC6BFD. agent.py:50-55, 95-108; sha256=B8289B13184F11CEAFCE669FBD0DD9EE164046E9FCD5CB9EEC2D3CBB2C97B446.

Completion sample: D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/tasks/manufacturing_v1_01_cash/task.toml:1-20 sha256=A0FF606B325719CA25F0FFC7D01BA5B999B3BA1643CEEF5C0299757AFB4264CE; environment/Dockerfile:12-14 sha256=FED58BDBE2452797F4251F39D9D3213EFDB23809311E428326EC549B0B71399F; environment/docker-compose.yaml:3-7 sha256=543982D727032C2EE71B8EDB2381D0FD7632338D4F14880120B3C4524AC1C4F4.

Review sample: D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/review_tasks/manufacturing_v1_01_je_completeness_review/task.toml:1-24 sha256=9E91265B892834FCD07805EF3170606FE50C62CA66B12D5CDC5A33638E35FD2A; environment/Dockerfile:12-14 sha256=FED58BDBE2452797F4251F39D9D3213EFDB23809311E428326EC549B0B71399F; environment/docker-compose.yaml:3-7 sha256=543982D727032C2EE71B8EDB2381D0FD7632338D4F14880120B3C4524AC1C4F4.

## g. Judge invocation, :batch, and a second Sonnet on the same prompt

V: fab run --grade invokes local grading after the Harbor run. The judge model is a source constant (gpt-5.6-luna, medium). judge_checks constructs one prepared judge request for each supplied request dictionary and schedules those requests in a 20-worker thread pool; each prepared request invokes complete once. The count at this layer is the supplied request list length; upstream grouping was not audited here, so this is not a rubric-criterion count.

For a one-off no-repository-edit model override, pass the exact string openrouter/openai/gpt-5.6-luna:batch as the model argument to build_judge_request for each existing request dictionary. The string begins openrouter/, so complete does not take the direct bare-gpt-* OpenAI Responses branch; it preserves the model in the request and sends it through LiteLLM completion. This does not activate a provider batch client: the harness still issues one completion call per supplied judge request, with up to 20 concurrent workers. NOT VERIFIED: whether OpenRouter interprets the :batch suffix or accepts this model/route.

For a second Sonnet on the same prompt without changing repository code, reuse the exact same request dictionary and call build_judge_request(request, model=<Sonnet model>, reasoning_effort=<same effort>), then execute_judge_request on that prepared request. Message construction uses that same request and effort, so the prompt remains the same; model is included in the fingerprint, giving the second model a distinct receipt/cache key. The built-in judge_checks and grading CLI expose no model override, so this is a one-off helper-level invocation (or transient in-memory override), not a supported CLI switch. This is a static description only; no judge was run.

Evidence V: judge_request.py:12-13, 210-216, 325-355; sha256=42F50CD87B08785F0A3AF2D8F14805E189139246DF1579ADFBE0F45256D9186E. judge.py:37-95, 98-116; sha256=A109C20033C82B8E5CA91F5060D553EBAED15E9DD428A5702E3D491E03A6F3E6. cli.py:52-70, 135-145; sha256=79AACC81CEC00190EA5B32FFBB564F4BFC5BA3B39E5E697B57FCAE46414F655A. grade.py:321-363; sha256=A128E89022A32A5B1E121B26E99554C585363EF8093F53558726C8EFD6D0A3E7. llms.py:56-61, 64-74, 64-87; sha256=7D86F87F811136592DDB092D3C4FB985A302234FDB4A54AD5DCC1279576217F9.

## h. Launching custom instructions and workbook inputs

V: the CLI has no standalone --instruction or --workbook option. It selects tasks with --tasks-dir, --task, --binder, and --review. --tasks-dir must point to a dataset root containing tasks/, review_tasks/, and inputs/. load_tasks constructs each Harbor Task from its task.toml directory; the builder recursively copies that task folder into the prepared task tree.

V: the sampled task has a visible prompt at D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/tasks/manufacturing_v1_01_cash/instruction.md. Lines 1-3 direct the agent to complete cash_workpaper.xlsx from the named evidence folders and save to /workspace/cash_workpaper.xlsx. The starting workbook exists at D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/tasks/manufacturing_v1_01_cash/environment/workspace/cash_workpaper.xlsx; only its existence, metadata, and SHA256 were checked, not workbook content. The adjacent task.toml line 2 declares the same /workspace artifact path. Its Dockerfile copies environment/workspace into /workspace. build.py recursively copies the task directory, so instruction.md and the source workspace are preserved in the prepared task tree. Exact Harbor instruction-file resolution and runtime visibility remain NOT VERIFIED.

For a custom local task, the observed sample layout is task-folder/instruction.md and task-folder/environment/workspace/<input workbook>. Set task.toml artifacts to /workspace/<output filename>, then select the dataset root and task with the existing --tasks-dir and --task flags (and --binder if needed). Task loading also checks the configured artifact against the task's rubric output declaration; no rubric content was opened.

Evidence V: instruction.md:1-3; sha256=B69E015E174325311AC41079A837B39AB67031EA624AD2C25DD579133F6C687C. Starting workbook D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/tasks/manufacturing_v1_01_cash/environment/workspace/cash_workpaper.xlsx exists; content not read; sha256=03D6361E32E1920B919336481691665E2ED8D0A40E2ECF1E5498B9172C796CE5. cli.py:52-70, 86-119; sha256=79AACC81CEC00190EA5B32FFBB564F4BFC5BA3B39E5E697B57FCAE46414F655A. dataset.py:11-29; sha256=0F39FB780F180ED10F36A35F58263108ABB75443D6BCB2C1876605507BA43B8A. tasks.py:10-27; sha256=D024E056BFB345D6AEEAFF76BC0E4E0C4F939E3A07862E87D90E8980414F2E2C. build.py:16-25, 28-31, 34-61; sha256=52302757FCD3E2B714AFC5A699ACA01233F8E45E797C1EA60DBAC9BD6CCC6BFD. Sample task.toml:1-2; sha256=A0FF606B325719CA25F0FFC7D01BA5B999B3BA1643CEEF5C0299757AFB4264CE. environment/Dockerfile:12-14; sha256=FED58BDBE2452797F4251F39D9D3213EFDB23809311E428326EC549B0B71399F.
## Offline blockers for any later execution

- Runtime compatibility for openrouter/openai/gpt-6-luna, reasoning_effort, and provider.order/allow_fallbacks is unverified.
- Runtime visibility of /logs/agent and any host-mounted tests/rubric/gold paths is unverified; static Docker samples do not prove Harbor's injected mounts.
- :batch is not a harness batch mode. Provider suffix semantics are unverified; the reviewed judge path issues individual calls concurrently.
