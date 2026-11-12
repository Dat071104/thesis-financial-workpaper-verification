r"""Build packs for the kept cells of a pool (20 DEV binders, CONFIRM binders, or the 4 example binders).

    set PYTHONUTF8=1 && set PYTHONPATH=src
    python -m d4s2.pack_run                                  # DEV, original selection (Part B's kept cells)
    python -m d4s2.pack_run --selection cr06                 # DEV, CR-06 fiscal-year scope
    python -m d4s2.pack_run --pool confirm --selection cr06  # CONFIRM pool, CR-06 scope
    python -m d4s2.pack_run --examples                       # 4 example binders (not part of the CR-06 work)

Payloads go to ``spike_out/packs/<label>/`` (label: dev, dev_cr06, confirm_cr06, confirm_original,
examples); gold, unmapped reasons and kept cells go to ``private/``; payload hashes of the DEV labels
go to ``build/spike/``.  Funnel and shortcut counts are in ``d4s2.funnel``.  ``--examples`` rewrites
``build/spike/solver_brief_examples/`` and is not rerun in the CR-06 work.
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
from d4s2.selection import manifest_binders, select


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


MANIFESTS = {"dev": "WORLD_MANIFEST_DEV.csv", "confirm": "WORLD_MANIFEST_CONFIRM.csv"}


def label_for(pool: str, selection: str, examples: bool) -> str:
    if examples:
        return "examples"
    return "dev" if (pool, selection) == ("dev", "original") else f"{pool}_{selection}"


def pool_candidates(repo_root: Path, pool: str, selection: str) -> dict[tuple[str, int], list[dict[str, Any]]]:
    if (pool, selection) == ("dev", "original"):
        return dev_candidates(repo_root)  # Part B's committed selection, read back from the private targets
    grouped = {}
    for industry, seed in manifest_binders(repo_root, MANIFESTS[pool]):
        grouped[(industry, seed)] = select(repo_root, BinderContext(repo_root, industry, seed), selection == "cr06")
    return grouped


def run(repo_root: Path, examples: bool = False, write: bool = True,
        pool: str = "dev", selection: str = "original") -> dict[str, Any]:
    label = label_for(pool, selection, examples)
    grouped = example_candidates(repo_root) if examples else pool_candidates(repo_root, pool, selection)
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
        if not examples and label != "dev":
            kept = [c for _, candidates in sorted(grouped.items()) for c in candidates]
            write_text(private / f"KEPT_{suffix}.jsonl", "".join(json.dumps(c, sort_keys=True) + "\n" for c in kept))
        if label in ("dev", "dev_cr06"):
            name = "PACKS_DEV_HASHES.csv" if label == "dev" else "PACKS_DEV_CR06_HASHES.csv"
            write_text(repo_root / "build" / "spike" / name,
                       "pack_id,payload_sha256\n" + "".join(f"{p},{d}\n" for p, d in sorted(hashes)))
        if examples:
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
    parser.add_argument("--pool", choices=("dev", "confirm"), default="dev")
    parser.add_argument("--selection", choices=("original", "cr06"), default="original")
    args = parser.parse_args()
    result = run(args.repo_root.resolve(), examples=args.examples, pool=args.pool, selection=args.selection)
    print(f"{result['label']}: built {len(result['built'])}, unmapped {len(result['unmapped'])}")


if __name__ == "__main__":
    main()
