"""Independent Node entry-point replay of the pinned companion ablation."""
import argparse
import csv
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
from statistics import fmean

GIT={
 "source.csv":"1274fa8381abc34032b55bba4d78e71999f515a9",
 "pins/run.mjs":"e54908432e9cc7dd3a2e24d3c08b651994d88538",
 "pins/allocation.mjs":"ad59c7977343697d7a08b9d8347d9b261f18ac46",
 "pins/summary.json":"68b9b4fcb0daedc05097b8200f28a257cbcd2a92",
 "pins/predictions.csv":"5cf23b8efaf14e03aa455540d95bf022ef94b5fb",
 "pins/allocation_summary.json":"6bac0b53acb77e2b0b9cf99444fa78760801224d",
 "pins/allocation_cases.csv":"a0ee5d3db7a3554a7d2234197d9416f4b4803ba2",
}

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def sha(b):return sha256(b).hexdigest()
def git(b):return sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def read(p):return json.loads(p.read_text(encoding="utf-8"))
def table(p):
    with p.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f))

def almost(x,y,tol):
    return abs(x-y)<=tol

def numdiff(x,y):
    if x==y:return (0,0)
    if isinstance(x,dict) and isinstance(y,dict) and x.keys()==y.keys():
        diffs=[numdiff(x[k],y[k]) for k in x]
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        diffs=[numdiff(a,b) for a,b in zip(x,y)]
    elif type(x) in (float,int) and type(y) in (float,int):
        diffs=[(1,abs(x-y))]
    else:raise ValueError("Mismatched nonnumeric values or structure")
    return sum(d[0] for d in diffs),max((d[1] for d in diffs),default=0)

def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("in_dir",type=Path);arg.add_argument("output",type=Path)
    opt=arg.parse_args()
    root,out=opt.in_dir,opt.output
    require(all(git((root/p).read_bytes())==v for p,v in GIT.items()),"Git blob mismatch")
    src=table(root/"source.csv")
    require(len(src)==971 and sum(x["incidentType"]!="Biological" for x in src)==912 and all(2010<=int(x["fyDeclared"])<=2024 for x in src),"Unexpected historical roster")
    require(all(x["event_group"] for x in src),"Empty episode group")
    out.mkdir()
    ml,a1=out/"ml",out/"allocation"
    subprocess.run(["node",str(root/"pins/run.mjs"),str(root/"source.csv"),str(ml)],check=True)
    subprocess.run(["node",str(root/"pins/allocation.mjs"),str(a1)],check=True)
    pub,rep=read(root/"pins/summary.json"),read(ml/"summary.json")
    require(pub["provenance"]["blob_sha"]==GIT["source.csv"],"Bad attached provenance")
    md={key:numdiff(pub[key],rep[key]) for key in ("folds","metrics","paired")}
    require(md["folds"]==(0,0) and md["metrics"]==(0,0) and md["paired"][1]<=1e-6,"Disagreed on archived ML scores")
    archival,run=table(root/"pins/predictions.csv"),table(ml/"predictions.csv")
    require(len(archival)==len(run)==8272,"ML row count differs")
    ml_diffs=[]
    for p,q in zip(archival,run):
        require(p.keys()==q.keys() and all(p[k]==q[k] for k in p if k!="prediction"),"ML identity/labeled row differs")
        ml_diffs.append(abs(float(p["prediction"])-float(q["prediction"])))
    require(max(ml_diffs)<=1e-6,"Dollar prediction mismatch")
    for r in rep["metrics"]:
        a=[x for x in run if x["screen"]==str(r["screen"]).lower() and x["method"]==r["method"]]
        require(len(a)==376 and len({x["id"] for x in a})==376,"Mismatched ML roster")
        tail=[x for x in a if int(x["band"])>=3]
        require(len(tail)==r["tail_n"]==13,"Mismatched tail roster")
        for result,rows in [("mae",a),("tailMAE",tail)]:
            require(almost(r[result],fmean(abs(float(x["actual"])-float(x["prediction"])) for x in rows),1e-6),"Independent MAE mismatch")

    paper,model=read(root/"pins/allocation_summary.json"),read(a1/"simulation.json")
    require(all(paper[k]==model[k] for k in ("states","trainingEpisodes","heldEpisodes")),"Simulation metadata mismatch")
    ad=numdiff(paper["metrics"],model["metrics"])
    require(ad[1]<=1e-12,"Simulation summary differs")
    old=table(root/"pins/allocation_cases.csv");new=model["cases"]
    require(len(old)==len(new)==5400 and len({(r["ratio"],r["noise"],r["j"]) for r in new})==1800,
            "Simulation triplet count differs")
    sim_diffs=[]
    for p,q in zip(old,new):
        require(p.keys()==q.keys() and p["policy"]==q["policy"] and int(p["j"])==q["j"]
                and all(float(p[k])==q[k] for k in ("ratio","noise")),"Simulation case or arm differs")
        for k in ("service","weighted","late","high","waste","spent","objective"):
            if q[k] is None:
                require(p[k]=="","Missing value differs")
                continue
            sim_diffs.append(abs(float(p[k])-q[k]))
    require(max(sim_diffs)<=1e-12,"Simulation case values differ")
    for m in model["metrics"]:
        group=[r for r in new if all(r[k]==m[k] for k in ("ratio","noise","policy"))]
        require(len(group)==m["n"]==300,"Allocation cell incomplete")
        for k in ("service","weighted","late","high","waste","spent","objective"):
            require(almost(m[k],fmean(r[k] for r in group if r[k] is not None),1e-12),"Independent simulation metric mismatch")
    altered=0
    for x in src:
        if x["fyDeclared"]=="2024" and x["incidentType"]!="Biological":
            val=0 if float(x["target"])>=1e5 else 700_000_000
            x.update(target=str(val),actual_band=str(0 if val==0 else 5))
            altered+=1
    require(altered==88,"Wrong counterfactual holdout length")
    flip=out/"counterfactual.csv"
    with flip.open("w",encoding="utf-8",newline="") as f:
        wr=csv.DictWriter(f,list(src[0]),lineterminator="\n");wr.writeheader();wr.writerows(src)
    newml=out/"flip"
    subprocess.run(["node",str(root/"pins/run.mjs"),str(flip),str(newml)],check=True)
    flipped=table(newml/"predictions.csv")
    require(len(flipped)==len(run),"Changed counterfactual roster length")
    same,oracle=0,0
    for a,b in zip(run,flipped):
        require(all(a[k]==b[k] for k in ("screen","fy","id","group","method")),"Changed counterfactual row keys")
        if a["fy"]!="2024":
            require(a==b,"Post-period target changed an earlier row")
            continue
        require(a["band"]!=b["band"],"Counterfactual band unchanged")
        if a["method"]=="fixed_oracle":
            require(a["route"]!=b["route"],"Oracle did not consume changed labels")
            oracle+=1
        else:
            require(a["prediction"]==b["prediction"] and a["route"]==b["route"],"Non-oracle read held label")
            same+=1
    require(same==1760 and oracle==176,"Counterfactual arm count differs")
    print(json.dumps({
        "upstream_git_blobs":GIT,"node":subprocess.check_output(["node","--version"],text=True).strip(),
        "ml":{"matched_rows":len(run),"prediction_numeric_differences":sum(x!=0 for x in ml_diffs),
              "max_prediction_abs_difference_usd":max(ml_diffs),"fold_metric_paired_difference_counts_and_maxima":md,
              "prediction_replay_sha256":sha((ml/"predictions.csv").read_bytes()),
              "summary_replay_sha256":sha((ml/"summary.json").read_bytes())},
        "allocation":{"matched_rows":len(new),"case_numeric_differences":sum(x!=0 for x in sim_diffs),
                     "max_case_abs_difference":max(sim_diffs),"metric_difference_counts_and_maxima":ad,
                     "replay_sha256":sha((a1/"simulation.json").read_bytes())},
        "counterfactual_FY2024":{"labels_changed":altered,"unchanged_nonoracle_rows":same,"changed_oracle_routes":oracle},
        "scope":"Numerical, not byte-for-byte replay; no new held cohort or participants"
    },sort_keys=True,indent=2))

if __name__=="__main__":
    main()
