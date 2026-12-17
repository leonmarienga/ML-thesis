"""Independent reconstruction by calendar keys, Decimal inputs and times."""
from datetime import datetime, timedelta
from decimal import Decimal as D
import csv, re, sys
from collections import defaultdict
from math import isclose
start=datetime.fromisoformat("1992-06-05T00:00:00+00:00")
def decode(line,gaps):
    words=(D(m[1]) for m in re.finditer(r"([\d.]+)(?:\*(\d+))?",line)
           for _ in range(int(m[2] or 1)))
    return {start+timedelta(minutes=15*i): None if i in gaps else next(words) for i in range(289)}
lines=open(sys.argv[1]).read().splitlines()
u=decode(lines[1],set())
d=decode(lines[3],{114,115})
ratio=D("232")/D("62.3")
counts=defaultdict(int)
stats=defaultdict(list)
extra=defaultdict(list)
rows=iter(csv.DictReader(open("PREDICTIONS.csv")))
methods="persistence local_trend upstream_unit upstream_sqrt_area upstream_area".split()
for delay in (0,1,3):
    for horizon in (1,3,6):
        hh=timedelta(hours=horizon); dd=timedelta(hours=delay)
        for t in d:
            s=t-dd; old=s-hh; future=t+hh
            if old not in d or future not in d:
                continue
            y,p,g=d[future],d[s],d[old]
            if None in (y,p,g):
                counts[delay,horizon]+=1
                continue
            r=next(rows)
            assert [str(delay),str(horizon),t.isoformat(),s.isoformat(),future.isoformat()]==list(r.values())[:5]
            assert y==D(r["target_cfs"])
            du=u[s]-u[old]
            estimates=[p,p+(p-g),p+du,p+du*ratio.sqrt(),p+du*ratio]
            for m,v in zip(methods,estimates):
                v=max(D(0),v)
                assert abs(D(r[m])-v)<D("0.000000001")
                stats[delay,horizon,m].append(v-y)
            adj=max(D(0),p+(p-g)*D(horizon+delay)/D(horizon))
            extra[delay,horizon].append(abs(adj-y))
assert next(rows,None) is None
for r in csv.DictReader(open("RESULTS.csv")):
    delay,horizon=map(int,(r["delay_h"],r["horizon_h"]))
    e=stats.pop((delay,horizon,r["rule"]))
    n=len(e)
    assert n==int(r["matched"]) and counts[delay,horizon]==int(r["excluded_missing"])
    v=[sum(map(abs,e))/n,(sum(x*x for x in e)/n).sqrt(),sum(e)/n,max(map(abs,e))]
    for k,x in enumerate(v):
        assert abs(x-D(list(r.values())[5+k]))<D("0.000000001")
assert not stats
print("45 summaries and full prediction ledger independently checked.")
print("Post hoc sensitivity: extrapolate downstream trend over horizon plus delay; not a selection rule.")
for (delay,horizon),err in extra.items():
    print(delay,horizon,len(err),f"{sum(err)/len(err):.6f}")
