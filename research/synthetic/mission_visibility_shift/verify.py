import csv
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path

n=8
contexts={"unchanged":(2,6),"neutral":(4,4),"reversed":(6,2),"thinned":(1,3)}
draws=list(product(range(2),range(n),range(n),range(n)))

def counts(limit):
    return Counter((y,sum(v<limit[y] for v in u)) for y,*u in draws)

def risk(m,k):
    return F(m[1,k],m[0,k]+m[1,k])

train=counts(contexts["unchanged"])
p={k:risk(train,k) for k in range(4)}
assert list(p.values())==[F(1,28),F(1,4),F(3,4),F(27,28)]
def validate():
    seen=[]
    with Path(__file__).with_name("RESULTS.csv").open() as f:
        for r in csv.DictReader(f):
            name=r["policy"]
            z=contexts[name]
            seen.append(name)
            assert (F(r["visibility_class0"]),F(r["visibility_class1"]))==tuple(F(x,n) for x in z)
            m=counts(z)
            tr, cr = 0, 0
            for y,*u in draws:
                k=sum(v<z[y] for v in u)
                tr+=(p[k]-y)**2
                cr+=(F(1,2)-y)**2
            tr,cr=tr/len(draws),cr/len(draws)
            gap=max(abs(p[k]-risk(m,k)) for k in range(4))
            assert tuple(F(r[c]) for c in ("brier_count","brier_constant","count_minus_constant","max_calibration_gap"))==(tr,cr,tr-cr,gap)
    assert seen==list(contexts)
    print(f"Verified {len(seen)} policies with {len(seen)*len(draws)} exact episode observations.")
validate()
