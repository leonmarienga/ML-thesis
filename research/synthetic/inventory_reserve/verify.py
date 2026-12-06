"""Constructive interval recursion with integer utility scale 48."""
import csv, sys
from fractions import Fraction as F

def opts(s,k):
    bv = 1 if k=="half" else 2
    bcap = 0 if k=="closed" else 4//bv
    for x in range(min(2,s)+1):
        for y in range(min(bcap,4-x,s-x)+1):
            yield (x,y,s-x-y,min(2*x,bv*y),2*x+bv*y)
def tie(a):
    x,y,s,q,v=a
    return (-q,-v,x+y,x,y)
def later(a):
    return tuple(min(opts(a[2],v),key=tie)[3] for v in ("open","half","closed"))
def U(a,b):
    n = later(a)
    return tuple(6*b*a[3] + 2*(sum(n)+add) for add in (3*n[0],sum(n),3*n[2]))
seen=set()
with open(sys.argv[1],encoding="utf-8") as f:
    for row in csv.reader(f):
        if row[0]=="stock":
            continue
        s,k,c,r,x,y,left,q,v,*rest=row
        assert s in ("3","4","5","6") and k in ("open","half","closed") and c in ("1/2","1","2")
        assert (s,k,c,r) not in seen
        seen.add((s,k,c,r))
        b=int(2*F(c))
        choices=list(opts(int(s),k))
        baseline=min(choices,key=tie)
        if r=="myopic":
            a=baseline
        else:
            if r=="protected":
                choices=[a for a in choices if a[3]>=baseline[3]]
            assert r in ("protected","nominal","robust")
            priority=lambda a: min(U(a,b)) if r=="robust" else U(a,b)[0]
            a=min(choices,key=lambda a:(-priority(a),*tie(a)))
        assert (int(x),int(y),int(left),F(q)*4,F(v)*2)==a
        assert tuple(F(n)*4 for n in rest[:3])==later(a)
        assert tuple(F(n)*48 for n in rest[3:])==U(a,b)
assert len(seen)==144
print("144 causal decisions and 432 prior-specific utility values match the independent integer replay.")
