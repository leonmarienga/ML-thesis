"""Evaluate fixed and OOF-trained one-step funding policies; no FY2025 rows."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score,balanced_accuracy_score,confusion_matrix,precision_recall_fscore_support

from baseline import metrics,require
COLUMNS=("specialist","band_median","global_median","global_extra_trees","global_ridge")
MULT=np.array([1.,.50,.75,.90,1.10,1.25,1.50])
BUCKETS=np.array([0.,5e4,5e5,5e6,1e8,3e8,7.5e8])
SEEDS=range(20261130,20261135)
CS=[f"p{k}" for k in range(6)]

def file_sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def contexts(x):
    return [(int(b),int(v>=.6)) for b,v in zip(x.predicted_band,x[CS].max(axis=1))]

def build_keys(tr, band_only=False):
    c=contexts(tr)
    groups={}
    for i,(k,h) in enumerate(c):
        for ctx in (("*",),(k,),(k,h)):
            if band_only and ctx==("*",):continue
            groups.setdefault(ctx,[]).append(i)
    eligible={k:np.array(v) for k,v in groups.items()
              if k==("*",) or tr.iloc[v].event_group.nunique()>=10}
    return c,eligible

def chain(ctx,band_only=False):
    return (ctx,(ctx[0],)) if band_only else (ctx,(ctx[0],),("*",))

def train_sampled(tr,L,seed,band_only=False):
    c,index=build_keys(tr,band_only)
    rng=np.random.default_rng(seed)
    scores={k:np.zeros(L.shape[1]) for k in index}; counts={k:np.zeros(L.shape[1],dtype=int) for k in index}
    trace=[]
    for turn in range(30):
        running=[]
        for i in rng.permutation(len(tr)):
            paths=[k for k in chain(c[i],band_only) if k in index]
            if not paths:continue
            key=paths[0]
            if rng.random()<.20:choice=int(rng.integers(L.shape[1]))
            else:choice=int(np.argmin(np.divide(scores[key],counts[key],out=np.full(L.shape[1],np.inf),where=counts[key]>0)))
            l=L[i,choice]; running.append(l)
            for k in paths:
                counts[k][choice]+=1;scores[k][choice]+=l
        trace.append(-float(np.mean(running)) if running else None)
    averages={k:scores[k]/counts[k] for k in index if counts[k].min()>0}
    return averages,trace,{str(k):v.tolist() for k,v in counts.items()}

def choose(rows,table,band_only=False,default=0):
    decisions=[]; fallbacks={}
    for ctx in contexts(rows):
        key=next((k for k in chain(ctx,band_only) if k in table),None)
        fallbacks[str(key)]=fallbacks.get(str(key),0)+1
        decisions.append(default if key is None else int(np.argmin(table[key])))
    return np.array(decisions),fallbacks

def full(tr,L):
    return {k:L[v].mean(axis=0) for k,v in build_keys(tr)[1].items()}

def scores(g):
    a=g.target.to_numpy(); p=g.amount.to_numpy()
    out=metrics(a,p);out["episodes"]=int(g.event_group.nunique())
    return out

def paired(g,h,level):
    m=g.merge(h,on=["disasterNumber","fyDeclared","event_group"],suffixes=("","_base"),validate="one_to_one")
    require(len(m)==len(g)==len(h) and np.array_equal(m.target,m.target_base),"Comparability failure")
    ae=abs(m.amount-m.target)-abs(m.amount_base-m.target)
    group=pd.DataFrame(dict(event_group=m.event_group,value=ae)).groupby("event_group")["value"].agg(["sum","size"])
    rng=np.random.default_rng(309917)
    idx=rng.integers(len(group),size=(2000,len(group)))
    draw=group["sum"].to_numpy()[idx].sum(axis=1)/group["size"].to_numpy()[idx].sum(axis=1)
    tailset=set(m.loc[m.target>=5e7,"event_group"])
    inf={str(x):float(ae[m.event_group!=x].mean()) for x in sorted(tailset)}
    return {"mean_delta_mae":float(ae.mean()),"ci_level":level,
            "interval":np.quantile(draw,[(1-level)/2,(1+level)/2]).tolist(),
            "groups":len(group),"leave_one_cat_episode_out":inf}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("ledger",type=Path);p.add_argument("receipt",type=Path)
    p.add_argument("protocol",type=Path);p.add_argument("out",type=Path);opt=p.parse_args()
    started=time.perf_counter()
    pin=json.loads(opt.receipt.read_text())
    require(pin["outputs"]["candidate_rows.csv"]==file_sha(opt.ledger),"Candidate hash mismatch")
    require("Pre-score protocol:" in opt.protocol.read_text() and "20261134" in opt.protocol.read_text(),"Protocol gate")
    a=pd.read_csv(opt.ledger)
    require(set(a.outer_fy)==set(range(2019,2025)) and 2010<=a.fyDeclared.min()<=a.fyDeclared.max()<=2024,"Outside admitted history")
    rows=[]; audit={}; classifier=[]
    for year in range(2019,2025):
        tr=a.query("outer_fy==@year and role=='inner_oof'").copy()
        held=a.query("outer_fy==@year and role=='held'").copy()
        require(tr.fyDeclared.max()<year and held.fyDeclared.eq(year).all() and not set(tr.event_group)&set(held.event_group),"Outer guard")
        require(tr.disasterNumber.is_unique and held.disasterNumber.is_unique and len(tr)==pin["fold_support"][str(year)]["oof_count"],"OOF roster")
        y=tr.target.to_numpy()
        train=tr.drop(columns=["target","actual_band"])
        test=held.drop(columns=["target","actual_band"])
        identity=held[["disasterNumber","fyDeclared","event_group","actual_band","predicted_band","incidentType","target"]].copy()
        require(np.array_equal(test[CS].to_numpy().argmax(axis=1),test.predicted_band.to_numpy()),"Route boundary")
        classifier.append(held[["target","actual_band","predicted_band",*CS]])
        audit[str(year)]={"seed_training":{},"actions":{}}
        summary=audit[str(year)]
        def save(name,x,code=None):
            require(len(x)==len(test) and np.all(np.isfinite(x)) and np.min(x)>=0,"Invalid amount")
            rows.append(identity.assign(method=name,amount=x,action=(code if code is not None else -1)))
        for k in COLUMNS:save(k,test[k].to_numpy())
        L=lambda actions:abs(actions-y[:,None])/1e6
        initial=test.specialist.to_numpy()
        info={"selection":(train[list(COLUMNS)].to_numpy(),test[list(COLUMNS)].to_numpy()),
              "correction":(train.specialist.to_numpy()[:,None]*MULT,initial[:,None]*MULT),
              "discrete":(np.tile(BUCKETS,(len(train),1)),np.tile(BUCKETS,(len(test),1)))}
        eligible=[int(k) for k,g in train.groupby("predicted_band") if g.event_group.nunique()>=20]
        summary["separate_eligible_predicted_bands"]=eligible
        for mode,(x,z) in info.items():
            losses=L(x); qi=full(train,losses); fixed=int(np.argmin(losses.mean(axis=0)))
            infer=lambda code:z[np.arange(len(test)),code]
            code,layers=choose(test,qi)
            save(mode+"_full",infer(code),code)
            save(mode+"_fixed",z[:,fixed],fixed)
            summary["actions"][mode]={"full_hierarchy":layers,"fixed_action":fixed,"sampled_hierarchy":{}}
            for seed in SEEDS:
                q,trace,n=train_sampled(train,losses,seed)
                code,layers=choose(test,q)
                save(f"{mode}_sampled_{seed}",infer(code),code)
                summary["seed_training"][f"{mode}_{seed}"]={"mean_negative_reward_trace":trace,"counts":n}
                summary["actions"][mode]["sampled_hierarchy"][str(seed)]=layers
                if mode=="selection":
                    bandcodes=code.copy()
                    for k in eligible:
                        i=np.flatnonzero(train.predicted_band.to_numpy()==k); j=np.flatnonzero(test.predicted_band.to_numpy()==k)
                        if not len(j):continue
                        local,_,_=train_sampled(train.iloc[i],losses[i],seed+10000*(k+1),True)
                        bc,_=choose(test.iloc[j],local,True)
                        bandcodes[j]=bc
                    require(np.array_equal(bandcodes[~test.predicted_band.isin(eligible)],code[~test.predicted_band.isin(eligible)]),"Nonlocal fallback changed")
                    save(f"selection_separate_{seed}",infer(bandcodes),bandcodes)
        e=np.log1p(y)-np.log1p(train.specialist.to_numpy())
        _,idx=build_keys(train)
        corrections={k:float(np.median(e[v])) for k,v in idx.items()}
        residual=np.array([next(corrections[k] for k in chain(ctx) if k in corrections) for ctx in contexts(test)])
        pred=np.clip(np.expm1(np.log1p(initial)+residual),.50*initial,1.50*initial)
        save("correction_supervised_residual",pred)

    f=pd.concat(rows,ignore_index=True)
    require(f.groupby("method").size().eq(376).all(),"Incomparable arms")
    results={}
    for name,g in f.groupby("method"):
        results[name]={"all":scores(g),"tail":scores(g[g.target>=5e7]),
                       "by_fy":{str(k):scores(v) for k,v in g.groupby("fyDeclared")},
                       "by_actual_band":{str(k):scores(v) for k,v in g.groupby("actual_band")},
                       "by_predicted_band":{str(k):scores(v) for k,v in g.groupby("predicted_band")},
                       "by_hazard":{str(k):scores(v) for k,v in g.groupby("incidentType")}}
    primary=[("selection_sampled_20261130","selection_full"),("correction_sampled_20261130","correction_full")]
    secondary=[("selection_full","selection_fixed"),("selection_full","specialist"),("selection_sampled_20261130","specialist"),
        ("selection_separate_20261130","selection_sampled_20261130"),("selection_full","global_median"),
        ("correction_full","specialist"),("correction_sampled_20261130","specialist"),("correction_supervised_residual","specialist"),
        ("discrete_sampled_20261130","discrete_full"),("discrete_sampled_20261130","global_median")]
    contrast={}
    for is_primary, pairs in [(True,primary),(False,secondary)]:
        for k,z in pairs:
            contrast[k+" minus "+z]=paired(f[f.method==k],f[f.method==z],.975 if is_primary else .95)
    c=pd.concat(classifier,ignore_index=True)
    t=c.actual_band.to_numpy();p=c.predicted_band.to_numpy();probs=c[CS].to_numpy()
    precision,recall,f1,support=precision_recall_fscore_support(t,p,labels=np.arange(6),zero_division=0)
    route={"accuracy":accuracy_score(t,p),"balanced_accuracy":balanced_accuracy_score(t,p),
           "precision":precision.tolist(),"recall":recall.tolist(),"macro_f1":float(f1.mean()),
           "counts":support.tolist(),"confusion":confusion_matrix(t,p,labels=np.arange(6)).tolist(),
           "multiclass_brier":float(np.mean(np.sum((np.eye(6)[t]-probs)**2,axis=1))),
           "tail_hits":int(np.sum((t>=3)&(p>=3))),"tail_false_alerts":int(np.sum((t<3)&(p>=3)))}
    opt.out.mkdir()
    f.sort_values(["method","fyDeclared","disasterNumber"]).to_csv(opt.out/"static_predictions.csv",index=False,float_format="%.16g")
    receipt={"metrics":results,"contrasts":contrast,"fixed_router":route,"training":audit,
             "input_sha256":file_sha(opt.ledger),"locked_protocol_sha256":file_sha(opt.protocol),
             "scope":"Retrospective static one-decision comparisons; no new held cohort"}
    (opt.out/"static_results.json").write_text(json.dumps(receipt,sort_keys=True,indent=2,allow_nan=False)+"\n")
    (opt.out/"runtime.json").write_text(json.dumps({"wall_seconds":time.perf_counter()-started},indent=2)+"\n")

if __name__=="__main__":main()
