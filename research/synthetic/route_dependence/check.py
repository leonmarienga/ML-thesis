"""Independent integer counts and grid endpoint verification."""
import csv
import json
import sys
from fractions import Fraction as F

D=625
def dispatches():
    for pa in range(3):
        for pb in range(3):
            stock=10-2*pa-2*pb
            for a in range(stock+1):
                for b in range(stock-a+1):
                    yield pa,pb,a,b

def audit(n,m,q,x):
    a,b,c,d=x
    A=(a,a,a+c,a+c)
    B=(b,b+d,b,b+d)
    W=(D-n-m+q,m-q,n-q,q)
    if min(W)<0 or sum(W)!=D or W[2]+W[3]!=n or W[1]+W[3]!=m:
        raise SystemExit("Invalid exact probability ledger")
    return tuple(sum(vals) for vals in zip(*(
        (w*min(u,v), w*(u+v), w*int(u>=5 and v>=5), w*int(u==0 or v==0))
        for w,u,v in zip(W,A,B))))

rows=list(csv.DictReader(open(sys.argv[1],newline="")))
grid_checks=0
plans=tuple(dispatches())
assert len(plans)==276
seen=set()
for n,m in [(375,375),(450,450),(500,500),(500,375)]:
    l,h=max(0,n+m-D),min(n,m)
    k=n*m//D
    assert n*m%D==0 and l<=k<=h
    ranked=[[],[]]
    for x in plans:
        nom,total,*_=audit(n,m,k,x)
        low=audit(n,m,l,x)[0]
        high=audit(n,m,h,x)[0]
        vals=[audit(n,m,q,x)[0] for q in range(l,h+1)]
        assert min(vals)==min(low,high) and max(vals)==max(low,high)
        assert all(i*(h-l)==low*(h-q)+high*(q-l)
                   for q,i in enumerate(vals,l))
        assert audit(n,m,l,x)[1]==total==audit(n,m,h,x)[1]
        grid_checks+=len(vals)
        ranked[0].append((-nom,-total,x))
        ranked[1].append((-min(vals),-total,x))
    for rule,rank in zip(("independent","ambiguity_aware"),ranked):
        x=sorted(rank)[0][2]
        for law,q in {"lower":l,"independent":k,"upper":h}.items():
            match=[(i,row) for i,row in enumerate(rows)
                   if F(row["p_a"])*D==n and F(row["p_b"])*D==m and row["rule"]==rule and row["law"]==law]
            assert len(match)==1
            i,row=match[0]
            assert i not in seen
            seen.add(i)
            assert tuple(int(row[k]) for k in ("protected_a","protected_b","contingent_a","contingent_b"))==x
            assert F(row["q"])*D==q
            result=audit(n,m,q,x)
            cols=("expected_min","expected_total","p_both_ge_half","p_either_zero")
            assert tuple(F(row[c]) for c in cols)==tuple(F(v,den) for v,den in zip(result,(10*D,20*D,D,D)))
            assert F(row["pointwise_min"])==F(min(x[:2]),10)
assert len(seen)==len(rows)==24
print(json.dumps(dict(feasible_integer_plans=len(plans), marginal_sets=4, exact_grid_plan_checks=grid_checks,
                      verified_result_rows=len(rows)),indent=2))
