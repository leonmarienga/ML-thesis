import csv
from itertools import product
from math import comb
from fractions import Fraction as F
from pathlib import Path

policies={"unchanged":(2,6),"neutral":(4,4),"reversed":(6,2),"thinned":(1,3)}

def count_mass(z,k):
    return comb(3,k)*F(z,8)**k*F(8-z,8)**(3-k)

def posterior(rates,k):
    a,b=[count_mass(z,k) for z in rates]
    return b/(a+b)

locked=[posterior(policies["unchanged"],k) for k in range(4)]

def evaluate(rates):
    loss=sum(count_mass(rates[y],k)*(p-y)**2/2
             for y,(k,p) in product(range(2),enumerate(locked)))
    gap=max(abs(p-posterior(rates,k)) for k,p in enumerate(locked))
    return loss,F(1,4),loss-F(1,4),gap

with Path(__file__).with_name("RESULTS.csv").open("w",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(("policy","visibility_class0","visibility_class1","brier_count","brier_constant","count_minus_constant","max_calibration_gap"))
    for name,rates in policies.items():
        w.writerow((name,*(F(x,8) for x in rates),*evaluate(rates)))
