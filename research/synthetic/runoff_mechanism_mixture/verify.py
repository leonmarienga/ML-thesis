"""Separate convolution, quadratic grid selection and NumPy least squares."""
from collections import defaultdict
from csv import DictReader
from math import ceil, floor
from pathlib import Path
from random import Random
from statistics import mean,median
import json,sys
import numpy as np

def batch(seed,n):
    rng=Random(seed)
    rows=[]
    for _ in range(n):
        w=rng.randrange(101)
        start,fac=rng.randrange(4),rng.randrange(3,17)
        rain=np.maximum(0,fac-4*np.abs(np.arange(8)-start))+[rng.randrange(7) for _ in range(8)]
        excess=np.r_[np.maximum(0,rain-4+w/50),np.zeros(8)]
        def response(alpha):
            lag=np.arange(16)
            out=np.convolve(excess,alpha*(1-alpha)**lag)[:16]
            residual=excess @ ((1-alpha)**(16-lag))
            assert abs(sum(out)+residual-sum(excess)) < 1e-10
            assert min(out)>=0 and residual>=0
            return out
        lo,hi=(response(x) for x in (.2,.7))
        u,v=(response(x) for x in (.24,.63))
        p,q=(response(x) for x in (.11,.36))
        m=.8 if w>=50 else .2
        true=np.stack(((1-m)*u+m*v,m*u+(1-m)*v,(1-m)*p+m*q))
        rows.append((w,tuple(rain),lo,hi,true))
    return rows

def grid(lo,hi,y):
    d=(hi-lo).ravel()
    res=(y-lo).ravel()
    denominator=d@d
    unrounded=float(np.clip((d@res)/denominator,0,1))*20 if denominator else 0.
    return min((floor(unrounded),ceil(unrounded)),key=lambda i:(abs(unrounded-i),i))/20

def x(rows):
    return np.asarray([[1,sum(r)/100,max(r)/20,w/100] for w,r,*_ in rows])

def main(folder):
    keyfields=("seed","size","domain","stratum","arm")
    expected={}
    held=batch(80210,192)
    wet=np.asarray([r[0]>=50 for r in held])
    hlow=np.stack([r[2] for r in held]); hhigh=np.stack([r[3] for r in held])
    labels=np.asarray([r[4].max(axis=1) for r in held])
    cases=set((r[0],r[1]) for r in held)
    all_training=[]
    for seed in range(70710,70718):
        sample=batch(seed,72)
        all_training += [(r[0],r[1]) for r in sample]
        assert not cases.intersection((r[0],r[1]) for r in sample)
        for size in (18,72):
            rows=sample[:size]
            tw=np.asarray([r[0]>=50 for r in rows])
            a=np.stack([r[2] for r in rows]); b=np.stack([r[3] for r in rows]); y=np.stack([r[4][0] for r in rows])
            g=grid(a,b,y)
            w0=grid(a[~tw],b[~tw],y[~tw]) if any(~tw) else g
            w1=grid(a[tw],b[tw],y[tw]) if any(tw) else g
            fit=np.linalg.lstsq(np.vstack((x(rows),np.diag([0,1,1,1]))),np.r_[y.max(axis=1),np.zeros(4)],rcond=None)[0]
            pp=[hlow.max(1),hhigh.max(1),((hlow+hhigh)/2).max(1),
                ((1-g)*hlow+g*hhigh).max(1)]
            mix=np.where(wet,w1,w0)[:,None]
            pp += [((1-mix)*hlow+mix*hhigh).max(1),np.maximum(0,x(held)@fit)]
            for domain, target in zip(("nominal","reversed","outside_rate"),labels.T):
                for stratum, mask in (("all",np.ones(len(wet),dtype=bool)),("wet",wet),("dry",~wet)):
                    t=target[mask]
                    for name,raw in zip(("slow","fast","half","global","gated","ridge"),pp):
                        val=raw[mask]
                        delta=val-t
                        values=dict(n=len(t),n_high=int(sum(t>8)),mae=float(mean(np.abs(delta))),bias=float(mean(delta)),
                                    false_high=int(sum((val>8)&(t<=8))),missed_high=int(sum((t>8)&(val<=8))),
                                    w_global=g,w_dry=w0,w_wet=w1,train_dry=int(sum(~tw)),train_wet=int(sum(tw)))
                        expected[(str(seed),str(size),domain,stratum,name)]=values
    seen=set()
    with (folder/"ledger.csv").open() as fh:
        for r in DictReader(fh):
            k=tuple(r[f] for f in keyfields)
            assert k not in seen
            seen.add(k)
            for field,want in expected[k].items():
                assert abs(float(r[field])-want)<1e-9,(k,field,r[field],want)
    assert seen==set(expected) and len(seen)==864
    summary=json.loads((folder/"summary.json").read_text())
    assert (summary["held"],summary["held_dry"],summary["train_draws"],
            summary["train_duplicates"],summary["held_duplicates"],summary["train_held_duplicates"]) == (
        192,int(sum(~wet)),8,len(all_training)-len(set(all_training)),len(held)-len(cases),0)
    all_pass=True
    for v in summary["summary"]:
        def errors(name):
            return [expected[(str(seed),str(v["size"]),v["domain"],"all",name)]["mae"] for seed in range(70710,70718)]
        for name, got in v["medians"].items():
            assert abs(got-median(errors(name)))<1e-9
        for name, got in v["paired"].items():
            d=[a-b for a,b in zip(errors("gated"),errors(name))]
            wins=sum(z<-1e-10 for z in d)
            assert got["wins"]==wins and abs(got["delta"]-median(d))<1e-9
            all_pass &= wins>=6 and median(d)<0
    assert summary["recommend_field_evaluation"]==all_pass
    print(json.dumps({"rows":len(seen),"numeric_or_count_checks":len(seen)*len(next(iter(expected.values()))),
                      "summary_cells":len(summary["summary"]),"train_held_duplicates":0,
                      "physical_trace_convolution":True,"quadratic_grid_and_lstsq":True,
                      "recommend_field_evaluation":bool(all_pass)},sort_keys=True))

if __name__=="__main__":
    main(Path(sys.argv[1]))
