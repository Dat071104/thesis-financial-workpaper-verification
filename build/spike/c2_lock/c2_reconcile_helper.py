"""C2 wave b helper (C2_PLAN.md §7.2). Two commands, run from the d4-spike root:

  python build/spike/c2_lock/c2_reconcile_helper.py make
      Writes C2_RECONCILE_34.csv: only the rows with needs_discussion = yes, both labelers'
      answers side by side, and three empty columns for Dat and Pai to fill together:
      final_status (ANSWERED / UNSURE / UNRESOLVED), final_answer, reason.
      Refuses to overwrite an existing helper file.

  python build/spike/c2_lock/c2_reconcile_helper.py merge [FILLED.csv]
      FILLED.csv defaults to C2_RECONCILE_34_FILLED.csv (the download from C2_RECONCILE.html), or
      C2_RECONCILE_34.csv if that file does not exist. Every column except the three final ones
      must still equal C2_RECONCILE_34.csv, or nothing is written.
      Copies final_status, final_answer and reason from the filled helper into a copy of the
      locked worksheet (C2_RECONCILE_INPUT.csv). Nothing else is changed, and the locked
      worksheet itself is never edited. Then run:
        python -m d4s2.c2_audit reconcile --worksheet build/spike/c2_lock/C2_RECONCILE_INPUT.csv
               --receipt build/spike/c2_lock/C2_LOCK_RECEIPT.json
               --output build/spike/c2_lock/C2_RECONCILED.csv

The helper decides nothing. The 'difference' column is a mechanical comparison of the two
labelers' own answers with the scorer's number normalisation; no key or gold value is read.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from d4s2.c2_audit import WORKSHEET_FIELDS, _normalise_decimal  # noqa: E402

WORKSHEET = HERE / "C2_DISAGREEMENTS.csv"
HELPER = HERE / "C2_RECONCILE_34.csv"
FILLED = HERE / "C2_RECONCILE_34_FILLED.csv"
MERGED = HERE / "C2_RECONCILE_INPUT.csv"
HELPER_FIELDS = ["row", "item", "speaks_first", "difference", "answer_SV1", "answer_SV2",
                 "records_used_SV1", "records_used_SV2", "note_SV1", "note_SV2",
                 "final_status", "final_answer", "reason"]


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write(path, fields, rows):
    with open(path, "x", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def make():
    if HELPER.exists():
        sys.exit(f"STOP: {HELPER.name} already exists; it is never overwritten.")
    out = []
    for r in read(WORKSHEET):
        if r["needs_discussion"] != "yes":
            continue
        a, b = _normalise_decimal(r["answer_a"]), _normalise_decimal(r["answer_b"])
        k = len(out) + 1
        out.append({
            "row": k, "item": r["item"], "speaks_first": "SV2" if k % 2 else "SV1",
            "difference": "format only (same number)" if a is not None and a == b else "VALUE",
            "answer_SV1": r["answer_a"], "answer_SV2": r["answer_b"],
            "records_used_SV1": r["records_used_a"], "records_used_SV2": r["records_used_b"],
            "note_SV1": r["note_a"], "note_SV2": r["note_b"],
            "final_status": "", "final_answer": "", "reason": ""})
    write(HELPER, HELPER_FIELDS, out)
    print(f"WROTE {HELPER.name}: {len(out)} rows to reconcile")


def merge():
    if MERGED.exists():
        sys.exit(f"STOP: {MERGED.name} already exists. Delete it only if the merge must be redone.")
    src = Path(sys.argv[2]) if len(sys.argv) > 2 else (FILLED if FILLED.exists() else HELPER)
    base = {r["item"]: r for r in read(HELPER)}
    filled = {r["item"]: r for r in read(src)}
    if set(filled) != set(base):
        sys.exit(f"STOP: {src.name} does not hold the same {len(base)} items as {HELPER.name}.")
    fixed = [f for f in HELPER_FIELDS if f not in ("final_status", "final_answer", "reason")]
    changed = [i for i in base if any(base[i][f] != filled[i].get(f) for f in fixed)]
    if changed:
        sys.exit(f"STOP: {src.name} changed a locked column for items {' '.join(changed)}.")
    print(f"reading decisions from {src.name}")
    rows, missing = read(WORKSHEET), []
    for r in rows:
        if r["needs_discussion"] != "yes":
            continue
        h = filled.get(r["item"])
        if h is None or not h["final_status"].strip() or not h["reason"].strip():
            missing.append(r["item"])
            continue
        r["final_status"] = h["final_status"].strip().upper()
        r["final_answer"] = h["final_answer"].strip()
        r["reason"] = h["reason"].strip()
    if missing:
        sys.exit(f"STOP: final_status or reason empty for items {' '.join(missing)}. Nothing written.")
    write(MERGED, list(WORKSHEET_FIELDS), rows)
    print(f"WROTE {MERGED.name}. Next: c2_audit reconcile (see the top of this file).")


if __name__ == "__main__":
    {"make": make, "merge": merge}.get((sys.argv[1:] or [""])[0], lambda: sys.exit(__doc__))()
