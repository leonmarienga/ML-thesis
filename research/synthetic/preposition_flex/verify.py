from fractions import Fraction as F
from pathlib import Path
import csv
rows=list(csv.DictReader(Path(__file__).with_name("RESULTS.csv").open()))
assert len(rows)==20 and len({(r["q"],r["policy"]) for r in rows})==20
for r in rows:
    q=F(r["q"]); candidates=[]
    for central in range(9):
        for east in range(9-central):
            west=8-central-east
            stats=[]; weights=[]
            for dw,de in ((2,8),(8,2)):
                w0,e0=min(west,dw),min(east,de)
                for bw,stock in ((q,0),(1-q,central)):
                    if bw==0: continue
                    # Conditional on west shipment, service is monotone in the east shipment.
                    levels=[]
                    for x in range(min(dw-w0,stock)+1):
                        y=min(de-e0,stock-x)
                        levels.append((min((w0+x)*(8//dw),(e0+y)*(8//de)),w0+e0+x+y,-x))
                    stats.append(max(levels))
                    weights.append(bw/2)
            em=sum(v[0]*p for v,p in zip(stats,weights))/8
            et=sum(v[1]*p for v,p in zip(stats,weights))
            wm=F(min(v[0] for v in stats),8)
            candidates.append(((west,east,central),(em,et,wm)))
    tag=r["policy"]
    if tag in ("central","local"):
        p=(0,0,8) if tag=="central" else (4,4,0)
        metrics=dict(candidates)[p]
    else:
        def key(item):
            p,(em,et,wm)=item
            return ((wm,) if tag=="robust" else ())+(em,et,p[2],-p[0])
        p,metrics=max(candidates,key=key)
    assert p==tuple(int(r[c]) for c in ("west","east","hub"))
    assert metrics==tuple(F(r[c]) for c in ("expected_min","expected_total","worst_min"))
print("20 rows matched; independent scaled-integer recourse and all 45 placements per scenario.")
