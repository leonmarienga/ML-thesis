"""Independent point/paired arithmetic and common route checks."""
from collections import Counter,defaultdict
from csv import DictReader
import gzip,hashlib,json,math,sys
from pathlib import Path
from statistics import fmean

def openread(p):
    return gzip.open(p,"rt",encoding="utf-8",newline="") if p.suffix==".gz" else p.open(encoding="utf-8",newline="")

def need(ok,s):
    if not ok:raise ValueError(s)

pp,j=map(Path,sys.argv[1:])
with openread(j) as f:r=json.load(f)
h=gzip.decompress(pp.read_bytes()) if pp.suffix==".gz" else pp.read_bytes()
need(hashlib.sha256(h).hexdigest()==r["prediction_sha256"],"Prediction receipt mismatch")
data=defaultdict(dict)
with openread(pp) as f:
    for row in DictReader(f):
        key=int(row["fyDeclared"]),int(row["disasterNumber"]),row["event_group"]
        need(2019<=key[0]<=2024 and key not in data[row["method"]],"Case uniqueness or year")
        data[row["method"]][key]=row
ref=data["fixed6"]
need(len(ref)==376 and len({k[2] for k in ref})==325 and len(data)==13,"Corpus count")
loss={}
for arm,rows in data.items():
    need(rows.keys()==ref.keys(),"Case mismatch")
    ae={}; tail={}
    m=[[0]*6 for _ in range(6)]
    for k,x in rows.items():
        y,p=float(x["target"]),float(x["amount"])
        need(float(ref[k]["target"])==y and math.isfinite(p) and p>=0,"Outcome mismatch or invalid prediction")
        ae[k]=abs(y-p)
        if y>=5e7:tail[k]=ae[k]
        label=sum(p>=z for z in (1e5,1e6,5e7,2e8,5e8))
        m[int(x["actual_band"])][label]+=1
        if x["route_probabilities"]:
            v=list(map(float,x["route_probabilities"].split(";")))
            need(abs(sum(v)-1)<1e-12 and int(x["chosen_band"])==v.index(max(v)),"Invalid route probabilities")
    loss[arm]=ae
    for key,parts in [("overall",ae),("tail",tail)]:
        need(abs(r["metrics"][arm][key]["mae"]-fmean(parts.values()))<1e-5,"Independent MAE")
    need(len(tail)==13 and m==r["metrics"][arm]["common_six_amount_confusion"],"Tail/common matrix")
for label,contrast in r["primary_contrasts"].items():
    a,b=label.split(" minus "); deltas={k:loss[a][k]-loss[b][k] for k in ref}
    need(abs(fmean(deltas.values())-contrast["mean_delta_mae"])<1e-5,"Primary contrast")
    for k,x in contrast["leave_one_cat_episode_out"].items():
        need(abs(fmean(d for i,d in deltas.items() if i[2]!=k)-x)<1e-5,"Tail influence")
print(json.dumps({"cases":len(ref),"arms":len(data),"prediction_rows":sum(map(len,data.values())),
      "mae_checks":26,"common_matrix_checks":13,"paired_mean_checks":4,"influence_checks":44},sort_keys=True,indent=2))
