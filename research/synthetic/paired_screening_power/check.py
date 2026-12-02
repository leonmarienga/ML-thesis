"""Independent verification by Pascal-count critical values and Decimal tails."""
import csv
from decimal import Decimal as D, localcontext
from math import comb, fsum
import json
import sys

rows=list(csv.DictReader(open(sys.argv[1],newline="")))
assert len(rows)==18
N=max(int(r["min_independent_positive_episodes"]) for r in rows)
w=(D(".5"),D(".60"),D(".70"),D(".80"))
ds=(D(".10"),D(".25"),D(".50"))
alpha=D(".05")
def criticals(limit):
    counts=[1]; values=[]
    for n in range(limit+1):
        rest=1<<n
        j=0
        while 20*rest>(1<<n):
            rest-=counts[j]
            j+=1
        values.append(j)
        counts=[1]+[a+b for a,b in zip(counts,counts[1:])]+[1]
    return values

def strict_tail(n,k,p):
    # Direct conditional binomial sum from the first admissible count.
    if k>n:return D(0)
    q=1-p
    mass=D(comb(n,k))*p**k*q**(n-k)
    total=mass
    for j in range(k+1,n+1):
        mass=mass*(n-j+1)*p/(j*q)
        total+=mass
    return total

def mode_pmf(n,d):
    # Independent full support weights scaled to one at the mode.
    p=float(d); mode=int((n+1)*p); weights=[0.]*(n+1);weights[mode]=1.
    for j in range(mode,0,-1):
        weights[j-1]=weights[j]*j*(1-p)/((n-j+1)*p)
    for j in range(mode,n):
        weights[j+1]=weights[j]*(n-j)*p/((j+1)*(1-p))
    return weights

def decimal_power(n,d,cond):
    q=1-d
    pm=q**n
    out=pm*cond[0]
    for j in range(1,n+1):
        pm=pm*(n-j+1)*d/(j*q)
        out+=pm*cond[j]
    return out

crit=criticals(N)
assert crit[:6]==[1,2,3,4,5,5]
seen={}
with localcontext() as ctx:
    ctx.prec=48
    cases={p:[strict_tail(n,k,p) for n,k in enumerate(crit)] for p in w}
    assert max(cases[w[0]])<=alpha and all(cases[p][0]==0 for p in w)
    cf={p:tuple(map(float,cases[p])) for p in w[1:]}
    targets=[D(".80"),D(".90")]
    cp={(p,t):next(i for i,x in enumerate(cases[p]) if x>=t) for p in w[1:] for t in targets}
    for n in range(1,N+1):
        for d in ds:
            m=mode_pmf(n,d)
            normal=fsum(m)
            for p in w[1:]:
                power=fsum(a*b for a,b in zip(m,cf[p]))/normal
                for t in targets:
                    if power>=float(t):seen.setdefault((d,p,t),n)
    maxerr=D(0)
    for r in rows:
        d,p,t=(D(r[name]) for name in ("discordance_probability","conditional_win_probability","power_target"))
        n=int(r["min_independent_positive_episodes"])
        assert n==seen[d,p,t] and int(r["min_discordant_pairs"])==cp[p,t]
        vals=[decimal_power(n-1,d,cases[p]),decimal_power(n,d,cases[p]),decimal_power(n,d,cases[w[0]])]
        assert vals[0]<t<=vals[1] and vals[2]<=alpha
        maxerr=max(maxerr,*(abs(k-D(r[col])) for k,col in zip(vals,["previous_power","power","null_size"])))
    assert maxerr<D("1e-12")
print(json.dumps(dict(sensitivity_rows=len(rows),complete_earlier_n_scan=N,
                      null_thresholds=len(crit),maximum_stored_rounding_error=float(maxerr),
                      all_ties_rejection_probability=0),indent=2))
