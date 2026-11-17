"""Build the $0 Part E 100-pack trial package from CR-06 DEV packs.

Public model input goes to spike_out/part_e/public_packs.jsonl. Exact gold and
required citation IDs go to private/PART_E_TRIAL_GOLD.jsonl, never to the runner.
Run ``python -m d4s2.part_e_trial``; it never calls a model or the network.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from d4s2.fileutil import write_text
from d4s2.part_a import sha256_file

SELECTION_SEED = 20261114
QUOTAS = {("manufacturing", "COPY"): 20,
          ("manufacturing", "AGGREGATE"): 20,
          ("manufacturing", "ARITHMETIC"): 20,
          ("staffing_services", "COPY"): 20,
          ("staffing_services", "AGGREGATE"): 20}


def _rank(pack_id: str) -> str:
    return hashlib.sha256(f"{SELECTION_SEED}|{pack_id}".encode("ascii")).hexdigest()


def select(root: Path) -> list[dict]:
    audit_path = root / "private/AUDIT_RESULTS_DEV_CR06.jsonl"
    audit = [json.loads(line) for line in audit_path.read_text(encoding="utf-8").splitlines()]
    chosen = []
    for stratum, quota in QUOTAS.items():
        candidates = [r for r in audit if (r["industry"], r["family"]) == stratum
                      and r["run"] == "SECONDARY_CR06"
                      and r["class"] == "SOLVED_MATCH" and r["tag"] is None]
        if len(candidates) < quota:
            raise AssertionError(f"too few CR-06 matches in {stratum}: {len(candidates)}")
        chosen.extend(sorted(candidates, key=lambda r: (_rank(r["pack_id"]), r["pack_id"]))[:quota])
    chosen.sort(key=lambda r: (_rank(r["pack_id"]), r["pack_id"]))
    if len(chosen) != 100 or len({r["pack_id"] for r in chosen}) != 100:
        raise AssertionError("trial selection is not 100 distinct packs")
    return chosen


def build(root: Path) -> dict:
    selected = select(root)
    public, private, items = [], [], []
    for number, row in enumerate(selected, 1):
        trial_id = f"T{number:03d}"
        path = root / "spike_out/packs/dev_cr06" / f"{row['pack_id']}.json"
        pack = json.loads(path.read_text(encoding="utf-8"))
        if pack["pack_id"] != row["pack_id"] or len(pack["records"]) != 8:
            raise AssertionError(f"invalid selected pack: {path}")
        public.append({"trial_id": trial_id, "pack": pack})
        private.append({"trial_id": trial_id, "pack_id": row["pack_id"],
                        "industry": row["industry"], "family": row["family"], "seed": row["seed"],
                        "gold_value": row["gold_value"], "required_records": row["required"]})
        items.append({"trial_id": trial_id, "pack_id": row["pack_id"], "industry": row["industry"],
                      "family": row["family"], "seed": row["seed"],
                      "pack_sha256": sha256_file(path)})
    public_path = root / "spike_out/part_e/public_packs.jsonl"
    gold_path = root / "private/PART_E_TRIAL_GOLD.jsonl"
    write_text(public_path, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in public))
    write_text(gold_path, "".join(json.dumps(r, sort_keys=True) + "\n" for r in private))
    # Manifest lists source packs but never answers, required records, or gold hash.
    manifest = {"selection": "CR-06 nondegenerate SOLVED_MATCH only", "selection_seed": SELECTION_SEED,
                "quotas": {"|".join(k): v for k, v in QUOTAS.items()}, "packs": len(items),
                "public_packs_sha256": sha256_file(public_path),
                "audit_source_sha256": sha256_file(root / "private/AUDIT_RESULTS_DEV_CR06.jsonl"),
                "items": items}
    write_text(root / "build/spike/trial/TRIAL_MANIFEST.json", json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    manifest = build(parser.parse_args().repo_root.resolve())
    print("Part E trial: selected", manifest["packs"], "CR-06 packs", manifest["quotas"])


if __name__ == "__main__":
    main()
