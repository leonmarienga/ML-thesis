"""Nested purged, forward-only candidate ledger for matched amount controllers."""
import argparse, hashlib, json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesClassifier,RandomForestClassifier,RandomForestRegressor,HistGradientBoostingClassifier,HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
import baseline as b

FEATURES=["incidentType","state","declarationType","incident_month","declaration_delay_days",
          "ihProgramDeclared","iaProgramDeclared","paProgramDeclared","hmProgramDeclared"]
TARGETS=["target","actual_band"]
ID=["disasterNumber","fyDeclared","event_group"]
CANDIDATES=["specialist","band_median","global_median","global_extra_trees","global_ridge"]

def setup(pin):
    b.require(all(b.identity(pin/n)==b.PIN[n] for n in ("cohort_features.csv","thesis_forward_models.py","thesis_rare_event_followup.py")),"Source pin changed")
    b.guarded_years(pin/"cohort_features.csv")
    env={**vars(b),"BANDS":np.arange(6),"Ridge":Ridge,"ExtraTreesClassifier":ExtraTreesClassifier,
         "RandomForestClassifier":RandomForestClassifier,"RandomForestRegressor":RandomForestRegressor,
         "HistGradientBoostingClassifier":HistGradientBoostingClassifier,"HistGradientBoostingRegressor":HistGradientBoostingRegressor}
    b.select(pin/"thesis_forward_models.py",["SEED","LABELS","YEARS","CATS","META","read_table","split","estimators","fit_predict"],env)
    b.select(pin/"thesis_rare_event_followup.py",["LIMITS","design","specialist_amounts"],env)
    b.require(env["CATS"]+env["META"]==FEATURES,"Unexpected feature scope")
    return env

def emit_candidate(train, test_features, env):
    # Test enters here as an allowlisted feature-only frame, without IDs or labels.
    b.require(list(test_features.columns)==FEATURES,"Unexpected columns at predictive boundary")
    p, q=env["fit_predict"](train,test_features,env["META"],"extra_trees",6)
    by_band, m, support=env["specialist_amounts"](train,test_features,env["META"])
    band=p.argmax(axis=1); i=np.arange(len(test_features))
    tr,te=env["design"](train,test_features,env["META"])
    ridge=np.expm1(Ridge(alpha=5).fit(tr,np.log1p(train.target)).predict(te)).clip(0,max(train.target))
    data={f"p{k}":p[:,k] for k in range(6)}
    data.update(predicted_band=band,specialist=by_band[i,band],band_median=m[i,band],
                global_median=np.repeat(train.target.median(),len(band)),global_extra_trees=q,global_ridge=ridge)
    b.require(np.isfinite(np.array(list(data.values()))).all() and np.allclose(p.sum(axis=1),1),"Invalid output")
    return pd.DataFrame(data),support

def masked(frame):
    return frame.loc[:,FEATURES].reset_index(drop=True)

def fit_rows(train,test,env,outer,role):
    pred,sup=emit_candidate(train,masked(test),env)
    meta=test.loc[:,ID+["incidentType"]+TARGETS].reset_index(drop=True)
    return pd.concat([meta.assign(outer_fy=outer,role=role),pred],axis=1),sup

def index_rows(train,test):
    clock=min(test.start.min(),test.declaration.min())
    b.require(train.fyDeclared.max()<test.fyDeclared.min() and train.end.fillna(train.start).max()<clock
              and not set(train.event_group)&set(test.event_group),"Time or group boundary crossed")
    return dict(train=sorted(map(int,train.disasterNumber)),validation=sorted(map(int,test.disasterNumber)))

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("pins",type=Path)
    a.add_argument("out",type=Path)
    args=a.parse_args()
    env=setup(args.pins)
    source=env["read_table"](args.pins/"cohort_features.csv")
    b.require(source.event_group.notna().all(),"Ungrouped row")
    batches=[]; members={}; supports={}; mutations=0
    for year in env["YEARS"]:
        train,held=env["split"](source,year)
        key=str(year)
        members[key]={"outer":index_rows(train,held),"inner":{}}
        out,sup=fit_rows(train,held,env,year,"held")
        batches.append(out)
        flipped=held.copy()
        flipped["target"]=np.where(held.actual_band.eq(5),0,7e8)
        flipped["actual_band"]=np.where(held.actual_band.eq(5),0,5)
        changed,_=fit_rows(train,flipped,env,year,"held")
        pd.testing.assert_frame_equal(out.drop(columns=TARGETS),changed.drop(columns=TARGETS),check_exact=True)
        b.require((out["actual_band"]!=changed["actual_band"]).all(),"Mutation fixture did not change all labels")
        mutations+=len(held)
        counts=out["predicted_band"].value_counts().sort_index().to_dict()
        supports[key]={"held_count":len(held),"held_routed_counts":{str(k):int(v) for k,v in counts.items()},"inner":{}}
        held_groups=set(held.event_group)
        oof_sets=[]
        for i in range(year-3,year):
            a,v=env["split"](train,i)
            m=index_rows(a,v)
            b.require(set(m["train"]+m["validation"])<=set(members[key]["outer"]["train"])
                and not held_groups.intersection(set(a.event_group)|set(v.event_group)),"Nested fold escaped outer training")
            members[key]["inner"][str(i)]=m
            oof,support=fit_rows(a,v,env,year,"inner_oof")
            batches.append(oof)
            oof_sets.append(oof)
            supports[key]["inner"][str(i)]={"train_rows":len(a),"oof_rows":len(v),"band_support":support}
        z=pd.concat(oof_sets)
        b.require(z.disasterNumber.is_unique and len(z)>70,"Incomplete OOF support")
        supports[key]["oof_count"]=len(z)
        supports[key]["oof_groups"]=int(z.event_group.nunique())
        supports[key]["oof_predicted_groups_by_band"]={str(k):int(v) for k,v in z.groupby("predicted_band").event_group.nunique().items()}
    f=pd.concat(batches,ignore_index=True)
    b.require(mutations==376 and f.query("role=='held'").disasterNumber.is_unique,"Held roster mismatch")
    args.out.mkdir()
    f.to_csv(args.out/"candidate_rows.csv",index=False,float_format="%.16g")
    (args.out/"fold_membership.json").write_text(json.dumps(members,sort_keys=True,separators=(",",":"))+"\n")
    report=dict(source_commit="ac0d631f2e130cd7020f1c6d249882afce198d74",feature_allowlist=FEATURES,
        candidate_actions=CANDIDATES,held_rows=376,inner_oof_rows=len(f)-376,
        exact_held_label_mutation_cases=mutations,seed=int(env["SEED"]),fold_support=supports,
        scope="Exploratory historical workbook proxy; no controller fitted or scored here",
        router="Fixed metadata ExtraTrees, 80 trees, min leaf 6, not archived nested selection",
        outputs={n:hashlib.sha256((args.out/n).read_bytes()).hexdigest() for n in ["candidate_rows.csv","fold_membership.json"]})
    print(json.dumps(report,sort_keys=True,indent=2,default=lambda v:v.item() if isinstance(v,np.generic) else str(v)))

if __name__=="__main__":main()
