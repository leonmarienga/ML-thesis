"""Independent lattice verification and direct episode arithmetic."""
import csv
import itertools
import sys
from fractions import Fraction as Q
from bounds import limits

def brute(a,b,lo,hi):
    # Domain exceeds all fixture breakpoints and bounds; loss is flat farther out.
    scores=[abs(b-y)-abs(a-y) for y in range(-160,331)
            if (lo is None or lo<=y) and (hi is None or y<=hi)]
    return min(scores),max(scores)

count=0
for a,b in itertools.product(range(-4,5),repeat=2):
    for lo,hi in itertools.product((None,*range(-5,6)), repeat=2):
        if lo is not None and hi is not None and lo>hi:
            try:
                limits(a,b,lo,hi)
            except ValueError:
                pass
            else:
                raise AssertionError((a,b,lo,hi))
        else:
            assert limits(a,b,lo,hi)==brute(a,b,lo,hi)
        count+=1
with open(sys.argv[1]) as f:
    rows=list(csv.DictReader(f))
with open(sys.argv[2]) as f:
    out=list(csv.DictReader(f))
scenarios=('verified_only','uncertified_ignored','certified_box','all_exact')
assert tuple(row['scenario'] for row in out)==scenarios
for row in out:
    s=row['scenario']
    arrays=[[] for _ in range(6)]
    fixed=[[] for _ in range(6)]
    c=0
    for r in rows:
        a,b,y=(int(r[k]) for k in ('baseline','candidate','constructed_outcome'))
        i=int(r['episode'][1:])-1
        if i<4 or s=='all_exact':
            z=abs(b-y)-abs(a-y)
            arrays[i].append((z,))
            fixed[i].append(z)
        else:
            lo=int(r['certificate_lower']) if s=='certified_box' else -160
            hi=int(r['certificate_upper']) if s=='certified_box' else 330
            c+=s=='certified_box'
            arrays[i].append(sorted(set(abs(b-z)-abs(a-z) for z in range(lo,hi+1))))
    e=[sorted(set(Q(sum(x),len(aa)) for x in itertools.product(*aa))) for aa in arrays]
    scores=[sum(x,Q(0))/6 for x in itertools.product(*e)]
    assert (min(scores),max(scores))==tuple(Q(row[k]) for k in ('finite_roster_lo','finite_roster_hi'))
    nonempty=[Q(sum(x),len(x)) for x in fixed if x]
    assert Q(row['verified_episode_mean'])==sum(nonempty)/len(nonempty)
    assert (int(row['episodes']),int(row['exact_declarations']),int(row['certified_envelopes']))==(6,sum(map(len,fixed)),c)
    assert min(scores)<=Q(29,3)<=max(scores)
print(f'PASS {count} row-domain checks, four roster scenarios, jointly attained fixture extrema.')
