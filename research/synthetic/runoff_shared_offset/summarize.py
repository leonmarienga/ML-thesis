"""Summarize fixed-denominator and common-feasibility outcomes."""
from collections import Counter, defaultdict
from fractions import Fraction
import csv
import sys

with open(sys.argv[1], newline='') as f:
    ledger=list(csv.DictReader(f))
assert len(ledger)==len({(r['world'],r['volume'],r['fast_fraction'],r['method']) for r in ledger})==600
groups=defaultdict(dict)
stats=defaultdict(Counter)
widths=defaultdict(list)
tolerant=('independent_wide','shared_bounded','difference_only')
for r in ledger:
    groups[r['world'],r['volume'],r['fast_fraction']][r['method']]=r
    s=stats[r['world'],r['method']]
    s.update(total=1,covered=int(r['covered']),empty=int(r['decision']=='empty'),
             conclusive=int(r['decision'] in ('high','low')),wrong=int(r['wrong']))
for (world,_,_), m in groups.items():
    if all(m[a]['lo'] for a in tolerant):
        for a in tolerant:
            widths[world,a].append(Fraction(m[a]['hi'])-Fraction(m[a]['lo']))
f=csv.writer(sys.stdout,lineterminator='\n')
cols=('total','covered','empty','conclusive','wrong')
f.writerow(('world','method',*cols,'matched_n','matched_mean_width'))
for (world,method),s in stats.items():
    w=widths[world,method]
    f.writerow((world,method,*(s[k] for k in cols),len(w),f'{sum(w)/len(w):.4f}' if w else ''))
