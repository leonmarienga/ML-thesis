"""Deterministic exact enumeration of the locked fictional logistics test."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

WEIGHTS=(F(1,4),F(1,2),F(1))
RULES=("observed_only","overflow","independence","bounded_access","law_informed")
WORLDS=tuple(product((0,1),(0,1),(3,5)))


def dispatch(b):
    return min(3,4-b),b


def metrics(b,c,d):
    a,s=dispatch(b)
    got=min(s,d)*c
    return min(F(a,3),F(got,d)),a+got


def score(b,c,d,w):
    floor,volume=metrics(b,c,d)
    return floor+w*volume


def predicted(b,p,demands,w):
    return sum((1-p)*score(b,0,d,w)+p*score(b,1,d,w) for d in demands)/len(demands)


def pick(rule,r,d,j,w):
    if r:
        return max(range(5),key=lambda b:(predicted(b,F(3,4),[d],w),-b))
    if rule in ("observed_only","overflow"):
        return int(rule=="overflow")
    if rule=="bounded_access":
        return max(range(5),key=lambda b:(min(predicted(b,p,[3,5],w) for p in (F(1,2),F(1))),-b))
    p=F(3,4) if rule=="independence" else F(3,2)-2*j
    return max(range(5),key=lambda b:(predicted(b,p,[3,5],w),-b))


def generate(detail_path, aggregate_path):
    with detail_path.open("x",newline="") as f, aggregate_path.open("x",newline="") as g:
        detail=csv.writer(f,delimiter="\t",lineterminator="\n")
        aggregate=csv.writer(g,delimiter="\t",lineterminator="\n")
        detail.writerow("weight j40 rule report route latent_b_need mass a_sent b_sent coverage_floor useful utility".split())
        aggregate.writerow("weight j40 rule hidden_b_sent expected_floor expected_useful expected_utility missing_closed_mass missing_closed_useful".split())
        for w,j40,rule in product(WEIGHTS,range(10,21),RULES):
            j=F(j40,40)
            masses=(j-F(1,4),F(3,4)-j,F(1,2)-j,j)
            totals=[F(0),F(0),F(0)]
            for r,c,d in WORLDS:
                mass=masses[r*2+c]/2
                b=pick(rule,r,d,j,w)
                a,b=dispatch(b)
                floor,useful=metrics(b,c,d)
                u=floor+w*useful
                detail.writerow((w,j40,rule,r,c,d,mass,a,b,floor,useful,u))
                totals=[t+mass*x for t,x in zip(totals,(floor,useful,u))]
                assert a+b<=4 and useful<=a+b
            b=pick(rule,0,None,j,w)
            aggregate.writerow((w,j40,rule,b,*totals,masses[0],dispatch(b)[0]))


if __name__=="__main__":
    generate(*map(Path,sys.argv[1:]))
