import json
from decimal import Decimal as D, getcontext
from pathlib import Path
from collections import Counter

getcontext().prec = 45
root = Path(__file__).resolve().parent
load = lambda path: json.loads((root / path).read_text())
a = load("floor/ledger.json")
m = {}
n = 0
for row in a["curves"]:
    x, y = row["first"]
    assert x + y == 4 and 0 <= x <= 4 and row["early"] == min(x,y)
    bounds = [(4-x,4-y),(4-x,0),(0,4-y),(0,0)]
    mins, totals = [], []
    for f, (l, r) in zip(row["final"], bounds, strict=True):
        n += (l+1)*(r+1)
        assert f["recourse"] == [l,r]
        assert (f["minimum"],f["total"]) == (min(x+l,y+r),4+l+r)
        mins.append(f["minimum"])
        totals.append(f["total"])
    assert row["worst"] == min(mins)
    m[x] = (mins,totals)
assert set(m) == set(range(5)) and n == a["candidates"] == 70
for law, w in a["laws"].items():
    for floor in range(3):
        def objective(x):
            mins,totals = m[x]
            return (sum(p*q for p,q in zip(w,mins)), sum(p*q for p,q in zip(w,totals)), min(x,4-x), -x)
        x = max(range(floor,5-floor),key=objective)
        matches = [r for r in a["policies"] if r["name"]==law and r["floor"]==floor]
        assert len(matches)==1
        result = matches[0]
        assert result["first"]==[x,4-x]
        assert (result["min10"],result["total10"])==objective(x)[:2]
for row in a["stress"]:
    x = row["first"][0]
    assert row["min10"] == sum(p*q for p,q in zip(a["laws"][row["name"]],m[x][0]))
print("allocation: 20 recourse optima, 12 first-stage policies, and 6 rescored decisions")

d=load("sector/DESIGN.json")
arch={(s,r):list(map(lambda x:D(str(x)),e)) for s,r,*e in load("sector/RESULTS.json")}
assert len(arch)==300
error=D(0)
wins=Counter()
means=Counter()
def total(mix,rates):
    return sum(q*p for q,p in zip(mix,rates))
for seed in range(1,1+d["replicates"]):
    fitted={}
    for regime in d["regimes"]:
        u=seed+872013
        def numbers(s):
            while True:
                s=(1664525*s+1013904223)%(2**32)
                yield D(s)/D(2**32)-D("0.5")
        draws=numbers(u)
        train=[[],[],[]]
        hold=[]
        for i in range(d["groups"]):
            shock=D(".40")*next(draws)
            sign=0 if regime=="homogeneous" else -1 if regime=="sector_shift" and i>=d["train"] else 1
            rates=[1+shock+sign*D(str(v)) for v in d["sectorEffects"]]
            if i<d["train"]:
                for j,k in enumerate((4,2,1)):
                    train[j].extend(rates[j]+D(".24")*next(draws) for _ in range(k))
            else:
                mix=d["fixedMixes"][(i-d["train"])%len(d["fixedMixes"])]
                hold.append((mix,total(mix,[r+D(".24")*next(draws) for r in rates])))
        counts=list(map(len,train))
        sums=list(map(sum,train))
        grand=sum(sums)/sum(counts)
        fits=[[grand]*3,[s/n for s,n in zip(sums,counts)],[(s+d["shrink"]*grand)/(n+d["shrink"]) for s,n in zip(sums,counts)]]
        fitted[regime]=fits
        values=[sum(abs(y-total(x,p)) for x,y in hold)/len(hold) for p in fits]
        for i,(v,b) in enumerate(zip(values,arch[seed,regime])):
            error=max(error,abs(v-b))
            means[regime,i]+=v
        wins[regime]+=values[0]<min(values[1:])
    assert fitted["sector_differences"]==fitted["sector_shift"]
assert error < D("0.000000000501") and wins["sector_shift"]==99
print(f"sector: 900 cells, max archived rounding delta {error:.3E}, reversal pooled wins {wins['sector_shift']}/100")
for regime in d["regimes"]:
    print(regime,*[f"{means[regime,i]/d['replicates']:.6f}" for i in range(3)])
