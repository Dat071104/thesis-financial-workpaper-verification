import numpy as np
from math import sqrt
rng = np.random.default_rng(20261205)

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; h = z*sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h

print("Binder-level eligibility from pilot (both preparers):")
for name, k, n in (("manufacturing", 9, 10), ("staffing", 4, 10)):
    lo, hi = wilson(k, n); print(f"  {name}: {k}/{n}  Wilson95 {lo:.3f}-{hi:.3f}")
lm, hm = wilson(9, 10); ls, hs = wilson(4, 10)
for per in (30, 60, 90):
    print(f"  candidates {per}/industry: point {per*0.9+per*0.4:.0f}, low {per*lm+per*ls:.0f}, high {per*hm+per*hs:.0f}")

def power(n, H, ph=0.70, c=0.05, conc=4.0, R=2, sims=3000):
    # wrong-draft targets: visible correct = (1-a) if hidden correct, c if hidden wrong
    a = (H + (1 - ph) * c) / ph
    hits = 0
    for _ in range(sims):
        p = rng.beta(ph * conc, (1 - ph) * conc, size=n)          # binder difficulty, shared by reviewers
        h = rng.random((n, R)) < p[:, None]
        v = np.where(h, rng.random((n, R)) > a, rng.random((n, R)) < c)
        d = (h.astype(float) - v.astype(float)).mean(axis=1)
        m, s = d.mean(), d.std(ddof=1)
        if s == 0:
            hits += m > 0; continue
        hits += (m - 1.984 * s / sqrt(n)) > 0                         # two-sided 95% CI excludes 0
    return hits / sims

print("\nPower for H (two reviewers, binder-level paired, 95% CI excludes 0); hidden acc 0.70:")
print("  n_binders  " + "  ".join(f"H={h:.2f}" for h in (0.05, 0.08, 0.10, 0.15, 0.20)))
for n in (40, 60, 78, 90, 117):
    print(f"  {n:9d}  " + "  ".join(f"{power(n, h):6.2f}" for h in (0.05, 0.08, 0.10, 0.15, 0.20)))
