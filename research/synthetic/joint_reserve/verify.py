"""Independent integer brute force; no imports from experiment.py."""
import csv, sys
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
folder = Path(sys.argv[1])
pgrid = [(a,b,c) for a,b,c in product(range(5),repeat=3) if a+b+c==4]
dgrid = [(0,0),(4,0),(0,4),(4,4)]
sim = {}
for a,b,c in pgrid:
    row=[]
    for x,y in dgrid:
        best = 0
        for A,B,C,D in product(range(5),repeat=4):
            if A<=a and B<=b and A+C<=x and B+D<=y and (not(C+D) or C+D+1<=c):
                best=max(best,A+B+C+D)
        row.append(x+y-best)
    sim[a,b,c]=row
means={}
record={}
for k in range(21):
    events=[0]*k+[1]*(20-k)+[2]*(20-k)+[3]*k
    assert len(events)==40 and sum(dgrid[e][0]>0 for e in events)==20
    assert sum(dgrid[e][1]>0 for e in events)==20
    for p,ls in sim.items():
        ys=[ls[e] for e in events]
        m=Q(sum(ys),len(events))
        means[k,p]=m
        record[k,p]=(ls,m,Q(sum(y>=5 for y in ys),40))
mins={k:min(means[k,p] for p in pgrid) for k in range(21)}
seen=set()
with (folder/'policies.csv').open() as f:
    for r in csv.DictReader(f):
        k=40*Q(r['joint']); p=tuple(int(r[s]) for s in ('local_a','local_b','depot'))
        assert (k,p) not in seen
        seen.add((k,p))
        loss,m,t=record[k,p]
        assert loss==[int(r[s]) for s in ('quiet','a_only','b_only','both')]
        assert (m,t,m-mins[k])==tuple(Q(r[s]) for s in ('expected_unserved','prob_unserved_ge_5','regret'))
assert len(seen)==315
expected={('expected',str(Q(k,40)),p,m) for (k,p),m in means.items() if m==mins[k]}
for is_regret in (False,True):
    scores={p:max(means[i,p]-(mins[i] if is_regret else 0) for i in range(21)) for p in pgrid}
    expected|={('minimax_regret' if is_regret else 'minimax_loss','all',p,m)
               for p,m in scores.items() if m==min(scores.values())}
with (folder/'selection.csv').open() as f:
    selected=[(r['rule'],r['joint'],tuple(int(r[s]) for s in ('local_a','local_b','depot')),Q(r['score']))
              for r in csv.DictReader(f)]
assert len(selected)==len(expected) and set(selected)==expected
print(f'PASS {len(sim)*4} recourse states, {len(seen)} law-policy rows, {len(selected)} selection rows')
