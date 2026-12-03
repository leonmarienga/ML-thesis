"""Independent exact verification using a brute stage-two policy cross product."""
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import product

rows = json.loads((Path(__file__).resolve().parent/'results.json').read_text())
train = ((4,4,4),(4,4,10),(10,10,4),(10,10,10))
test = ((4,4,4),(4,10,4),(10,4,10),(10,10,10))

def feasible(stock):
    return [p for p in product(range(stock+1),repeat=3) if sum(p)==stock]

def world(early,late,d,y):
    met = [min(F(n),F(x)+y*z) for x,z,n in zip(early,late,d)]
    return min(m/n for m,n in zip(met,d)), sum(met)

assert len(rows)==38
for primary,shifted in zip(rows[::2],rows[1::2],strict=True):
    r, y, mode = primary['reserve'], F(primary['yield_quarters'],4), primary['signal']
    assert primary['evaluation']=='nominal' and shifted['evaluation']=='shifted'
    assert all(primary[k]==shifted[k] for k in ('reserve','yield_quarters','signal','initial','actions','fallback'))
    a = tuple(primary['initial'])
    lookup = {tuple(k):tuple(v) for k,v in primary['actions']}
    sig = lambda d:d[:{'none':0,'a':1,'all':3}[mode]]
    keys = sorted({sig(d) for d in train})
    late = feasible(r)
    assert a in feasible(12-r) and set(lookup)==set(keys) and all(b in late for b in lookup.values())
    assert tuple(primary['fallback']) in late
    for row, states in [(primary,train),(shifted,test)]:
        vals = [world(a,lookup.get(sig(d),row['fallback']),d,y) for d in states]
        assert sum(z[0] for z in vals)/4 == F(row['coverage_numerator'],row['coverage_denominator'])
        assert sum(z[1] for z in vals)/4 == F(row['total_numerator'],row['total_denominator'])
        assert sum(sig(d) not in lookup for d in states)==row['off_support']
    for early in feasible(12-r):
        val = {(d,b):world(early,b,d,y) for d in train for b in late}
        def rank(items):
            return tuple(map(sum,zip(*(val[d,b] for d,b in items))))
        if r <= 2 or mode!='all':
            alternatives = product(late,repeat=len(keys))
            objective = max((rank((d,v[keys.index(sig(d))]) for d in train),tuple(tuple(-j for j in b) for b in v)) for v in alternatives)
        else:
            # All four training outcomes return unique signals, so each action
            # can be optimized separately instead of visiting their cross product.
            bestb = [max(late,key=lambda b:(val[d,b],tuple(-i for i in b))) for d in keys]
            objective = rank((d,b) for d,b in zip(keys,bestb)),tuple(tuple(-j for j in b) for b in bestb)
        actual = ((F(primary['coverage_numerator'],80),F(primary['total_numerator'],4)),
                  tuple(tuple(-j for j in lookup[k]) for k in keys))
        assert (objective[0],tuple(-i for i in early)) <= (actual[0],tuple(-i for i in a))
        if early == a:
            assert objective==actual
            assert max(late,key=lambda b:(rank((d,b) for d in train),tuple(-i for i in b)))==tuple(primary['fallback'])
print('PASS: 19 fitted policies, 38 policy-law rows, objectives, ties, and off-support fallback')
