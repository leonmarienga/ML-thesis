from csv import DictReader,writer
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

def tail(d):
    n=len(d)
    if not 0<n<=16 or any(not -1<=z<=1 for z in d):
        raise ValueError('need 1 to 16 bounded paired differences')
    return F(sum(sum(s)<=0 for k in range(n+1) for s in combinations(d,k)),2**n)
def bound(los,his):
    if len(los)!=len(his) or not los or any(a>b for a,b in zip(los,his)):
        raise ValueError('invalid completion box')
    return tail(his),tail(los)
def emit(fi,out):
    with open(fi) as h:
        rows=list(DictReader(h))
    if len(rows)!=6 or len({r['pair'] for r in rows})!=6:
        raise ValueError('wrong fictional pair roster')
    a,b=zip(*[(F(r['hybrid']),F(r['unaided'])) for r in rows])
    if any(not 0<=z<=1 for z in a+b):
        raise ValueError('session mean outside [0,1]')
    d=tuple(u-v for u,v in zip(a,b))
    cases={
        'complete':(d,d),
        'last_hybrid_missing':(d[:-1]+(-b[-1],),d[:-1]+(1-b[-1],)),
        'certified_lower_sensitivity':(d[:-1]+(F(3,5)-b[-1],),d[:-1]+(1-b[-1],)),
        'complete_pair_diagnostic':(d[:-1],d[:-1]),
    }
    w=writer(out,lineterminator='\n')
    w.writerow(('case','pairs','mean_lo','mean_hi','p_lo','p_hi','all_completions_reject_at_005'))
    for name,(lo,hi) in cases.items():
        p,q=bound(lo,hi)
        decision='not_applicable' if name=='complete_pair_diagnostic' else str(q<=F(1,20)).lower()
        w.writerow((name,len(lo),sum(lo)/len(lo),sum(hi)/len(hi),p,q,decision))
if __name__=='__main__':
    emit(Path(sys.argv[1]),sys.stdout)
