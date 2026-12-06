"""Describe finite synthetic sensitivities without inferential field claims."""
import csv,sys
from collections import Counter
from decimal import Decimal
from statistics import median,mean
methods=("physics","fixed_residual","feature_prior","nominal_blend","stress_blend")
modes=("nominal","loss_shift","routing_shift","joint")
rows=list(csv.DictReader(open("per_seed.csv",encoding="utf-8")))
assert len(rows)==96
D=Decimal
def delta_stats(vals):
    return tuple(f'{m:.9f}' for m in (median(vals),min(vals),max(vals)))+(
        sum(x<0 for x in vals),sum(x==0 for x in vals),sum(x>0 for x in vals))
out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow(("n","scope","method","median_paired_delta","min_paired_delta","max_paired_delta","wins","ties","losses"))
for n in ("8","32"):
    by={(int(r["seed"]),r["domain"]):r for r in rows if r["n"]==n}
    for name in (*modes,"equal_domain_mean","worst_domain"):
        for m in methods:
            vals=[]
            for seed in range(12):
                d=lambda k:[D(by[seed,g][k]) for g in modes]
                if name=="worst_domain":
                    vals.append(max(d(m))-max(d("direct")))
                elif name=="equal_domain_mean":
                    vals.append(mean(d(m))-mean(d("direct")))
                else:
                    r=by[seed,name]
                    vals.append(D(r[m])-D(r["direct"]))
            out.writerow((n,name,m,*delta_stats(vals)))
    for m in ("alpha_nominal","alpha_stress"):
        c=Counter(by[s,"nominal"][m] for s in range(12))
        print(n,m,sorted(c.items()),file=sys.stderr)
