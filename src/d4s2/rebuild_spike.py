"""W6 free-spike rebuild: restore local artifacts, then replay from registered DEV seeds.

This module never generates held-out checker seeds or invokes a model API.
The frozen Part D code and the held-out decisions are verified by hashes only.
It no longer builds the void run-1 human audit set (C2_PLAN.md §8, 17 Nov).

Run 2 note (DECISIONS_IN_FORCE.md, erratum E-1): the replay below is still the
run-1 flow and needs run-1 inputs that stay on tag spike-p-gen-1-run1. It is
reworked for run 2 in W6 (Dat), after Q3/Q4. Do not run it before then.

    python -m d4s2.rebuild_spike restore
    python -m d4s2.rebuild_spike replay --label run1
    python -m d4s2.rebuild_spike replay --label run2
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import time
from pathlib import Path

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.audit import audit_run, summarise
from d4s2.fileutil import write_text
from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.pack_run import payload_text
from d4s2.pack_run import run as build_packs
from d4s2.part_a import _manifest_row
from d4s2.part_e_capacity import calculate as calculate_capacity
from d4s2.part_e_trial import build as build_trial
from d4s2.solver_displayed import main as solve_packs

STABLE_MANIFEST_FIELDS = ("seed", "industry", "run_id", "world_sha256", "pbc_file_map_sha256",
                          "planning_inputs_sha256", "retained_tree_sha256", "artifact_count")
MANIFESTS = ("WORLD_MANIFEST_DEV.csv", "WORLD_MANIFEST_CONFIRM.csv", "WORLD_MANIFEST_EXAMPLES.csv")
REPLAY_INPUTS = MANIFESTS + ("WORLD_MANIFEST_DEV_BUILDER_RERUN.csv", "GENERATION_LOG.csv",
                             "GENERATION_LOG_CHECKER_HELDOUT.csv")


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def _verify_binder(root: Path, expected: dict[str, str]) -> None:
    actual = _manifest_row(root, expected["industry"], int(expected["seed"]), 0)
    if any(str(actual[name]) != str(expected[name]) for name in STABLE_MANIFEST_FIELDS):
        raise AssertionError(f"binder differs from saved manifest: {expected['industry']} {expected['seed']}")


def restore_binders(root: Path, source: Path, names: tuple[str, ...] = MANIFESTS) -> None:
    for name in names:
        rows = _rows(source / "build/spike" / name)
        for expected in rows:
            industry, seed = expected["industry"], int(expected["seed"])
            binder = root / "spike_out/dev" / f"{industry}_{seed}"
            private = root / "private" / f"{industry}_{seed}"
            if binder.exists() != private.exists():
                raise FileExistsError(f"half-existing binder/world: {industry} {seed}")
            if not binder.exists():
                started = time.perf_counter()
                run_synthetic_binder_keep(
                    SyntheticBinderConfig(industry, seed, binder, run_id=expected["run_id"]),
                    root / "private", allowed_seed_ranges=("dev",))
                print(f"generated {industry} {seed} in {time.perf_counter()-started:.1f}s", flush=True)
            _verify_binder(root, expected)
        print(f"verified {len(rows)} binders from {name}", flush=True)


def _restore_examples(root: Path, source: Path) -> None:
    built = build_packs(root, examples=True, write=False)["built"]
    out_dir = root / "spike_out/packs/examples"
    gold_path = root / "private/PACK_GOLD_EXAMPLES.jsonl"
    # Compare every regenerated public example with the committed brief before
    # writing ignored local outputs; the brief itself remains untouched.
    counts: dict[str, int] = {}
    for result in built:
        family = result["family"].lower()
        counts[family] = counts.get(family, 0) + 1
        example = source / "build/spike/solver_brief_examples" / f"{family}_{counts[family]}.json"
        if example.read_text(encoding="utf-8") != payload_text(result["payload"]):
            raise AssertionError(f"example pack differs from committed brief: {example.name}")
        write_text(out_dir / f"{result['pack_id']}.json", payload_text(result["payload"]))
    write_text(out_dir / "INDEX.txt", "".join(f"{r['pack_id']}\n" for r in sorted(built, key=lambda r: r["pack_id"])))
    write_text(gold_path, "".join(json.dumps(r["gold"], sort_keys=True) + "\n" for r in built))


def restore_outputs(root: Path, source: Path) -> None:
    # The main checkout already has the original DEV and CR-06 pack files. For
    # an isolated replay, build these from its newly generated binders.
    if not (root / "private/PART_B_TARGETS_DEV.jsonl").exists():
        from d4s2.exact_answers import run_part_b
        run_part_b(root, root / "spike_out/w6_part_b")
        targets = root / "spike_out/w6_part_b/PART_B_TARGETS_DEV.jsonl"
        write_text(root / "private/PART_B_TARGETS_DEV.jsonl", targets.read_text(encoding="utf-8"))
    for pool, selection, label in (("dev", "original", "dev"), ("dev", "cr06", "dev_cr06"),
                                   ("confirm", "cr06", "confirm_cr06"), ("confirm", "original", "confirm_original")):
        if not (root / "private" / f"PACK_GOLD_{label.upper()}.jsonl").exists():
            result = build_packs(root, pool=pool, selection=selection)
            print(f"built {label}: {len(result['built'])} packs", flush=True)
    if not (root / "private/PACK_GOLD_EXAMPLES.jsonl").exists():
        _restore_examples(root, source)
    for label in ("dev", "dev_cr06", "confirm_cr06"):
        answers = root / "spike_out/answers" / f"{label}.jsonl"
        answers.parent.mkdir(parents=True, exist_ok=True)
        if not answers.exists():
            solve_packs(["--packs", str(root / "spike_out/packs" / label), "--out", str(answers)])
    expected = json.loads((source / "build/spike/SOLVABILITY.json").read_text(encoding="utf-8"))["runs"]
    for run in ("PRIMARY", "SECONDARY_CR06", "SECONDARY_CONFIRM"):
        actual = summarise(audit_run(root, run))
        if actual != expected[run]:
            raise AssertionError(f"replayed solvability differs: {run}")
        print(f"solvability matched {run}", flush=True)
    # The run-1 human audit set (src/d4s2/human_audit.py) is void (C2_PLAN.md §1,
    # D-32) and is never rebuilt; the C2 packet replaces it (C2_PLAN.md §8).
    if root != source:
        capacity = calculate_capacity(root)
        expected_capacity = json.loads((source / "build/spike/PART_E_CAPACITY.json").read_text(encoding="utf-8"))
        if capacity != expected_capacity:
            raise AssertionError("replayed Part E capacity differs")
        write_text(root / "build/spike/PART_E_CAPACITY.json", json.dumps(capacity, indent=2, sort_keys=True) + "\n")
        build_trial(root)


def replay_hashes(root: Path) -> dict[str, str]:
    patterns = ("private/PART_B_TARGETS_DEV.jsonl", "private/PACK_GOLD_*.jsonl",
                "private/PART_E_TRIAL_GOLD.jsonl", "private/AUDIT_RESULTS_*.jsonl",
                "spike_out/packs/**/*.json",
                "spike_out/packs/**/INDEX.txt", "spike_out/answers/*.jsonl",
                "spike_out/part_e/public_packs.jsonl",
                "build/spike/PART_E_CAPACITY.json", "build/spike/trial/TRIAL_MANIFEST.json")
    paths = sorted({p for pattern in patterns for p in root.glob(pattern)})
    if len(paths) < 900:
        raise AssertionError(f"too few deterministic replay artifacts: {len(paths)}")
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def compare_replays(source: Path) -> None:
    first_path = source / "spike_out/w6_replay/run1/build/spike/W6_DETERMINISTIC_HASHES.json"
    second_path = source / "spike_out/w6_replay/run2/build/spike/W6_DETERMINISTIC_HASHES.json"
    first = json.loads(first_path.read_text(encoding="utf-8"))
    second = json.loads(second_path.read_text(encoding="utf-8"))
    if first != second:
        differing = sorted(k for k in first.keys() | second.keys() if first.get(k) != second.get(k))
        raise AssertionError(f"replay hashes differ: {differing[:20]} ({len(differing)} total)")
    report = {"status": "PASS", "runs": 2, "artifact_count": len(first),
              "run1_manifest_sha256": hashlib.sha256(first_path.read_bytes()).hexdigest(),
              "run2_manifest_sha256": hashlib.sha256(second_path.read_bytes()).hexdigest(),
              "matching_sha256": hashlib.sha256(json.dumps(first, sort_keys=True).encode("utf-8")).hexdigest(),
              "exclusions": ["xlsx bytes (ZIP metadata)", "binder generation seconds", "held-out seeds"]}
    write_text(source / "build/spike/W6_REPRO_COMPARISON.json", json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"two isolated replays matched {len(first)} deterministic artifact hashes", flush=True)


def verify_static(root: Path) -> None:
    def sha(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()

    snapshot = {}
    for line in (root / "build/spike/SRC_D4_SHA256.txt").read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        snapshot[path] = digest
    actual = {p.relative_to(root).as_posix(): sha(p) for p in (root / "src/d4").rglob("*")
              if p.is_file() and "__pycache__" not in p.parts}
    if actual != snapshot:
        raise AssertionError("src/d4 differs from the start-of-spike byte snapshot")

    freeze = json.loads((root / "build/spike/CHECKER_FREEZE.json").read_text(encoding="utf-8"))
    for entry in freeze["files"].values():
        if sha(root / entry["path"]) != entry["sha256"]:
            raise AssertionError(f"frozen Part D code differs: {entry['path']}")
    if sha(root / "build/spike/CHECKER_DEV.json") != freeze["dev_report_sha256"]:
        raise AssertionError("Part D DEV report differs from freeze")
    heldout = json.loads((root / "build/spike/CHECKER_HELDOUT.json").read_text(encoding="utf-8"))
    for name, filename in (("local_cases_sha256", "cases.jsonl"),
                           ("local_decisions_sha256", "decisions.jsonl")):
        if sha(root / "spike_out/checker/heldout/scored" / filename) != heldout[name]:
            raise AssertionError(f"held-out {filename} differs from registered hash")
    receipt = {"status": "PASS", "src_d4_files": len(snapshot), "frozen_code_files": len(freeze["files"]),
               "heldout_cases": heldout["case_count"], "heldout_binders": heldout["binder_count"],
               "heldout_cases_sha256": heldout["local_cases_sha256"],
               "heldout_decisions_sha256": heldout["local_decisions_sha256"]}
    write_text(root / "build/spike/W6_STATIC_VERIFY.json", json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(f"static freeze verified: {len(snapshot)} src/d4 files and held-out receipts", flush=True)


def source_manifest(root: Path) -> list[str]:
    """Hash the reviewable repository tree, excluding local-only generated data."""
    excluded_dirs = {".git", ".agents", ".codex", ".pytest_cache", ".ruff_cache",
                     ".venv", "__pycache__", "_upstream", "spike_out", "private", "runs"}
    paths = []
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in excluded_dirs)
        for name in sorted(files):
            path = Path(current) / name
            relative = path.relative_to(root).as_posix()
            if (relative == "build/spike/MANIFEST_SPIKE.sha256" or name.endswith((".pyc", ".tmp", ".zip", ".env"))
                    or name.startswith(".env") or name == "auth.json"):
                continue
            if relative.startswith(("build/tooling/", "build/recalc_test_cache/")):
                continue
            paths.append((relative, path))
    return [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {relative}" for relative, path in sorted(paths)]


def handle_manifest(root: Path, check: bool) -> None:
    path = root / "build/spike/MANIFEST_SPIKE.sha256"
    lines = source_manifest(root)
    text_value = "\n".join(lines) + "\n"
    if check:
        if path.read_text(encoding="utf-8") != text_value:
            raise AssertionError("repository source manifest differs from current files")
        print(f"repository source manifest verified: {len(lines)} files", flush=True)
    else:
        write_text(path, text_value)
        print(f"repository source manifest written: {len(lines)} files", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("action", choices=("restore", "replay", "compare", "verify", "manifest", "manifest-check"))
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--label", choices=("run1", "run2"))
    args = parser.parse_args()
    source = args.repo_root.resolve()
    if args.action == "restore":
        restore_binders(source, source)
        restore_outputs(source, source)
    elif args.action == "compare":
        compare_replays(source)
    elif args.action == "verify":
        verify_static(source)
    elif args.action in ("manifest", "manifest-check"):
        handle_manifest(source, check=args.action == "manifest-check")
    else:
        if not args.label:
            parser.error("replay requires --label")
        target = source / "spike_out/w6_replay" / args.label
        target.mkdir(parents=True, exist_ok=True)
        for name in REPLAY_INPUTS:
            path = target / "build/spike" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            original = (source / "build/spike" / name).read_bytes()
            if path.exists() and path.read_bytes() != original:
                raise AssertionError(f"replay input differs: {name}")
            path.write_bytes(original)
        restore_binders(target, source)
        restore_outputs(target, source)
        hashes = replay_hashes(target)
        write_text(target / "build/spike/W6_DETERMINISTIC_HASHES.json", json.dumps(hashes, indent=2, sort_keys=True) + "\n")
        print(f"{args.label}: hashed {len(hashes)} deterministic artifacts", flush=True)


if __name__ == "__main__":
    main()
