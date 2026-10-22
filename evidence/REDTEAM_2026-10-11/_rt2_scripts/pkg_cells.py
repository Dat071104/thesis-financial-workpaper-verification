"""Package cells: PILOT(15, K1) + FINAL(22, K=k) pooled, R=3, double PRE, f=0.03; and S-INJ at alpha 0.005/0.0125."""
import random, zlib, json
from multiprocessing import Pool
from sim_core import Model, analyse, injection_sim
def job(a):
    name,kF,d,n,dkr=a
    mP=Model(G=15,K=1,R=3,f=0.03,cohort="double",dcr=d,dkr=dkr)
    mF=Model(G=22,K=kF,R=3,f=0.03,cohort="double",dcr=d,dkr=dkr)
    rng=random.Random(zlib.crc32(f"{name}{d}{dkr}".encode()))
    keys=["cr_rej","cr_and_mme","ni","ni3","sev_ok","positive","pos_no_sev"]
    acc={k:0 for k in keys}
    for _ in range(n):
        t1,L1,s1M,s1B=mP.simulate(rng); t2,L2,s2M,s2B=mF.simulate(rng)
        o=analyse(t1+t2,L1,s1M+s2M,s1B+s2B)
        for k in keys: acc[k]+=o[k]
    return name,d,dkr,{k:round(v/n,3) for k,v in acc.items()}
def inj(a):
    name,J,R,al,d,n=a; rng=random.Random(zlib.crc32(f"{name}{d}".encode()))
    return name,d,round(sum(injection_sim(rng,J=J,R=R,dcr=d,alpha=al) for _ in range(n))/n,3)
if __name__=="__main__":
    jobs=[(f"P15K1+F22K{k}_R3dbl",k,d,2000,dkr) for k in (1,3,5) for d in (0.0,0.05,0.10,0.15,0.20) for dkr in (0.0,-0.01)]
    ij=[(f"INJ_J{J}_R2_a{al}",J,2,al,d,3000) for J in (6,8) for al in (0.005,0.0125,0.025) for d in (0.05,0.10,0.15,0.20)]
    with Pool(18) as p:
        for r in sorted(p.map(job,jobs)): print(r)
        for r in sorted(p.map(inj,ij)): print(r)
