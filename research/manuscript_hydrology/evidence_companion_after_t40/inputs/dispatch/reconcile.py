"""Reconcile visible selected plans and scores using exact independent arithmetic."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import re
from sys import argv

capture=json.loads(Path(argv[1]).read_text())
rows=capture["rows"]
arms={"assisted","unaided","automated"}
assert len(rows)==6 and {(r["width"],r["arm"]) for r in rows}=={(w,a) for w in (1180,390) for a in arms}
assert len({r["fingerprint"] for r in rows})==1
expected_exclusions={
    "hill-untimed-report • no verified availability time",
    "island-later-report • available after cutoff",
    "island-reopening-plan • plan, not verified route state",
}
out=[]
for r in rows:
    assert set(r["exclusions"])==expected_exclusions
    stock, handling = map(int,re.fullmatch(r"Total stock: (\d+) kits; handling limit: (\d+)\.",r["stock"]).groups())
    need,capacity,yield_,shipped={},{},{},{}
    for entry in r["case"]:
        name,n,cap,y = re.fullmatch(r"(.+): need (\d+) kits, route capacity (\d+), (\d+(?:\.\d+)?)% in-horizon arrival in this fictional case",entry).groups()
        assert name not in need
        need[name],capacity[name],yield_[name]=int(n),int(cap),Fraction(y)/100
    for entry in r["shipments"]:
        name,q = re.fullmatch(r"(.+): (\d+) kits shipped",entry).groups()
        assert name not in shipped
        shipped[name]=int(q)
    assert shipped.keys()==need.keys()=={"East bank","Shelter hill","Island"}
    assert all(q<=capacity[k] for k,q in shipped.items())
    assert sum(shipped.values())<=min(stock,handling)
    # This fixed single-item, unit-resource, weight-one case is not a generic scoring engine.
    service={k:min(Fraction(need[k]),yield_[k]*q) for k,q in shipped.items()}
    worst=min(service[k]/n for k,n in need.items() if n>0)
    assert need["Island"]==2 and capacity["Island"]==0 and worst==0
    total=sum(service.values())
    m=re.fullmatch(r"Feasibility: passes • Minimum coverage: ([\d/]+) • Weighted service units delivered: ([\d/]+)",r["shown_score"])
    assert m and (worst,total)==tuple(Fraction(v) for v in m.groups()),r["arm"]+" rendered score mismatch"
    keys=tuple(need)
    # Enumerate the tiny visible choice set; no use of the application's optimizer.
    objective={}
    for move in product(*(range(capacity[k]+1) for k in keys)):
        if sum(move)>min(stock,handling):
            continue
        v=[min(Fraction(need[k]),yield_[k]*q) for k,q in zip(keys,move,strict=True)]
        objective[move]=(min(x/need[k] for k,x in zip(keys,v,strict=True) if need[k]>0), sum(v))
    best=max(objective.values())
    maximizers=[move for move,value in objective.items() if value==best]
    assert len(objective)==19 and len(maximizers)==1
    if r["arm"]=="automated":
        assert tuple(shipped[k] for k in keys)==maximizers[0]
    out.append(dict(feasible_plans=len(objective), optimum_weighted_service=str(best[1]), width=r["width"],arm=r["arm"],minimum=str(worst),weighted_service=str(total),shipped=shipped))
for arm in arms:
    a,b = ({k:v for k,v in x.items() if k!="width"} for x in out if x["arm"]==arm)
    assert a==b
print(json.dumps(out,indent=2,sort_keys=True))
