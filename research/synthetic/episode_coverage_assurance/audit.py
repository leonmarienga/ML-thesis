from fractions import Fraction
from math import comb
import json

def numerator(n,f,s,d):
    return sum(comb(n,j)*(d-s)**j*s**(n-j) for j in range(f+1))

def cdf(n,f,p):
    s,d=p.numerator,p.denominator
    return Fraction(numerator(n,f,s,d), d**n)

def dp_cdf(n,f,p):
    if f<0:return 0.0
    s=float(p)
    a=[1.0]+[0.0]*f
    for _ in range(n):
        for j in range(f,0,-1):
            a[j]=a[j]*s+a[j-1]*(1-s)
        a[0]*=s
    return sum(a)

out=[]
comparisons=0
for p0 in (Fraction(4,5),Fraction(9,10)):
    for family in (1,2,3):
        alpha=Fraction(1,20*family)
        p1s=[p for p in (Fraction(9,10),Fraction(19,20),Fraction(39,40)) if p>p0]
        floor=[None]*4
        power={str(p):{'first_n_at_80':None,'last_below_80_through_600':0} for p in p1s}
        f=-1
        for n in range(1,601):
            while f+1<=n and cdf(n,f+1,p0)<=alpha:
                f+=1
            for j in range(min(f,3)+1):
                if floor[j] is None:
                    floor[j]=n
                    assert cdf(n-1,j,p0)>alpha
                    assert dp_cdf(n-1,j,p0)>float(alpha)
                    comparisons+=1
            for p1 in p1s:
                val=cdf(n,f,p1)
                r=power[str(p1)]
                if val>=Fraction(4,5):
                    if r['first_n_at_80'] is None:
                        r['first_n_at_80']=n
                        assert abs(float(val)-dp_cdf(n,f,p1))<=1e-12
                        comparisons+=1
                else:r['last_below_80_through_600']=n
                if n%25==0:
                    assert abs(float(val)-dp_cdf(n,f,p1))<=1e-12
                    comparisons+=1
            if n%25==0:
                assert abs(float(cdf(n,f,p0))-dp_cdf(n,f,p0))<=1e-12
                assert cdf(n,f+1,p0)>alpha
                comparisons+=1
        out.append({'coverage_null':str(p0),'family':family,'alpha_per_check':str(alpha),
                    'min_episodes_for_0_to_3_misses':floor,'power':power})
print(json.dumps({'designs':out,'exact_vs_independent_dp_checks':comparisons},indent=2))
