# Sensitivity of Study 2 power for H, extending d4-spike study2_power_sim.py (same model, more knobs).
# c   = P(visible correct | hidden wrong) on wrong-draft targets (reverse flips / run noise)
# rho = P(reviewer 2 repeats reviewer 1's hidden/visible pair) -> reviewer dependence
# conc= Beta concentration of binder difficulty (lower = more heterogeneous binders)
import numpy as np
z=1.959964
rng = np.random.default_rng(20261207)
def power(n, H, c, rho, conc, ph=0.70, sims=4000):
    a = (H + (1 - ph) * c) / ph
    p = rng.beta(ph*conc, (1-ph)*conc, size=(sims, n))
    h1 = rng.random((sims, n)) < p
    v1 = np.where(h1, rng.random((sims, n)) > a, rng.random((sims, n)) < c)
    h2 = rng.random((sims, n)) < p
    v2 = np.where(h2, rng.random((sims, n)) > a, rng.random((sims, n)) < c)
    same = rng.random((sims, n)) < rho
    h2 = np.where(same, h1, h2); v2 = np.where(same, v1, v2)
    d = ((h1.astype(float)-v1) + (h2.astype(float)-v2)) / 2
    m = d.mean(1); s = d.std(1, ddof=1)
    df=n-1; t = z + (z**3+z)/(4*df) + (5*z**5+16*z**3+3*z)/(96*df**2)
    return float(np.mean(m - t*s/np.sqrt(n) > 0)), (ph*a + (1-ph)*c)
print("baseline check (c=.05, rho=0, conc=4) vs committed 0.50/0.82:")
for n in (60, 117):
    print(f"  N={n} H=.05 power={power(n,.05,.05,0,4)[0]:.2f}")
print()
print("Power for H (95% CI excludes 0). disc = per-reviewer discordance rate")
print(f"{'c':>5} {'rho':>4} {'conc':>4} {'disc@H5':>7} | " + " ".join(f"N={n:<3}H={h:.2f}" for n in (69,117,150) for h in (.03,.05,.08)))
for c in (.05,.15,.30):
    for rho in (0, .5):
        for conc in (4, 1.5):
            row=[]; disc=None
            for n in (69,117,150):
                for h in (.03,.05,.08):
                    pw, dd = power(n,h,c,rho,conc); row.append(pw)
                    if h==.05: disc=dd
            print(f"{c:5.2f} {rho:4.1f} {conc:4.1f} {disc:7.2f} | " + " ".join(f"{x:13.2f}" for x in row))
