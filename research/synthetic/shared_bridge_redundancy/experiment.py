"""Exact mass accounting on a fictional two-zone relief network."""
import csv
import itertools as it
import sys
from fractions import Fraction as F

def Bernoulli(p, bit):
    return p if bit else 1-p

def metrics(b, a, c, d_open, d_closed, plan):
    mass = [F(0),F(0),F(0)]
    ph = pl = F(0)
    for B,A,C,D in it.product((0,1),repeat=4):
        prob = Bernoulli(b,B)*Bernoulli(a,A)*Bernoulli(c,C)*Bernoulli(d_open if B else d_closed,D)
        hi,lo = B*A if plan=="bridge" else D,B*C
        mass[hi+lo] += prob
        ph += prob*hi
        pl += prob*lo
    assert sum(mass)==1
    return ph,pl,ph+pl,mass[0],mass[1],mass[2]

def rows():
    for b,a,c,d in it.product(map(F,('3/5','4/5','9/10')),map(F,('3/4','9/10')),
                              map(F,('7/10','9/10')),map(F,('13/20','3/4','17/20'))):
        lo=max(F(0),(d-b)/(1-b))
        hi=min(F(1),d/(1-b))
        for dependence,closed in (('weak_when_bridge_closed',lo),('independent',d),('strong_when_bridge_closed',hi)):
            opened=(d-(1-b)*closed)/b
            assert 0<=opened<=1
            for plan in ('bridge','detour'):
                yield b,a,c,d,dependence,opened,closed,plan,*metrics(b,a,c,opened,closed,plan)

if __name__=="__main__":
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow("bridge high_feeder low_feeder detour dependence detour_given_open detour_given_closed plan p_high p_low mean_zones p_zero p_one p_both".split())
    out.writerows(rows())
