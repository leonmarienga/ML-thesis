"""Independently check the exported fixed-router physical comparison."""
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

root=Path(sys.argv[1])
p=root/"physical_controller.csv"
summary=json.loads((root/"physical_controller.json").read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==summary["prediction_sha256"]
arms=defaultdict(dict)
with p.open(newline="") as f:
    for r in csv.DictReader(f):
        key=(int(r["fyDeclared"]),int(r["disasterNumber"]),r["event_group"])
        assert 2019<=key[0]<=2024
        k=(r["arm"],r["policy"])
        assert key not in arms[k]
        y,pred,base=(float(r[v]) for v in ("target","amount","specialist"))
        multipliers=[1.,.50,.75,.90,1.10,1.25,1.50]
        assert math.isclose(pred,base*multipliers[int(r["action"])],abs_tol=1e-7,rel_tol=1e-14)
        arms[k][key]=(y,pred,base,int(r["predicted_band"]),r["physical_coverage_any"]=="True")
ref=arms["metadata","none"]
assert len(ref)==376 and len(arms)==24
tail={k for k,x in ref.items() if x[0]>=50e6}
assert len(tail)==13 and len({k[-1] for k in tail})==11 and len({k[-1] for k in ref})==325
coverage={k for k,v in ref.items() if v[-1]}
assert summary["coverage"]["declaration_rows_any"]==len(coverage)
assert summary["coverage"]["tail_rows_any"]==len(coverage&tail)
assert summary["coverage"]["episode_groups_any"]==len({k[-1] for k in coverage})
abserr={}
cells=0
for arm,d in arms.items():
    assert d.keys()==ref.keys()
    assert all(d[k][0]==ref[k][0] and d[k][-2:]==ref[k][-2:] for k in ref)
    # Upper bands' direct estimates are identical through every arm.
    assert all(d[k][2]==ref[k][2] for k in ref if ref[k][-2]>=3)
    abserr[arm]={k:abs(v[0]-v[1]) for k,v in d.items()}
    candidate=summary["metrics"]["_".join(arm)]
    for subset,m in [(ref.keys(),candidate["overall"]),(tail,candidate["tail"])]:
        assert m["n"]==len(subset)
        assert math.isclose(m["mae"],mean(abserr[arm][k] for k in subset),abs_tol=1e-5)
        cells+=1
v=lambda a,p,k:abserr[a,p][k]
diffs={
 "values_minus_flags_uncorrected":{k:v("values","none",k)-v("flags","none",k) for k in ref},
 "change_in_sampled_minus_full_gap":{k:(v("values","sampled_20261130",k)-v("values","full",k))
                              -(v("flags","sampled_20261130",k)-v("flags","full",k)) for k in ref},
}
for name,d in diffs.items():
    c=summary["primary"][name]
    assert math.isclose(mean(d.values()),c["delta_mae"],abs_tol=1e-5)
    for e,l in c["leave_one_cat_episode_out"].items():
        assert math.isclose(mean(w for k,w in d.items() if k[-1]!=e),l,abs_tol=1e-5)
print(json.dumps({"verified_case_arm_rows":sum(map(len,arms.values())),
                  "verified_overall_tail_mae_cells":cells,"verified_primary_component_means":len(diffs),
                  "verified_primary_influence_cells":len(diffs)*11,"upper_direct_amount_parity":True}))
