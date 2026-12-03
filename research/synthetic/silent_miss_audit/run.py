from fractions import Fraction as F
from functools import cache
from math import comb
from pathlib import Path
import csv

N=72
TP=6
ALPHA=F(1,20)
DEPTHS=(0,8,16,32,48,72)
TARGETS=(F(3,4),F(17,20),F(9,10))

def c(n,k):
    return comb(n,k) if 0<=k<=n else 0

@cache
def weights(n,k):
    return tuple(c(k,x)*c(N-k,n-x) for x in range(n+1))

def bounds(n,x):
    den=comb(N,n)
    feasible=range(x,N-n+x+1)
    accepted=[k for k in feasible if F(sum(weights(n,k)[:x+1]),den)>ALPHA]
    assert accepted
    return max(accepted)

def make():
    detailed=[]
    coverage=[]
    for n in DEPTHS:
        uppers=[bounds(n,x) for x in range(n+1)]
        for x,upper in enumerate(uppers):
            logical=N-n+x
            detailed.append((n,x,logical,upper,str(F(TP,TP+logical)),str(F(TP,TP+upper))))
        for k in range(N+1):
            mass=sum(w for x,w in enumerate(weights(n,k)) if uppers[x]>=k)
            p=F(mass,comb(N,n))
            coverage.append((n,k,str(p)))
    planning=[]
    for target in TARGETS:
        n=next(n for n in range(N+1) if F(TP,TP+bounds(n,0))>=target)
        planning.append((str(target),n,bounds(n,0),str(F(TP,TP+bounds(n,0))),str(F(TP,TP+bounds(n-1,0)))))
    return detailed,coverage,planning

def emit(name,header,rows):
    with Path(name).open("w",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header);w.writerows(rows)

if __name__=="__main__":
    d,c,p=make()
    emit("BOUNDS.tsv",("audit_n","observed_misses","logical_upper_misses","exact_upper_misses",
         "logical_recall_floor","exact_recall_floor"),d)
    emit("COVERAGE.tsv",("audit_n","actual_misses","coverage"),c)
    emit("PLANNING.tsv",("target_recall_floor","minimum_n_if_zero","upper_misses_if_zero",
         "floor_at_minimum","floor_one_smaller"),p)
