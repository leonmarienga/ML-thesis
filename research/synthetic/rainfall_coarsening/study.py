import csv
from itertools import product
from pathlib import Path
from collections import defaultdict

def options(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]

def peak(path, loss, exit_fraction):
    store = 0.
    mass = 0.
    out = []
    for rain in path + (0,)*6:
        effective = max(0., rain-loss)
        mass += effective
        store += effective
        q = exit_fraction * store
        store -= q
        out.append(q)
    assert sum(out)+store == mass
    return max(out)

def envelope(values):
    return min(values), max(values)

def records():
    for a,b in product((3,6,9),repeat=2):
        paths = [p+q for p,q in product(options(a), options(b))]
        nominal = {p:peak(p,.5,.5) for p in paths}
        coarse = envelope(nominal.values())
        groups = defaultdict(list)
        for p,y in nominal.items(): groups[p[0],p[3]].append(y)
        fine = {key:envelope(ys) for key,ys in groups.items()}
        point = peak((a//3,)*3+(b//3,)*3,.5,.5)
        for p in paths:
            yield (a,b,*p,point,*coarse,*fine[p[0],p[3]],nominal[p],
                   peak(p,.5,.25),peak(p,1.5,.5))

if __name__ == '__main__':
    with Path('ledger.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('a b r0 r1 r2 r3 r4 r5 uniform cl ch fl fh nominal slow highloss'.split())
        w.writerows(records())
