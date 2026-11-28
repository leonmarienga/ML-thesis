import csv
from collections import defaultdict,Counter
from hashlib import sha256
from io import TextIOWrapper
import json,math,statistics as st,sys
from pathlib import Path
from zipfile import ZipFile


def load(folder,y):
    filename,digest=SPEC[y]
    p=folder/filename
    if sha256(p.read_bytes()).hexdigest()!=digest: raise ValueError("source hash mismatch")
    out=defaultdict(dict)
    dup=set();counts=Counter()
    with ZipFile(p) as z:
        member=f"Firegrowth_groups_v1_1_{y}.csv"
        if z.namelist()!=[member] or z.getinfo(member).file_size>80000000:
            raise ValueError("archive layout mismatch")
        with z.open(member) as stream:
            for row in csv.DictReader(TextIOWrapper(stream,encoding="utf-8-sig",newline="")):
                counts["source_rows"]+=1
                fid=row["ID"].strip()
                if not fid or int(row["year"])!=y:raise ValueError("event source key mismatch")
                dob=int(row["DOB"])
                if dob in out[fid]:dup.add(fid)
                try:
                    k=int(row["fireday"]); area=float(row["cumuarea"]); g=float(row["firearea"])
                    valid=0<dob<=365+(y%4==0) and k>=1 and math.isfinite(area) and math.isfinite(g) and area>0 and g>=0
                except ValueError: valid=False
                out[fid][dob]=(k,area,g) if valid else None
    return out,dup,counts

from random import Random
from dataclasses import dataclass

@dataclass(frozen=True)
class Case:
    fire: str
    age: int
    area: float
    growth: float
    root: float
    step: float
    observed: float

def cohort(folder, spec):
    global SPEC
    SPEC=spec
    all_data={y:load(folder,y) for y in sorted(SPEC)}
    frequencies=Counter(i for events,_,_ in all_data.values() for i in events)
    shared={i for i,v in frequencies.items() if v>1}
    cohorts={}
    for y,(events,dups,counts) in all_data.items():
        counts.update(source_fires=len(events),shared_fires=len(shared&events.keys()),duplicate_fires=len(dups))
        rows=[]
        for i,series in sorted(events.items()):
            if i in shared or i in dups:continue
            for t in sorted(series):
                try:a,b,c=(series[k] for k in (t-2,t-1,t))
                except KeyError:counts['missing_triplet']+=1;continue
                if None in (a,b,c):
                    counts['invalid']+=1;continue
                (k,A,_),(m,B,g),(n,C,h)=a,b,c
                if (m,n)!=(k+1,k+2):
                    counts['inconsistent_fireday']+=1;continue
                if not (B>=A and C>=B and abs(B-A-g)<=0.01 and abs(C-B-h)<=0.01):
                    counts['unreconciled']+=1;continue
                r=math.sqrt(B)
                rows.append(Case(i,m,B,B-A,r,r-math.sqrt(A),h))
        if not rows:raise ValueError('missing scoring cohort')
        cohorts[y]=(rows,dict(counts))
    return cohorts

def age_bin(age):return 0 if age<=7 else 1 if age<=21 else 2
def radial(c,q):
    x=q*c.step
    return (2*c.root+x)*x

GRID=[i/20 for i in range(21)]
PRIOR=[.55,.35,.15]

def fit(rows):
    fit_q={m:[] for m in ('scale','radial_real','radial_hybrid')}
    audit=[]
    for j,lo in enumerate(PRIOR):
        z=[c for c in rows if age_bin(c.age)==j]
        n=Counter(c.fire for c in z)
        prior_q=[lo+.4*(i+.5)/11 for i in range(11)]
        w=[1/n[c.fire] for c in z]
        gen=[[radial(c,q) for q in prior_q] for c in z]
        losses={m:[] for m in fit_q}
        for q in GRID:
            area_loss=math.fsum(v*abs(c.growth*q-c.observed) for c,v in zip(z,w))/len(n)
            pred=[radial(c,q) for c in z]
            rloss=math.fsum(v*abs(p-c.observed) for c,p,v in zip(z,pred,w))/len(n)
            synth=math.fsum(v*sum(abs(p-g) for g in gs)/11 for p,gs,v in zip(pred,gen,w))/len(n)
            for m,r in zip(losses,(area_loss,rloss,.75*rloss+.25*synth)):
                losses[m].append(r)
        for m,l in losses.items():
            fit_q[m].append(next(q for v,q in zip(l,GRID) if v<=min(l)+1e-9))
        audit.append({'age_bin':j,'fires':len(n),'rows':len(z),'losses':losses})
    return fit_q,audit

def forecast(c,q):
    j=age_bin(c.age)
    return {'zero':0.,'persistence':c.growth,'radial_fixed':radial(c,1.),
            'scale':c.growth*q['scale'][j],'radial_real':radial(c,q['radial_real'][j]),
            'radial_hybrid':radial(c,q['radial_hybrid'][j])}

def score(rows,q,boot):
    counts=Counter(c.fire for c in rows)
    err=defaultdict(lambda:defaultdict(list))
    pos=defaultdict(lambda:defaultdict(list))
    zer=defaultdict(list)
    for c in rows:
        for m,p in forecast(c,q).items():
            e=abs(p-c.observed)
            err[m][c.fire].append(e)
            if c.observed>0:pos[m][c.fire].append(e)
            else:zer[m].append(p)
    fire_err={m:{i:st.mean(x) for i,x in a.items()} for m,a in err.items()}
    risks={m:{'equal_fire_mae_ha':st.mean(fire_err[m].values()),
              'pooled_mae_ha':st.mean(e for x in err[m].values() for e in x),
              'positive_equal_fire_mae_ha':st.mean(st.mean(x) for x in pos[m].values()),
              'zero_target_mean_prediction_ha':st.mean(zer[m])} for m in err}
    r={'fires':len(counts),'days':len(rows),'zero_targets':len(zer['zero']),
       'positive_targets_after_zero_lag':sum(c.observed>0 and c.growth==0 for c in rows),
       'risks':risks}
    if boot:
        d=[fire_err['radial_hybrid'][i]-fire_err['radial_real'][i] for i in sorted(counts)]
        rng=Random(8453)
        vals=sorted(sum(rng.choices(d,k=len(d)))/len(d) for _ in range(999))
        r['hybrid_minus_real_fire_bootstrap_95_ha']=[vals[24],vals[974]]
        stats=lambda m,k='equal_fire_mae_ha':risks[m][k]
        r['checks']={'vs_persistence_5pct':stats('radial_hybrid')<=.95*stats('persistence'),
                      'strictly_beats_zero_real_scale':all(stats('radial_hybrid')<stats(m) for m in ('zero','scale','radial_real')),
                      'positive_guard':stats('radial_hybrid','positive_equal_fire_mae_ha')<=1.05*stats('persistence','positive_equal_fire_mae_ha'),
                      'paired_upper_below_zero':vals[974]<0}
    return r

def run(sources, identity, out):
    spec={int(y):(v['name'],v['sha256']) for y,v in json.loads(identity.read_text()).items()}
    if set(spec)!=set(range(2013,2023)):raise ValueError('expected 10 selected years')
    C=cohort(sources,spec)
    train=[c for y,(x,_) in C.items() if y<=2017 for c in x]
    q,audit=fit(train)
    results={'q':q,'fit_audit':audit,'coverage':{y:{'fires':len({c.fire for c in rows}),'days':len(rows),**a} for y,(rows,a) in C.items()},
             'scores':{y:score(rows,q,y>=2020) for y,(rows,a) in C.items() if y>=2018}}
    results['synthetic_passed']=all(all(results['scores'][y]['checks'].values()) for y in (2020,2021,2022))
    out.write_text(json.dumps(results,sort_keys=True,indent=2)+'\n')

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
