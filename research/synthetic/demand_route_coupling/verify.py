"""Solve recourse by threshold feasibility and independently check the output."""
from csv import DictReader
from fractions import Fraction as F
from pathlib import Path
from sys import argv


def ledger(name):
    with (Path(argv[1])/name).open(newline='',encoding='utf-8') as f:
        return list(DictReader(f))


states = [(8,2,False),(8,2,True),(2,8,False),(2,8,True)]
scores = {}
for w in range(9):
    for e in range(9):
        h = 8-w-e
        if h < 0:
            continue
        p = (w,e,h)
        for j,(a,b,opened) in enumerate(states):
            local = (min(a,w),min(b,e))
            residual = (a-local[0] if opened else 0,b-local[1])
            best = None
            for t in range(9):
                needed = (max(0,(t*a+7)//8-local[0]),max(0,(t*b+7)//8-local[1]))
                if needed[0] <= residual[0] and needed[1] <= residual[1] and sum(needed) <= h:
                    best = F(t,8)
            total = sum(local)+min(h,sum(residual))
            assert best is not None and total <= min(8,a+b)
            scores[j,p] = (best,total)

grid = {}
for k in range(21):
    z = F(k,40)
    probs = (z,F(1,2)-z,F(1,2)-z,z)
    assert sum(probs) == 1 and min(probs) >= 0
    assert probs[0]+probs[1] == probs[0]+probs[2] == F(1,2)
    for j,p in scores:
        if j == 0:
            grid[k,p] = tuple(sum(probs[i]*scores[i,p][col] for i in range(4)) for col in [0,1])
plans = {p for _,p in grid}

def fields(row):
    return tuple(int(row[x]) for x in ('w','e','h'))

def actual(row):
    return (F(int(row['expected_min_fill_times_320']),320),
            F(int(row['expected_total_times_40']),40))

rows = ledger('WORLD.csv')
assert len(rows) == len({(r['state'],fields(r)) for r in rows}) == 180
for r in rows:
    assert (F(int(r['min_fill_times_8']),8),int(r['total'])) == scores[int(r['state']),fields(r)]
rows = ledger('LAWS.csv')
assert len(rows) == len({(r['k'],fields(r)) for r in rows}) == 945
for r in rows:
    k,p = int(r['k']),fields(r)
    assert actual(r) == grid[k,p]
    assert actual(r) == tuple((1-F(k,20))*a+F(k,20)*b for a,b in zip(grid[0,p],grid[20,p]))

def choose(keys):
    val,p = sorted(((-x,-y),p) for p,(x,y) in keys.items())[0]
    return p, sum((-x,-y)==val for x,y in keys.values())

opt = {k:choose({p:grid[k,p] for p in plans}) for k in range(21)}
robust = choose({p:tuple(min(grid[i,p][j] for i in (0,20)) for j in (0,1)) for p in plans})
rows = ledger('SUMMARY.csv')
assert len(rows) == len({(r['k'],r['role']) for r in rows}) == 84
for r in rows:
    k = int(r['k'])
    p,n = {'best':opt[k],'independent':opt[10],'robust':robust,'equal_local':((4,4,0),0)}[r['role']]
    assert fields(r)==p and actual(r)==grid[k,p] and int(r['selection_ties_or_0'])==n
    assert F(int(r['gap_times_320']),320)==grid[k,opt[k][0]][0]-grid[k,p][0]
print('Verified: 180 recourse scores, 945 expected scores, 84 policy summaries')
