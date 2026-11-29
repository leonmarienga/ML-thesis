"""Check fidelity of archived nested metadata routing before controller transfer."""
import argparse,json,hashlib
from pathlib import Path
from time import perf_counter
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score,precision_recall_fscore_support,
                             mean_absolute_error,mean_squared_error,median_absolute_error,r2_score)
import baseline as base
import oof

def choose(env,train,validation_year,fitness):
    """Reproduce the metadata branch of pinned fit_year; retain split receipts."""
    splits=[env["split"](train,y) for y in (validation_year-2,validation_year-1)]
    fold_ids=[oof.index_rows(t,v) for t,v in splits]
    grid=env["GRID"]
    rows=[]
    for family,params in grid.items():
        for hp in params:
            values=[]
            for t,v in splits:
                p,a=env["fit_predict"](t,oof.masked(v),env["META"],family,hp)
                values.append(env["score"](v,a,p))
            mean=pd.DataFrame(values).mean()
            rows.append({"family":family,"hp":hp,"macro_f1":float(mean.macro_f1),"mae_usd":float(mean.mae_usd)})
    pick=(max(rows,key=lambda x:x["macro_f1"]) if fitness=="route" else min(rows,key=lambda x:x["mae_usd"]))
    return pick,rows,fold_ids

def predictions(env,train,test,year,which="route"):
    pick,grid,ids=choose(env,train,year,which)
    p,a=env["fit_predict"](train,oof.masked(test),env["META"],pick["family"],pick["hp"])
    return p,a,{"pick":pick,"grid":grid,"selection_folds":ids}

def main():
    t0=perf_counter()
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("pins",type=Path);a.add_argument("out",type=Path)
    x=a.parse_args()
    base.require(base.identity(x.pins/"forward_predictions.csv")==base.PIN["forward_predictions.csv"],"Archived probability pin")
    base.guarded_years(x.pins/"forward_predictions.csv")
    env=oof.setup(x.pins)
    env.update(accuracy_score=accuracy_score,precision_recall_fscore_support=precision_recall_fscore_support,
               mean_absolute_error=mean_absolute_error,mean_squared_error=mean_squared_error,median_absolute_error=median_absolute_error,r2_score=r2_score)
    base.select(x.pins/"thesis_forward_models.py",["GRID","score"],env)
    source=env["read_table"](x.pins/"cohort_features.csv")
    stored=pd.read_csv(x.pins/"forward_predictions.csv").query("variant=='nested_metadata'").set_index("disasterNumber",verify_integrity=True)
    absolute_tol=1e-12
    checks={};rows=[];outer_receipts={}
    cols=[f"p_band_{i}" for i in range(6)]
    for year in env["YEARS"]:
        train,held=env["split"](source,year)
        base.require(np.array_equal(stored.loc[held.disasterNumber,"fyDeclared"],held.fyDeclared),"Archived case year")
        expected=stored.loc[held.disasterNumber,cols].to_numpy()
        p,_,r=predictions(env,train,held,year)
        maxerr=float(np.max(abs(p-expected))); mismatch=int(np.sum(p.argmax(1)!=expected.argmax(1)))
        checks[str(year)]={"held_rows":len(held),"max_probability_delta":maxerr,"route_mismatch_n":mismatch,
                           "passed":maxerr<=absolute_tol and mismatch==0,"choice":r["pick"]}
        outer_receipts[str(year)]=r
        part=held[["disasterNumber","fyDeclared","event_group"]].copy()
        for i in range(6):part[f"local_p{i}"]=p[:,i];part[f"archive_p{i}"]=expected[:,i]
        rows.append(part)
    passed=all(x["passed"] for x in checks.values())
    inner={}
    if passed:
        for year in env["YEARS"]:
            train,held=env["split"](source,year)
            allowed=set(train.disasterNumber)
            q={}
            for inner_year in range(year-3,year):
                t,v=env["split"](train,inner_year)
                p,_,r=predictions(env,t,v,inner_year)
                member=oof.index_rows(t,v)
                seen=set(member["train"]+member["validation"])
                for f in r["selection_folds"]:seen.update(f["train"]+f["validation"])
                base.require(seen<=allowed and not set(held.disasterNumber)&seen,"Inner data escaped outer training")
                q[str(inner_year)]={"decision":r,"partition":member,"p_shape":list(p.shape)}
            inner[str(year)]=q
    x.out.mkdir()
    pd.concat(rows,ignore_index=True).to_csv(x.out/"outer_probability_replay.csv",index=False)
    (x.out/"selection_receipts.json").write_text(json.dumps({"outer":outer_receipts,"inner":inner},
                                                            sort_keys=True,separators=(",",":"))+"\n")
    result={"scope":"Archived router identity gate, not a new controller outcome","all_outer_passed":passed,
      "relative_tolerance":0,"absolute_probability_tolerance":absolute_tol,"outer":checks,
      "inner_pairs_completed":sum(map(len,inner.values())),"requires_all_outer_identity_before_inner":True,
      "outputs":{k:hashlib.sha256((x.out/k).read_bytes()).hexdigest() for k in ["outer_probability_replay.csv","selection_receipts.json"]}}
    (x.out/"receipt.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True,indent=2),flush=True)
    print(f"Elapsed seconds {perf_counter()-t0:.2f}",flush=True)

if __name__=="__main__":main()
