"""Matched static correction sensitivity; reproduce original v1 dollar arm first."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from baseline import require
from static import (CS, MULT, SEEDS, build_keys, choose, file_sha, full,
                    scores, train_sampled)

LOCK = "7412b0c70a0adcf395e1cca11b9fd712d9a3cdb5154655b591bae664db3629ab"
M = 1e6
ROSTER = ["fyDeclared", "disasterNumber", "event_group"]
LABELS = ["target", "actual_band"]
OBJECTIVES = ("dollar", "log", "tail_cost")
GRIDS = ("relative", "additive")
OFFSETS = M*np.array([0.,-1.,-10.,-50.,1.,10.,50.])


def choices(a,grid):
    a = np.asarray(a).reshape(-1,1)
    if grid == "relative":
        return a*MULT
    return np.maximum(a+OFFSETS,0)


def loss(a,y,objective):
    if objective=="log":
        return abs(np.log1p(a/M)-np.log1p(y/M))
    l=abs(a-y)/M
    return l if objective=="dollar" else l*np.where((y>=50*M)&(a<y),2.,1.)


def fit(train,ta,training_target,grid,objective):
    x=choices(ta,grid)
    l=loss(x,training_target[:,None],objective)
    fixed=l.mean(axis=0)
    controllers={"fixed":int(np.argmin(fixed)), "full":full(train,l)}
    receipt={"eligible_contexts":{str(k):{"rows":len(i),"groups":int(train.iloc[i].event_group.nunique())}
                                   for k,i in build_keys(train)[1].items()},
             "fixed_mean_losses":fixed.tolist(),
             "available_training_rows_with_duplicate_values":int(np.sum(np.any(np.diff(np.sort(x,axis=1),axis=1)==0,axis=1))),
             "training_loss_tied_keys":{"fixed":int(sum(fixed==min(fixed))>1),
                   "full":int(sum(sum(v==min(v))>1 for v in controllers["full"].values()))},
             "sampled":{}}
    for seed in SEEDS:
        key=f"sampled_{seed}"
        tab,trace,n=train_sampled(train,l,seed)
        controllers[key]=tab
        receipt["training_loss_tied_keys"][key]=int(sum(sum(v==min(v))>1 for v in tab.values()))
        receipt["sampled"][key]={"counts":n,"reward_trace":trace}
    return controllers,receipt


def features(held):
    return held[["predicted_band","specialist",*CS]]


def predict(held,grid,controller):
    require(list(held)==["predicted_band","specialist",*CS],"Unexpected policy inputs")
    z=choices(held.specialist,grid)
    if isinstance(controller,int):
        code=np.full(len(z),controller)
        layer={"all":len(z)}
    else:
        code,layer=choose(held,controller)
    return z[np.arange(len(z)),code],code,layer


def details(g):
    y=g.target.to_numpy(); a=g.amount.to_numpy()
    return {**scores(g), "objectives":{o:float(loss(a,y,o).mean()) if len(a) else None for o in OBJECTIVES},
            "targets_ge_50m_detected":int(np.sum((a>=50*M)&(y>=50*M))),
            "below_50m_flagged":int(np.sum((a>=50*M)&(y<50*M))),
            "zero_base_moves":int(np.sum((g.specialist==0)&(a>0)))}


def run(ledger, receipt, archive):
    source=pd.read_csv(ledger)
    require(source.fyDeclared.between(2010,2024).all() and set(source.outer_fy)==set(range(2019,2025)), "Unapproved dates")
    a0=pd.read_csv(archive)
    a0=a0[a0.method.str.startswith("correction_") & ~a0.method.str.contains("residual")]
    records=[]; meta={}
    for fy in sorted(source.outer_fy.unique()):
        tr=source.query("outer_fy==@fy and role=='inner_oof'")
        held=source.query("outer_fy==@fy and role=='held'")
        require(tr.fyDeclared.max()<fy and held.fyDeclared.eq(fy).all()
                and not set(tr.event_group)&set(held.event_group)
                and tr.disasterNumber.is_unique and held.disasterNumber.is_unique
                and len(tr)==receipt["fold_support"][str(fy)]["oof_count"],"Chronological roster")
        for part in (tr,held):
            require(np.array_equal(part[CS].to_numpy().argmax(axis=1),part.predicted_band),"Router integrity")
        modified=held.copy()
        modified["target"]=np.where(held.target>=50*M,0,700*M)
        modified["actual_band"]=np.where(held.target>=50*M,0,5)
        require((modified.actual_band!=held.actual_band).all(), "Mutation incomplete")
        x=features(held); twin=features(modified)
        pd.testing.assert_frame_equal(x,twin,check_exact=True)
        y=held[ROSTER+LABELS+["predicted_band","incidentType","specialist"]].copy()
        records.append(y.assign(method="none", action=0, amount=x.specialist))
        meta[str(fy)]={}
        for grid in GRIDS:
            zz=choices(x.specialist,grid)
            for objective in OBJECTIVES:
                policy,fit_info=fit(tr.drop(columns=LABELS),tr.specialist.to_numpy(),tr.target.to_numpy(),grid,objective)
                key=f"{objective}_{grid}"
                meta[str(fy)][key]={**fit_info,"held_fallbacks":{},"available_held_rows_with_duplicate_values":
                                    int(np.sum(np.any(np.diff(np.sort(zz,axis=1),axis=1)==0,axis=1)))}
                for name,mod in policy.items():
                    amount,action,layer=predict(x,grid,mod)
                    z,c,_=predict(twin,grid,mod)
                    require(np.array_equal(z,amount) and np.array_equal(c,action),"Label mutation")
                    out=y.assign(method=f"{key}_{name}",action=action,amount=amount)
                    records.append(out)
                    meta[str(fy)][key]["held_fallbacks"][name]=layer
                    if key=="dollar_relative":
                        old=a0[(a0.fyDeclared==fy)&(a0.method==f"correction_{name}")]
                        pair=out.merge(old,on=ROSTER,validate="one_to_one",suffixes=("","_old"))
                        require(len(pair)==len(old)==len(out) and np.array_equal(pair.action,pair.action_old)
                                and np.allclose(pair.amount,pair.amount_old,atol=.01,rtol=0),"V1 parity")
    out=pd.concat(records,ignore_index=True).sort_values(["method",*ROSTER])
    require(len(out)==43*376 and out.groupby("method").size().eq(376).all()
            and not out.duplicated(["method",*ROSTER]).any()
            and int((out[out.method=="none"].target>=50*M).sum())==13,"Unmatched rows")
    return out,meta


def summarize(out):
    arms={name:g for name,g in out.groupby("method")}
    metrics={n:{"overall":details(g),"tail":details(g[g.target>=50*M]),
                **{by:{str(k):details(z) for k,z in g.groupby(by)} for by in
                   ("fyDeclared","actual_band","predicted_band","incidentType")}} for n,g in arms.items()}
    pair={}; grid_diff={}
    tail_groups=set(arms["none"].loc[arms["none"].target>=50*M,"event_group"])
    for o in OBJECTIVES:
        for grid in GRIDS:
            key=f"{o}_{grid}"
            a,b=arms[f"{key}_sampled_20261130"],arms[f"{key}_full"]
            require(a[ROSTER].reset_index(drop=True).equals(b[ROSTER].reset_index(drop=True)),
                    "Pair misalignment")
            d=loss(a.amount.to_numpy(),a.target.to_numpy(),o)-loss(b.amount.to_numpy(),b.target.to_numpy(),o)
            g=pd.DataFrame({"episode":a.event_group.to_numpy(),"d":d}).groupby("episode").d.agg(["sum","size"])
            picks=np.random.default_rng(20261201).integers(len(g),size=(6000,len(g)))
            draw=g["sum"].to_numpy()[picks].sum(1)/g["size"].to_numpy()[picks].sum(1)
            loo=[float(d[a.event_group.to_numpy()!=ep].mean()) for ep in sorted(tail_groups)]
            pair[key]={"sampled_minus_full":float(d.mean()),"bound":np.quantile(draw,[.05/12,1-.05/12]).tolist(),
                       "leave_one_catastrophic_episode_range":[min(loo),max(loo)]}
        for c in ("fixed","full","sampled_20261130"):
            grid_diff[f"{o}_{c}"]={p:metrics[f"{o}_additive_{c}"]["overall"]["objectives"][p]
                                         -metrics[f"{o}_relative_{c}"]["overall"]["objectives"][p]
                                  for p in OBJECTIVES}
    return dict(metrics=metrics,primary=pair,descriptive_additive_minus_relative=grid_diff,
                cases=376,arms=43,tail_cases=13,exact_same_case_membership=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("ledger","receipt","archive_v1","protocol","out"):
        p.add_argument(k,type=Path)
    x=p.parse_args()
    pinned=json.loads(x.receipt.read_text())
    require(file_sha(x.ledger)==pinned["outputs"]["candidate_rows.csv"] and file_sha(x.protocol)==LOCK,"Pin mismatch")
    out,audit=run(x.ledger,pinned,x.archive_v1)
    x.out.mkdir()
    f=x.out/"reward_actions.csv"
    out.to_csv(f,index=False,float_format="%.17g")
    doc={**summarize(out),"training":audit,"ledger_sha256":file_sha(x.ledger),"prediction_sha256":file_sha(f),
         "protocol_sha256":LOCK,"v1_amount_tolerance":.01,"mutated_held_cases":376}
    (x.out/"reward_actions.json").write_text(json.dumps(doc,sort_keys=True,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
