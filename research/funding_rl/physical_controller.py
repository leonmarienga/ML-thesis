"""Fixed-router, linkage-availability-controlled physical amount sensitivity."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

import baseline as b
import oof
from reward_action import details, features, fit, predict

LOCK = "dbcfd80ef8deeb3c1187786fef98b626ddad02cf1d119ef49de672ed7702e9ef"
PHYS = ["cyclone_max_wind_kt","cyclone_min_pressure_mb","cyclone_max_34kt_radius_nm","mtbs_burned_acres"]
FLAGS = [f+"__observed" for f in PHYS]
ARMS = ("metadata","flags","values")
IDS = ["disasterNumber","fyDeclared","event_group"]


def scope(train, held_features, ns, arm):
    allowed = oof.FEATURES+PHYS
    b.require(list(held_features)==allowed,"Held boundary violated")
    if arm not in ("flags","values"):
        raise ValueError(arm)
    # Training columns contain labels for fitting only. Test has an explicit allowlist.
    t=train.copy()
    h=held_features.copy()
    medians={}
    for f,flag in zip(PHYS,FLAGS):
        t[flag]=t[f].notna().astype(float)
        h[flag]=h[f].notna().astype(float)
        median=float(t[f].median()) if t[f].notna().any() else 0.
        t[f]=t[f].fillna(median)
        h[f]=h[f].fillna(median)
        medians[f]=median
    fields=ns["META"]+FLAGS+(PHYS if arm=="values" else [])
    bank,_,_=ns["specialist_amounts"](t,h,fields,geography=True)
    return bank,medians


def coverage(df):
    return {f:{"rows":int(df[f].notna().sum()),"groups":int(df.loc[df[f].notna(),"event_group"].nunique())} for f in PHYS}


def align(ledger, frame, role):
    v=ledger.set_index("disasterNumber",verify_integrity=True)
    d=frame.set_index("disasterNumber",verify_integrity=True)
    b.require(d.index.difference(v.index).empty, "Ledger missing case")
    g=v.loc[d.index].reset_index()
    b.require(g.role.eq(role).all() and np.array_equal(g.event_group,d.event_group) and
              np.array_equal(g.fyDeclared,d.fyDeclared) and np.array_equal(g.actual_band,d.actual_band) and
              np.allclose(g.target,d.target,rtol=0,atol=.00001),"Misaligned immutable scores")
    return g


def replay(c, m, env, d, source, archive):
    output=[]; audit={}
    for fy in env["YEARS"]:
        train, held=env["split"](d,fy)
        outer=m[str(fy)]
        b.require(oof.index_rows(train,held)==outer["outer"],"Outer mismatch")
        dev=source.query("outer_fy==@fy and role=='inner_oof'")
        te=source.query("outer_fy==@fy and role=='held'")
        b.require(len(dev)==c["fold_support"][str(fy)]["oof_count"] and len(te)==len(held),"Ledger size")
        val=align(te,held,"held")
        audit[str(fy)]={"outer":{"train":coverage(train),"held":coverage(held)},"inner":{},"policies":{}}
        pieces={arm:[] for arm in ARMS}
        held_arms={"metadata":val.copy()}
        for arm in ARMS[1:]:
            hv=held[oof.FEATURES+PHYS].reset_index(drop=True)
            change=held.assign(target=np.where(held.target>=5e7,0,7e8),
                                 actual_band=np.where(held.target>=5e7,0,5))
            b.require((change.actual_band!=held.actual_band).all(),"Fixture unchanged")
            a,med=scope(train,hv,env,arm)
            twin,_=scope(train,change[oof.FEATURES+PHYS].reset_index(drop=True),env,arm)
            b.require(np.array_equal(a,twin),"Held label changed physical amount")
            held_arms[arm]=val.assign(specialist=a[np.arange(len(val)),val.predicted_band])
            audit[str(fy)]["outer"][arm+"_training_medians"]=med
        for earlier in range(fy-3,fy):
            dt,dv=env["split"](train,earlier)
            rec=m[str(fy)]["inner"][str(earlier)]
            b.require(oof.index_rows(dt,dv)==rec and not set(dt.event_group).intersection(held.event_group)
                      and not set(dv.event_group).intersection(held.event_group),"Inner mismatch")
            inner=align(dev,dv,"inner_oof")
            pieces["metadata"].append(inner)
            audit[str(fy)]["inner"][str(earlier)]={"train":coverage(dt),"validation":coverage(dv)}
            for arm in ARMS[1:]:
                bank,med=scope(dt,dv[oof.FEATURES+PHYS].reset_index(drop=True),env,arm)
                pieces[arm].append(inner.assign(specialist=bank[np.arange(len(inner)),inner.predicted_band]))
                audit[str(fy)]["inner"][str(earlier)][arm+"_training_medians"]=med
        for arm in ARMS:
            x=held_arms[arm]
            t=pd.concat(pieces[arm],ignore_index=True)
            # Match original v1 ordering for pseudo-random exploration draws and parity.
            t=t.set_index("disasterNumber").loc[dev.disasterNumber].reset_index()
            b.require(len(t)==len(dev),"OOF count")
            if arm=="metadata":
                for f in ("specialist","target","actual_band","predicted_band"):
                    b.require(np.array_equal(t[f],dev[f]),"Metadata candidate parity")
            selected=x[IDS+["target","actual_band","predicted_band","incidentType","specialist"]].copy()
            selected["physical_coverage_any"]=held[PHYS].notna().any(axis=1).to_numpy()
            selected["physical_coverage_count"]=held[PHYS].notna().sum(axis=1).to_numpy()
            output.append(selected.assign(arm=arm,policy="none",amount=x.specialist.to_numpy(),action=0))
            controllers,receipt=fit(t.drop(columns=["target","actual_band"]),t.specialist.to_numpy(),
                                    t.target.to_numpy(),"relative","dollar")
            audit[str(fy)]["policies"][arm]={**receipt,"fallbacks":{}}
            for name,model in controllers.items():
                p,k,fb=predict(features(x),"relative",model)
                yhat=selected.assign(arm=arm,policy=name,amount=p,action=k)
                output.append(yhat)
                audit[str(fy)]["policies"][arm]["fallbacks"][name]=fb
                altered=x.assign(target=np.where(x.target>=5e7,0,7e8),actual_band=np.where(x.target>=5e7,0,5))
                pp,kk,_=predict(features(altered),"relative",model)
                b.require(np.array_equal(p,pp) and np.array_equal(k,kk),"Held mutation reached policy")
                if arm=="metadata":
                    orig=archive[(archive.method==f"correction_{name}")&(archive.fyDeclared==fy)]
                    pair=yhat.merge(orig,on=IDS,validate="one_to_one",suffixes=("","_v1"))
                    b.require(len(pair)==len(orig)==len(x) and np.array_equal(pair.action,pair.action_v1)
                              and np.allclose(pair.amount,pair.amount_v1,atol=.01,rtol=0),"V1 controller parity")
    out=pd.concat(output).sort_values(["arm","policy",*IDS]).reset_index(drop=True)
    b.require(len(out)==376*24 and out.groupby(["arm","policy"]).size().eq(376).all() and
              not out.duplicated(["arm","policy",*IDS]).any(),"Output roster")
    return out,audit


def summarize(d):
    by={(arm,pol):g.reset_index(drop=True) for (arm,pol),g in d.groupby(["arm","policy"])}
    ref=by["metadata","none"]
    y=ref.target.to_numpy()
    groups=ref.event_group.to_numpy()
    b.require(len(np.unique(groups))==325 and (y>=5e7).sum()==13
              and len(np.unique(groups[y>=5e7]))==11,"Unexpected tail/group support")
    for g in by.values():
        b.require(g[IDS].equals(ref[IDS]) and np.array_equal(g.target,y),"Not matched")
    def ae(a,k):
        return abs(by[a,k].amount.to_numpy()-y)
    def pair(delta):
        g=pd.DataFrame({"episode":groups,"d":delta}).groupby("episode").d.agg(["sum","size"])
        picks=np.random.default_rng(20261202).integers(len(g),size=(5000,len(g)))
        fit=g["sum"].to_numpy()[picks].sum(1)/g["size"].to_numpy()[picks].sum(1)
        return dict(delta_mae=float(delta.mean()), interval=np.quantile(fit,[.0125,.9875]).tolist(),
                    leave_one_cat_episode_out={str(k):float(delta[groups!=k].mean()) for k in sorted(set(groups[y>=5e7]))})
    def gap(a):
        return ae(a,"sampled_20261130")-ae(a,"full")
    metrics={}
    for (arm,policy),g in by.items():
        metrics[arm+"_"+policy]={"overall":details(g),"tail":details(g[g.target>=5e7]),
              "by_predicted_band":{str(k):details(v) for k,v in g.groupby("predicted_band")},
              "by_fy":{str(k):details(v) for k,v in g.groupby("fyDeclared")},
              "by_coverage":{str(k):details(v) for k,v in g.groupby("physical_coverage_any")}}
    return dict(metrics=metrics,primary={"values_minus_flags_uncorrected":pair(ae("values","none")-ae("flags","none")),
                                    "change_in_sampled_minus_full_gap":pair(gap("values")-gap("flags"))},
                descriptive={"flags_minus_metadata_uncorrected":pair(ae("flags","none")-ae("metadata","none")),
                             "values_minus_metadata_uncorrected":pair(ae("values","none")-ae("metadata","none"))},
                coverage={"declaration_rows_any":int(ref.physical_coverage_any.sum()),
                          "episode_groups_any":int(ref.loc[ref.physical_coverage_any,"event_group"].nunique()),
                          "tail_rows_any":int(ref.loc[ref.target>=5e7,"physical_coverage_any"].sum())},
                reference="FY2019–24 historical, no verified physical availability at cutoff")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("pins","ledger","receipt","memberships","archive","protocol","out"):
        parser.add_argument(k,type=Path)
    x=parser.parse_args()
    rec=json.loads(x.receipt.read_text())
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    b.require(sha(x.protocol)==LOCK and all(sha(p)==rec["outputs"][k] for p,k in
            ((x.ledger,"candidate_rows.csv"),(x.memberships,"fold_membership.json"))),"Pin mismatch")
    env=oof.setup(x.pins); data=env["read_table"](x.pins/"cohort_features.csv")
    r=pd.read_csv(x.ledger); archive=pd.read_csv(x.archive)
    out,audit=replay(rec,json.loads(x.memberships.read_text()),env,data,r,archive)
    x.out.mkdir()
    f=x.out/"physical_controller.csv"
    out.to_csv(f,index=False,float_format="%.17g")
    result={**summarize(out),"audit":audit,"prediction_sha256":sha(f),"protocol_sha256":LOCK,
            "identical_case_arm_rows":len(out),"held_label_mutation_cases":376}
    (x.out/"physical_controller.json").write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
