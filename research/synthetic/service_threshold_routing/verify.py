"""Independent closed-form ledger check; does not import replay."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import csv
import sys

pqs = [(80,70),(95,95),(70,60),(95,55)]
thresholds = [(1,1),(2,1),(2,2)]
expected = {(*a,j,x,*t) for a in pqs
            for j in range(101) if 0 <= j <= min(a) and sum(a)-j<=100
            for x,t in product(range(3),thresholds)}
found = set()
bounds = defaultdict(list)
with open(sys.argv[1], newline="") as f:
    for p,q,j,x,t1,t2,z1,z2,both,unmet in csv.reader(f):
        if p == "p":
            continue
        p,q,j,x,t1,t2,z1,z2,both = map(int,(p,q,j,x,t1,t2,z1,z2,both))
        k = (p,q,j,x,t1,t2)
        assert k in expected and k not in found
        found.add(k)
        if x != 1:
            e1,e2 = (q,p) if x==0 else (p,q)
            eb = j
        else:
            any_route = p+q-j
            e1,e2 = (j if t==2 else any_route for t in (t1,t2))
            eb = min(e1,e2)
        assert (e1,e2,eb) == (z1,z2,both)
        assert Fraction(unmet) == 4-Fraction(p+q,50)
        bounds[p,q,x,t1,t2].append(both)
assert found == expected
for a in pqs:
    for t in thresholds:
        intervals = [bounds[*a,x,*t] for x in range(3)]
        mins = [min(b) for b in intervals]
        # Complete ambiguity set: joint probability is affine between endpoints.
        assert all(all(b[i]-b[i-1]==b[1]-b[0] for i in range(1,len(b)))
                   for b in intervals)
        print(a,t,[(min(b),max(b)) for b in intervals],
              "maximin plans", [x for x in range(3) if mins[x]==max(mins)])
print("Verified distinct plan-law-threshold rows:",len(found))
