"""Measure robustness of a fixed retrospective comparison to episode dependence."""
from collections import defaultdict
from hashlib import file_digest
from pathlib import Path
import csv
import json
import sys
import numpy as np

pred, cohort=map(Path,sys.argv[1:])
def sha(p):
    with p.open("rb") as f:return file_digest(f,"sha256").hexdigest()
assert sha(pred)=="9bffa25a8cfe0275fa09a35b763450082a47d6dee5f25bab7c8adddd93047731"
assert sha(cohort)=="319a45fc486dbf1dc07e3b7190256575cca9031144ecdac294d86b008f8b0e92"
with cohort.open() as f:
    group={}
    for r in csv.DictReader(f):
        k=int(r["disasterNumber"]); year=int(r["fyDeclared"])
        assert 2010<=year<=2024 and k not in group and r["event_group"]
        if r["incidentType"]=="Biological":continue
        group[k]=(year,r["event_group"])
    assert len(group)==912
with pred.open() as f:
    arms=defaultdict(dict)
    for r in csv.DictReader(f):
        assert 2010<=int(r["year"])<=2024
        if r["scope"]=="forward_coverage376" and r["model"] in ("mission","metadata"):
            k=int(r["id"])
            assert k not in arms[r["model"]]
            arms[r["model"]][k]=tuple(int(r[n]) for n in ("year","actual","pred"))
a,b=arms["mission"],arms["metadata"]
assert a.keys()==b.keys() and len(a)==376
keys=sorted({group[k][1] for k in a})
idx={k:i for i,k in enumerate(keys)}
n=np.zeros(len(keys),dtype=int)
cm=np.zeros((len(keys),2,6,6),dtype=int)
for k,(year,y,x) in a.items():
    yy,z=b[k][1:]
    assert year==b[k][0]==group[k][0] and y==yy and all(0<=v<=5 for v in (y,x,z))
    i=idx[group[k][1]]
    n[i]+=1
    cm[i,0,y,x]+=1
    cm[i,1,y,z]+=1
tot=cm.sum(0)
assert np.trace(tot[0])==308 and np.trace(tot[1])==272
cd=np.trace(cm,axis1=2,axis2=3)
delta=cd[:,0]-cd[:,1]
units=delta/n
assert n.sum()==376
def macro(c):
    z=c.diagonal(axis1=-1,axis2=-2)
    d=c.sum(-1)+c.sum(-2)
    return np.divide(2*z,d,out=np.zeros_like(z,dtype=float),where=d>0).mean(-1)
rng=np.random.default_rng(20261214)
res=[]
for off in range(0,10000,100):
    j=rng.integers(0,len(keys),size=(100,len(keys)))
    matr=cm[j].sum(1)
    z=macro(matr)
    pos=matr[:,0,3:,:].sum(axis=(1,2))
    hit=matr[:,:,3:,3:].sum(axis=(2,3))
    alert=np.divide(hit[:,0]-hit[:,1],pos,out=np.full(100,np.nan),where=pos>0)
    res.extend(np.stack([delta[j].sum(1)/n[j].sum(1),units[j].mean(1),z[:,0]-z[:,1],alert],axis=1).tolist())
d=np.asarray(res)
plo=lambda x:[float(v) for v in np.quantile(x,[.025,.975])]
span=lambda a:[float(a.min()),float(a.max())]
p=cm[:,0,3:,:].sum(axis=(1,2))
h=cm[:,:,3:,3:].sum(axis=(2,3))
t=h.sum(0)
l=(delta.sum()-delta)/(n.sum()-n)
g=(units.sum()-units)/(len(n)-1)
for row in range(len(n)):
    z=cm[np.arange(len(n))!=row].sum(0)
    assert abs(l[row]-(np.trace(z[0])-np.trace(z[1]))/int(z[0].sum()))<1e-12
p0=float(p.sum())
out={"groups":len(keys),"declarations":len(a),"positive_declarations":int(p0),"positive_groups":int((p>0).sum()),
     "group_exact_match_effect_counts":{"improved":int((delta>0).sum()),"unchanged":int((delta==0).sum()),"worse":int((delta<0).sum())},
     "declaration_weighted_accuracy_difference":float(delta.sum()/n.sum()),"declaration_weighted_percentile_interval":plo(d[:,0]),
     "equal_group_accuracy_difference":float(units.mean()),"equal_group_percentile_interval":plo(d[:,1]),
     "leave_one_group_out":{"declaration_weighted_range":span(l),"equal_group_range":span(g),
        "mission_tail_hit_count_range":span(t[0]-h[:,0]),"metadata_tail_hit_count_range":span(t[1]-h[:,1]),
        "positive_count_range":span(p0-p)},
     "macro_f1_difference":float(np.diff(macro(tot))[0]*-1),"macro_f1_percentile_interval":plo(d[:,2]),
     "fixed_tail_alert":{"mission_hits":int(t[0]),"metadata_hits":int(t[1]),
        "mission_alerts":int(tot[0,:,3:].sum()),"metadata_alerts":int(tot[1,:,3:].sum()),
        "hit_fraction_difference":float((t[0]-t[1])/p0),"conditional_percentile_interval":plo(d[np.isfinite(d[:,3]),3]),
        "undefined_draws":int((~np.isfinite(d[:,3])).sum())},
     "numpy":np.__version__}
print(json.dumps(out,indent=2,sort_keys=True))
