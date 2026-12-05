"""Exact rational finite-sample calculation by conditioning on severe episodes."""
import csv,sys
from math import comb
from fractions import Fraction as F

NS=(9,19,49)
WEIGHTS={"episode_max":(1,1),"routine_x4":(4,1),"severe_x4":(1,4)}
PREVS=(F(1,10),F(1,5),F(2,5))

def calculate(n,a,b):
    r=cov_r=cov_s=F(0)
    for s in range(n+1):
        l=n-s
        prob=F(comb(n,s)*4**l,5**n)
        rank=(9*(l*a+s*b+1)+9)//10
        assert rank<=l*a+s*b
        if rank<=l*a:
            q=F((rank+a-1)//a,l+1)
            r+=prob*q
            cov_r+=prob*q
        else:
            q=F((rank-l*a+b-1)//b,s+1)
            r+=prob*(4+q)
            cov_r+=prob
            cov_s+=prob*q
    return r,cov_r,cov_s

w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(("episodes","method","critical_prevalence","routine_coverage","severe_coverage","episode_coverage","expected_radius"))
for n in NS:
    for name,(a,b) in WEIGHTS.items():
        r,cr,cs=calculate(n,a,b)
        for p in PREVS:
            w.writerow((n,name,str(p),*(f"{float(x):.9f}" for x in (cr,cs,(1-p)*cr+p*cs,r))))
