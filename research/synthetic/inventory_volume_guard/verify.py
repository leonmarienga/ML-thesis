"""Recompute every decision directly on a half-unit lattice, without fixture imports."""
import csv,itertools,sys
from collections import defaultdict
from fractions import Fraction

route_states=("open","half","closed")
weights={"1/2":1,"1":2,"2":4}
caps={"off":None,"0":0,"1/2":1,"1":2}
keys=set(itertools.product(range(3,7),route_states,weights))
policy_keys={("myopic","off")}|set(itertools.product(("nominal","robust"),caps))
prior={}
with open(sys.argv[2],encoding="utf8") as f:
    for r in csv.DictReader(f):
        k=int(r["stock"]),r["first"],r["priority"],r["rule"]
        assert k not in prior
        prior[k]=r
assert set(prior)=={(*key,r) for key in keys for r in ("myopic","nominal","protected","robust")}

def lattice(n,state):
    yield_b,limit_b={"open":(2,2),"half":(1,4),"closed":(0,0)}[state]
    for a in (0,1,2):
        for b in range(limit_b+1):
            if a+b<=min(n,4):
                yield (a,b,n-a-b,min(2*a,yield_b*b),2*a+yield_b*b)

def rank(p):
    a,b,n,q,v=p
    return (q,v,n,-a,-b)

recourse={}
for n,state in itertools.product(range(7),route_states):
    recourse.setdefault(n,[]).append(max(p[3] for p in lattice(n,state)))
assert all(all(a<=b for a,b in zip(recourse[n],recourse[n+1])) for n in range(6))

def score(p,v):
    o,h,c=recourse[p[2]]
    return (6*v*p[3]+2*(4*o+h+c),6*v*p[3]+4*(o+h+c),6*v*p[3]+2*(o+h+4*c))

def scaled(text,m):
    x=Fraction(text)*m
    assert x.denominator==1,text
    return int(x)

summary=defaultdict(list)
seen=set()
with open(sys.argv[1],encoding="utf8") as f:
    for row in csv.DictReader(f):
        n,k,c=int(row["stock"]),row["first"],row["priority"]
        rule,cap=row["decision_rule"],row["volume_cap"]
        entry=(n,k,c,rule,cap)
        assert (n,k,c) in keys and (rule,cap) in policy_keys and entry not in seen
        seen.add(entry)
        choices=list(lattice(n,k))
        ref=max(choices,key=rank)
        got=ref
        if rule!="myopic":
            limit=caps[cap]
            valid=[p for p in choices if p[3]>=ref[3] and (limit is None or p[4]>=ref[4]-limit)]
            assert ref in valid
            s=(lambda p:score(p,weights[c])[0]) if rule=="nominal" else (lambda p:min(score(p,weights[c])))
            got=max(valid,key=lambda p:(s(p),*rank(p)))
            if limit==0:
                assert got==ref and all(p[2]<=ref[2] for p in valid)
        got_score=score(got,weights[c])
        ref_score=score(ref,weights[c])
        delta=tuple(a-b for a,b in zip(got_score,ref_score))
        assert got==(*[int(row[x]) for x in ("ship_a","ship_b","remaining")],scaled(row["current_min"],4),scaled(row["current_received"],2))
        assert scaled(row["current_min_delta"],4)==got[3]-ref[3]
        assert scaled(row["current_received_delta"],2)==got[4]-ref[4]
        assert tuple(scaled(row["second_"+x+"_min"],4) for x in route_states)==tuple(recourse[got[2]])
        assert tuple(scaled(row["delta_"+x],48) for x in ("openheavy","equal","closedheavy"))==delta
        if cap=="off":
            old=prior[n,k,c,"protected" if rule=="nominal" else rule]
            assert (int(old["first_a"]),int(old["first_b"]),int(old["remaining"]))==got[:3]
            assert tuple(scaled(old["utility_"+x],48) for x in ("openheavy","equal","closedheavy"))==got_score
        summary[rule,cap,c].append((got,ref,delta))
assert len(seen)==len(keys)*len(policy_keys)==324
print("PASS: 324 causal decisions and 972 distribution-specific utility deltas match direct integer enumeration.")
print("PASS: all 108 uncapped decisions and absolute utilities match the previously preserved minimum-only controls; all 72 zero-cap decisions match myopic.")
print("PASS: second-packet minimum coverage is monotone in remaining stock at all 18 adjacent stock/state pairs.")
print("rule,cap,weight,changed,volume_loss_cells,worst_volume_delta,mean_volume_delta,distribution,mean_utility_delta,worst_utility_delta,better,worse")
for (rule,cap,c),cases in sorted(summary.items()):
    assert len(cases)==12
    vol=[p[4]-r[4] for p,r,_ in cases]
    assert all(v<=0 for v in vol)
    for j,name in enumerate(("open-heavy","equal","closed-heavy")):
        z=[d[j] for _,_,d in cases]
        print(",".join(map(str,(rule,cap,c,sum(p!=r for p,r,_ in cases),sum(v<0 for v in vol),
            Fraction(min(vol),2),Fraction(sum(vol),24),name,Fraction(sum(z),576),Fraction(min(z),48),
            sum(d>0 for d in z),sum(d<0 for d in z)))))
