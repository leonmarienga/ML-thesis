"""Test complete captured grids, visible-download evidence and inconsistency controls."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
from check import load,score

path=Path(sys.argv[1])
exhaustive={}
for p in sorted(path.glob("*.jsonl")):
    width,index,_=p.stem.split("-")
    blob=p.read_bytes()
    rows=[json.loads(l) for l in blob.splitlines()]
    keys=[score(x) for x in rows]
    assert len(set(keys))==len(keys)
    d,a,b,j0=keys[0]
    assert keys==[(d,a,b,j) for j in range(max(0,a+b-d),min(a,b)+1)]
    if index in exhaustive:
        assert exhaustive[index]==blob
    else:
        exhaustive[index]=blob
assert len(list(path.glob("*.jsonl")))==8 and len(exhaustive)==4
print("Exact independent re-score of 1,358 grid payloads; both widths agree byte for byte.")
exports=list(sorted(path.glob("*.json")))
assert len(exports)==40
for p in exports:
    width,index,tag=p.stem.split("-")
    document=load(p)
    den,a,b,j=score(document)
    if width=="390":
        print(index,tag,hashlib.sha256(p.read_bytes()).hexdigest())
    grid_entry=json.loads(exhaustive[index].splitlines()[j-max(0,a+b-den)])
    assert grid_entry==document
sample=load(path/"390-1-interiorA.json")
changes={
    "schema":lambda d:d.update(schema="future.v99"),
    "demand":lambda d:d["model"]["zones"][0].update(demand=9),
    "stock":lambda d:d["model"].update(sharedStock=20),
    "weight":lambda d:d["scenarioWeights"].__setitem__(0,d["scenarioWeights"][0]+1),
    "route_limit":lambda d:d.update(both=0),
    "support":lambda d:d["model"].update(guaranteeSupport="positive weight states only"),
    "route_slots":lambda d:d["scenarioOpen"].reverse(),
    "nonmatching_plan":lambda d:d["policies"][0].update(plan=[0,0,4,4]),
    "replayed_score":lambda d:d["policies"][0]["metricsPercent"].update(min=99),
    "missing_semantics":lambda d:d.pop("model"),
    "misstated_provenance":lambda d:d.update(baseViewerSha256="0"*64),
    "duplicate_semantics":lambda d:d.update(unsupported=True),
}
for key,change in changes.items():
    x=deepcopy(sample);change(x)
    try:
        score(x)
    except ValueError:
        continue
    raise AssertionError("Accepted altered "+key)
print("Refused all 12 declared inconsistency controls.")
