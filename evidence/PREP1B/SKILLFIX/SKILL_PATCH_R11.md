Generated: 2026-10-09T01:12:05+07:00
Author: PREP-1b T11 worker (gpt-6-luna, effort max)
Files produced:
- SKILL_PATCH_R11.md, STALE_REFERENCES.md, session_receipts.json: per-file SHA-256 entries are in MANIFEST.sha256.
- MANIFEST.sha256: lists each report/receipt hash and excludes its own hash.

```diff
diff --git a/.agents/skills/d4-fab-harness-facts/SKILL.md b/.agents/skills/d4-fab-harness-facts/SKILL.md
--- a/.agents/skills/d4-fab-harness-facts/SKILL.md
+++ b/.agents/skills/d4-fab-harness-facts/SKILL.md
@@ -28,5 +28,4 @@
 - `routed_litellm_model`:
-  - prefixes `gpt-` and `claude-` are called directly (OpenAI Responses API / Anthropic);
-  - `openrouter/...` goes through LiteLLM;
-  - other names get `openrouter/` prepended.
+  - performs model-string normalization: with `api_base`, slash-qualified names stay unchanged and other names get `openai/` prepended; without `api_base`, names beginning `openrouter/`, `openai/`, `gpt-`, or `claude-` stay unchanged and other names get `openrouter/` prepended.
+- Client selection is separate: `complete` and `acomplete` use the OpenAI Responses API only for `gpt-` models when `api_base is None`; every other model, including `claude-`, uses LiteLLM `completion` / `acompletion`. A non-None `api_base` keeps the call on LiteLLM and is included in its request.
 - `cache_control: ephemeral` is set only when the model string starts with `claude-` or `anthropic/`. So `openrouter/anthropic/...` gets **no** cache_control.
 ```