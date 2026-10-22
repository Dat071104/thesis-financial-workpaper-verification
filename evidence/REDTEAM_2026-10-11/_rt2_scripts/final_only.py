# FINAL-only confirmatory configs (Sol S2-01). Simplified two-arm model of RT2 v1 (alpha .025, no route selection, no alpha graph).
import random, json
from sim_core import Model, analyse
cfgs = {"F_K1R2_plan": dict(R=2), "F_K1R3_double": dict(R=3, cohort="double"),
        "F_K3R3_double": dict(K=3, R=3, cohort="double"), "F_K5R3_double": dict(K=5, R=3, cohort="double")}
out = {}
for name, kw in cfgs.items():
    row = {}
    for i, d in enumerate((0.0, 0.10, 0.15, 0.20)):
        m = Model(f=0.03, dcr=d, **kw); rng = random.Random(9000 + 10*i + len(name)); n = 1500
        acc = {"cr_rej": 0, "pos_no_sev": 0, "ni": 0}
        for _ in range(n):
            o = analyse(*m.simulate(rng))
            for k in acc: acc[k] += o[k]
        row[str(d)] = {k: round(v/n, 3) for k, v in acc.items()}
    out[name] = row; print(name, row, flush=True)
json.dump(out, open("final_only_results.json", "w"), indent=1)
