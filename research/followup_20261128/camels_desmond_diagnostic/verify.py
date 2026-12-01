"""Separate data selector, recurrence, grid search and aggregation."""
from collections import defaultdict
from datetime import date,datetime
from hashlib import sha256
from statistics import mean
from pathlib import Path
import csv
import json
import math
import sys
import numpy as np

def group(d):
    if d.month in (1,2,12) and (d.month,d.day)!=(2,29):
        if 2007<=d.year<=2010:
            return "train"
        if 2012<=d.year<=2014:
            return str(d.year)
    if date(2015,12,4)<=d<=date(2015,12,8):
        return "desmond"
    return None
def parse(p):
    assert sha256(p.read_bytes()).hexdigest()=="a518584f87fc44d2f0fba23237013ab5769bb69e196309ea6fc1628ac825a30a"
    cases=defaultdict(list)
    with p.open() as f:
        rd=csv.reader(f)
        assert next(rd)==["date","precipitation_cehgear","precipitation_gradgb","discharge_spec",
            "discharge_vol","discharge_flag","level","level_flag"]
        for x in rd:
            d=date.fromisoformat(x[0][:10])
            if group(d):
                cases[d].append(x)
    good=defaultdict(list)
    lens=defaultdict(int)
    for d,v in sorted(cases.items()):
        g=group(d)
        lens[g]+=1
        assert [x[0] for x in v]==[f"{d} {h:02d}:00:00" for h in range(24)]
        try:
            values=[[float(x[k]) for k in (3,1,2,5)] for x in v]
        except ValueError:
            continue
        if not all(all(math.isfinite(q) and q>=0 for q in row[:3]) and row[-1]==0
            for row in values):
            continue
        good[g].append((d,np.array(values)))
    return good,{g:{"expected":n,"eligible":len(good[g])} for g,n in lens.items()}
def prediction(x,a,c,col):
    state=x[:,0,0].copy()
    ys=[]
    for t in range(1,24):
        if col:
            state = a*state+(1-a)*c*x[:,t,col]
        else:
            state = a*state
        ys.append(state)
    return np.array(ys).T
def run(path):
    groups,counts=parse(path)
    lock=json.loads(Path("fit.json").read_text())
    assert {"train":counts.pop("train")}==lock["counts"]
    assert counts==json.loads(Path("counts.json").read_text())
    modes={"persistence":0,"recession":0,"cehgear":1,"gradgb":2}
    train=np.array([x for _,x in groups.pop("train")])
    for k in list(modes)[1:]:
        col=modes[k]
        aa=[x/1000 for x in list(range(800,981,20))+[990,995,1000]]
        cc=[i/10 for i in range(11)] if col else [0]
        e,c,a=min((abs(prediction(train,a,c,col)-train[:,1:,0]).mean(),c,a) for a in aa for c in cc)
        p=lock["parameters"][k]
        assert (c,a)==(p["c"],p["a"]) and abs(e-p["training_mae"])<1e-10
    observed={}
    for g,rows in groups.items():
        X=np.array([x for _,x in rows])
        y=X[:,1:,0]
        for k,col in modes.items():
            p=lock["parameters"].get(k,{"a":1.,"c":0.})
            pr=prediction(X,p["a"],p["c"],col)
            for i,(d,_) in enumerate(rows):
                r,z=pr[i],y[i]
                obs=[mean(abs(float(rr)-float(zz)) for rr,zz in zip(r,z)),
                     abs(float(r[-1])-float(z[-1])),abs(max(r)-max(z)),
                     abs(list(r).index(max(r))-list(z).index(max(z)))]
                observed[str(d),g,k]=obs
    groupscores=defaultdict(list)
    maximum=0.
    consumed=set()
    desmond=[]
    with open("scores.csv") as f:
        for r in csv.DictReader(f):
            key=r["date"],r["group"],r["model"]
            assert key not in consumed
            consumed.add(key)
            vals=[float(r[x]) for x in ("mae","end_abs","peak_abs","peak_hour_abs")]
            maximum=max(maximum,*(abs(u-v) for u,v in zip(vals,observed[key])))
            groupscores[key[1:]].append(vals)
            if r["group"]=="desmond":
                desmond.append(r)
    assert consumed==set(observed) and len(consumed)==1080 and maximum<1e-9
    summary={}
    for (g,k),v in groupscores.items():
        summary.setdefault(g,{})[k]=dict(zip(("mae","end_abs","peak_abs","peak_hour_abs"),
                  (round(mean(s),12) for s in zip(*v))))
    return {"daily_method_rows":len(consumed),"largest_metric_error":format(maximum,".3g"),
            "counts":counts,"metrics_mm_h_excluding_peak_hour":summary}
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
