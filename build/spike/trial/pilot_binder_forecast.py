"""Binder-level view of the Q5 pilot: per DEV binder (industry, seed) and preparer,
how many piloted cells and how many WRONG_VALUE outcomes. Prints counts only (no gold,
no values). Uses the frozen scorer's classify()."""
import json
import sys
from collections import defaultdict
from pathlib import Path

root = Path(sys.argv[1])
sys.path.insert(0, str(root / "src"))
from d4s2.part_e_scorer import classify  # noqa: E402

gold = {}
for line in (root / "private/PART_E_TRIAL_GOLD.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(line)
    gold[r["trial_id"]] = r
public = {}
for line in (root / "spike_out/part_e/public_packs.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(line)
    public[r["trial_id"]] = r
manifest = json.loads((root / "build/spike/trial/TRIAL_MANIFEST.json").read_text(encoding="utf-8"))
seed_of = {it["trial_id"]: (it["industry"], it["seed"], it["family"]) for it in manifest["items"]}

cells = defaultdict(lambda: defaultdict(list))  # (industry, seed) -> preparer -> [(family, outcome)]
for line in (root / "spike_out/part_e/pilot_q5b/responses.jsonl").read_text(encoding="utf-8").splitlines():
    resp = json.loads(line)
    tid = resp["trial_id"]
    known = {rec["record_id"] for rec in public[tid]["pack"]["records"]}
    outcome = classify(resp["response_text"], gold[tid], known)
    ind, seed, fam = seed_of[tid]
    cells[(ind, seed)][resp["model_key"]].append((fam, outcome))

print("industry seed | n_cells famlist | A_wrong B_wrong | any_A any_B any_AB")
tot = defaultdict(int)
for (ind, seed) in sorted(cells):
    a = cells[(ind, seed)]["preparer_a"]
    b = cells[(ind, seed)]["preparer_b"]
    fams = "".join(sorted(f[0] for f, _ in a))
    aw = sum(o == "WRONG_VALUE" for _, o in a)
    bw = sum(o == "WRONG_VALUE" for _, o in b)
    print(f"{ind[:5]} {seed} | {len(a)} {fams} | {aw} {bw} | {int(aw>0)} {int(bw>0)} {int(aw+bw>0)}")
    tot[(ind, "binders")] += 1
    tot[(ind, "cells")] += len(a)
    tot[(ind, "anyA")] += aw > 0
    tot[(ind, "anyB")] += bw > 0
    tot[(ind, "anyAB")] += (aw + bw) > 0
print()
for ind in ("manufacturing", "staffing_services"):
    n = tot[(ind, "binders")]
    print(f"{ind}: binders={n} mean_cells={tot[(ind,'cells')]/n:.1f} "
          f"anyA={tot[(ind,'anyA')]}/{n} anyB={tot[(ind,'anyB')]}/{n} anyAB={tot[(ind,'anyAB')]}/{n}")
