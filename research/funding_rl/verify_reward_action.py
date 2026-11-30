"""Separate standard-library empty-network verification of exported reward/action receipts."""
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

root=Path(sys.argv[1])
path=root/"reward_actions.csv"
with path.open(newline="") as fh:
    rd=list(csv.DictReader(fh))
doc=json.loads((root/"reward_actions.json").read_text())
assert hashlib.sha256(path.read_bytes()).hexdigest()==doc["prediction_sha256"]
arms=defaultdict(dict)
mult=[1.,.50,.75,.90,1.10,1.25,1.50]
offsets=[0,-1e6,-10e6,-50e6,1e6,10e6,50e6]
for row in rd:
    name=row["method"]
    key=(int(row["fyDeclared"]),int(row["disasterNumber"]),row["event_group"])
    amount,y,base=(float(row[s]) for s in ("amount","target","specialist"))
    a=int(row["action"])
    assert key[0] in range(2019,2025) and key not in arms[name] and 0<=a<7
    expected = base*mult[a] if "_relative_" in name else (max(base+offsets[a],0) if "_additive_" in name else base)
    assert math.isclose(amount,expected,rel_tol=1e-14,abs_tol=1e-7),(name,key,amount,expected)
    arms[name][key]=(amount,y,base)
assert len(arms)==43 and len(rd)==16168
assert all(set(vals)==set(arms["none"]) and len(vals)==376 for vals in arms.values())
assert sum(v[1]>=50e6 for v in arms["none"].values())==13

def cost(a,y,o):
    if o=="log":
        return abs(math.log1p(a/1e6)-math.log1p(y/1e6))
    return abs(a-y)/1e6*(2 if o=="tail_cost" and y>=50e6 and a<y else 1)

def eq(a,b):
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10),(a,b)

cells=0
for name,arm in arms.items():
    assert all(v[1:]==arms["none"][k][1:] for k,v in arm.items())
    for label,vals in (("overall",list(arm.values())),("tail",[v for v in arm.values() if v[1]>=50e6])):
        m=doc["metrics"][name][label]
        for o,l in m["objectives"].items():
            eq(l,mean(cost(a,y,o) for a,y,b in vals))
            cells+=1
        eq(m["mae"],mean(abs(a-y) for a,y,b in vals))
        assert m["targets_ge_50m_detected"]==sum(a>=50e6 and y>=50e6 for a,y,b in vals)
        assert m["below_50m_flagged"]==sum(a>=50e6 and y<50e6 for a,y,b in vals)
        assert m["zero_base_moves"]==sum(b==0 and a>0 for a,y,b in vals)

for key,info in doc["primary"].items():
    obj=key.rsplit("_",1)[0]
    a=arms[key+"_sampled_20261130"]
    f=arms[key+"_full"]
    diff={k:cost(v[0],v[1],obj)-cost(f[k][0],v[1],obj) for k,v in a.items()}
    eq(info["sampled_minus_full"],mean(diff.values()))
    episodes={k[2] for k,v in a.items() if v[1]>=50e6}
    loo=[mean(v for k,v in diff.items() if k[2]!=ep) for ep in episodes]
    eq(info["leave_one_catastrophic_episode_range"][0],min(loo))
    eq(info["leave_one_catastrophic_episode_range"][1],max(loo))
print(json.dumps({"verified_case_arm_rows":len(rd),"verified_pooled_and_tail_reward_cells":cells,
                  "verified_primary_points_and_influence_ranges":len(doc["primary"])},sort_keys=True))
