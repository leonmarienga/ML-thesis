"""Independent sum of explicit two-point shocks with exact probability replay."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import csv
from pathlib import Path


def shock(distribution,a):
    out=defaultdict(F)
    for total,prob in distribution.items():
        out[total+a]+=prob/2
        out[total-a]+=prob/2
    return out


def check():
    table=Path(__file__).with_name('RESULTS.csv')
    with table.open(newline='',encoding='utf-8') as f:
        rows=list(csv.DictReader(f))
    expected={(n,m,w) for n,m,w in product((8,16,32,64),(1,2,4,8,16,32,64),('heterogeneous','homogeneous'))
              if m in {1,2,4,8,n}}
    seen=set()
    for r in rows:
        n,m,w=int(r['pairs']),int(r['scenarios']),r['world']
        assert (n,m,w) not in seen
        seen.add((n,m,w))
        law={F(3):F(1)}
        for _ in range(m):
            law=shock(law,F(9,m) if w=='heterogeneous' else F(0))
        for _ in range(n):
            law=shock(law,F(4,n))
        assert len(law)==int(r['support']) and sum(law.values())==1
        mu=sum(score*p for score,p in law.items())
        assert mu==F(r['mean'])==3
        assert sum((score-mu)**2*p for score,p in law.items())==F(r['variance'])
        assert sum(p for score,p in law.items() if score<=0)==F(r['p_nonpositive'])
        radius=F(r['radius95'])
        assert sum(p for score,p in law.items() if abs(score-mu)<radius)<F(19,20)
        assert sum(p for score,p in law.items() if abs(score-mu)<=radius)==F(r['p_within_radius'])>=F(19,20)
    assert seen==expected
    print(f'Verified {len(seen)} exact scenario/participant designs')


if __name__=='__main__':
    check()
