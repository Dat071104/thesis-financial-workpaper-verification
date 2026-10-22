"""Mid-p vs conventional exact sign-flip: size and power (stdlib, multiprocessing)."""
import random, zlib, json
from multiprocessing import Pool
from sim_core import Model
def sf(vals):
    a=[abs(v) for v in vals if v]; T=sum(v for v in vals if v); n=len(a)
    if n==0: return 1.0,1.0
    dist={0:1}
    for x in a:
        nd={}
        for s,c in dist.items():
            nd[s+x]=nd.get(s+x,0)+c; nd[s-x]=nd.get(s-x,0)+c
        dist=nd
    N=2**n; ge=sum(c for s,c in dist.items() if s>=T); eq=dist.get(T,0)
    return ge/N, (ge-0.5*eq)/N
def job(a):
    name,kw,d,n=a; m=Model(**dict(kw,dcr=d)); rng=random.Random(zlib.crc32(f"{name}{d}".encode()))
    c=mp=0
    for _ in range(n):
        t,L,_,_=m.simulate(rng); p,pm=sf([x[0] for x in t]); c+=p<=0.025; mp+=pm<=0.025
    return name,d,round(c/n,3),round(mp/n,3)
if __name__=="__main__":
    cells={"K1R2_f03":dict(R=2,f=0.03),"K1R1_f03":dict(R=1,f=0.03),"K3R3dbl_f03":dict(K=3,R=3,f=0.03,cohort="double")}
    jobs=[(n,k,d,3000) for n,k in cells.items() for d in (0.0,0.10,0.20)]
    with Pool(9) as p:
        for r in sorted(p.map(job,jobs)): print(r)
