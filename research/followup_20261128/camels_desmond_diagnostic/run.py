"""Observed-forcing retrospective diagnostic; pinned private source CSV."""
from collections import defaultdict
import argparse
import csv
from datetime import date, datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np

HASH="a518584f87fc44d2f0fba23237013ab5769bb69e196309ea6fc1628ac825a30a"
A=(.8,.82,.84,.86,.88,.9,.92,.94,.96,.98,.99,.995,1.)
C=tuple(i/10 for i in range(11))
NAMES=("persistence","recession","cehgear","gradgb")
FIELDS=("date","group","model","mae","end_abs","peak_abs","peak_hour_abs")
def labels(training):
    for yr in (range(2007,2011) if training else range(2012,2016)):
        t=date(yr,1,1)
        while t.year==yr:
            if (t.year<=2014 and t.month in (1,2,12) and (t.month,t.day)!=(2,29)):
                yield t,"train" if training else str(yr)
            elif yr==2015 and t.month==12 and 4<=t.day<=8:
                yield t,"desmond"
            t+=timedelta(days=1)
def load(path,training):
    assert path.stat().st_size==16198844 and sha256(path.read_bytes()).hexdigest()==HASH
    expected=dict(labels(training))
    raw=defaultdict(list)
    with path.open() as f:
        for row in csv.DictReader(f):
            t=datetime.fromisoformat(row["date"])
            dy=t.date()
            if dy not in expected:
                continue
            vals=[]
            for k in ("discharge_spec","precipitation_cehgear","precipitation_gradgb","discharge_flag"):
                try: vals.append(float(row[k]))
                except ValueError: vals.append(float("nan"))
            raw[dy].append((t.hour,t.minute,t.second,*vals))
    days=[]
    counts=defaultdict(lambda:dict(expected=0,eligible=0))
    for dy,group in expected.items():
        counts[group]["expected"]+=1
        rr=raw.get(dy,[])
        if [(h,m,s) for h,m,s,*_ in rr] != [(h,0,0) for h in range(24)]:
            continue
        vals=np.array([r[3:] for r in rr])
        if not np.isfinite(vals).all() or np.any(vals[:,:3]<0) or not np.all(vals[:,3]==0):
            continue
        days.append((dy,group,vals[:,:3]))
        counts[group]["eligible"]+=1
    return days,dict(counts)
def vec(p,a):
    acc=np.zeros(len(p))
    out=[]
    for r in p.T:
        acc=a*acc+(1-a)*r
        out.append(acc)
    return np.asarray(out).T
def fit(path):
    rows,counts=load(path,True)
    assert rows
    data=np.array([v for _,_,v in rows])
    y=data[:,1:,0]
    params={}
    for name,col in zip(NAMES[1:],(None,1,2)):
        ranking=[]
        for a in A:
            initial=data[:,0,0,None]*a**np.arange(1,24)[None,:]
            signal=0 if col is None else vec(data[:,1:,col],a)
            for c in ((0,) if col is None else C):
                ranking.append((float(abs(initial+c*signal-y).mean()),c,a))
        error,c,a=min(ranking)
        params[name]={"a":a,"c":c,"training_mae":round(error,12)}
    out={"source_hash":HASH,"counts":counts,"parameters":params,
         "protocol_sha256":sha256(Path("PROTOCOL.md").read_bytes()).hexdigest()}
    return out
def score(path,lock):
    assert lock["source_hash"]==HASH
    assert lock["protocol_sha256"]==sha256(Path("PROTOCOL.md").read_bytes()).hexdigest()
    days,counts=load(path,False)
    assert counts["desmond"]["eligible"]==5
    result=[]
    for day,group,data in days:
        y=data[1:,0]
        for name,col in zip(NAMES,(None,None,1,2)):
            p=lock["parameters"].get(name,{"a":1.,"c":0.})
            a,c=p["a"],p["c"]
            q=data[0,0]*a**np.arange(1,24)
            if col is not None:
                q=q+c*vec(data[None,1:,col],a)[0]
            result.append((str(day),group,name,*(f"{v:.12f}" for v in
                          (abs(q-y).mean(),abs(q[-1]-y[-1]),abs(q.max()-y.max()),
                           abs(q.argmax()-y.argmax())))))
    return counts,result
def main():
    p=argparse.ArgumentParser()
    p.add_argument("stage",choices=("fit","score"))
    p.add_argument("station",type=Path)
    p.add_argument("--fit",type=Path,default=Path("fit.json"))
    args=p.parse_args()
    if args.stage=="fit":
        with args.fit.open("x") as f:
            json.dump(fit(args.station),f,indent=2,sort_keys=True)
            f.write("\n")
    else:
        with args.fit.open() as f:
            lock=json.load(f)
        counts,rows=score(args.station,lock)
        from sys import stdout
        w=csv.writer(stdout,lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)
        Path("counts.json").write_text(json.dumps(counts,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    main()
