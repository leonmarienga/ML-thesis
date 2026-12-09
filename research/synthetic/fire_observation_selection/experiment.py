"""Exact fractional population scores for the fictional protocol."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv
import sys

def generate():
    for r,v,a,b in product((8,16),(2,4),range(3),range(3)):
        days=(r+a*v,r+(a+b)*v)
        loss=[tuple(abs((r+h*v*k//2)**2-y*y) for k in range(3))
              for h,y in enumerate(days,1)]
        yield (r,v,a,b,(8,3,1)[a],*loss[0],*loss[1])

def windows(row):
    a=row[2]
    p=(F(1,4),F(1,2),F(1))[a]
    return (
        ("population24",1,1),("independent24",F(1,2),1),
        ("informative24",p,1),("no_halt24",p if a else 0,1),
        ("next_observation",1,1 if a else 2),
        ("halt24",not a,1),("halt48",not a,2),
        ("population48",1,2),("ipw24",p/p,1))

def recover_probabilities(ps):
    if len(ps)!=3 or any(p<=0 or p>1 for p in ps):
        raise ValueError("all three regimes need positive observation probability")
    return tuple(1/p for p in ps)

def write(path,header,rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)

def main(out):
    out.mkdir(exist_ok=True)
    rows=list(generate())
    inv=recover_probabilities((F(1,4),F(1,2),F(1)))
    try:
        recover_probabilities((F(0),F(1,2),F(1)))
    except ValueError:
        pass
    else:
        raise AssertionError("zero-support recovery accepted")
    assert len(rows)==36 and len({r[:4] for r in rows})==36
    results={}
    for row in rows:
        for name,p,h in windows(row):
            if name=="ipw24":
                p=(F(1,4),F(1,2),F(1))[row[2]]*inv[row[2]]
            f=p*row[4]
            totals=results.setdefault(name,[F(0)]*4)
            totals[0]+=f
            for k in range(3):
                totals[k+1]+=f*row[5+(h-1)*3+k]
    score=lambda a: tuple(n/a[0] for n in a[1:])
    assert score(results["population24"])==score(results["independent24"])==score(results["ipw24"])
    write(out/'cells.csv',('radius','previous_rate','regime1','regime2','mass','persist24','damped24','radial24','persist48','damped48','radial48'),rows)
    write(out/'scores.csv',('estimand','mass','persist_mae','damped_mae','radial_mae'),
          [(n,a[0],*score(a)) for n,a in results.items()])

if __name__=='__main__':
    main(Path(sys.argv[1]))
