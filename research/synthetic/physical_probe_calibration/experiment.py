"""Exact factorial synthetic sample; all quantities except x are in quarter-units."""
from collections import Counter
from itertools import product
import json
B=(-2,0,2)
E=(-1,1)
FITS=("rising","p16","p20","p24","p29")
WORLDS=FITS+("slow","late")
HELD=(4,8,14,16,18,21,22)
TH=(72,152)

def physical(w,x):
    if w=="rising":
        return x*8
    if w=="slow":
        return x*8 if x<=6 else 42+x
    return min(x*8,136 if w=="late" else 4*int(w[1:]))

def measure(y,b,e):
    return 2*((y+b+e+1)//2)

def admission(ideal,obs):
    offsets=[{b for b in B if z in {measure(y,b,e) for e in E}}
             for y,z in zip(ideal,obs,strict=True)]
    return bool(set.intersection(*offsets)),bool(set.intersection(*offsets[:6]) and offsets[6]),all(offsets)

def stats(w,counts):
    n=sum(counts.values())
    ret=sum(v for m,v in counts.items() if w in FITS and m&(1<<FITS.index(w)))
    acc={"calibration_count":n,"truth_retained":ret,"masks":dict(counts),"held_denominator":n*len(HELD),
         "abstentions":0,"coverage":0,"width_sum_quarters":0,
         "alerts":{str(t):{"ambiguous":0,"wrong":0,"decisive":0} for t in TH}}
    for mask,weight in counts.items():
        if not mask:
            acc["abstentions"]+=weight*len(HELD)
            continue
        kept=[law for i,law in enumerate(FITS) if mask&(1<<i)]
        for x in HELD:
            truth=physical(w,x)
            predictions=[physical(law,x) for law in kept]
            lo,hi=min(predictions),max(predictions)
            acc["coverage"]+=weight*(lo<=truth<=hi)
            acc["width_sum_quarters"]+=weight*(hi-lo)
            for t in TH:
                alert=acc["alerts"][str(t)]
                if lo<t<=hi:
                    alert["ambiguous"]+=weight
                else:
                    alert["decisive"]+=weight
                    alert["wrong"]+=weight*((lo>=t)!=(truth>=t))
    assert acc["coverage"]>=ret*len(HELD)
    return acc

def main():
    settings=0
    rows={}
    errors=list(product(E,repeat=7))
    for name,p in (("low",5),("high",15)):
        grid=(2,4,6,8,10,12,p)
        ideal={w:tuple(min(physical(w,x),48 if i<6 else 136) for i,x in enumerate(grid)) for w in WORLDS}
        for mode,offsets in (("shared",list(zip(B,B))),("split",list(product(B,repeat=2)))):
            for w in WORLDS:
                counters=[Counter() for _ in range(3)]
                obs=Counter(tuple(measure(y,b0 if i<6 else b1,r[i])
                                  for i,y in enumerate(ideal[w])) for (b0,b1),r in product(offsets,errors))
                settings+=sum(obs.values())
                for record,weight in obs.items():
                    masks=[0,0,0]
                    for i,law in enumerate(FITS):
                        for j,ok in enumerate(admission(ideal[law],record)):
                            masks[j]|=int(ok)<<i
                    assert masks[0]&masks[1]==masks[0] and masks[1]&masks[2]==masks[1]
                    if w in FITS:
                        assert masks[int(mode=="split")]&(1<<FITS.index(w))
                    for c,m in zip(counters,masks,strict=True):
                        c[m]+=weight
                for m,c in zip("PGI",counters,strict=True):
                    rows[f"{name}/{mode}/{w}/{m}"]=stats(w,c)
    assert settings==21504 and len(rows)==84
    print(json.dumps(dict(settings=settings,methods=list("PGI"),rows=rows),sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main()
