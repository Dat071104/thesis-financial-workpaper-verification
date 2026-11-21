"""Read the registered Part D DEV inputs without opening retained worlds or gold."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

from d4s2 import packs
from d4s2.case_builder_r2 import cases_from_match
from d4s2.delivered import read_table, render_value
from d4s2.pack_run import payload_text
from d4s2.selection import manifest_binders
from d4s2.solver_displayed import solve_pack

SOLVER_CONTENT_SHA256 = "dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86"
SELECTION_RUNS = {
    "cr06": ("SECONDARY_CR06", "PACKS_DEV_CR06_HASHES.csv"),
    "original": ("PRIMARY", "PACKS_DEV_HASHES.csv"),
}


def _rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def _check_digest(data: bytes, expected: str, label: str) -> None:
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {label}")


class DeliveredTables:
    def __init__(self, binder: Path, industry: str):
        self.tables = {
            name: read_table(binder, spec.document, spec.sheet, spec.required, spec.key_label, spec.key_regex)
            for name, spec in packs.SPECS[industry].items() if name in {"INV", "SHIP", "DETAIL"}
        }
        self._token_cache: dict = {}

    def tokens(self, name, row, profile):
        return packs.BinderContext.tokens(self, name, row, profile)


def _original_payloads(root: Path, missing: dict[str, str]) -> dict[str, bytes]:
    """Recover missing registered payloads by ID and verify each against its published digest."""
    recovered = {}
    for industry, seed in manifest_binders(root, "WORLD_MANIFEST_DEV.csv"):
        family = "COPY" if industry == "manufacturing" else "ARITHMETIC"
        profiles = packs.PROFILES[(industry, family)]
        ctx = DeliveredTables(root / "spike_out" / "dev" / f"{industry}_{seed}", industry)
        inv = ctx.tables["INV"]
        label = packs.TARGET_LABEL[(industry, family)]
        for row in inv.rows:
            candidate = {"industry": industry, "seed": seed, "family": family, "target_cell": row.cells[label].coordinate}
            pack_id = packs.pack_id_for(candidate)
            if pack_id not in missing:
                continue
            key = str(row.cells[inv.key_label].value)
            if family == "COPY":
                true_rows = [("SHIP", ctx.tables["SHIP"].by_key[key][0])]
            else:
                true_rows = [("INV", row), ("DETAIL", ctx.tables["DETAIL"].by_key[key][0])]
            plan = packs.Plan(key, "INV", row, true_rows, [], None, {})
            members = true_rows + [(name, other) for name, other, _ in packs.pick_distractors(ctx, candidate, plan, pack_id)]
            members.sort(key=lambda entry: packs.stable_hash(pack_id, "order", entry[0], entry[1].number))
            slots = {
                slot: render_value(row.cells[display].value)[1]
                for slot, display in (
                    ("invoice", "Invoice"), ("customer", "Customer"),
                    ("invoice_date", "Invoice date"), ("description", "Goods/services"),
                )
            }
            payload = {
                "pack_id": pack_id,
                "task_text": packs.TEMPLATES[(industry, family)].format(register=inv.stem, period=inv.period, **slots),
                "records": [
                    packs.render_record(ctx.tables[name], member, profiles[name], f"r{i}")
                    for i, (name, member) in enumerate(members, 1)
                ],
            }
            data = payload_text(payload).encode("utf-8")
            _check_digest(data, missing[pack_id], pack_id)
            recovered[pack_id] = data
    if set(recovered) != set(missing):
        raise ValueError(f"Could not recover registered original payloads: {sorted(set(missing) - set(recovered))}")
    return recovered


def load_dev_cases(root: Path) -> tuple[list[dict], list[dict]]:
    solver_path = root / "src" / "d4s2" / "solver_displayed.py"
    _check_digest(solver_path.read_bytes().replace(b"\r\n", b"\n"), SOLVER_CONTENT_SHA256, solver_path.name)
    spec = root / "build" / "spike"
    audit = _rows(spec / "SOLVABILITY_PER_PACK.csv")
    pack_dir = root / "spike_out" / "packs" / "dev_cr06"
    if not pack_dir.is_dir():
        raise FileNotFoundError("Missing registered DEV public CR-06 pack directory")
    verified = {}
    cases, funnel = [], []
    for selection, (run_id, hash_file) in SELECTION_RUNS.items():
        manifest = {row["pack_id"]: row["payload_sha256"] for row in _rows(spec / hash_file)}
        registered = {row["pack_id"]: row for row in audit if row["run"] == run_id}
        if manifest.keys() != registered.keys():
            raise ValueError(f"DEV {selection} manifest and frozen audit IDs differ")
        if selection == "original":
            # Reuse exact CR-06 payload bytes for the cells shared across selections.
            verified.update(_original_payloads(root, {pid: digest for pid, digest in manifest.items() if pid not in verified}))
        counts = Counter()
        for pack_id, digest in sorted(manifest.items()):
            data = verified[pack_id] if pack_id in verified else (pack_dir / f"{pack_id}.json").read_bytes()
            _check_digest(data, digest, pack_id)
            verified[pack_id] = data
            pack = json.loads(data)
            result = solve_pack(pack)
            row = registered[pack_id]
            category = row["class"]
            required_status = {"SOLVED_MATCH": "ANSWER", "SOLVED_MISMATCH": "ANSWER", "AMBIGUOUS": "AMBIGUOUS", "NO_FIT": "NO_FIT"}
            if result["pack_id"] != pack_id or result["status"] != required_status.get(category):
                raise ValueError(f"Frozen solver result conflicts with the published DEV audit: {pack_id}")
            counts[(row["industry"], row["family"], row["tag"], category)] += 1
            if category == "SOLVED_MATCH" and row["tag"] != "ARITHMETIC_DEGENERATE":
                cases.extend(cases_from_match(pack, result, selection, row["industry"], row["family"]))
        funnel.extend(
            {"selection": selection, "industry": industry, "family": family, "tag": tag,
             "solver_class": category, "packs": count}
            for (industry, family, tag, category), count in sorted(counts.items())
        )
    return cases, funnel
