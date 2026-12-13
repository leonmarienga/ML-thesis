"""Independent doubled-coordinate midpoint/lattice witness enumeration."""
from itertools import product
from pathlib import Path
import json
import random
import sys
from audit import episode_states, summary

def witness(row):
    a,b=row['b']; c,d=row['c']
    lo,hi=row.get('outcome',[None,None])
    cuts=sorted({i for i in (a,b,c,d,lo,hi) if i is not None})
    xs={2*i for i in cuts}|{i+j for i,j in zip(cuts,cuts[1:])}|{2*cuts[0]-1,2*cuts[-1]+1}
    return {(int(2*a<=x<=2*b),int(2*c<=x<=2*d)) for x in xs
             if (lo is None or 2*lo<=x) and (hi is None or x<=2*hi)}

def brute(rows):
    return {(int(all(g[0] for g in points)),int(all(g[1] for g in points)))
            for points in product(*(witness(row) for row in rows))}

def check(rows):
    got=episode_states(rows)
    assert got==brute(rows)
    swapped=[dict(r,b=r['c'],c=r['b']) for r in rows]
    assert episode_states(swapped)=={(b,a) for a,b in got}
    aa,bb=map(list,zip(*got))
    delta={b-a for a,b in got}
    assert min(bb)-max(aa)<=min(delta)<=max(delta)<=max(bb)-min(aa)
    return got

ds=json.loads(Path(sys.argv[1]).read_text())
result=json.loads(Path(sys.argv[2]).read_text())
assert summary(ds)==result
exact=[check(e['rows']) for e in ds]
diffs={sum(b-a for a,b in states) for states in product(*exact)}
assert sorted(diffs)==result['attainable_paired_numerators']
assert len(ds)==8 and sum(len(e['rows']) for e in ds)==12
exact_all_marg=[]
for method in (0,1):
    sums={sum(g[method] for g in states) for states in product(*exact)}
    exact_all_marg.append((min(sums),max(sums)))
a,b=exact_all_marg
assert result['separate_marginal_numerator_endpoints']==[b[0]-a[1],b[1]-a[0]]
for case, exp in {'F':{(1,1)},'G':{(0,0),(1,0),(0,1)}}.items():
    assert exact[ord(case)-65]==exp

rng=random.Random(7142)
def lim():
    return sorted((rng.randint(-4,4),rng.randint(-4,4)))

def gen():
    interval=lim()
    for side in (0,1):
        if rng.randrange(3)==0:
            interval[side]=None
    return {'b':lim(),'c':lim(),'outcome':interval}

for _ in range(4096):
    check([gen(),gen()])

for bad in ([],[{'id':'A','rows':[]}], [ds[0]]*2,
            [{'id':'bad','rows':[{'b':[1,0],'c':[0,1]}]}],
            [{'id':'bad','rows':[{'b':[0,1],'c':[0,1.5]}]}]):
    try: summary(bad)
    except ValueError: pass
    else: raise AssertionError('malformed input accepted')

assert check(ds[4]['rows'])=={(0,0),(0,1),(1,0),(1,1)}
print('8 episodes / 12 declarations and 4,096 added two-row episodes checked by exact boundary/midpoint/tail enumeration.')
print('Paired roster support and separate-marginal extrema reproduced; five malformed cases rejected; method-swap and nesting checked.')
