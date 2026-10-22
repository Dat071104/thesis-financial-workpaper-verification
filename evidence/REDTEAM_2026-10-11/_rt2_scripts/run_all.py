"""RT2 grid runner. Usage: python run_all.py [nsim]   -> writes results.json
Pure stdlib + multiprocessing. Seeds are deterministic per cell (zlib.crc32 of name)."""
import json
import math
import random
import sys
import time
import zlib
from multiprocessing import Pool
from statistics import NormalDist

from sim_core import Model, analyse, signflip_p_upper, injection_sim, cluster_t

ND = NormalDist()
NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
DELTAS = [0.0, 0.05, 0.10, 0.15, 0.20]

REAL = dict(rho=0.3, s_run=0.5)  # 'realistic' defaults already in DEFAULT

MAIN = {
    # name: params
    "A01_illustration_rho1_norun_K1R2_f0": dict(rho=1.0, s_run=0.0, s_inst=0.0, R=2, f=0.0),
    "A02_K1R1_f0": dict(R=1, f=0.0),
    "A03_K1R2_f0": dict(R=2, f=0.0),
    "A04_K1R2_f03": dict(R=2, f=0.03),
    "A05_K1R2_f06": dict(R=2, f=0.06),
    "A06_K1R3_f03": dict(R=3, f=0.03),
    "A07_K1R4_f03": dict(R=4, f=0.03),
    "A08_K2R2_f03": dict(K=2, R=2, f=0.03),
    "A09_K3R2_f03": dict(K=3, R=2, f=0.03),
    "A10_K5R2_f03": dict(K=5, R=2, f=0.03),
    "A11_pool37_K1R2_f03": dict(G=37, R=2, f=0.03),
    "A12_K1R2_f03_doublePRE": dict(R=2, f=0.03, cohort="double"),
    "A13_K1R2_f06_doublePRE": dict(R=2, f=0.06, cohort="double"),
    "A14_K1R2_f03_concentrated_overall": dict(R=2, f=0.03, concentrate=0.35),
    "A15_K1R2_f03_concentrated_restricted": dict(R=2, f=0.03, concentrate=0.35, restrict_class=True),
    "A16_K1R2_f03_uniform_restricted": dict(R=2, f=0.03, restrict_class=True),
    "A17_PKG_K3R3_double_f03": dict(K=3, R=3, f=0.03, cohort="double"),
    "A18_PKG_K5R3_double_f03": dict(K=5, R=3, f=0.03, cohort="double"),
    "A19_PKG_pool37_K3R3_double_f03": dict(G=37, K=3, R=3, f=0.03, cohort="double"),
    "A20_K3R2_f03_aug_err2.5": dict(K=3, R=2, f=0.03, err_mean_aug=2.5),
    "A21_K1R2_f03_rho1": dict(R=2, f=0.03, rho=1.0),
    "A22_K1R2_f03_KRsafer1pp": dict(R=2, f=0.03, dkr=-0.01),
    "A23_K3R3_double_f03_KRsafer1pp": dict(K=3, R=3, f=0.03, cohort="double", dkr=-0.01),
}

# fingerprint-gating bias (asymmetric re-judging)
BIAS = {
    "C01_sym_f03": dict(R=2, f=0.03, q_b=1.0, q_m=1.0),
    "C02_gate_f03_qB.6_qM.2": dict(R=2, f=0.03, q_b=0.6, q_m=0.2),
    "C03_sym_f06": dict(R=2, f=0.06, q_b=1.0, q_m=1.0),
    "C04_gate_f06_qB.6_qM.2": dict(R=2, f=0.06, q_b=0.6, q_m=0.2),
}

# KR NI-focused cells (dcr irrelevant -> 0.10)
KR = {}
for dname, d in [("K1R1", dict(R=1)), ("K1R2", dict(R=2)), ("K1R3", dict(R=3)),
                 ("K3R2", dict(K=3, R=2)), ("K5R3", dict(K=5, R=3)), ("pool37R2", dict(G=37, R=2))]:
    for f in (0.0, 0.03, 0.06):
        for dkr in (0.0, -0.01):
            KR[f"B_{dname}_f{f}_dkr{dkr}"] = dict(d, f=f, dkr=dkr, dcr=0.10)


def seed_of(name):
    return zlib.crc32(name.encode()) & 0xFFFFFFFF


def run_main(args):
    name, params, delta, nsim = args
    p = dict(params)
    if "dcr" not in p:
        p["dcr"] = delta
    m = Model(**p)
    rng = random.Random(seed_of(f"{name}|{delta}"))
    keys = ["cr_rej", "cr_and_mme", "ni", "ni3", "ni5", "sev_ok", "positive", "pos_no_sev",
            "harm", "naive_rej", "ub_below_mme"]
    acc = {k: 0 for k in keys}
    acc["clt_rej"] = 0
    labs = {"POSITIVE": 0, "HARM": 0, "NNMG": 0, "INCONCLUSIVE": 0}
    sdh = sdk = 0.0
    nz_le5 = 0
    nerr = npass = 0
    for _ in range(nsim):
        tasks, L, sM, sB = m.simulate(rng)
        o = analyse(tasks, L, sM, sB)
        for k in keys:
            acc[k] += o[k]
        acc["clt_rej"] += cluster_t(tasks, L)
        labs[o["label"]] += 1
        sdh += o["dcr_hat"]
        sdk += o["dkr_hat"]
        nz_le5 += o["nz"] <= 5
        nerr += sum(x[1] for x in tasks)
        npass += sum(x[3] for x in tasks)
    res = {k: v / nsim for k, v in acc.items()}
    res.update({"lab_" + k: v / nsim for k, v in labs.items()})
    res.update(mean_dcr_hat=sdh / nsim, mean_dkr_hat=sdk / nsim, p_nz_le5=nz_le5 / nsim,
               mean_err_cohort=nerr / nsim, mean_pass_cohort=npass / nsim)
    return name, delta, res


def run_seamless(args):
    """Stage 1 = PILOT (15 tasks), stage 2 = FINAL (22). Inverse-normal combination of
    exact sign-flip p-values; stage-1 p Bonferroni-adjusted x n_arms (closed test, selection)."""
    name, s1, s2, delta, nsim, n_arms, futility = args
    m1 = Model(**dict(s1, dcr=delta))
    m2 = Model(**dict(s2, dcr=delta))
    G1, G2 = s1.get("G", 15), s2.get("G", 22)
    w1, w2 = math.sqrt(G1 / (G1 + G2)), math.sqrt(G2 / (G1 + G2))
    rng = random.Random(seed_of(f"{name}|{delta}"))
    rej = rej_fut = g3 = final_only = 0
    for _ in range(nsim):
        t1, L1, _, _ = m1.simulate(rng)
        t2, L2, _, _ = m2.simulate(rng)
        p1, _ = signflip_p_upper([x[0] for x in t1])
        p2, _ = signflip_p_upper([x[0] for x in t2])
        p1a = min(1.0, n_arms * p1)
        z1 = ND.inv_cdf(min(1 - 1e-12, max(1e-12, 1 - p1a)))
        z2 = ND.inv_cdf(min(1 - 1e-12, max(1e-12, 1 - p2)))
        Z = w1 * z1 + w2 * z2
        r = Z >= 1.959964
        e1 = sum(x[1] for x in t1)
        d1 = sum(x[0] for x in t1) / L1 / e1 if e1 else 0
        go = d1 >= 0.10
        rej += r
        rej_fut += r and go
        g3 += go
        final_only += p2 <= 0.025
    return name, delta, dict(comb_rej=rej / nsim, comb_rej_with_G3_binding=rej_fut / nsim,
                             p_G3_pointrule=g3 / nsim, final_only_rej=final_only / nsim,
                             final_only_and_G3=None)


def run_gate(args):
    """G2 (FRESH vs B1, 23 tasks R=1) or G3 (E vs B1, PILOT 15 R=1)."""
    name, params, delta, nsim, kind = args
    m = Model(**dict(params, dcr=delta))
    rng = random.Random(seed_of(f"{name}|{delta}"))
    go = go2 = 0
    sh = 0.0
    for _ in range(nsim):
        tasks, L, sM, sB = m.simulate(rng)
        e = sum(x[1] for x in tasks)
        h = sum(x[0] for x in tasks) / L / e if e else 0
        sh += h
        if kind == "G2":
            p, _ = signflip_p_upper([x[0] for x in tasks])
            go += (h >= 0.10) and (p <= 0.10)
        else:
            go += h >= 0.10
            go2 += (h >= 0.10) and (m.totM <= m.totB)
    return name, delta, dict(p_go=go / nsim, p_go_with_safety=go2 / nsim, mean_hat=sh / nsim)


def run_inj(args):
    name, kw, delta, nsim = args
    rng = random.Random(seed_of(f"{name}|{delta}"))
    rej = sum(injection_sim(rng, dcr=delta, **kw) for _ in range(nsim))
    return name, delta, dict(rej=rej / nsim)


def run_size(args):
    """Type-I checks incl. cluster percentile bootstrap (B=400)."""
    name, params, nsim = args
    m = Model(**dict(params, dcr=0.0))
    rng = random.Random(seed_of(name))
    sf = clt = naive = boot = 0
    for _ in range(nsim):
        tasks, L, sM, sB = m.simulate(rng)
        o = analyse(tasks, L, sM, sB)
        sf += o["cr_rej"]
        naive += o["naive_rej"]
        clt += cluster_t(tasks, L)
        rows = [(x[0] / L, x[1]) for x in tasks]
        G = len(rows)
        ests = []
        for _b in range(400):
            sd = se = 0.0
            for _g in range(G):
                d, e = rows[rng.randrange(G)]
                sd += d
                se += e
            if se > 0:
                ests.append(sd / se)
        ests.sort()
        lb = ests[int(0.025 * len(ests))] if ests else 0
        boot += lb > 0
    return name, 0.0, dict(signflip=sf / nsim, cluster_t=clt / nsim, naive_criterion=naive / nsim,
                           cluster_boot_pct=boot / nsim)


def main():
    t0 = time.time()
    jobs_main = [(n, p, d, NSIM) for n, p in {**MAIN, **BIAS}.items() for d in DELTAS]
    jobs_kr = [(n, p, 0.10, NSIM) for n, p in KR.items()]
    seam = []
    for nm, s1, s2, arms in [
        ("S01_seam_P15R1_F22R2_f03_bonf2", dict(G=15, R=1, f=0.03), dict(G=22, R=2, f=0.03), 2),
        ("S02_seam_P15R2_F22R2_f03_bonf2", dict(G=15, R=2, f=0.03), dict(G=22, R=2, f=0.03), 2),
        ("S03_seam_P15R2_F22R2_f03_onearm", dict(G=15, R=2, f=0.03), dict(G=22, R=2, f=0.03), 1),
        ("S04_seam_P15R3dbl_F22K3R3dbl_f03_bonf2", dict(G=15, R=3, f=0.03, cohort="double"),
         dict(G=22, K=3, R=3, f=0.03, cohort="double"), 2),
    ]:
        for d in DELTAS:
            seam.append((nm, s1, s2, d, NSIM, arms, True))
    gates = []
    for f in (0.0, 0.03, 0.06):
        for qb in (1.0, 0.6, 0.3):
            for d in (0.0, 0.05, 0.10, 0.20):
                gates.append((f"G2_f{f}_qB{qb}", dict(G=23, R=1, f=f, q_b=qb, q_m=1.0), d, NSIM, "G2"))
    for d in DELTAS:
        gates.append(("G3_P15R1_f03", dict(G=15, R=1, f=0.03), d, NSIM, "G3"))
    inj = []
    for J in (4, 8):
        for R in (1, 2):
            for d in DELTAS:
                inj.append((f"INJ_J{J}_R{R}", dict(J=J, R=R), d, NSIM))
    sizes = [(n, p, min(NSIM, 2000)) for n, p in {
        "Z1_baseline_K1R2_f03": dict(R=2, f=0.03),
        "Z2_hetero_null_sM1.5_sB0.3": dict(R=2, f=0.03, s_run=0.3, s_run_m=1.5),
        "Z3_strong_run_effect_s1.2": dict(R=2, f=0.03, s_run=1.2),
        "Z4_K3R2_f03": dict(K=3, R=2, f=0.03),
    }.items()]
    out = {"nsim": NSIM, "main": {}, "kr": {}, "seamless": {}, "gates": {}, "inj": {}, "size": {}}
    with Pool(18) as pool:
        for n, d, r in pool.imap_unordered(run_main, jobs_main + jobs_kr, chunksize=1):
            (out["kr"] if n.startswith("B_") else out["main"]).setdefault(n, {})[str(d)] = r
        for n, d, r in pool.imap_unordered(run_seamless, seam, chunksize=1):
            out["seamless"].setdefault(n, {})[str(d)] = r
        for n, d, r in pool.imap_unordered(run_gate, gates, chunksize=1):
            out["gates"].setdefault(n, {})[str(d)] = r
        for n, d, r in pool.imap_unordered(run_inj, inj, chunksize=1):
            out["inj"].setdefault(n, {})[str(d)] = r
        for n, d, r in pool.imap_unordered(run_size, sizes, chunksize=1):
            out["size"][n] = r
    out["elapsed_s"] = time.time() - t0
    json.dump(out, open("results.json", "w"), indent=1, sort_keys=True)
    print("done", round(out["elapsed_s"], 1), "s")


if __name__ == "__main__":
    main()
