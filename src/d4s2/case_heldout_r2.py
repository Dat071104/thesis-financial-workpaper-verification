r"""Part D run 2: the once-only held-out execution and its DEV rehearsal.

    set PYTHONUTF8=1 && set PYTHONPATH=src
    _upstream\fab\.venv\Scripts\python -m d4s2.case_heldout_r2 --rehearsal-dev
    _upstream\fab\.venv\Scripts\python -m d4s2.case_heldout_r2 --write-freeze   # after R1 passes
    _upstream\fab\.venv\Scripts\python -m d4s2.case_heldout_r2 --heldout        # once only

Both modes run the same pipeline: select cells (CR-06 and original), build packs, mask-check,
classify with the frozen solver audit (``audited_cases``), build cases, score them through
``case_score_r2.score_cases`` and write the DEV tables plus the run-2 headline tables.  The
rehearsal regenerates no seed: it rebuilds packs from the 20 registered DEV binders.  Held-out
generates seeds 7,100,230-7,100,259 with one shared counter and refuses to start twice.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from typing import Any

from d4s2 import case_dev_r2
from d4s2.case_builder_r2 import CASE_TYPES, audited_cases
from d4s2.case_dev_inputs_r2 import SELECTION_RUNS, SOLVER_CONTENT_SHA256, _check_digest
from d4s2.case_dev_r2 import EVIDENCE_TYPES, _counterexamples, _csv, _group_report
from d4s2.case_score_r2 import CHECKERS, score_cases
from d4s2.fileutil import write_text
from d4s2.pack_checks import verify_pack
from d4s2.pack_run import payload_text
from d4s2.packs import BinderContext, build_one
from d4s2.part_a import sha256_tree
from d4s2.seeds import require_allowed_seed
from d4s2.selection import manifest_binders, select

FIRST_SEED, LAST_SEED = 7_100_230, 7_100_259
INDUSTRY_ORDER = ("manufacturing", "staffing_services")
BINDERS_PER_INDUSTRY = 5
FAMILIES = ("COPY", "AGGREGATE", "ARITHMETIC")
DIAGNOSTIC_CASE_TYPES = ("sibling_account",)
HEADLINE_CASE_TYPES = tuple(c for c in CASE_TYPES if c not in DIAGNOSTIC_CASE_TYPES)
GATE_PASS = re.compile(r"^GATE R1 PASSED\b", re.MULTILINE)
FREEZE_NAME = "CHECKER_FREEZE_R2.json"
LOCK = "build/spike/PART_D_LOCK.md"
DEV_TABLES = ("pack_funnel.csv", "checker_table.csv", "checker_table_by_family.csv")
#: run-2 capability rule (PART_D_LOCK.md, tables rule 3): (checker, family or None = any, evidence type)
NOT_SUPPORTED = (("v1.5", None, "COMPUTED"), ("v2", "ARITHMETIC", "COMPUTED"), ("v2.1", "ARITHMETIC", "VALUE"))


# ----------------------------------------------------------------------------- guards
def check_seed(seed: int) -> None:
    """Accept only the run-2 block; the registered held-out range alone would allow 200-299."""
    if isinstance(seed, bool) or not isinstance(seed, int) or not FIRST_SEED <= seed <= LAST_SEED:
        raise ValueError(f"seed {seed!r} is outside the run-2 block {FIRST_SEED}-{LAST_SEED}")
    require_allowed_seed(seed, ("held_out",))


def lf_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def frozen_paths(root: Path) -> list[str]:
    """Every d4s2/d4 source module loaded by this script, plus the lock and the DEV tables."""
    src = (root / "src").resolve()
    paths = set()
    for module in list(sys.modules.values()):
        file = getattr(module, "__file__", None)
        if not file:
            continue
        path = Path(file).resolve()
        if src in path.parents and path.suffix == ".py":
            paths.add(path.relative_to(root.resolve()).as_posix())
    paths.update(f"build/spike/part_d_dev_r2/{name}" for name in DEV_TABLES)
    return sorted(paths)


def write_freeze(root: Path) -> dict:
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain", "--", "src"], cwd=root, text=True).strip()
    if dirty:
        raise RuntimeError(f"src has uncommitted changes; commit before freezing:\n{dirty}")
    freeze = {
        "code_commit": commit,
        "lock_sha256": lf_sha256(root / LOCK),
        "files": {path: lf_sha256(root / path) for path in frozen_paths(root)},
    }
    write_text(root / "build" / "spike" / FREEZE_NAME, json.dumps(freeze, indent=2) + "\n")
    return freeze


def verify_freeze(root: Path) -> dict:
    gates = (root / "build" / "spike" / "GATES.md").read_text(encoding="utf-8")
    if not GATE_PASS.search(gates):
        raise RuntimeError("GATES.md has no line beginning 'GATE R1 PASSED'")
    path = root / "build" / "spike" / FREEZE_NAME
    if not path.is_file():
        raise RuntimeError(f"missing {FREEZE_NAME}")
    freeze = json.loads(path.read_text(encoding="utf-8"))
    if lf_sha256(root / LOCK) != freeze["lock_sha256"]:
        raise RuntimeError("PART_D_LOCK.md changed since the freeze")
    changed = [p for p, digest in freeze["files"].items() if not (root / p).is_file() or lf_sha256(root / p) != digest]
    unlisted = [p for p in frozen_paths(root) if p not in freeze["files"]]
    if changed or unlisted:
        raise RuntimeError(f"freeze mismatch: changed={changed} unlisted={unlisted}")
    return freeze


def is_supported(checker: str, family: str, evidence_type: str) -> bool:
    return not any(c == checker and f in (None, family) and e == evidence_type for c, f, e in NOT_SUPPORTED)


# ----------------------------------------------------------------------------- pipeline
def process_binder(root: Path, ctx: BinderContext, candidates_by_selection: dict[str, list[dict]],
                   payload_cache: dict[str, str]) -> tuple[list[dict], Counter, list[dict]]:
    """Build, mask-check and audit every selected cell. One pack never aborts the run."""
    cases, counts, exclusions = [], Counter(), []
    for selection, candidates in candidates_by_selection.items():
        for candidate in candidates:
            base = {"selection": selection, "industry": ctx.industry, "seed": ctx.seed,
                    "family": candidate["family"], "target_cell": candidate["target_cell"]}
            try:
                result = build_one(ctx, candidate)
            except Exception as error:  # noqa: BLE001 - recorded as a funnel row by rule
                exclusions.append({**base, "pack_id": "", "status": "BUILDER_EXCLUDED",
                                   "reason": f"{type(error).__name__}: {error}"})
                continue
            if result["status"] != "BUILT":
                exclusions.append({**base, "pack_id": result["pack_id"], "status": "UNMAPPED",
                                   "reason": result["reason"]})
                continue
            problems = verify_pack(ctx.tables, result["payload"], result["gold"])
            if problems:
                exclusions.append({**base, "pack_id": result["pack_id"], "status": "MASKING_EXCLUDED",
                                   "reason": "; ".join(map(str, problems))})
                continue
            text = payload_text(result["payload"])
            payload_cache[result["pack_id"]] = text
            gold = result["gold"]
            category, pack_cases = audited_cases(json.loads(text), gold, selection)
            counts[(selection, ctx.industry, candidate["family"], gold.get("tag") or "", category)] += 1
            cases.extend(pack_cases)
    return cases, counts, exclusions


def funnel_rows(counts: Counter) -> list[dict]:
    rows = []
    for selection in SELECTION_RUNS:
        rows.extend({"selection": s, "industry": i, "family": f, "tag": t, "solver_class": c, "packs": n}
                    for (s, i, f, t, c), n in sorted(counts.items()) if s == selection)
    return rows


def order_cases(cases: list[dict]) -> list[dict]:
    """DEV order: selections in SELECTION_RUNS order, packs by ID, case types as built."""
    rank = {name: i for i, name in enumerate(SELECTION_RUNS)}
    position = {id(case): i for i, case in enumerate(cases)}
    return sorted(cases, key=lambda c: (rank[c["selection"]], c["case_id"].split(":")[1], position[id(c)]))


# ----------------------------------------------------------------------------- run-2 headline tables
def _rate(errors: int, cases: int) -> str:
    return f"{100 * errors / cases:.2f}" if cases else ""


def headline_matrix(scored: list[dict], split_family: bool) -> list[dict]:
    dims = ("selection", "evidence_type", "case_type", "checker") + (("family",) if split_family else ())
    levels = (tuple(SELECTION_RUNS), EVIDENCE_TYPES, HEADLINE_CASE_TYPES, tuple(CHECKERS)) + ((FAMILIES,) if split_family else ())
    grouped = defaultdict(list)
    for row in scored:
        grouped[tuple(row[d] for d in dims)].append(row)
    out = []
    for group in product(*levels):
        meta = dict(zip(dims, group, strict=True))
        rows = grouped[group]
        supported = [r for r in rows if is_supported(r["checker"], r["family"], r["evidence_type"])]
        unsupported = len(rows) - len(supported)
        fully_unsupported = all(not is_supported(meta["checker"], f, meta["evidence_type"])
                                for f in ((meta["family"],) if split_family else FAMILIES))
        record = {**meta, "status": "", "cases": len(supported), "accepted": "", "rejected": "", "errors": "",
                  "error_rate_pct": "", "not_supported_cases": unsupported}
        if fully_unsupported:
            record["status"] = "not supported"
        elif not supported:
            record["status"] = "no cases"
        else:
            accepted, errors = sum(r["accepted"] for r in supported), sum(r["error"] for r in supported)
            record.update(status="scored", accepted=accepted, rejected=len(supported) - accepted,
                          errors=errors, error_rate_pct=_rate(errors, len(supported)))
        out.append(record)
    return out


def headline_aggregates(scored: list[dict]) -> list[dict]:
    out = []
    views = (("headline", HEADLINE_CASE_TYPES), ("diagnostic_with_sibling_account", CASE_TYPES))
    for (view, types), checker, selection, evidence in product(views, CHECKERS, SELECTION_RUNS, EVIDENCE_TYPES):
        rows = [r for r in scored if (r["checker"], r["selection"], r["evidence_type"]) == (checker, selection, evidence)
                and r["case_type"] in types and is_supported(r["checker"], r["family"], r["evidence_type"])]
        true_rows = [r for r in rows if r["truth"]]
        false_rows = [r for r in rows if not r["truth"]]
        fr, fa = sum(r["error"] for r in true_rows), sum(r["error"] for r in false_rows)
        out.append({"view": view, "checker": checker, "selection": selection, "evidence_type": evidence,
                    "status": "scored" if rows else "not supported",
                    "true_cases": len(true_rows), "false_rejects": fr, "false_reject_rate_pct": _rate(fr, len(true_rows)),
                    "false_cases": len(false_rows), "false_accepts": fa, "false_accept_rate_pct": _rate(fa, len(false_rows))})
    return out


HEADLINE_NOTE = """# Run-2 headline tables

Generated by `src/d4s2/case_heldout_r2.py` under `build/spike/PART_D_LOCK.md` (tables rules 2-4).

- `headline_matrix.csv` (primary result) and `headline_matrix_by_family.csv`: checker x case type x
  VALUE/COMPUTED x selection. `sibling_account` is left out (interface-conformance diagnostic only;
  its raw counts stay in `checker_table_by_family.csv`).
- Not supported, with no error rate and no headline denominator: v1.5 x COMPUTED, v2 x ARITHMETIC x
  COMPUTED, v2.1 x VALUE x ARITHMETIC. In the matrix without the family split, such cases are dropped
  from the row and counted in `not_supported_cases`.
- Errors are false accepts for decoys and false rejects for genuine cases.
- `headline_aggregates.csv`: false rejects per true case and false accepts per false case by checker,
  selection and evidence type. View `headline` excludes `sibling_account`; view
  `diagnostic_with_sibling_account` includes it and is not a headline result.
- Every aggregate rate is mix-dependent: changing the proportions of constructed case types changes it
  even when the checker is unchanged. Rates describe constructed synthetic cases, not error rates on
  external audit work.
"""


def write_tables(report: Path, local: Path, cases: list[dict], counts: Counter, exclusions: list[dict]) -> dict:
    cases = order_cases(cases)
    by_id = {c["case_id"]: c for c in cases}
    if len(by_id) != len(cases):
        raise ValueError("duplicate case ID")
    scored = score_cases(cases)
    receipts = case_dev_r2._case_evidence(local, cases, scored)
    _csv(report / "pack_funnel.csv", funnel_rows(counts))
    _csv(report / "pack_exclusions.csv", exclusions or [{"selection": "", "industry": "", "seed": "", "family": "",
                                                          "target_cell": "", "pack_id": "", "status": "none", "reason": ""}])
    _csv(report / "checker_table.csv", _group_report(scored))
    _csv(report / "checker_table_by_family.csv", _group_report(scored, split_family=True))
    _csv(report / "counterexamples.csv", _counterexamples(scored, by_id))
    supported = [r for r in scored if r["error"] is not None and is_supported(r["checker"], r["family"], r["evidence_type"])
                 and r["case_type"] in HEADLINE_CASE_TYPES]
    _csv(report / "headline_counterexamples.csv", _counterexamples(supported, by_id) or [{"checker": "all", "note": "none observed"}])
    _csv(report / "case_receipts.csv", receipts)
    _csv(report / "headline_matrix.csv", headline_matrix(scored, split_family=False))
    _csv(report / "headline_matrix_by_family.csv", headline_matrix(scored, split_family=True))
    _csv(report / "headline_aggregates.csv", headline_aggregates(scored))
    write_text(report / "HEADLINE_NOTES.md", HEADLINE_NOTE)
    summary = {
        "cases": len(cases), "decisions": len(scored),
        "case_ids_sha256": hashlib.sha256("".join(sorted(f"{i}\n" for i in by_id)).encode()).hexdigest(),
        "exclusions": dict(Counter(e["status"] for e in exclusions)),
        "files": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(report.glob("*")) if p.is_file()},
    }
    return summary


def _canonical(rows: list[dict], drop: tuple[str, ...] = ()) -> set[str]:
    return {json.dumps({k: v for k, v in row.items() if k not in drop}, sort_keys=True, ensure_ascii=False) for row in rows}


def _shards(directory: Path, pattern: str) -> list[dict]:
    return [json.loads(line) for path in sorted(directory.glob(pattern))
            for line in path.read_text(encoding="utf-8").splitlines() if line]


# ----------------------------------------------------------------------------- modes
def rehearsal_dev(root: Path) -> dict:
    _check_digest((root / "src/d4s2/solver_displayed.py").read_bytes().replace(b"\r\n", b"\n"),
                  SOLVER_CONTENT_SHA256, "solver_displayed.py")
    out = root / "spike_out" / "part_d_r2_rehearsal"
    if out.exists():
        shutil.rmtree(out)
    report, local = out / "tables", out / "evidence"
    cases, counts, exclusions, cache = [], Counter(), [], {}
    for industry, seed in sorted(manifest_binders(root, "WORLD_MANIFEST_DEV.csv")):
        ctx = BinderContext(root, industry, seed)
        chosen = {"cr06": select(root, ctx, True), "original": select(root, ctx, False)}
        binder_cases, binder_counts, binder_excl = process_binder(root, ctx, chosen, cache)
        cases += binder_cases
        counts += binder_counts
        exclusions += binder_excl
        print(f"rehearsal {industry} {seed}: {len(binder_cases)} cases", flush=True)
    summary = write_tables(report, local, cases, counts, exclusions)

    committed = root / "build" / "spike" / "part_d_dev_r2"
    tables = {name: (root / "build/spike/part_d_dev_r2" / name).read_bytes() == (report / name).read_bytes()
              for name in DEV_TABLES}
    # The committed receipts hold the SHA-256 of every DEV case and decision shard, so equal receipt
    # files mean identical case and decision records in identical order (stronger than order-insensitive).
    receipts_identical = (committed / "dev_case_receipts.csv").read_bytes() == (report / "case_receipts.csv").read_bytes()
    new_cases, new_decisions = _shards(local, "cases_*.jsonl"), _shards(local, "decisions.jsonl")
    dev_local = root / "spike_out" / "checker_r2" / "dev"  # Pai's local DEV evidence, if present
    old_cases = _shards(dev_local, "cases_*.jsonl") if dev_local.is_dir() else new_cases
    old_decisions = _shards(dev_local, "decisions.jsonl") if dev_local.is_dir() else new_decisions
    payload_hashes = {}
    for name in ("PACKS_DEV_CR06_HASHES.csv", "PACKS_DEV_HASHES.csv"):
        with (root / "build/spike" / name).open(encoding="utf-8", newline="") as stream:
            payload_hashes.update({r["pack_id"]: r["payload_sha256"] for r in csv.DictReader(stream)})
    payload_mismatch = sorted(p for p, d in payload_hashes.items()
                              if p in cache and hashlib.sha256(cache[p].encode()).hexdigest() != d)
    checks = {
        "tables_byte_identical": tables,
        "case_and_decision_shard_receipts_identical": receipts_identical,
        "local_dev_evidence_compared": dev_local.is_dir(),
        "case_count": len(new_cases), "decision_count": len(new_decisions),
        "case_ids_identical": {c["case_id"] for c in new_cases} == {c["case_id"] for c in old_cases},
        "case_records_identical": _canonical(new_cases) == _canonical(old_cases),
        "decision_records_identical": _canonical(new_decisions) == _canonical(old_decisions),
        "registered_payloads_rebuilt": sum(p in cache for p in payload_hashes),
        "registered_payloads": len(payload_hashes),
        "payload_sha_mismatches": payload_mismatch,
    }
    checks["passed"] = (all(tables.values()) and receipts_identical and checks["case_count"] == 3707
                        and checks["case_ids_identical"]
                        and checks["case_records_identical"] and checks["decision_records_identical"]
                        and not payload_mismatch)
    receipt = {"mode": "rehearsal-dev", "binders": 20, "checks": checks, "summary": summary,
               "committed_dev_tables": {n: hashlib.sha256((committed / n).read_bytes()).hexdigest() for n in DEV_TABLES}}
    write_text(root / "build" / "spike" / "PART_D_R2_REHEARSAL_RECEIPT.json", json.dumps(receipt, indent=2) + "\n")
    return receipt


class GenerationLog:
    FIELDS = ("attempt", "industry", "seed", "status", "detail", "seconds", "time")

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = path.open("x", encoding="utf-8", newline="")
        self.writer = csv.DictWriter(self.stream, fieldnames=self.FIELDS, lineterminator="\n")
        self.writer.writeheader()
        self._flush()

    def _flush(self) -> None:
        self.stream.flush()
        os.fsync(self.stream.fileno())

    def append(self, **row: Any) -> None:
        self.writer.writerow({**row, "time": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
        self._flush()


def heldout(root: Path) -> dict:
    from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

    from d4s2.gen_keep import run_synthetic_binder_keep

    freeze = verify_freeze(root)
    out = root / "spike_out" / "heldout_r2"
    report = root / "build" / "spike" / "part_d_heldout_r2"
    existing = [p for p in (out, report) if p.exists()]
    existing += [root / "private" / f"{i}_{s}" for i in INDUSTRY_ORDER for s in range(FIRST_SEED, LAST_SEED + 1)
                 if (root / "private" / f"{i}_{s}").exists()]
    if existing:
        raise FileExistsError(f"held-out run 2 already started: {existing}")
    binder_root = out / "binders"
    binder_root.mkdir(parents=True)
    write_text(out / "STARTED.json", json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                                                 "freeze_code_commit": freeze["code_commit"]}, indent=2) + "\n")
    log = GenerationLog(report / "generation_log.csv")
    cases, counts, exclusions, cache, binders = [], Counter(), [], {}, []
    seed, attempt = FIRST_SEED, 0
    for industry in INDUSTRY_ORDER:
        done = 0
        while done < BINDERS_PER_INDUSTRY:
            if seed > LAST_SEED:
                log.append(attempt="", industry=industry, seed="", status="STOPPED",
                           detail=f"seed counter passed {LAST_SEED}", seconds="")
                raise RuntimeError(f"seed counter passed {LAST_SEED}; partial run preserved for review")
            check_seed(seed)
            attempt += 1
            started = time.perf_counter()
            try:
                run_synthetic_binder_keep(
                    SyntheticBinderConfig(industry, seed, binder_root / f"{industry}_{seed}",
                                          run_id=f"pgen1-r2-heldout-{industry}-{seed}"),
                    root / "private", allowed_seed_ranges=("held_out",))
            except Exception as error:  # noqa: BLE001 - every attempt consumes its seed
                log.append(attempt=attempt, industry=industry, seed=seed, status="GENERATION_FAILED",
                           detail=f"{type(error).__name__}: {error}", seconds=f"{time.perf_counter() - started:.1f}")
                seed += 1
                continue
            receipt = sha256_tree(root / "private" / f"{industry}_{seed}")
            log.append(attempt=attempt, industry=industry, seed=seed, status="GENERATED",
                       detail=f"retained_tree_sha256={receipt}", seconds=f"{time.perf_counter() - started:.1f}")
            ctx = BinderContext(root, industry, seed, binder_root=binder_root)
            chosen = {"cr06": select(root, ctx, True), "original": select(root, ctx, False)}
            binder_cases, binder_counts, binder_excl = process_binder(root, ctx, chosen, cache)
            cases += binder_cases
            counts += binder_counts
            exclusions += binder_excl
            binders.append({"industry": industry, "seed": seed, "retained_tree_sha256": receipt})
            print(f"held-out {industry} {seed}: {len(binder_cases)} cases", flush=True)
            done += 1
            seed += 1
    log.stream.close()
    summary = write_tables(report, out / "evidence", cases, counts, exclusions)
    result = {"mode": "heldout", "freeze_code_commit": freeze["code_commit"], "lock_sha256": freeze["lock_sha256"],
              "seeds_used": f"{FIRST_SEED}-{seed - 1}", "generation_attempts": attempt, "binders": binders,
              "summary": summary}
    write_text(report / "RUN_RECEIPT.json", json.dumps(result, indent=2) + "\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--rehearsal-dev", action="store_true")
    mode.add_argument("--write-freeze", action="store_true")
    mode.add_argument("--heldout", action="store_true")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.repo_root.resolve()
    if args.rehearsal_dev:
        receipt = rehearsal_dev(root)
        print(json.dumps(receipt["checks"], indent=2))
        sys.exit(0 if receipt["checks"]["passed"] else 1)
    if args.write_freeze:
        print(json.dumps(write_freeze(root), indent=2))
        return
    result = heldout(root)  # any failure propagates; partial outputs and the log stay for review
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()
