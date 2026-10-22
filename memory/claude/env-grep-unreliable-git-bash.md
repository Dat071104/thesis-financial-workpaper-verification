---
name: env-grep-unreliable-git-bash
description: "On this Windows machine, Git Bash grep silently loses output when piped to head and aborts (exit 134) on large recursive scans — negative results are invalid"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6956bc65-5bb9-4ff6-ad9c-5994b7973d05
  modified: 2026-09-23T07:36:51.614Z
---

In the Bash tool here, `cmd | head` swallows output (shows "Aborted" or nothing), and `grep -r` over D:\GRADUATION_THESIS aborts with SIGABRT (exit 134). A "no match" from such a command is NOT evidence of absence. Discovered 2026-09-23 after it falsely suggested SWE-Proof/EvoPath were absent.

**Why:** a false negative nearly got reported as fact to the thesis owner.
**How to apply:** never pipe to `head` in Bash here; for wide content search use the Grep tool on narrow paths or PowerShell `Get-ChildItem -Recurse | Select-String -List` writing to a file; always sanity-check a negative search against a known-positive file first.
