"""RL-01: re-fit original forward-adapted specialists under their archived router.

No base model change or hyperparameter search. The archived router score is an
input to the monetary replay, not a separately validated or re-fit router here.
"""
import argparse, ast, csv, hashlib, json, math, platform, sys
from pathlib import Path
from statistics import fmean, median
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PIN={
 "cohort_features.csv":"1274fa8381abc34032b55bba4d78e71999f515a9",
 "forward_predictions.csv":"e8a929f679ebf16f7e7a8a15402313248738f915",
 "tail_point_predictions.csv":"5ad57025f591f9be62a80d6cd70220e7c2007759",
 "tail_point_metrics.csv":"e27bea0bcb4d19c07122bcf9fec1111f42f36365",
 "forward_specialist_support.csv":"d27996b75f6caa3ce473eed75030fc7f3d04182e",
 "thesis_forward_models.py":"f9e4a4a4359853b10960f28a74e0af9e258e468d",
 "thesis_rare_event_followup.py":"f01bf5fbc7636a972cf20b9596af30afe7a66e92",
}

def require(ok,msg):
    if not ok:raise ValueError(msg)

def identity(path):
    b=path.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()

def guarded_years(path):
    with path.open(newline="",encoding="utf-8") as f:
        years={int(r["fyDeclared"]) for r in csv.DictReader(f)}
    require(years and min(years)>=2010 and max(years)<=2024,"Unexpected fiscal year")

def select(path,names,ns):
    t=ast.parse(path.read_text())
    rows=[]
    for n in t.body:
        key=n.name if isinstance(n,ast.FunctionDef) else n.targets[0].id if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) else None
        if key in names:rows.append((key,n))
    require({k for k,_ in rows}==set(names),"Pinned definitions missing")
    exec(compile(ast.Module(body=[n for _,n in rows],type_ignores=[]),str(path),"exec"),ns)

def metrics(y,p):
    e=np.array(p)-np.array(y); a=np.abs(e); denom=sum((y-np.mean(y))**2)
    return {"n":len(y),"mae":float(np.mean(a)),"rmse":float(np.sqrt(np.mean(e**2))),
        "r2":float(1-sum(e**2)/denom) if denom>0 else None,"median_ae":float(np.median(a)),
        "log_mae":float(np.mean(abs(np.log1p(p)-np.log1p(y)))),"mean_signed_error":float(np.mean(e)),
        "over_n":int(sum(e>0)),"under_n":int(sum(e<0))}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("sources",type=Path);p.add_argument("out",type=Path);a=p.parse_args()
    pin=a.sources
    require(all(identity(pin/n)==h for n,h in PIN.items()),"Pinned Git blob changed")
    for n in ("cohort_features.csv","forward_predictions.csv","tail_point_predictions.csv"):guarded_years(pin/n)
    ns={**globals(),"BANDS":np.arange(6)}
    select(pin/"thesis_forward_models.py",["SEED","LABELS","YEARS","CATS","META","read_table","split"],ns)
    select(pin/"thesis_rare_event_followup.py",["LIMITS","design","specialist_amounts"],ns)
    data=ns["read_table"](pin/"cohort_features.csv")
    archive=pd.read_csv(pin/"forward_predictions.csv").query("variant == 'nested_metadata'")
    report=pd.read_csv(pin/"tail_point_predictions.csv")
    expected=pd.read_csv(pin/"tail_point_metrics.csv")
    expected_support=pd.read_csv(pin/"forward_specialist_support.csv").query("feature_scope=='metadata'")
    router=archive.set_index("disasterNumber",verify_integrity=True)
    cols=ns["CATS"]+ns["META"]
    prob_cols=[f"p_band_{i}" for i in range(6)]
    rows=[]; support=[]; roster=[]
    for year in ns["YEARS"]:
        train,test=ns["split"](data,year)
        route=router.loc[test.disasterNumber,prob_cols].to_numpy().argmax(axis=1)
        point,med,sup=ns["specialist_amounts"](train,test[cols],ns["META"])
        ids=test[["disasterNumber","target","event_group","fyDeclared","incidentType","actual_band"]].reset_index(drop=True)
        ordered=np.arange(len(test))
        variants={
            "nested_metadata":router.loc[test.disasterNumber,"predicted_amount"].to_numpy(),
            "forward_hurdle_and_band_specialists":point[ordered,route],
            "same_router_band_medians":med[ordered,route],
            "training_median_reference":np.repeat(train.target.median(),len(test)),
            "oracle_forward_band_specialists":point[ordered,test.actual_band.to_numpy(int)],
        }
        for key,vals in variants.items():rows.append(ids.assign(variant=key,amount_usd=vals,predicted_band=route))
        support.extend(dict(year=int(year),**x) for x in sup)
        roster.extend(dict(year=int(year),disasterNumber=int(row.disasterNumber),episode=str(row.event_group),role=role)
                      for role,t in [("train",train),("held",test)] for row in t.itertuples())
    ref=pd.DataFrame(support).reset_index(drop=True)
    pd.testing.assert_frame_equal(ref,expected_support[ref.columns].reset_index(drop=True))
    frame=pd.concat(rows,ignore_index=True)
    keys=["disasterNumber","event_group","fyDeclared","variant"]
    checked=frame.merge(report,on=keys,validate="one_to_one",suffixes=("","_archived"))
    require(len(checked)==len(frame)==1880,"Roster mismatch")
    require(np.max(abs(checked.target-checked.target_archived))<=1e-6,"Archived label difference")
    require(np.array_equal(checked.actual_band,checked.actual_band_archived),"Archived band mismatch")
    diffs={k:float(max(abs(g.amount_usd-g.amount_usd_archived))) for k,g in checked.groupby("variant")}
    groups={}
    for key,g in frame.groupby("variant"):
        axes={"all":[("all",g)],"by_year":list(g.groupby("fyDeclared")),
              "by_hazard":list(g.groupby("incidentType")),"by_actual_band":list(g.groupby("actual_band")),
              "tail":[("at_least_50m",g[g.target>=50e6])]}
        groups[key]={axis:{str(k):metrics(d.target.to_numpy(),d.amount_usd.to_numpy()) for k,d in values} for axis,values in axes.items()}
        archived=expected.query("variant==@key and axis=='obligations' and subset=='all'").iloc[0]
        groups[key]["archived_all_mae_usd"]=float(archived.mae_usd)
    a.out.mkdir()
    frame.to_csv(a.out/"predictions.csv",index=False)
    pd.DataFrame(roster).to_csv(a.out/"roster.csv",index=False)
    result={"scope":"Historical exploratory forward amount re-fit; router probabilities supplied from archive. True-band oracle is diagnostic only.",
        "pins":PIN,"environment":{"python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__,"sklearn":sklearn.__version__},
        "held":376,"episodes":int(frame.event_group.nunique()),"tail":13,"max_archived_row_delta_usd":diffs,
        "matches_archived_within_one_cent":all(x<=.01 for x in diffs.values()),"metrics":groups}
    print(json.dumps(result,sort_keys=True,indent=2,allow_nan=False))
if __name__=="__main__":main()
