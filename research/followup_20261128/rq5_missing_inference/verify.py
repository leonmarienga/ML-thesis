"""Verify the subset implementation via direct signed reassignment."""
import csv
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
import sys

from run import bound,tail
def direct(d):
    target=sum(d)
    count=0
    for ss in product((1,-1),repeat=len(d)):
        t=sum(a*b for a,b in zip(ss,d))
        count+=t>=target
    return Q(count,2**len(d))
fixed=list(map(Q,('3/10','1/5','1/4','3/10','1/5')))
scenarios=[
    ('complete',[fixed+[Q(2,5)]]),
    ('last_hybrid_missing',[fixed+[Q(i,100)] for i in range(-40,61)]),
    ('certified_lower_sensitivity',[fixed+[Q(i,100)] for i in range(20,61)]),
    ('complete_pair_diagnostic',[fixed]),
]
with open(sys.argv[1]) as f:
    recs=list(csv.DictReader(f))
assert len(recs)==len(scenarios)
for row,(label,grid) in zip(recs,scenarios):
    assert row['case']==label
    assert int(row['pairs'])==len(grid[0])
    p=[direct(d) for d in grid]
    vals=[Q(sum(d),len(d)) for d in grid]
    assert (min(p),max(p))==(Q(row['p_lo']),Q(row['p_hi']))
    assert (min(vals),max(vals))==(Q(row['mean_lo']),Q(row['mean_hi']))
    assert row['all_completions_reject_at_005']==('not_applicable' if label.endswith('diagnostic') else str(max(p)<=Q(1,20)).lower())
    for d in grid: assert tail(d)==direct(d)
for n in range(1,6):
    for d in combinations_with_replacement([-1,Q(-1,2),0,Q(1,2),1],n):
        assert tail(d)==direct(d)
for lo,hi in (([1],[0]),([],[]),([0],[2]),([0],[0,1])):
    try: bound(lo,hi)
    except ValueError: pass
    else: raise AssertionError((lo,hi))
print('PASS: 144 declared-grid completions, 251 extra signed vectors, four malformed inputs rejected.')
