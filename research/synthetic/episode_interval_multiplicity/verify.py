"""Independent CDF integration over a weighted-score-count distribution."""
from itertools import product
from fractions import Fraction
import csv,sys
import numpy as np

# Joint counts indexed by severe episodes and number of scores below t.
# No conditional order-statistic formula is used.
def cdf(n,a,b,t):
    g=np.zeros((n+1, n*max(a,b)+1))
    g[0,0]=1.
    u=min(max(t,0),1)
    v=min(max(t-4,0),1)
    for _ in range(n):
        h=g*.8*(1-u)
        h[:,a:]+=g[:,:-a]*.8*u
        h[1:,:]+=g[:-1,:]*.2*(1-v)
        h[1:,b:]+=g[:-1,:-b]*.2*v
        g=h
    assert abs(g.sum()-1)<1e-12
    return sum(g[s,(9*((n-s)*a+s*b+1)+9)//10:].sum() for s in range(n+1))

def integrated(n,a,b):
    # 26-point Gauss-Legendre integrates each interval's polynomial
    # (maximum degree 49) without quadrature approximation in exact arithmetic.
    z,w=np.polynomial.legendre.leggauss(26)
    vals=[sum(k*(1-cdf(n,a,b,offset+(x+1)/2))/2 for x,k in zip(z,w))
          for offset in (0,4)]
    return vals[0],vals[1],vals[0]+vals[1]+3*(1-cdf(n,a,b,2.))

weights={"episode_max":(1,1),"routine_x4":(4,1),"severe_x4":(1,4)}
cases={(n,k):integrated(n,*v) for n,(k,v) in product((9,19,49),weights.items())}
expected={(n,k,p) for n,k,p in product((9,19,49),weights,("1/10","1/5","2/5"))}
with open(sys.argv[1],newline="") as f:
    for row in csv.DictReader(f):
        n,k,p=int(row["episodes"]),row["method"],row["critical_prevalence"]
        expected.remove((n,k,p))
        cr,cs,r=cases[n,k]
        prev=float(Fraction(p))
        values=[float(row[c]) for c in ("routine_coverage","severe_coverage","episode_coverage","expected_radius")]
        assert np.max(np.abs(np.array(values)-[cr,cs,(1-prev)*cr+prev*cs,r]))<5.1e-10
assert not expected
assert all(abs(.8*cases[n,"episode_max"][0]+.2*cases[n,"episode_max"][1]-.9)<1e-12 for n in (9,19,49))
print("PASS: independent count-CDF integration agrees on 27 rows; equal-episode matched law is exactly 90%.")
