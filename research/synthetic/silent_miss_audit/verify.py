"""Independent subset-count dynamic program; no import from evaluation."""
from fractions import Fraction
from pathlib import Path
import csv

def read(name):
    return list(csv.DictReader(Path(name).open(),delimiter="\t"))
bound=read("BOUNDS.tsv")
cover=read("COVERAGE.tsv")
plan=read("PLANNING.tsv")
dep=sorted({int(row["audit_n"]) for row in bound})
assert dep==[0,8,16,32,48,72]
# Choose or skip each episode. Track sample sizes and audited positive counts.
U={}
C={}
for actual in range(73):
    dist=[[1]]
    for label in [1]*actual+[0]*(72-actual):
        updated=[[0]*(i+1) for i in range(len(dist)+1)]
        for i, row in enumerate(dist):
            for x,count in enumerate(row):
                updated[i][x]+=count
                updated[i+1][x+label]+=count
        dist=updated
    for n, row in enumerate(dist):
        total=sum(row)
        assert total>0
        cumulative=0
        for x,p in enumerate(row):
            cumulative+=p
            if actual>=x and actual<=72-n+x and 20*cumulative>total:
                U[n,x]=actual
        if n in dep:
            C[n,actual]=row
assert len(bound)==sum(n+1 for n in dep)
for q in bound:
    n,x=map(int,(q["audit_n"],q["observed_misses"]))
    m=U[n,x]
    assert m==int(q["exact_upper_misses"]) and 72-n+x==int(q["logical_upper_misses"])
    assert Fraction(q["exact_recall_floor"])==Fraction(6,6+m)
    assert Fraction(q["logical_recall_floor"])==Fraction(6,78-n+x)
assert len(cover)==len(dep)*73
v=[]
for q in cover:
    n,k=map(int,(q["audit_n"],q["actual_misses"]))
    row=C[n,k]
    c=Fraction(sum(w for x,w in enumerate(row) if U[n,x]>=k),sum(row))
    assert c==Fraction(q["coverage"]) and c>=Fraction(19,20)
    v.append(c)
for q in plan:
    t=Fraction(q["target_recall_floor"])
    b=next(n for n in range(73) if Fraction(6,6+U[n,0])>=t)
    assert b==int(q["minimum_n_if_zero"])
    assert U[b,0]==int(q["upper_misses_if_zero"])
    assert Fraction(6,6+U[b-1,0])==Fraction(q["floor_one_smaller"])
    assert Fraction(6,6+U[b,0])==Fraction(q["floor_at_minimum"])
print(f"{len(bound)} bounds, {len(cover)} coverages and {len(plan)} audit sizes matched; minimum exact coverage {float(min(v)):.9f}.")
