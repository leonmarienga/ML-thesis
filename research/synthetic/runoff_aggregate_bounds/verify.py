"""Independent verification via bounded compositions and closed-form convolution."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

def compositions(n,total,cap):
    if n==0:
        if total==0: yield ()
        return
    for v in range(max(0,total-(n-1)*cap),min(cap,total)+1):
        for suffix in compositions(n-1,total-v,cap):
            yield v,*suffix

def conv(r,d):
    a=[max(0,x-1) for x in r]
    if all(isinstance(x,int) for x in a):
        units=[sum(a[i]*(d-1)**(t-i)*d**(11-t+i)
                   for i in range(min(t+1,6))) for t in range(12)]
        residual=sum(a[i]*(d-1)**(12-i)*d**i for i in range(6))
        assert sum(units)+residual==sum(a)*d**12
        return Fraction(max(units),d**12)
    y=[sum(Fraction((d-1)**(t-i),d**(t-i+1))*a[i]
           for i in range(min(t+1,6))) for t in range(12)]
    residual=sum(Fraction(d-1,d)**(12-i)*a[i] for i in range(6))
    assert sum(y)+residual==sum(a)
    return max(y)

rows=json.loads(Path("RESULTS.json").read_text())
assert len(rows)==24 and list(compositions(6,24,4))==[(4,)*6]
assert list(compositions(3,16,4))==[]
checked=Counter()
for total,cap in product((6,12,18,24),(4,8)):
    draw=list(compositions(6,total,cap))
    assert len(draw)==len(set(draw))
    peaks=[(r,conv(r,2),conv(r,4)) for r in draw]
    for half in (None,total//3,2*total//3):
        key=f"{total},{cap},{half}"
        output=rows[key]
        roster=[r for r in peaks if half is None or sum(r[0][:3])==half]
        assert output["episodes"]==len(roster)
        checked["nonempty" if roster else "empty"]+=1
        assert set(output["modes"])==({"nominal","alternate","union"} if roster else set())
        for m,values in output["modes"].items():
            js={"nominal":[1],"alternate":[2],"union":[1,2]}[m]
            ordered=sorted((record[j],record[0]) for record in roster for j in js)
            lo,hi=ordered[0][0],ordered[-1][0]
            for end,value in (("low",lo),("high",hi)):
                tied=[x[1] for x in ordered if x[0]==value]
                assert values[end]==str(value) and values[end+"_ties"]==len(tied)
                assert tuple(values[end+"_witness"])==tied[0]
            if half is None:
                baseline=[Fraction(total,6)]*6
            else:
                baseline=[Fraction(half,3)]*3+[Fraction(total-half,3)]*3
            expected=[str(conv(baseline,d=2*j)) for j in js] if max(baseline)<=cap else []
            assert values["point_peaks"]==expected
            statuses={}
            for t in range(1,5):
                q={peak>t for peak,_ in ordered}
                statuses[str(t)]="ambiguous" if len(q)==2 else ("all" if True in q else "none")
            assert values["status"]==statuses
            checked[m+"_thresholds"]+=len(statuses)
            for parent in [(total,8,half)]*(cap==4)+[(total,cap,None)]*(half is not None):
                enclosing=rows[",".join(map(str,parent))]["modes"][m]
                assert Fraction(enclosing["low"])<=lo<=hi<=Fraction(enclosing["high"])
                checked["nested_checks"]+=1
            if m=="union": checked.update(statuses.values())
print(json.dumps(checked,sort_keys=True))
