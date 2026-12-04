"""External numerical cross-check using SciPy inverse CDF, not the integer recurrence."""
import csv
from itertools import product
from pathlib import Path
import numpy as np
from scipy.stats import binom
from scipy import __version__

n=np.arange(1,2001)
alphas=(.05,.025)
targets=(.80,.90)
spec={("coverage",p,"","complete"):p for p in (.95,.97,.99)}
for c in (.98,.95,.92):
    spec.update({("confirmed_coverage",.97,str(f"{c:.12f}"),label):q for label,q in (
        ("independent",.97*c),("lower",max(0,.97+c-1)),("upper",min(.97,c)))})
expected=set(product(spec,alphas,targets))
seen=set()
with Path("DESIGNS.csv").open(newline="") as f:
    rows=list(csv.DictReader(f))

rules={}
for a in alphas:
    # Locate the adjacent inverse-quantile candidate independently for all n;
    # check both neighboring rejection thresholds without relying on rounding.
    cand=binom.ppf(a,n,.1).astype(int)
    rule=cand-(binom.cdf(cand,n,.1)>a)
    assert np.all(binom.cdf(rule,n,.1)<=a)
    assert np.all(binom.cdf(rule+1,n,.1)>a)
    rules[a]=rule
max_recorded_difference=0.
for r in rows:
    k=r["endpoint"],float(r["p"]),r["completeness"],r["mechanism"]
    a,t=float(r["alpha"]),float(r["desired_power"])
    assert (k,a,t) not in seen
    seen.add((k,a,t))
    q=spec[k]
    assert abs(q-float(r["success_prob"]))<.5e-12
    rule=rules[a]
    pow=binom.cdf(rule,n,1-q)
    assert rule[28]==int(r["n29_allowed_misses"])
    assert abs(pow[28]-float(r["n29_power"]))<5.1e-13
    if q<=.90:
        assert r["status"]=="LEVEL_BOUND" and not r["n"] and pow.max()<=a
    else:
        success=np.flatnonzero(pow>=t)
        if not len(success):
            assert r["status"]=="ABOVE_CAP" and not r["n"]
        else:
            i=success[0]
            assert r["status"]=="FOUND" and int(r["n"])==n[i] and int(r["allowed_misses"])==rule[i]
            assert abs(binom.cdf(rule[i],n[i],.1)-float(r["actual_size"]))<6e-13
            diff=abs(pow[i]-float(r["power_at_n"]))
            max_recorded_difference=max(max_recorded_difference,diff)
            assert diff<6e-13
assert seen==expected
p76=float(binom.cdf(rules[.05][75],76,.03))
p77=float(binom.cdf(rules[.05][76],77,.03))
assert p76>=.8>p77
print(f"SciPy {__version__}: {len(rows)} rows, 4,000 rules; max rounding difference {max_recorded_difference:.3g}.")
print(f"Discreteness check at p=.97, alpha=.05: n=76 {p76:.6f}, n=77 {p77:.6f}.")
