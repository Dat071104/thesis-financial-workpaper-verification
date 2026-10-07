---
name: "d4-receipts-manifest"
description: "Produce the D4 report header, per-file sha256 receipts, a MANIFEST.sha256 and a handoff zip for a phase folder, using the bundled script. Use whenever a D4 task finishes writing files or packages a phase for handoff."
---

# D4 receipts, manifest and zip

## Report header (first lines of every report .md)

```
Generated: <ISO-8601 timestamp with timezone>
Author: <role> (<model>, effort <x>)
Files produced:
- <relative path> sha256=<hex>
```

## Manifest and zip

Run the bundled script with plain Python. It needs no network access.

```
python .agents/skills/d4-receipts-manifest/scripts/make_manifest.py <phase_folder> [--zip <zip_path>]
```

What it does:
1. Writes `<phase_folder>/MANIFEST.sha256`, one `sha256 *relative/path` line per file, sorted. The manifest itself is excluded.
2. With `--zip`, zips the folder (paths relative to the folder's parent) and prints the zip's sha256.

**Rules:**
- Put zips in the repo's `_handoff\` folder, never inside the phase folder.
- Re-run the script after any change. A manifest proves file identity, not correctness.
- Paste the zip sha256 into the final chat reply.
