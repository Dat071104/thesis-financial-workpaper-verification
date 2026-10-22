"""RT2 power simulation core (pure standard library, no numpy).

Model (all INFERENCE, stated in RT2_METHOD_POWER.md section 2):
  * G tasks; K W0 instances per task (K=1 official only; K>1 = AUG); criteria per
    instance ~ round(N(11.8, 3)) (533/45 = 11.84); true FAIL count per instance ~
    NegBin(mean 1.55, size 3)  -> P(0 FAIL) ~= 0.29 (13/45 strict pass in FAB paper).
  * Criterion is LLM-judged with prob 0.65 (346/533 LLM-declared, PREP-1); the rest
    are deterministic (no judge noise).
  * Correction of a true error by arm X in run r:
        logit p = mu_X + u_task + u_inst + s_crit*(sqrt(rho)*s_j + sqrt(1-rho)*w_jX) + b_{X,r}
    rho = correlation of error 'fixability' between arms (rho=1: both arms find the
    same errors easy; rho<1: discordant mechanisms, e.g. reconstruction vs review).
  * Corruption of a true PASS criterion: logit k = kappa_X + c_task + g_{X,r}.
  * Judge noise: consensus label flipped w.p. f independently at PRE and at each POST
    re-scoring (LLM criteria only).  POST re-scoring happens if the arm changed the
    truth of that criterion, otherwise with prob q_X (q=1: symmetric full re-judge;
    q<1: fingerprint inheritance -> label copied from PRE).
  * Cohort: z0_obs = 0 (CR) / z0_obs = 1 (KR).  'double' cohort = FAIL (PASS) in two
    independent PRE scorings.
Analysis = plan section 8.1: d_t = sum over cohort of (mean_r zM - mean_r zB);
ΔCR = Σd/Σe; one-sided exact sign-flip test (ties counted, p = P(T* >= T)).
"""
import math
import random
from statistics import NormalDist

ND = NormalDist()
Z975 = ND.inv_cdf(0.975)


def logistic(x):
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


_GRID = None


def _grid():
    global _GRID
    if _GRID is None:
        n = 4001
        zs = [-8 + 16 * i / (n - 1) for i in range(n)]
        ws = [math.exp(-0.5 * z * z) for z in zs]
        s = sum(ws)
        _GRID = (zs, [w / s for w in ws])
    return _GRID


def mean_logistic(mu, sd):
    zs, ws = _grid()
    return sum(w * logistic(mu + sd * z) for z, w in zip(zs, ws))


def calibrate(target, sd):
    lo, hi = -15.0, 15.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if mean_logistic(mid, sd) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def nb_draw(rng, mean, size):
    lam = rng.gammavariate(size, mean / size)
    # Poisson via inversion (lam small)
    L = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= rng.random()
        if p <= L:
            return k
        k += 1


def signflip_p_upper(vals):
    """Exact one-sided p = P(sum eps*v >= sum v) for integer vals (zeros dropped)."""
    a = [abs(v) for v in vals if v != 0]
    T = sum(v for v in vals if v != 0)
    n = len(a)
    if n == 0:
        return 1.0, 0
    dist = {0: 1}
    for x in a:
        nd = {}
        for s, c in dist.items():
            nd[s + x] = nd.get(s + x, 0) + c
            nd[s - x] = nd.get(s - x, 0) + c
        dist = nd
    cnt = sum(c for s, c in dist.items() if s >= T)
    return cnt / (2 ** n), n


def normal_flip_p_lower(xs):
    """Normal approx to sign-flip p = P(T* <= T); T* has var sum x^2."""
    T = sum(xs)
    v = sum(x * x for x in xs)
    if v <= 0:
        return 1.0 if T >= 0 else 0.0
    return ND.cdf(T / math.sqrt(v))


def normal_flip_p_upper(xs):
    T = sum(xs)
    v = sum(x * x for x in xs)
    if v <= 0:
        return 1.0 if T <= 0 else 0.0
    return 1.0 - ND.cdf(T / math.sqrt(v))


DEFAULT = dict(
    G=22, K=1, R=2, R_aug=1,
    crit_mean=11.8, crit_sd=3.0,
    err_mean=1.55, err_size=3.0, err_mean_aug=None,
    cr_b=0.25, dcr=0.10,
    s_task=0.8, s_inst=0.4, s_crit=1.2, s_run=0.5, s_run_m=None, rho=0.3,
    kr_b=0.03, dkr=0.0, s_ktask=0.5, s_krun=1.0,
    f=0.0, p_llm=0.65, q_b=1.0, q_m=1.0,
    cohort="single",
    nim=0.02, mme=0.05, alpha=0.025,
    sev_frac=0.5,
    concentrate=None,  # None or pi: effect only in deterministic class, size dcr/pi there
    restrict_class=False,  # analyse only deterministic criteria
)


class Model:
    def __init__(self, **kw):
        p = dict(DEFAULT)
        p.update(kw)
        self.p = p
        s_run_m = p["s_run_m"] if p["s_run_m"] is not None else p["s_run"]
        sd_b = math.sqrt(p["s_task"] ** 2 + p["s_inst"] ** 2 + p["s_crit"] ** 2 + p["s_run"] ** 2)
        sd_m = math.sqrt(p["s_task"] ** 2 + p["s_inst"] ** 2 + p["s_crit"] ** 2 + s_run_m ** 2)
        self.s_run_m = s_run_m
        self.mu_b = calibrate(p["cr_b"], sd_b)
        if p["concentrate"]:
            pi = p["concentrate"]
            tgt = min(0.95, p["cr_b"] + p["dcr"] / pi)
            self.mu_m_det = calibrate(tgt, sd_m)
            self.mu_m_llm = calibrate(p["cr_b"], sd_m)
        else:
            self.mu_m_det = self.mu_m_llm = calibrate(p["cr_b"] + p["dcr"], sd_m)
        sdk = math.sqrt(p["s_ktask"] ** 2 + p["s_krun"] ** 2)
        self.k_b = calibrate(p["kr_b"], sdk)
        self.k_m = calibrate(max(1e-4, p["kr_b"] + p["dkr"]), sdk)

    def simulate(self, rng, G=None):
        """Return per-task lists for CR and KR plus severity counts."""
        p = self.p
        G = G or p["G"]
        K, R, Ra = p["K"], p["R"], p["R_aug"]
        f, pllm, qb, qm = p["f"], p["p_llm"], p["q_b"], p["q_m"]
        rho = p["rho"]
        sr, sr1 = math.sqrt(rho), math.sqrt(1 - rho)
        sc = p["s_crit"]
        L = R * Ra // math.gcd(R, Ra)
        tasks = []
        sevM = sevB = 0
        self.totM = self.totB = 0
        double = p["cohort"] == "double"
        restrict = p["restrict_class"]
        for t in range(G):
            ut = rng.gauss(0, p["s_task"])
            ct = rng.gauss(0, p["s_ktask"])
            d_int = 0  # scaled by L
            d2_int = 0  # sum of squared criterion-level diffs (naive test)
            e_t = 0
            k_int = 0  # corruption diff scaled by L
            n_t = 0
            for i in range(K):
                Ri = R if i == 0 else Ra
                w = L // Ri
                nc = max(5, int(round(rng.gauss(p["crit_mean"], p["crit_sd"]))))
                em = p["err_mean"] if (i == 0 or p["err_mean_aug"] is None) else p["err_mean_aug"]
                E = min(nc, nb_draw(rng, em, p["err_size"]))
                ui = rng.gauss(0, p["s_inst"])
                bB = [rng.gauss(0, p["s_run"]) for _ in range(Ri)]
                bM = [rng.gauss(0, self.s_run_m) for _ in range(Ri)]
                gB = [rng.gauss(0, p["s_krun"]) for _ in range(Ri)]
                gM = [rng.gauss(0, p["s_krun"]) for _ in range(Ri)]
                for j in range(nc):
                    true0 = 0 if j < E else 1
                    llm = rng.random() < pllm
                    if restrict and llm:
                        continue
                    z0 = true0 ^ (1 if (llm and rng.random() < f) else 0)
                    if double:
                        z0b = true0 ^ (1 if (llm and rng.random() < f) else 0)
                        if z0b != z0:
                            continue
                    if true0 == 0:
                        sj = rng.gauss(0, 1)
                        base = ut + ui + sc * sr * sj
                        muM = self.mu_m_llm if llm else self.mu_m_det
                        etaB = self.mu_b + base + sc * sr1 * rng.gauss(0, 1)
                        etaM = muM + base + sc * sr1 * rng.gauss(0, 1)
                    sumB = sumM = 0
                    corB = corM = 0
                    for r in range(Ri):
                        # arm B
                        if true0 == 0:
                            ta = 1 if rng.random() < logistic(etaB + bB[r]) else 0
                        else:
                            ta = 0 if rng.random() < logistic(self.k_b + ct + gB[r]) else 1
                            if ta == 0:
                                corB += 1
                        if not llm:
                            ob = ta
                        elif ta != true0 or rng.random() < qb:
                            ob = ta ^ (1 if rng.random() < f else 0)
                        else:
                            ob = z0
                        sumB += ob
                        # arm M
                        if true0 == 0:
                            ta = 1 if rng.random() < logistic(etaM + bM[r]) else 0
                        else:
                            ta = 0 if rng.random() < logistic(self.k_m + ct + gM[r]) else 1
                            if ta == 0:
                                corM += 1
                        if not llm:
                            om = ta
                        elif ta != true0 or rng.random() < qm:
                            om = ta ^ (1 if rng.random() < f else 0)
                        else:
                            om = z0
                        sumM += om
                    # severity: true corruptions, human-confirmed, severe w.p. sev_frac
                    self.totB += corB
                    self.totM += corM
                    for _ in range(corB):
                        if rng.random() < p["sev_frac"]:
                            sevB += 1
                    for _ in range(corM):
                        if rng.random() < p["sev_frac"]:
                            sevM += 1
                    if z0 == 0:
                        d_int += w * (sumM - sumB)
                        d2_int += (w * (sumM - sumB)) ** 2
                        e_t += 1
                    else:
                        # corruption indicator = 1 - obs ; diff M - B
                        k_int += w * ((Ri - sumM) - (Ri - sumB))
                        n_t += 1
            tasks.append((d_int, e_t, k_int, n_t, d2_int))
        return tasks, L, sevM, sevB


def analyse(tasks, L, sevM, sevB, nim=0.02, mme=0.05, alpha=0.025):
    d = [x[0] for x in tasks]
    e = [x[1] for x in tasks]
    k = [x[2] for x in tasks]
    n = [x[3] for x in tasks]
    Se, Sn = sum(e), sum(n)
    out = {}
    dcr_hat = (sum(d) / L) / Se if Se else 0.0
    p_cr, nz = signflip_p_upper(d)
    out["cr_rej"] = p_cr <= alpha
    out["nz"] = nz
    out["dcr_hat"] = dcr_hat
    # UB(ΔCR) < MME  (normal approx to sign-flip of d - mme*e)
    xs = [di / L - mme * ei for di, ei in zip(d, e) if ei > 0]
    out["ub_below_mme"] = normal_flip_p_lower(xs) <= alpha
    # KR
    dkr_hat = (sum(k) / L) / Sn if Sn else 0.0
    out["dkr_hat"] = dkr_hat
    p_harm, _ = signflip_p_upper(k)
    out["harm"] = p_harm <= alpha
    xs = [ki / L - nim * ni for ki, ni in zip(k, n) if ni > 0]
    out["ni"] = normal_flip_p_lower(xs) <= alpha
    for nm, mg in (("ni3", 0.03), ("ni5", 0.05)):
        xs = [ki / L - mg * ni for ki, ni in zip(k, n) if ni > 0]
        out[nm] = normal_flip_p_lower(xs) <= alpha
    # naive criterion-level test ignoring clustering
    d2 = sum(x[4] for x in tasks)
    out["naive_rej"] = (sum(d) / math.sqrt(d2) > Z975) if d2 > 0 else False
    out["sev_ok"] = sevM <= sevB
    out["positive"] = (not out["harm"]) and out["cr_rej"] and dcr_hat >= mme and out["ni"] and out["sev_ok"]
    out["pos_no_sev"] = (not out["harm"]) and out["cr_rej"] and dcr_hat >= mme and out["ni"]
    out["cr_and_mme"] = out["cr_rej"] and dcr_hat >= mme
    if out["harm"]:
        lab = "HARM"
    elif out["positive"]:
        lab = "POSITIVE"
    elif out["ub_below_mme"]:
        lab = "NNMG"
    else:
        lab = "INCONCLUSIVE"
    out["label"] = lab
    return out


def cluster_t(tasks, L, df_table=None):
    """Ratio estimator with CR1 cluster-robust SE, t_{G-1} one-sided 0.025."""
    rows = [(x[0] / L, x[1]) for x in tasks if x[1] > 0]
    G = len(rows)
    if G < 3:
        return False
    Se = sum(e for _, e in rows)
    est = sum(d for d, _ in rows) / Se
    res = [d - est * e for d, e in rows]
    var = G / (G - 1) * sum(r * r for r in res) / (Se * Se)
    if var <= 0:
        return est > 0
    tcrit = TCRIT.get(G - 1, 2.0 if G - 1 > 40 else 2.2)
    return est / math.sqrt(var) > tcrit


TCRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179,
         13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093,
         20: 2.086, 21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060, 26: 2.056,
         27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042, 31: 2.040, 32: 2.037, 33: 2.035,
         34: 2.032, 35: 2.030, 36: 2.028, 37: 2.026, 38: 2.024, 39: 2.023, 40: 2.021}


def injection_sim(rng, G=22, J=4, R=2, cr_b=0.40, dcr=0.10, s_task=0.8, s_crit=1.0,
                  s_run=0.5, rho=0.5, alpha=0.025, cache={}):
    key = (cr_b, dcr, s_task, s_crit, s_run)
    if key not in cache:
        sd = math.sqrt(s_task ** 2 + s_crit ** 2 + s_run ** 2)
        cache[key] = (calibrate(cr_b, sd), calibrate(cr_b + dcr, sd))
    mu_b, mu_m = cache[key]
    sr, sr1 = math.sqrt(rho), math.sqrt(1 - rho)
    d = []
    for t in range(G):
        ut = rng.gauss(0, s_task)
        bB = [rng.gauss(0, s_run) for _ in range(R)]
        bM = [rng.gauss(0, s_run) for _ in range(R)]
        dt = 0
        for j in range(J):
            sj = rng.gauss(0, 1)
            eB = mu_b + ut + s_crit * (sr * sj + sr1 * rng.gauss(0, 1))
            eM = mu_m + ut + s_crit * (sr * sj + sr1 * rng.gauss(0, 1))
            for r in range(R):
                dt += (1 if rng.random() < logistic(eM + bM[r]) else 0) - \
                      (1 if rng.random() < logistic(eB + bB[r]) else 0)
        d.append(dt)
    p, _ = signflip_p_upper(d)
    return p <= alpha
