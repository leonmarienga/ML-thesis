"""Locked fictional runoff study; emits only generated episodes and scores."""
import csv
import json
from pathlib import Path
from random import Random
from statistics import fmean, median
import sys

ARMS=("slow","fast","half","global","gated","ridge")
DOMAINS=("nominal","reversed","outside_rate")
STRATA=("all","wet","dry")

def generate(seed,n):
    rng=Random(seed)
    for i in range(n):
        wet=rng.randint(0,100)
        start,factor=rng.randint(0,3),rng.randint(3,16)
        rain=tuple(max(0,factor-4*abs(t-start))+rng.randint(0,6) for t in range(8))
        yield (seed,i),wet,rain

def route(excess,a):
    hydro=[]
    storage=0.
    for x in excess:
        storage+=x
        hydro.append(a*storage)
        storage-=hydro[-1]
    return hydro,storage

def blend(a,b,w):
    return [x+w*(y-x) for x,y in zip(a[0],b[0])],a[1]+w*(b[1]-a[1])

def verify_mass(trace,excess):
    assert min(trace[0])>=0 and trace[1]>=0
    assert abs(sum(trace[0])+trace[1]-sum(excess))<1e-10

def make(ep):
    key,wet,rain=ep
    w=wet/100
    excess=[max(0,x-(4-2*w)) for x in rain]+[0]*8
    slow,fast=route(excess,.20),route(excess,.70)
    m=.20 if wet<50 else .80
    n0,n1=route(excess,.24),route(excess,.63)
    truth=(blend(n0,n1,m),blend(n0,n1,1-m),blend(route(excess,.11),route(excess,.36),m))
    for t in (slow,fast,*truth):
        verify_mass(t,excess)
    return key,wet,rain,excess,slow,fast,truth

def weights(rows):
    def loss(k):
        w=k/20
        return sum((x+w*(y-x)-z)**2
                   for _,_,_,_,a,b,t in rows for x,y,z in zip(a[0],b[0],t[0][0]))
    return min(range(21),key=loss)/20

def features(row):
    return (1,sum(row[2])/100,max(row[2])/20,row[1]/100)

def ridge(rows):
    f=[features(r) for r in rows]
    y=[max(r[-1][0][0]) for r in rows]
    m=[[sum(r[i]*r[j] for r in f)+(i==j and i>0) for j in range(4)]
       +[sum(r[i]*p for r,p in zip(f,y))] for i in range(4)]
    for i in range(4):
        pivot=max(range(i,4),key=lambda k:abs(m[k][i]))
        m[i],m[pivot]=m[pivot],m[i]
        denom=m[i][i]
        m[i]=[v/denom for v in m[i]]
        for k in range(4):
            if k!=i:
                c=m[k][i]
                m[k]=[x-c*y for x,y in zip(m[k],m[i])]
    return [r[-1] for r in m]

def point(r,g,low,high,beta):
    _,wet,_,e,a,b,_=r
    w=(0,1,.5,g,high if wet>=50 else low)
    traces=[blend(a,b,k) for k in w]
    for t in traces:
        verify_mass(t,e)
    return [max(t[0]) for t in traces]+[max(0,sum(x*y for x,y in zip(features(r),beta)))]

def main(out):
    out.mkdir()
    train={s:[make(e) for e in generate(s,72)] for s in range(70710,70718)}
    held=[make(e) for e in generate(80210,192)]
    keys=lambda rows:{(r[1],r[2]) for r in rows}
    full=[r for rr in train.values() for r in rr]
    dup_train=len(full)-len(keys(full))
    dup_hold=len(held)-len(keys(held))
    assert not keys(full)&keys(held)
    assert len({r[0] for r in full+held}) == len(full+held)
    rows=[]
    for s,full_train in train.items():
        for size in (18,72):
            tr=full_train[:size]
            dry=[r for r in tr if r[1]<50]
            wet=[r for r in tr if r[1]>=50]
            g=weights(tr)
            k0=weights(dry) if dry else g
            k1=weights(wet) if wet else g
            beta=ridge(tr)
            all_points=[point(r,g,k0,k1,beta) for r in held]
            for d,domain in enumerate(DOMAINS):
                all_true=[max(r[-1][d][0]) for r in held]
                for st in STRATA:
                    idx=[i for i,r in enumerate(held) if st=="all" or (r[1]>=50)==(st=="wet")]
                    for j,arm in enumerate(ARMS):
                        py=[all_points[i][j] for i in idx]
                        yy=[all_true[i] for i in idx]
                        ee=[p-y for p,y in zip(py,yy)]
                        rows.append(dict(seed=s,size=size,domain=domain,stratum=st,arm=arm,n=len(idx),
                                         n_high=sum(y>8 for y in yy),mae=fmean(map(abs,ee)),bias=fmean(ee),
                                         false_high=sum(p>8>=y for p,y in zip(py,yy)),missed_high=sum(y>8>=p for p,y in zip(py,yy)),
                                         w_global=g,w_dry=k0,w_wet=k1,train_dry=len(dry),train_wet=len(wet)))
    with (out/"ledger.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary=[]
    for size in (18,72):
        for domain in DOMAINS:
            ma={arm:[r["mae"] for r in rows if (r["size"],r["domain"],r["stratum"],r["arm"])==(size,domain,"all",arm)]
                for arm in ARMS}
            checks={}
            for arm in ("global","half","ridge"):
                delta=[a-b for a,b in zip(ma["gated"],ma[arm])]
                checks[arm]={"delta":median(delta),"wins":sum(d<0 for d in delta)}
            summary.append(dict(size=size,domain=domain,medians={k:median(v) for k,v in ma.items()},paired=checks))
    obj={"held":192,"held_dry":sum(r[1]<50 for r in held),"train_draws":8,
         "train_duplicates":dup_train,"held_duplicates":dup_hold,"train_held_duplicates":0,
         "ledger_rows":len(rows),"summary":summary,
         "recommend_field_evaluation":all(v["wins"]>=6 and v["delta"]<0 for s in summary for v in s["paired"].values())}
    (out/"summary.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    main(Path(sys.argv[1]))
