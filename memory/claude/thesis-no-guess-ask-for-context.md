---
name: thesis-no-guess-ask-for-context
description: "For thesis advising, never guess — list missing context and ask; user relays to GPT to synthesize; keep output selective"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6956bc65-5bb9-4ff6-ad9c-5994b7973d05
  modified: 2026-09-23T07:17:01.446Z
---

When advising on the thesis search, do not guess. If context is missing (e.g. results that exist only in chat, not on disk), stop and name exactly what is missing and why it matters; the user will have GPT synthesize and provide it. Only give support once context is sufficient, and keep output selective to avoid overflow. If "AI novelty" meaning is unclear, ask the user rather than assume.

**Why:** user explicitly required this (2026-09-23); past sessions produced stale/overconfident verdicts from partial state.
**How to apply:** start with a short state receipt + missing-context list + only decision-changing questions; label claims PROVEN / REPORTED / INFERENCE. Related: [[thesis-meta-auditor-role]].
