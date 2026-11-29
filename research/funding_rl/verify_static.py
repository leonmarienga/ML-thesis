"""Verify static point predictions and reported paired metrics from CSV alone."""
import csv,gzip,json,sys
from collections import defaultdict
from statistics import fmean
from pathlib import Path

def open_text(path):
    return gzip.open(path,"rt",encoding="utf8",newline="") if path.suffix==".gz" else path.open(encoding="utf8",newline="")

def require(ok,label):
    if not ok:raise ValueError(label)
def same(a,b):
    return abs(a-b)<1e-5

with open_text(Path(sys.argv[1])) as f:pub=json.load(f)
m=defaultdict(dict)
with open_text(Path(sys.argv[2])) as f:
    for r in csv.DictReader(f):
        i=(int(r["fyDeclared"]),int(r["disasterNumber"]),r["event_group"])
        y,p=float(r["target"]),float(r["amount"])
        k=r["method"]
        require(2019<=i[0]<=2024 and i not in m[k] and p>=0,"Roster, period or sign")
        m[k][i]=(y,abs(y-p))
base=m["specialist"]
require(len(base)==376 and len({k[2] for k in base})==325,"Held case and episode counts")
for k,r in m.items():
    require(r.keys()==base.keys() and all(r[i][0]==base[i][0] for i in base),"Nonidentical targets/roster")
    t=[e for y,e in r.values() if y>=5e7]
    require(len(t)==13 and same(fmean(e for _,e in r.values()),pub["metrics"][k]["all"]["mae"])
            and same(fmean(t),pub["metrics"][k]["tail"]["mae"]),"Monetary scores")
for label,j in pub["contrasts"].items():
    a,b=label.split(" minus ")
    delta={i:m[a][i][1]-m[b][i][1] for i in base}
    require(same(fmean(delta.values()),j["mean_delta_mae"]),"Primary paired delta")
    for grp,expected in j["leave_one_cat_episode_out"].items():
        require(same(fmean(e for k,e in delta.items() if k[2]!=grp),expected),"Influence deletion")
print(json.dumps({"rows":sum(map(len,m.values())),"policies":len(m),"all_and_tail_checks":len(m)*2,
                  "paired_mean_checks":len(pub["contrasts"]),"held_rows":len(base),
                  "scope":"Independent aggregations; not a separate held cohort"},sort_keys=True,indent=2))
