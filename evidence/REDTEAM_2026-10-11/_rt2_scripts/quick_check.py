import time, random, sys
from sim_core import Model, analyse
def run(n, **kw):
    m = Model(**kw); rng = random.Random(1)
    acc = {"cr_rej":0,"positive":0,"ni":0,"sev_ok":0,"cr_and_mme":0}
    dh=0; t0=time.time()
    for _ in range(n):
        tasks,L,sM,sB = m.simulate(rng)
        o = analyse(tasks,L,sM,sB)
        for k in acc: acc[k]+=o[k]
        dh+=o["dcr_hat"]
    return {k:round(v/n,3) for k,v in acc.items()}, round(dh/n,4), round(time.time()-t0,1)
print("illustration-like R2 10pp", run(600, rho=1.0, s_run=0.0, s_inst=0.0, R=2, dcr=0.10))
print("illustration-like R1 10pp", run(600, rho=1.0, s_run=0.0, s_inst=0.0, R=1, dcr=0.10))
print("illustration-like R2 20pp", run(600, rho=1.0, s_run=0.0, s_inst=0.0, R=2, dcr=0.20))
print("realistic R2 10pp f0", run(600, dcr=0.10))
print("realistic R2 10pp f.06", run(600, dcr=0.10, f=0.06))
