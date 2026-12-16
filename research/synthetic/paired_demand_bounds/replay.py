"""Exact integer fixture: a score unit is 1/840 of full minimum fill."""
from itertools import combinations, combinations_with_replacement, product
from hashlib import sha256
import json

ranges = list(combinations_with_replacement(range(2, 9), 2))
plans = list(combinations(range(1, 6), 2))
def minimum(left_shipment, left_demand, right_demand):
    return min(840, 840*left_shipment//left_demand,
               840*(6-left_shipment)//right_demand)

rows, narrow, strong, false_reverse, checks = [], 0, 0, 0, 0
for (l,u),(m,v) in product(ranges, repeat=2):
    states = list(product(range(l,u+1), range(m,v+1)))
    for a,b in plans:
        pairs = [(minimum(a,x,y),minimum(b,x,y)) for x,y in states]
        A,B = zip(*pairs)
        paired = [x-y for x,y in pairs]
        outer = [min(A)-max(B),max(A)-min(B)]
        inner = [min(paired),max(paired)]
        assert outer[0] <= inner[0] <= inner[1] <= outer[1]
        rows.append([l,u,m,v,a,b,*outer,*inner])
        checks += len(states)
        narrow += outer != inner
        strong += (inner[0]>0 and outer[0]<=0) or (inner[1]<0 and outer[1]>=0)
        false_reverse += outer[0]<0<outer[1] and not inner[0]<0<inner[1]
result = dict(cells=len(rows),state_pair_checks=checks,narrower=narrow,
              additional_strict_directions=strong,excluded_apparent_reversals=false_reverse,
              first_witness=next(r for r in rows if r[8]>0>=r[6]),
              digest=sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
print(json.dumps(result,indent=2))
