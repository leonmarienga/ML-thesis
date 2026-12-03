from fractions import Fraction as F
from itertools import product
import csv,sys
placements=[p for p in product(range(9),repeat=3) if sum(p)==8]
assert len(placements)==45
def service(p,d,opened):
    l,r,h=p; x,y=d
    l,r=min(l,x),min(r,y)
    options=[]
    for a,b in product(range(x-l+1),range(y-r+1)):
        if a+b <= h*opened:
            options.append((min(F(l+a,x),F(r+b,y)),l+r+a+b,-a))
    return max(options)[:2]
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(["q","policy","west","east","hub","expected_min","expected_total","worst_min"])
for q in map(F,["0","1/5","2/5","3/5","1"]):
    scores={}
    for p in placements:
        terms=[(weight/2,*service(p,d,o)) for d in [(8,2),(2,8)] for o,weight in [(False,q),(True,1-q)] if weight]
        scores[p]=(sum(k*m for k,m,_ in terms),sum(k*t for k,_,t in terms),min(m for _,m,_ in terms))
    expected=max(placements,key=lambda p:(*scores[p][:2],p[2],-p[0]))
    robust=max(placements,key=lambda p:(scores[p][2],*scores[p][:2],p[2],-p[0]))
    for name,p in [("central",(0,0,8)),("local",(4,4,0)),("expect",expected),("robust",robust)]:
        w.writerow([q,name,*p,*scores[p]])
