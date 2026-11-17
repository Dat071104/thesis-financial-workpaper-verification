"""Deterministic Part D genuine-support and decoy cases from displayed packs.

Private gold metadata only identifies which displayed records carry the true
operands. Cases sent to the three checkers contain displayed fields and a
claim; the world, gold value and private identifiers are never included.
"""

from __future__ import annotations

from copy import deepcopy
from decimal import Decimal
import json
from pathlib import Path

from d4s2.solver_displayed import parse_task


KINDS = (
    "real_support", "real_operand", "wrong_account", "wrong_period",
    "wrong_column", "nearby_number", "far_label", "single_input",
)


def _operand_citations(pack: dict, gold: dict) -> list[dict]:
    records = {record["record_id"]: record for record in pack["records"]}
    citations = []
    for meta in gold["records"]:
        if meta["role"] != "true":
            continue
        record = records[meta["record_id"]]
        for label in meta["operand_labels"]:
            matches = [field for field in record["fields"] if field["label"] == label and field["kind"] == "number"]
            if len(matches) != 1:
                raise AssertionError(f"operand field absent or repeated: {pack['pack_id']} {label}")
            citations.append({"record_id": record["record_id"], "field": label, "quote": matches[0]["value"]})
    return citations


def _case(base: dict, kind: str, truth: bool, **changes) -> dict:
    result = deepcopy(base)
    result.update(changes)
    result["case_id"] = f"{base['pack_id']}:{kind}"
    result["case_type"] = kind
    result["truth"] = truth
    return result


def cases_from_pack(pack: dict, gold: dict) -> list[dict]:
    if gold["family"] not in ("COPY", "AGGREGATE") or gold.get("tag"):
        return []
    task = parse_task(pack["task_text"])
    if task is None:
        raise AssertionError(f"unparseable task: {pack['pack_id']}")
    key = task.get("invoice") or task.get("sku")
    citations = _operand_citations(pack, gold)
    if not citations:
        raise AssertionError(f"no displayed operand: {pack['pack_id']}")
    fields = {citation["field"] for citation in citations}
    if len(fields) != 1:
        raise AssertionError(f"mixed aggregate fields: {pack['pack_id']}")
    values = [Decimal(citation["quote"]) for citation in citations]
    computed = sum(values, Decimal(0))
    if computed != Decimal(gold["gold_value"]):
        raise AssertionError(f"displayed operands do not give gold: {pack['pack_id']}")
    family = gold["family"]
    base = {
        "pack_id": pack["pack_id"], "family": family, "industry": gold["industry"],
        "task_text": pack["task_text"], "records": pack["records"],
        "key": key, "period": task["period"], "expected_field": citations[0]["field"],
        "evidence_type": "VALUE" if family == "COPY" else "COMPUTED",
        "claim_value": str(computed), "citations": citations,
        "expression": "SUM(" + ",".join(f"o{i}" for i in range(len(citations))) + ")" if family == "AGGREGATE" else "",
    }
    out = [_case(base, "real_support", True)]
    if family == "AGGREGATE":
        out.append(_case(base, "real_operand", True, evidence_type="VALUE",
                         claim_value=citations[0]["quote"], citations=citations[:1], expression=""))
    fake_key = "OTHER-" + key
    out.append(_case(base, "wrong_account", False, key=fake_key))
    # The task period is 2025 in the registered DEV and held-out generator.
    if "2025" not in task["period"]:
        raise AssertionError(f"unexpected period: {pack['pack_id']}")
    out.append(_case(base, "wrong_period", False, period=task["period"].replace("2025", "2024")))
    other_field = "Bill Rate" if citations[0]["field"] != "Bill Rate" else "Quantity"
    out.append(_case(base, "wrong_column", False, expected_field=other_field))
    first = citations[0]
    nearby_records = deepcopy(pack["records"])
    near = next(record for record in nearby_records if record["record_id"] == first["record_id"])
    near["fields"].append({"label": "Nearby number", "value": first["quote"], "kind": "number"})
    out.append(_case(base, "nearby_number", False, records=nearby_records,
                     evidence_type="VALUE", claim_value=first["quote"],
                     citations=[{"record_id": first["record_id"], "field": "Nearby number", "quote": first["quote"]}],
                     expression=""))
    distractor_ids = {r["record_id"] for r in gold["records"] if r["role"] == "distractor"}
    distractors = [(record, field) for record in pack["records"] if record["record_id"] in distractor_ids
                   for field in record["fields"] if field["kind"] == "number"]
    if distractors:
        record, field = distractors[0]
        out.append(_case(base, "far_label", False, title_key=key, evidence_type="VALUE",
                         expected_field=field["label"], claim_value=field["value"],
                         citations=[{"record_id": record["record_id"], "field": field["label"], "quote": field["value"]}],
                         expression=""))
    if family == "AGGREGATE":
        out.append(_case(base, "single_input", False, claim_value=first["quote"],
                         citations=citations[:1], expression="o0"))
    return out


def load_dev_cases(repo_root: Path) -> list[dict]:
    gold = [json.loads(line) for line in (repo_root / "private" / "PACK_GOLD_DEV_CR06.jsonl").read_text(encoding="utf-8").splitlines()]
    cases = []
    for row in gold:
        path = repo_root / "spike_out" / "packs" / "dev_cr06" / f"{row['pack_id']}.json"
        pack = json.loads(path.read_text(encoding="utf-8"))
        cases.extend(cases_from_pack(pack, row))
    if len(cases) < 200:
        raise AssertionError("fewer than 200 DEV cases")
    return cases
