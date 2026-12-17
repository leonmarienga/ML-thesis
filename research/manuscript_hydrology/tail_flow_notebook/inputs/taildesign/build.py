"""Illustrative prospective-design calculation, no disaster inputs."""
import csv
from fractions import Fraction as F
from math import comb, ceil
from pathlib import Path

def weights(n, p):
    a,b=p.numerator,p.denominator
    return [comb(n,k)*a**k*(b-a)**(n-k) for k in range(n+1)],b**n

def decision(n,target,alpha):
    mass,den=weights(n,target)
    total=0
    for k in range(n,-1,-1):
        total+=mass[k]
        if total*alpha.denominator>den*alpha.numerator:
            return k+1
    raise AssertionError

def power(n,k,p):
    mass,den=weights(n,p)
    return F(sum(mass[k:]),den)

def plan(target,alt,alpha,goal):
    best=F(0)
    for n in range(1,501):
        k=decision(n,target,alpha)
        q=power(n,k,alt)
        if q>=goal:
            return n,k,q,best
        best=max(best,q)
    raise ValueError

def main():
    with Path("DESIGN.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["minimum_claim","assumed_true","alpha","target_power","first_n","required_successes","actual_power","max_power_smaller_n"])
        for target,alt in [(F(4,5),F(9,10)),(F(4,5),F(19,20)),(F(9,10),F(19,20))]:
            for alpha in (F(1,20),F(1,40)):
                for goal in (F(4,5),F(9,10)):
                    n,k,q,best=plan(target,alt,alpha,goal)
                    w.writerow([target,alt,alpha,goal,n,k,f"{float(q):.9f}",f"{float(best):.9f}"])
    with Path("FINITE_RANK.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["nominal_coverage","minimum_disjoint_calibration_units","first_finite_rank","all_successes_minimum_independent_evaluation_at_95pct"])
        for c in [F(4,5),F(9,10),F(19,20),F(99,100)]:
            n=next(n for n in range(1,501) if ceil(c*(n+1))<=n)
            m=next(n for n in range(1,501) if c**n<=F(1,20))
            w.writerow([c,n,ceil(c*(n+1)),m])
if __name__=="__main__":
    main()
