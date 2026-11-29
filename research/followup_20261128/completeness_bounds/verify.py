"""Independent optimality audit based on feasibility of critical ratios, not enumeration."""
import csv
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

def v(row, name):
    return tuple(int(row[name+str(i)]) for i in (1,2,3))

def optimizer(denom, reported, cap, stock):
    possible = {Q(0), Q(1)} | {Q(k,d) for c,d in zip(cap,denom) for k in range(1,min(c,d)+1)}
    for q in sorted(possible, reverse=True):
        base = [math.ceil(q*d) for d in denom]
        spent = sum(base)
        if spent>stock or any(x>c for x,c in zip(base,cap)):
            continue
        # Maximize credited service using only useful extras; to minimize the
        # lexicographic tuple with total fixed, assign extras right to left.
        for i in (2,1,0):
            extra = min(stock-spent, max(0, min(reported[i],cap[i])-base[i]))
            base[i] += extra
            spent += extra
        return tuple(base)
    raise AssertionError("Zero must be feasible")

with (Path(sys.argv[1])/"worlds.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 900
identity = {}
seen = set()
valid = boundary = breached = 0
for row in rows:
    key = (row["seed"],row["world"])
    regime = row["regime"]
    assert (key,regime) not in seen
    seen.add((key,regime))
    r,m,d,c,a,b = (v(row,k) for k in ("R","M","D","cap","x_A","x_B"))
    stock = int(row["stock"])
    u = tuple(x+y for x,y in zip(r,m))
    breach = any(y > x for x,y in zip(u,d))
    breached += regime == "invalid" and breach
    fingerprint = (r,m,c,a,b,stock)
    if key not in identity:
        assert a == optimizer(r,r,c,stock)
        assert b == optimizer(u,r,c,stock)
        identity[key] = fingerprint
    else:
        assert fingerprint == identity[key]
    for p,x in (("A",a),("B",b)):
        scores = tuple(min(Q(1), min(Q(i,j) for i,j in zip(x,t))) for t in (d,u,r))
        f,l,h = scores
        assert scores == tuple(Q(row[p+"_"+k]) for k in ("floor","lower","upper"))
        assert int(row[p+"_failure"]) == (l>f)
        if l > f:
            assert breach
        assert int(row[p+"_false50"]) == (l>=Q(1,2)>f)
        if regime in ("valid","boundary"):
            assert l<=f<=h
            valid+=1
        if regime == "boundary":
            assert l==f
            boundary+=1
assert len(identity)==300 and valid==1200 and boundary==600 and breached==103
print("Independent critical-ratio/lexicographic audit passed for all 600 policy decisions and 1,800 scored outputs.")
