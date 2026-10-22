import json
r = json.load(open("results.json"))
D = ["0.0","0.05","0.1","0.15","0.2"]
def row(name, key, src="main"):
    c = r[src][name]
    return " | ".join(f"{c[d][key]:.3f}" for d in D)
print("nsim", r["nsim"])
print("\n## MAIN: cr_rej (LB>0) per delta 0/5/10/15/20")
for n in sorted(r["main"]):
    print(f"{n:45s} | {row(n,'cr_rej')}")
print("\n## MAIN: positive (full label)")
for n in sorted(r["main"]):
    print(f"{n:45s} | {row(n,'positive')}")
print("\n## MAIN: pos_no_sev")
for n in sorted(r["main"]):
    print(f"{n:45s} | {row(n,'pos_no_sev')}")
print("\n## MAIN: cluster-t / naive rej")
for n in sorted(r["main"]):
    print(f"{n:45s} | CLT {row(n,'clt_rej')} || NAIVE {row(n,'naive_rej')}")
print("\n## MAIN at delta=0.10: ni, ni3, ni5, sev_ok, mean_dcr_hat, mean_dkr_hat, p_nz_le5, err, pass, labels")
for n in sorted(r["main"]):
    c = r["main"][n]["0.1"]
    print(f"{n:45s} ni={c['ni']:.3f} ni3={c['ni3']:.3f} ni5={c['ni5']:.3f} sev={c['sev_ok']:.3f} dhat={c['mean_dcr_hat']:.4f} dkr={c['mean_dkr_hat']:.4f} nz5={c['p_nz_le5']:.3f} err={c['mean_err_cohort']:.1f} pass={c['mean_pass_cohort']:.1f} POS={c['lab_POSITIVE']:.3f} NNMG={c['lab_NNMG']:.3f} INC={c['lab_INCONCLUSIVE']:.3f} HARM={c['lab_HARM']:.3f}")
print("\n## mean_dcr_hat per delta")
for n in sorted(r["main"]):
    print(f"{n:45s} | {row(n,'mean_dcr_hat')}")
print("\n## labels at 0.2 and 0.05")
for n in sorted(r["main"]):
    for d in ("0.05","0.2"):
        c=r["main"][n][d]
        print(f"{n:45s} d={d} POS={c['lab_POSITIVE']:.3f} NNMG={c['lab_NNMG']:.3f} INC={c['lab_INCONCLUSIVE']:.3f} HARM={c['lab_HARM']:.3f} mme={c['cr_and_mme']:.3f}")
print("\n## KR NI")
for n in sorted(r["kr"]):
    c = r["kr"][n]["0.1"]
    print(f"{n:35s} ni2={c['ni']:.3f} ni3={c['ni3']:.3f} ni5={c['ni5']:.3f} harm={c['harm']:.3f} pass={c['mean_pass_cohort']:.0f} dkr_hat={c['mean_dkr_hat']:.4f} sev_ok={c['sev_ok']:.3f}")
print("\n## SEAMLESS")
for n in sorted(r["seamless"]):
    for k in ("comb_rej","comb_rej_with_G3_binding","p_G3_pointrule","final_only_rej"):
        print(f"{n:45s} {k:28s} | {row(n,k,'seamless')}")
print("\n## GATES")
for n in sorted(r["gates"]):
    c = r["gates"][n]
    print(n, {d:(round(v['p_go'],3), round(v['p_go_with_safety'],3), round(v['mean_hat'],3)) for d,v in c.items()})
print("\n## INJ")
for n in sorted(r["inj"]):
    print(f"{n:20s} | {row(n,'rej','inj')}")
print("\n## SIZE")
for n,v in r["size"].items(): print(n, v)
