"""Historical >=$50M screen under exactly matched annual review workload."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression

import baseline as b
import oof
from band_count import FIXED, bin_ids

LOCK = "17f97f6c591c731ef3c507123b3864de9cdc2ac9fb0d10ed3640a1a586af603a"
ARMS = ("fixed6", "binary_trees", "binary_logit")
QUOTAS = (5, 10, 15)
THRESHOLD = 50_000_000
KEYS = ["fyDeclared", "disasterNumber"]


def infer(train, held_features, env):
    b.require(list(held_features.columns) == oof.FEATURES, "Unapproved predictor")
    a, z = env["design"](train, held_features, env["META"])
    target = train.target.to_numpy()
    y = target >= THRESHOLD
    b.require(len(np.unique(y)) == 2, "Binary target unsupported")
    bands = bin_ids(target, FIXED["fixed6"])

    def trees(labels):
        return ExtraTreesClassifier(n_estimators=80, min_samples_leaf=6, max_features=.8,
                                    class_weight="balanced", random_state=20261117,
                                    n_jobs=1).fit(a, labels)

    router = trees(bands)
    return np.column_stack((
        router.predict_proba(z)[:, router.classes_ >= 3].sum(axis=1),
        trees(y).predict_proba(z)[:, 1],
        LogisticRegression(C=.25, class_weight="balanced", max_iter=1000).fit(a,y).predict_proba(z)[:,1],
    ))


def metrics(flags, target):
    n, positives, hits = (int(v) for v in (flags.sum(), target.sum(), (flags & target).sum()))
    return dict(n=len(target), positives=positives, alerts=n, tp=hits, fp=n-hits, fn=positives-hits,
                precision=hits/n if n else None, recall=hits/positives if positives else None)


def contrasts(ledger):
    positive = ledger.positive.to_numpy()
    a = ledger.alert10_fixed6.to_numpy()
    eligible = ledger.event_group[positive].unique()
    rng = np.random.default_rng(20261130)
    idx = pd.factorize(ledger.event_group, sort=True)[0]
    n = len(np.unique(idx))
    draws = rng.integers(0,n,size=(5000,n))
    support = np.bincount(idx, weights=positive, minlength=n)[draws].sum(axis=1)
    result = {}
    for name in ARMS[1:]:
        flags = ledger[f"alert10_{name}"].to_numpy()
        delta = (flags.astype(int) - a.astype(int)) * positive
        counts = np.bincount(idx, weights=delta, minlength=n)[draws].sum(axis=1)
        lopo = [float(delta[ledger.event_group != g].sum()/positive[ledger.event_group != g].sum()) for g in eligible]
        result[name] = dict(delta_tp=int(delta.sum()), delta_recall=float(delta.sum()/positive.sum()),
                            bootstrap95=np.quantile(counts[support>0]/support[support>0],[.025,.975]).tolist(),
                            discarded_zero_positive=int((support==0).sum()), positive_episodes=len(eligible),
                            leave_positive_episode_out_range=[min(lopo),max(lopo)])
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("pins", "protocol", "band_outputs", "out"):
        ap.add_argument(k, type=Path)
    x = ap.parse_args()
    b.require(hashlib.sha256(x.protocol.read_bytes()).hexdigest()==LOCK, "Protocol differs")
    prev = json.loads((x.band_outputs/"band_results.json").read_text())
    apath=x.band_outputs/"band_predictions.csv"
    b.require(hashlib.sha256(apath.read_bytes()).hexdigest()==prev["prediction_sha256"], "Archive hash mismatch")
    pd0=pd.read_csv(apath).query('method == "fixed6"').set_index(KEYS)
    env=oof.setup(x.pins)
    data=env["read_table"](x.pins/"cohort_features.csv")
    batches=[]
    parity=[]
    for fy in env["YEARS"]:
        train,held=env["split"](data,fy)
        b.require(oof.index_rows(train,held)==prev["folds"][str(fy)]["membership"], "Roster differs")
        p=infer(train,oof.masked(held),env)
        mutant=held.copy()
        mutant["target"]=np.where(held.target>=THRESHOLD,0,7e8)
        mutant["actual_band"]=np.where(held.target>=THRESHOLD,0,5)
        b.require(np.array_equal(p,infer(train,oof.masked(mutant),env)) and
                  (mutant.actual_band!=held.actual_band).all() and
                  ((mutant.target>=THRESHOLD)!=(held.target>=THRESHOLD)).all(), "Mutation check")
        frame=held[KEYS+["target","event_group"]].reset_index(drop=True)
        ref=pd0.loc[pd.MultiIndex.from_frame(frame[KEYS])]
        b.require(np.array_equal(ref.event_group.to_numpy(),frame.event_group.to_numpy()) and
                  np.allclose(ref.target,frame.target,atol=.00001,rtol=0), "Misaligned archive")
        archival_score=np.array([sum(float(q) for q in s.split(";")[3:]) for s in ref.route_probabilities])
        parity.append(float(np.max(np.abs(archival_score-p[:,0]))))
        b.require(parity[-1]<=1e-14 and np.isfinite(p).all() and (p>=0).all() and (p<=1+1e-14).all(), "Score parity")
        frame["positive"]=frame.target>=THRESHOLD
        for j,name in enumerate(ARMS):
            # Use 17 significant digits below to retain IEEE-754 ties/order on CSV roundtrip.
            frame[f"score_{name}"]=p[:,j]
            order=np.lexsort((frame.disasterNumber,-p[:,j]))
            rank=np.empty(len(frame),dtype=int)
            rank[order]=np.arange(1,len(frame)+1)
            frame[f"rank_{name}"]=rank
            for q in QUOTAS:
                frame[f"alert{q}_{name}"]=rank<=(q*len(frame)+99)//100
        batches.append(frame)
    out=pd.concat(batches,ignore_index=True)
    b.require(len(out)==376 and not out.duplicated(KEYS).any() and out.event_group.nunique()==325
              and int(out.positive.sum())==13, "Cohort differs")
    results={}
    for q in QUOTAS:
        results[q]={}
        for name in ARMS:
            col=f"alert{q}_{name}"
            per_year={str(y):metrics(g[col],g.positive) for y,g in out.groupby("fyDeclared")}
            b.require(all(v["alerts"]==(q*v["n"]+99)//100 for v in per_year.values()),"Quota failure")
            results[q][name]={**metrics(out[col],out.positive),"per_year":per_year}
    x.out.mkdir()
    path=x.out/"screen_scores.csv"
    out.to_csv(path, index=False,float_format="%.17g")
    summary={"results":results,"primary_contrasts":contrasts(out),"positive_cases":13,
             "unique_episode_groups":325,"held_mutation_cases":len(out),"max_archive_score_delta":max(parity),
             "score_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"protocol_sha256":LOCK}
    (x.out/"screen_results.json").write_text(json.dumps(summary,sort_keys=True,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
