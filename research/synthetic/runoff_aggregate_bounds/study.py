"""Exact finite lattice scenario evaluation. No external data."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json

TOTALS=(6,12,18,24)
CAPS=(4,8)
RATES=(F(1,2),F(1,4))
THRESHOLDS=(1,2,3,4)

def peak(rain,rate):
    store=F(0)
    out=[]
    excess=[max(0,F(x)-1) for x in rain]+[F(0)]*6
    for e in excess:
        store+=e
        release=rate*store
        out.append(release)
        store-=release
    assert sum(out)+store==sum(excess)
    return max(out)

def cls(lo,hi,t):
    return "all" if lo>t else "none" if hi<=t else "ambiguous"

def run():
    roster=defaultdict(list)
    pools=tuple(product(range(9),repeat=3))
    # Join by two half-storm totals without using any outcomes.
    blocks=defaultdict(list)
    for b in pools:
        blocks[sum(b)].append(b)
    for left in blocks:
        for total in TOTALS:
            for a,b in product(blocks[left],blocks.get(total-left,())):
                r=a+b
                row=(r,tuple(peak(r,k) for k in RATES))
                for cap in CAPS:
                    if max(r)>cap: continue
                    roster[total,cap,None].append(row)
                    if left in {total//3,2*total//3}:
                        roster[total,cap,left].append(row)
    results={}
    for R,cap in product(TOTALS,CAPS):
        for L in (None,R//3,2*R//3):
            rows=roster[R,cap,L]
            mode={}
            flat=(F(R,6),)*6 if L is None else (F(L,3),)*3+(F(R-L,3),)*3
            point_ok = max(flat)<=cap
            rules={name:[(x,vals[i]) for x,vals in rows]
                   for i,name in enumerate(("nominal","alternate"))}
            rules["union"]=[*rules["nominal"],*rules["alternate"]]
            for name, rr in rules.items():
                if not rr: continue
                lo=min(p for _,p in rr)
                hi=max(p for _,p in rr)
                points = tuple(peak(flat,k) for k in RATES) if point_ok else ()
                if points and name!="union": points=(points[name=="alternate"],)
                mode[name]=dict(
                    low=str(lo),high=str(hi),
                    low_witness=min(x for x,p in rr if p==lo),
                    high_witness=min(x for x,p in rr if p==hi),
                    low_ties=sum(p==lo for _,p in rr),high_ties=sum(p==hi for _,p in rr),
                    point_peaks=[str(p) for p in points],
                    status={str(t):cls(lo,hi,t) for t in THRESHOLDS})
            results[f"{R},{cap},{L}"]=dict(episodes=len(rows), modes=mode)
    return results

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
