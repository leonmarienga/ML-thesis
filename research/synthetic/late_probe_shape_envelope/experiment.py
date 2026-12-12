"""Integer reachability for equal-budget probes; no external inputs."""
from collections import Counter
from functools import cache
from itertools import product
import json

B=(-2,0,2)
E=(-1,1)
NUISANCE=list(product(B,B))
BASE=(2,4,6,8,10,12)
HELD=(14,16,18,19,21,22,23,25,26,28,30)
T=(152,184)
LAWS=("linear","cap64","cap80","cap96","cap116")
HINGES=("bend13","bend17","bend20","bend23","bend27")
TRUTHS=LAWS+HINGES+("outside",)

def h(l,x):
    if l=="linear":
        return 8*x
    if l.startswith("cap"):
        return min(8*x,int(l[3:]))
    k=17 if l=="outside" else int(l[4:])
    return 8*min(k,x)+(12 if l=="outside" else 2)*max(0,x-k)

def reading(y,b,e):
    return 2*((y+b+e+1)//2)

def cap(i):
    return 48 if i<6 else 208

@cache
def interval(x,c,obs,b):
    # Enumerate latent physical heights, not observed clipped values.
    vals=[k for k in range(8*x+1)
          if any(reading(min(k,c),b,e)==obs for e in E)]
    if not vals:
        return None
    assert len(vals)==vals[-1]-vals[0]+1
    return vals[0],vals[-1]

def reach(at):
    low=[0]*31
    high=[8*x for x in range(31)]
    for x,(a,b) in at.items():
        low[x],high[x]=a,b
    for x in range(1,31):
        low[x]=max(low[x],low[x-1])
        high[x]=min(high[x],high[x-1]+8)
    for x in range(29,-1,-1):
        low[x]=max(low[x],low[x+1]-8)
        high[x]=min(high[x],high[x+1])
    if any(a>b for a,b in zip(low,high,strict=True)):
        return None
    return tuple((low[x],high[x]) for x in HELD)

@cache
def predictions(xs,z):
    fit=set()
    shape=[]
    for b0,b1 in NUISANCE:
        constraints={}
        for i,(x,obs) in enumerate(zip(xs,z,strict=True)):
            iv=interval(x,cap(i),obs,(b0 if i<6 else b1))
            if iv is None:
                break
            constraints[x]=iv
        if len(constraints)!=len(xs):
            continue
        band=reach(constraints)
        if band is None:
            continue
        shape.append(band)
        for w in LAWS:
            if all(a<=h(w,x)<=b for x,(a,b) in constraints.items()):
                fit.add(w)
    finite=tuple((min(h(w,x) for w in fit),max(h(w,x) for w in fit)) for x in HELD) if fit else ()
    envelope=tuple((min(a for a,_ in col),max(b for _,b in col)) for col in zip(*shape,strict=True)) if shape else ()
    if finite:
        assert envelope and all(c<=a<=b<=d for (a,b),(c,d) in zip(finite,envelope,strict=True))
    return finite,envelope

def blank():
    return dict(calibrations=0,slots=0,abstain=0,coverage=0,width_sum_quarters=0,
                thresholds={str(t):dict(ambiguous=0,correct=0,wrong=0) for t in T})

def score(out,law,ranges,n):
    out["calibrations"]+=n
    out["slots"]+=n*len(HELD)
    if not ranges:
        out["abstain"]+=n*len(HELD)
        return
    for x,(lo,hi) in zip(HELD,ranges,strict=True):
        actual=h(law,x)
        out["coverage"]+=n*(lo<=actual<=hi)
        out["width_sum_quarters"]+=n*(hi-lo)
        for t in T:
            event="ambiguous" if lo<t<=hi else ("wrong" if (lo>=t)!=(actual>=t) else "correct")
            out["thresholds"][str(t)][event]+=n

def main():
    settings=0
    rows={}
    for probe in (15,24):
        xs=BASE+(probe,)
        for law in TRUTHS:
            observed=Counter(tuple(reading(min(h(law,x),cap(i)),(b0 if i<6 else b1),e[i])
                                   for i,x in enumerate(xs))
                             for b0,b1 in NUISANCE for e in product(E,repeat=len(xs)))
            settings+=sum(observed.values())
            datasets=[blank(),blank()]
            for z,n in observed.items():
                for pred,out in zip(predictions(xs,z),datasets,strict=True):
                    score(out,law,pred,n)
            for method,row in zip(("F","S"),datasets,strict=True):
                assert all(row["abstain"]+sum(v.values())==row["slots"] for v in row["thresholds"].values())
                if (method=="F" and law in LAWS) or (method=="S" and law in LAWS+HINGES):
                    assert row["coverage"]==row["slots"] and row["abstain"]==0
                rows[f"{probe}/{law}/{method}"]=row
    assert settings==25344 and len(rows)==44
    print(json.dumps(dict(settings=settings,rows=rows),sort_keys=True,indent=2))

if __name__=="__main__":
    main()
