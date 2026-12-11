"""Independent exact scorer of exported plans, with the HTML fixture assumptions."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from sys import argv

root = Path(argv[1])
margins = [(375, 375), (450, 450), (500, 500), (500, 375)]
demand = (10, 10)  # Read from the sealed viewer text, not from the JSON.
stock = 10
provenance = "96db84bff3f642eee52efbfea56a720f00f4e6ef"
bins = ("low", "nom", "high")
seen_paths = set()

def exact(plan, n, m, k):
    joint = F(k, 625)
    pa, pb = F(n, 625), F(m, 625)
    p = {(1, 1): joint, (1, 0): pa-joint, (0, 1): pb-joint}
    p[0,0] = 1 - sum(p.values())
    outcomes = {state: [F(plan[i]+state[i]*plan[i+2], demand[i]) for i in range(2)]
                for state in p}
    return {
        "min": 100*sum(prob*min(outcomes[s]) for s,prob in p.items()),
        "total": 100*sum(prob*sum(outcomes[s])/2 for s,prob in p.items()),
        "half": 100*sum(prob for s,prob in p.items() if min(outcomes[s]) >= F(1,2)),
        "zero": 100*sum(prob for s,prob in p.items() if min(outcomes[s]) == 0),
        "guarantee": 100*min(min(x) for x in outcomes.values()),
    }

for m_index, preset in itertools.product(range(4), bins):
    n,m = margins[m_index]
    low, nom, high = max(0,n+m-625), n*m//625, min(n,m)
    k = dict(zip(bins,(low,nom,high)))[preset]
    paths = [root/f"{width}-{m_index}-{preset}.json" for width in (1180,390)]
    seen_paths.update(paths)
    raw = paths[0].read_bytes()
    assert paths[1].read_bytes() == raw, paths
    x = json.loads(raw)
    assert x["fictional"] is True and x["studyCommit"] == provenance
    assert set(x) == {"fictional","denominator","routeA","routeB","both","scenarioWeights",
                      "scenarioOrder","policies","planOrder","studyCommit"}
    assert (x["denominator"],x["routeA"],x["routeB"],x["both"]) == (625,n,m,k)
    assert x["scenarioWeights"] == [625-n-m+k,n-k,m-k,k]
    assert sum(x["scenarioWeights"]) == 625 and min(x["scenarioWeights"]) >= 0
    assert x["planOrder"] == ["protectedA","protectedB","contingentA","contingentB"]
    assert len(x["policies"]) == 2
    for a in x["policies"]:
        plan = a["plan"]
        assert len(plan) == 4 and all(type(v) is int and v >= 0 for v in plan)
        assert max(plan[:2]) <= 2 and sum(plan)+sum(plan[:2]) <= stock
        e = exact(plan,n,m,k)
        e["worst"] = min(exact(plan,n,m,v)["min"] for v in (low,high))
        assert e.keys() == a["metricsPercent"].keys()
        for metric,value in e.items():
            assert abs(float(value)-a["metricsPercent"][metric]) < 1e-10
    print(f"{m_index},{preset},{hashlib.sha256(raw).hexdigest()}")
assert set(root.glob("*.json")) == seen_paths
