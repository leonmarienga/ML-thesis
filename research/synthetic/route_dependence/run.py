"""Exact enumeration of locked two-zone fictional dispatch fixture, Python stdlib."""
from fractions import Fraction as F
from itertools import product
import csv
import sys

MARGINS = ((F(3,5),F(3,5)), (F(18,25),F(18,25)), (F(4,5),F(4,5)), (F(4,5),F(3,5)))
PLAN = [x for x in product(range(3), range(3), range(11), range(11))
        if 2*(x[0]+x[1])+x[2]+x[3]<=10]

def scores(x,p,r,q):
    weights=(1+q-p-r, p-q, r-q, q)
    assert min(weights)>=0 and sum(weights)==1 and weights[1]+q==p and weights[2]+q==r
    a,b,c,d=x
    delivered=((a,b),(a+c,b),(a,b+d),(a+c,b+d))
    return tuple(sum(w*metric(u,v) for w,(u,v) in zip(weights,delivered)) for metric in (
        lambda u,v: F(min(u,v),10), lambda u,v: F(u+v,20),
        lambda u,v: min(u,v)>=5, lambda u,v: min(u,v)==0))

def choose(p,r,q_low,q_high,robust):
    def rank(x):
        nom=scores(x,p,r,p*r)
        obj=min(scores(x,p,r,q)[0] for q in (q_low,q_high)) if robust else nom[0]
        return (-obj,-nom[1],x)
    return min(PLAN,key=rank)

if __name__=="__main__":
    out=csv.writer(sys.stdout,lineterminator=chr(10))
    out.writerow(("p_a","p_b","rule","law","q","protected_a","protected_b","contingent_a","contingent_b",
                  "expected_min","expected_total","p_both_ge_half","p_either_zero","pointwise_min"))
    for p,r in MARGINS:
        lo,hi=max(0,p+r-1),min(p,r)
        for name,rob in (("independent",False),("ambiguity_aware",True)):
            x=choose(p,r,lo,hi,rob)
            for law,q in (("lower",lo),("independent",p*r),("upper",hi)):
                out.writerow((p,r,name,law,q,*x,*scores(x,p,r,q),F(min(x[:2]),10)))
