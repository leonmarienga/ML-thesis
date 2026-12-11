"""Validate an exact native example and replay its metrics from the local manifest."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from json import loads
from pathlib import Path
from sys import argv

root = Path(__file__).resolve().parent
manifest = root / "FIXTURE.json"
fixture_bytes = manifest.read_bytes()
if sha256(fixture_bytes).hexdigest() != "fa47ed8aa51531c448f1619cefe920ae1312eb0d3b4e92cf60ff09ad70727ea5":
    raise ValueError("Fixture manifest digest mismatch")
fixture = loads(fixture_bytes)
assert fixture["version"] == "fictional-route-fixture-v1"
assert fixture["synthetic"] is True
assert fixture["protected_arrives_in_all_states"] is True
assert fixture["contingent_requires_local_route"] is True
assert fixture["total_coverage"] == "demand-weighted fill across both zones"
assert fixture["guarantee_support"] == "all four modeled route states, including zero probability states"
assert [z["id"] for z in fixture["zones"]] == ["A", "B"]
raw = Path(argv[1] if len(argv)>1 else root / fixture["example"]["file"]).read_bytes()
if sha256(raw).hexdigest() != fixture["example"]["sha256"]:
    raise ValueError("Example digest mismatch")
q = loads(raw)
assert q["fictional"] is True and q["studyCommit"] == fixture["study_commit"]
assert q["planOrder"] == ["protectedA","protectedB","contingentA","contingentB"]
assert q["scenarioOrder"] == ["Neither route opens","Only A opens","Only B opens","Both routes open"]
denom=q["denominator"]
a,b,c=map(lambda name:F(q[name],denom),("routeA","routeB","both"))
d = [z["demand"] for z in fixture["zones"]]
threshold = F(**fixture["half_need_threshold"])
for x in q["policies"]:
    raw_plan=x["plan"]
    assert all(type(v) is int and v>=0 for v in raw_plan)
    protected, contingent = raw_plan[:2], raw_plan[2:]
    cost=fixture["stock_cost"]
    if max(protected)>fixture["protected_cap_per_zone"] or cost["protected"]*sum(protected)+cost["contingent"]*sum(contingent)>fixture["shared_stock"]:
        raise ValueError("Infeasible stock or protected cap")
    outcome = {(i,j): (protected[0]+i*contingent[0], protected[1]+j*contingent[1])
               for i,j in product((0,1),repeat=2)}
    def all_metrics(p):
        law={(0,0):1-a-b+p,(1,0):a-p,(0,1):b-p,(1,1):p}
        assert sum(law.values())==1 and min(law.values())>=0
        mins={k:min(F(x,y) for x,y in zip(v,d)) for k,v in outcome.items()}
        return dict(min=sum(law[k]*mins[k] for k in law),
            total=sum(law[k]*F(sum(outcome[k]),sum(d)) for k in law),
            half=sum(law[k] for k in law if mins[k]>=threshold),
            zero=sum(law[k] for k in law if mins[k]==0),guarantee=min(mins.values()))
    scored=all_metrics(c)
    scored["worst"]=min(all_metrics(t)["min"] for t in (max(0,a+b-1),min(a,b)))
    assert scored.keys()==x["metricsPercent"].keys()
    for name, value in scored.items():
        assert abs(float(value*100)-x["metricsPercent"][name])<1e-10, name
print("Replayed six metrics for both policies from a checked native export plus its local fixture manifest.")
