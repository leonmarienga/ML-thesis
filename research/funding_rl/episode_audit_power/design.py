"""Exact integer arithmetic for the fixed-sample episode coverage audit."""
import csv
from fractions import Fraction as F
from pathlib import Path

MAX=2000
P0=F(9,10)
ALPHAS=(F(1,20),F(1,40))
TARGETS=(F(4,5),F(9,10))

def cdf_num(n,k,p):
    """Numerator for P(at most k misses) with coverage p=a/b."""
    if k<0: return 0
    a,b=p.numerator,p.denominator
    term=a**n
    count=term
    for j in range(k):
        # term_j = C(n,j)*(b-a)^j*a^(n-j)
        nterm=term*(n-j)*(b-a)
        term,r=divmod(nterm,(j+1)*a)
        assert r==0
        count+=term
    return count

def null_rules(alpha):
    k=-1
    output=[]
    for n in range(1,MAX+1):
        # Adding one Bernoulli trial cannot lower the allowed miss cutoff
        # and cannot raise it by more than one.
        nxt=cdf_num(n,k+1,P0)
        if nxt*alpha.denominator <= 10**n*alpha.numerator: k+=1
        size=cdf_num(n,k,P0)
        assert size*alpha.denominator <= 10**n*alpha.numerator
        output.append((n,k,size))
    return output

def search(rules,p,t):
    if p<=P0: return ("LEVEL_BOUND",None,None,None)
    for n,k,size in rules:
        numer=cdf_num(n,k,p)
        denom=p.denominator**n
        if numer*t.denominator>=denom*t.numerator:
            return "FOUND",n,k,F(numer,denom)
    return "ABOVE_CAP",None,None,None

def cases():
    for p in (F(95,100),F(97,100),F(99,100)):
        yield "coverage", p, None, "complete",p
    p=F(97,100)
    for c in (F(98,100),F(95,100),F(92,100)):
        for label,q in (("independent",p*c),("lower",max(F(0),p+c-1)),("upper",min(p,c))):
            yield "confirmed_coverage",p,c,label,q

def dec(x):
    return "" if x is None else f"{float(x):.12f}"

def run():
    result=[]
    for alpha in ALPHAS:
        rules=null_rules(alpha)
        for endpoint,p,completeness,mechanism,q in cases():
            n0,k0,size0=rules[28]
            for target in TARGETS:
                state,n,k,power=search(rules,q,target)
                result.append(dict(endpoint=endpoint,p=dec(p),completeness=dec(completeness),
                    mechanism=mechanism,success_prob=dec(q),alpha=dec(alpha),desired_power=dec(target),
                    status=state,n=n,allowed_misses=k,power_at_n=dec(power),
                    actual_size=dec(F(rules[n-1][2],10**n) if n else None),
                    n29_allowed_misses=k0,n29_power=dec(F(cdf_num(n0,k0,q),q.denominator**n0))))
    return result

if __name__=="__main__":
    rows=run()
    with Path("DESIGNS.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        w.writeheader();w.writerows(rows)
    print(f"{len(rows)} prespecified power designs; search capped at {MAX} episodes")
