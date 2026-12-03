"""Run the locked synthetic observation-clock transport comparison."""
import csv
import hashlib
from collections import defaultdict
from pathlib import Path
import json

P=Path(__file__).resolve().parent
CLOCKS=('routine','special','blackout')
ARMS=('max','broad-pooled','broad-cell','mixed-cell')
SHAPES=('broad','narrow')
def draw(key, name, lo, hi):
    n=int.from_bytes(hashlib.sha256(f'{key}:{name}'.encode()).digest()[:8],'big')
    return lo+n%(hi-lo+1)

def triangle(t,c,w,h):
    return h*max(0,w-abs(t-c))//w

def episode(key,shape,clock):
    phase=draw(key,'phase',0,5)
    center=draw(key,'center',20,40)
    burst=center+draw(key,'offset',-7,7)
    base=draw(key,'base',70,145)
    env=draw(key,'envelope',75,200)
    high=draw(key,'extra',35,210)
    width=draw(key,'width',5,10) if shape=='broad' else draw(key,'width',1,3)
    g=[base+triangle(t,center,22,env)+triangle(t,burst,width,high) for t in range(61)]
    first=next((t for t,gust in enumerate(g) if gust>=280),None)
    obs=[(t,gust) for t,gust in enumerate(g)
         if (t%6==phase or (clock=='special' and gust>=280))
         and not (clock=='blackout' and first is not None and first<=t<first+18)]
    assert len(obs)>1
    top=max(gust for t,gust in obs)
    top_t=next(t for t,gust in obs if gust==top)
    gap=min(abs(t-top_t) for t,gust in obs if t!=top_t)
    cell=(0 if top<240 else 1 if top<320 else 2,int(gap>6))
    return top,cell,max(g),len(obs)

def train(which,n):
    bins=defaultdict(list)
    complete=[]
    for i in range(n):
        shape='broad' if which=='broad' or i%2==0 else 'narrow'
        observed,cell,target,_=episode(f'train:{which}:{i}',shape,'routine')
        correction=target-observed
        bins[cell].append(correction)
        complete.append(correction)
    return {**{k:quantiles(v) for k,v in bins.items()},None:quantiles(complete)}

def quantiles(values):
    v=sorted(values)
    return v[(len(v)-1)//2],v[(9*len(v)+9)//10-1]

def experiment():
    broad,mixed=(train(k,400) for k in ('broad','mixed'))
    rows=[]
    for shape in SHAPES:
        for i in range(300):
            key=f'held:{shape}:{i}'
            for clock in CLOCKS:
                top,cell,truth,n=episode(key,shape,clock)
                for arm in ARMS:
                    if arm=='max':
                        point,upper=top,None
                    elif arm=='broad-pooled':
                        point,upper=top+broad[None][0],None
                    else:
                        fit=broad if arm=='broad-cell' else mixed
                        d,q=fit.get(cell,fit[None])
                        point,upper=top+d,top+q
                    rows.append((key,shape,clock,arm,n,top,truth,point,'' if upper is None else upper))
    return rows

def summarize(rows):
    buckets=defaultdict(list)
    for key,shape,clock,arm,n,top,truth,point,upper in rows:
        buckets[shape,clock,arm].append((point-truth,upper,truth))
    return [dict(shape=shape,clock=clock,arm=arm,n=len(rs),abs_error_tenths=sum(abs(r[0]) for r in rs),
                 signed_error_tenths=sum(r[0] for r in rs),
                 upper_count=None if rs[0][1]=='' else sum(r[1]>=r[2] for r in rs))
            for (shape,clock,arm),rs in sorted(buckets.items())]

if __name__=='__main__':
    rows=experiment()
    with (P/'trace.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('episode shape clock arm samples observed latent point upper'.split())
        w.writerows(rows)
    print(json.dumps(summarize(rows),sort_keys=True,indent=2))
