"""Independent decimal recurrence, no imports from the builder."""
import csv
from decimal import Decimal as D, getcontext
getcontext().prec=50

def frac(s):
    a,b=s.split("/")
    return D(a)/D(b)

def tails(n,p):
    vals=[p**n]
    for k in range(n,0,-1):
        vals.append(vals[-1]*D(k)/D(n-k+1)*(1-p)/p)
    for i in range(1,len(vals)):
        vals[i]+=vals[i-1]
    return vals[::-1]+[D(0)]

for r in csv.DictReader(open("DESIGN.csv")):
    p,q,a,g=map(frac,(r["minimum_claim"],r["assumed_true"],r["alpha"],r["target_power"]))
    n,k=map(int,(r["first_n"],r["required_successes"]))
    best=D(0)
    for m in range(1,n+1):
        cutoff=next(j for j,v in enumerate(tails(m,p)) if v<=a)
        power=tails(m,q)[cutoff]
        if m<n:
            assert power<g
            best=max(best,power)
        else:
            assert cutoff==k and power>=g
            assert abs(power-D(r["actual_power"]))<D("0.0000000005")
            assert abs(best-D(r["max_power_smaller_n"]))<D("0.0000000005")
for r in csv.DictReader(open("FINITE_RANK.csv")):
    p=frac(r["nominal_coverage"])
    n=int(r["minimum_disjoint_calibration_units"])
    m=int(r["all_successes_minimum_independent_evaluation_at_95pct"])
    assert p*n>n-1 and p*(n+1)<=n and n==int(r["first_finite_rank"])
    assert p**m<=D(".05")<p**(m-1)
print("12 exact-test design rows and 4 finite-rank rows checked by independent decimal recurrence/inequalities")
