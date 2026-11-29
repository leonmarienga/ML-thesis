"""Matched target-blind monetary-band count sensitivity."""
import argparse,hashlib,json,platform
from pathlib import Path
import numpy as np
import pandas as pd
import scipy,sklearn
from sklearn.ensemble import ExtraTreesClassifier,ExtraTreesRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
import baseline as b
import oof
from static import scores,paired

FIXED={"fixed3":[1e5,5e7],"fixed4":[1e5,1e6,5e7],"fixed6":[1e5,1e6,5e7,2e8,5e8],
       "fixed8":[1e4,1e5,1e6,1e7,5e7,2e8,5e8]}
LOCK="658cad15f6f1c998bb86ef3ddfa8884394783d1debf9119a9c5d26e0483fe8aa"

def cuts_for(y):
    cut=np.quantile(y[y>0],[.2,.4,.6,.8],method="linear")
    b.require(np.all(cut>0) and np.all(np.diff(cut)>0),"Quantile band cannot be formed")
    return np.r_[np.nextafter(0.,1.),cut]

def bin_ids(x,cuts):return np.searchsorted(cuts,x,side="right")
def expert(a,y,z):
    reg=ExtraTreesRegressor(n_estimators=160,min_samples_leaf=3,random_state=20261117,n_jobs=1)
    return np.expm1(reg.fit(a,np.log1p(y)).predict(z))

def global_models(a,y,z):
    pos=y>0
    p=LogisticRegression(C=.25,max_iter=1000).fit(a,pos).predict_proba(z)[:,1]
    return {"global_median":np.repeat(np.median(y),len(z)),
            "global_logtrees":np.clip(expert(a,y,z),0,y.max()),
            "global_hurdle":np.clip(expert(a[pos],y[pos],z)*(p>=.5),0,y.max())}

def amount_bank(train,a,z,cuts):
    y=train.target.to_numpy()
    g=bin_ids(y,cuts)
    lo=np.r_[0,cuts];hi=np.r_[cuts,np.inf]
    mat=[];profile=[]
    for k,l in enumerate(lo):
        full=g==k; pos=full&(y>0)
        groups=train.loc[pos,"event_group"].nunique()
        around=np.repeat(np.median(y[full]) if full.any() else l,len(z))
        fitted=int(pos.sum())>=15 and groups>=10
        if fitted:
            around=expert(a[pos],y[pos],z)
            if np.any(full&(y==0)):
                risk=LogisticRegression(C=.25,max_iter=1000).fit(a[full],pos[full]).predict_proba(z)[:,1]
                around *= risk>=.5
        mat.append(np.clip(around,l,np.nextafter(hi[k],0)))
        profile.append({"bin":k,"training_rows":int(full.sum()),"positive_training_rows":int(pos.sum()),
                        "positive_training_episodes":int(groups),"amount_model_fitted":fitted})
    return np.column_stack(mat),g,profile

def infer(train,test_features,env):
    b.require(list(test_features.columns)==oof.FEATURES,"Held predictive fields not allowlisted")
    a,z=env["design"](train,test_features,env["META"])
    y=train.target.to_numpy()
    arms={}
    for name,c in {**FIXED,"quantile6":cuts_for(y)}.items():
        cuts=np.array(c)
        amounts,g,profile=amount_bank(train,a,z,cuts)
        mod=ExtraTreesClassifier(n_estimators=80,min_samples_leaf=6,max_features=.8,
                                   class_weight="balanced",random_state=20261117,n_jobs=1).fit(a,g)
        p=np.zeros_like(amounts);p[:,mod.classes_]=mod.predict_proba(z)
        routes=p.argmax(1);b.require(np.allclose(p.sum(1),1),"Invalid probability")
        arms[name]=(p,amounts,routes,cuts,profile)
    return arms, global_models(a,y,z)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ["pins","protocol","out"]:ap.add_argument(n,type=Path)
    x=ap.parse_args()
    b.require(hashlib.sha256(x.protocol.read_bytes()).hexdigest()==LOCK,"Changed locked protocol")
    ns=oof.setup(x.pins); d=ns["read_table"](x.pins/"cohort_features.csv")
    r=[]; details={}; mutations=0
    for year in ns["YEARS"]:
        tr,te=ns["split"](d,year)
        arms,globalp=infer(tr,oof.masked(te),ns)
        flip=te.copy();flip["target"]=np.where(te.actual_band.eq(5),0,7e8);flip["actual_band"]=np.where(te.actual_band.eq(5),0,5)
        twin,twing=infer(tr,oof.masked(flip),ns)
        b.require(all(np.array_equal(arms[k][i],twin[k][i]) for k in arms for i in range(4))
                  and all(np.array_equal(globalp[k],twing[k]) for k in globalp),"Predictor responds to held targets")
        mutations+=len(te)
        ids=te[["fyDeclared","disasterNumber","event_group","actual_band","incidentType","target"]].copy()
        roster=oof.index_rows(tr,te)
        detail={}
        for name,(p,aa,pick,cuts,prof) in arms.items():
            known=bin_ids(te.target.to_numpy(),cuts); k=np.arange(len(te))
            pred=aa[k,pick]
            r.append(ids.assign(method=name,amount=pred,chosen_band=pick,evaluator_band=known,
                                 route_probabilities=[";".join(format(q,".16g") for q in item) for item in p]))
            r.append(ids.assign(method=name+"_oracle",amount=aa[k,known],chosen_band=known,
                                evaluator_band=known,route_probabilities=""))
            detail[name]={"thresholds":cuts.tolist(),"confusion":confusion_matrix(known,pick,labels=np.arange(p.shape[1])).tolist(),
                          "train_support":prof,"fallback_routed_n":int(sum(not prof[j]["amount_model_fitted"] for j in pick))}
        for method,p in globalp.items():r.append(ids.assign(method=method,amount=p,chosen_band=-1,evaluator_band=-1,route_probabilities=""))
        details[str(year)]={"membership":roster,"arms":detail}
    df=pd.concat(r,ignore_index=True)
    b.require(df.groupby("method").size().eq(376).all() and mutations==376 and df.method.nunique()==13,"Matched design")
    result={}
    for k,g in df.groupby("method"):
        eligible=g.target>=50e6;y=g.actual_band.to_numpy();p=bin_ids(g.amount.to_numpy(),FIXED["fixed6"])
        result[k]={"overall":scores(g),"tail":scores(g[eligible]),"by_year":{str(fy):scores(v) for fy,v in g.groupby("fyDeclared")},
                   "common_six_amount_confusion":confusion_matrix(y,p,labels=np.arange(6)).tolist(),
                   "tail_amount_hits":int(np.sum(eligible&(p>=3))),"tail_amount_false_positive":int(np.sum(~eligible&(p>=3)))}
    pair={}
    for arm in ["fixed3","fixed4","fixed8","quantile6"]:
        pair[arm+" minus fixed6"]=paired(df[df.method==arm],df[df.method=="fixed6"],.9875)
    x.out.mkdir(); pf=x.out/"band_predictions.csv"; df.to_csv(pf,index=False,float_format="%.16g")
    summary={"scope":"Exploratory matched historical; oracle is evaluator-only","episode_cluster_bootstrap":True,
       "primary_contrasts":pair,"metrics":result,"folds":details,"held_label_mutation_cases":mutations,
       "python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"pandas":pd.__version__,"sklearn":sklearn.__version__,
       "protocol_sha256":LOCK,"prediction_sha256":hashlib.sha256(pf.read_bytes()).hexdigest()}
    (x.out/"band_results.json").write_text(json.dumps(summary,indent=2,sort_keys=True,allow_nan=False)+"\n")

if __name__=="__main__":main()
