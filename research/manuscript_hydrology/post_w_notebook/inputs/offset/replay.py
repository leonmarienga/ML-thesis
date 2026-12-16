"""Exact assumed-law comparison; 1/729 is a probability unit."""
import itertools as it
import json
from collections import Counter

values=(-1,0,1)
n=6
worlds=list(it.product(values,repeat=n))
units=len(worlds)
counts={k:[0,0,0] for k in range(1,n+1)}   # common lower, equal, higher
result={}
for clearance in worlds:
    common=Counter(sum(c+shift>0 for c in clearance) for shift in values)
    separate=Counter(sum(c+shift>0 for c,shift in zip(clearance,outcome)) for outcome in worlds)
    assert 243*sum(k*v for k,v in common.items()) == sum(k*v for k,v in separate.items())
    tails=[]
    for k in counts:
        a=243*sum(common[x] for x in range(k,n+1))
        b=sum(separate[x] for x in range(k,n+1))
        counts[k][(a>b)-(a<b)+1]+=1
        tails.append([a,b])
    if clearance==(0,)*n:
        result["zero_clearance_tail_units"]=tails
out=dict(nominal_profiles=units,independent_pairs=units**2,tail_comparisons=units*n,
         tail_counts={k:v for k,v in counts.items()},probability_denominator=units,**result)
print(json.dumps(out,sort_keys=True,separators=(",",":")))
