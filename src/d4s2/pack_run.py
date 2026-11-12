r"""Build packs for Part B's kept cells on the 20 DEV binders (or the 4 example binders).

    set PYTHONUTF8=1 && set PYTHONPATH=src
    _upstream\fab\.venv\Scripts\python.exe -m d4s2.pack_run            # 20 DEV binders
    _upstream\fab\.venv\Scripts\python.exe -m d4s2.pack_run --examples # 4 example binders

Payloads go to ``spike_out/packs/{dev,examples}/``; gold and unmapped reasons go to ``private/``;
payload hashes go to ``build/spike/``.  Funnel and shortcut counts are in ``d4s2.funnel``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from collections import defaultdict
from pathlib import Path
from typing import Any

from d4s2.exact_answers import FAMILIES
from d4s2.fileutil import write_text
from d4s2.example_binders import EXAMPLE_SEEDS
from d4s2.mappable_pool import full_pool_candidates
from d4s2.pack_checks import verify_pack
from d4s2.packs import BinderContext, Unmapped, build_one, make_plan, stable_hash
from d4s2.part_a import INDUSTRIES


def payload_text(payload: dict[str, Any]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def dev_candidates(repo_root: Path) -> dict[tuple[str, int], list[dict[str, Any]]]:
    path = repo_root / "private" / "PART_B_TARGETS_DEV.jsonl"
    grouped: dict[tuple[str, int], list[dict[str, Any]]] = defaultdict(list)
    for line in path.read_text(encoding="utf-8").splitlines():
        candidate = json.loads(line)
        grouped[(candidate["industry"], candidate["seed"])].append(candidate)
    return grouped


def example_candidates(repo_root: Path) -> dict[tuple[str, int], list[dict[str, Any]]]:
    """One mappable cell per family per example binder, picked by a fixed hash (not first-six)."""
    grouped: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for industry in INDUSTRIES:
        for seed in EXAMPLE_SEEDS[industry]:
            ctx = BinderContext(repo_root, industry, seed)
            pool = full_pool_candidates(repo_root, industry, seed)
            chosen = []
            for family in FAMILIES:
                usable = []
                for candidate in (c for c in pool if c["family"] == family):
                    try:
                        plan, _ = make_plan(ctx, candidate)
                    except Unmapped:
                        continue
                    if plan.tag is None or (industry, family) == ("staffing_services", "ARITHMETIC"):
                        usable.append(candidate)
                chosen.append(usable[stable_hash("example", industry, seed, family) % len(usable)])
            grouped[(industry, seed)] = chosen
    return grouped


def run(repo_root: Path, examples: bool = False, write: bool = True) -> dict[str, Any]:
    label = "examples" if examples else "dev"
    grouped = example_candidates(repo_root) if examples else dev_candidates(repo_root)
    built, unmapped = [], []
    for (industry, seed), candidates in sorted(grouped.items()):
        ctx = BinderContext(repo_root, industry, seed)
        for candidate in candidates:
            result = build_one(ctx, candidate)
            if result["status"] == "BUILT":
                problems = verify_pack(ctx.tables, result["payload"], result["gold"])
                if problems:
                    raise AssertionError(f"{result['pack_id']} violates the masking rules: {problems}")
            (built if result["status"] == "BUILT" else unmapped).append(result)
        print(f"{industry} {seed}: {sum(1 for r in built if r['industry'] == industry and r['seed'] == seed)}"
              f" built of {len(candidates)}", flush=True)
    if write:
        out_dir = repo_root / "spike_out" / "packs" / label
        if out_dir.exists():
            shutil.rmtree(out_dir)
        hashes = []
        for result in built:
            text = payload_text(result["payload"])
            write_text(out_dir / f"{result['pack_id']}.json", text)
            hashes.append((result["pack_id"], hashlib.sha256(text.encode("utf-8")).hexdigest()))
        write_text(out_dir / "INDEX.txt", "".join(f"{pid}\n" for pid, _ in sorted(hashes)))
        private = repo_root / "private"
        suffix = label.upper()
        write_text(private / f"PACK_GOLD_{suffix}.jsonl",
                   "".join(json.dumps(r["gold"], sort_keys=True) + "\n" for r in built))
        write_text(private / f"PACK_UNMAPPED_{suffix}.jsonl",
                   "".join(json.dumps(r, sort_keys=True) + "\n" for r in unmapped))
        if not examples:
            write_text(repo_root / "build" / "spike" / "PACKS_DEV_HASHES.csv",
                       "pack_id,payload_sha256\n" + "".join(f"{p},{d}\n" for p, d in sorted(hashes)))
        else:
            brief = repo_root / "build" / "spike" / "solver_brief_examples"
            if brief.exists():
                shutil.rmtree(brief)
            counters: dict[str, int] = defaultdict(int)
            for result in built:  # payload only: no gold, no tag; the family appears only in the file name
                name = {"COPY": "copy", "AGGREGATE": "aggregate", "ARITHMETIC": "arithmetic"}[result["family"]]
                counters[name] += 1
                write_text(brief / f"{name}_{counters[name]}.json", payload_text(result["payload"]))
    return {"built": built, "unmapped": unmapped, "label": label}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--examples", action="store_true")
    args = parser.parse_args()
    result = run(args.repo_root.resolve(), examples=args.examples)
    print(f"built {len(result['built'])}, unmapped {len(result['unmapped'])}")


if __name__ == "__main__":
    main()
