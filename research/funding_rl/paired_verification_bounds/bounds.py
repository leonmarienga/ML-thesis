"""Exact finite-roster identification region. Standard library only."""
from collections import defaultdict
from csv import DictReader, writer
from fractions import Fraction as F
from pathlib import Path
import sys

def paired(a,b,y):
    return abs(b-y)-abs(a-y)

def limits(a,b,lo=None,hi=None):
    if lo is not None and hi is not None and lo>hi:
        raise ValueError('reversed target limits')
    # Replacing infinity with the outer breakpoint is exact beyond the flat tail.
    left=lo if lo is not None else min(a,b,hi) if hi is not None else min(a,b)
    right=hi if hi is not None else max(a,b,lo) if lo is not None else max(a,b)
    return tuple(sorted((paired(a,b,left),paired(a,b,right))))

def run(fi,out):
    with open(fi) as h:
        rows = list(DictReader(h))
    assert len({r['row'] for r in rows})==len(rows)
    scenarios=('verified_only','uncertified_ignored','certified_box','all_exact')
    with open(out, 'w', newline='') as f:
        w=writer(f,lineterminator='\n')
        w.writerow(('scenario','episodes','exact_declarations','certified_envelopes',
                    'finite_roster_lo','finite_roster_hi','verified_episode_mean'))
        for s in scenarios:
            ep=defaultdict(list); exact=defaultdict(list); cert=0
            for r in rows:
                a,b,y=[int(r[k]) for k in ('baseline','candidate','constructed_outcome')]
                e=r['episode']; lo=hi=None
                if s=='all_exact' or not r['certificate_lower']:
                    lo=hi=y
                    exact[e].append(paired(a,b,y))
                elif s=='certified_box':
                    lo=int(r['certificate_lower']); hi=int(r['certificate_upper'])
                    cert+=1
                # Does not score the constructed truth for incomplete rows.
                ep[e].append(limits(a,b,lo,hi))
            pair=[sum(F(sum(z[i] for z in ee),len(ee)) for ee in ep.values())/len(ep) for i in (0,1)]
            exact_mean=sum(F(sum(ee),len(ee)) for ee in exact.values())/len(exact)
            w.writerow((s,len(ep),sum(map(len,exact.values())),cert,*pair,exact_mean))

if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
