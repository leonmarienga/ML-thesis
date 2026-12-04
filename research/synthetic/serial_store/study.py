"""Two exact fictional serial stores, two clocks, three proxy regimes."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from statistics import median
import json
import sys

HERE=Path(__file__).resolve().parent
RATES=list(product((F(1,4),F(1,2),F(3,4)),repeat=2))
MODES=("outlet_only","exact_storage","storage_plus_minus_one","storage_double_gain","bounded_one")

def run(rain,rate,changed=False):
    x=y=F(0); out=[]; xs=[]
    inflow=outflow=0
    for t,p in enumerate(rain):
        a,b=rate
        a += F(1,8) if changed and t>=3 else 0
        first=a*(x+p)
        x=x+p-first
        last=b*(y+first)
        y=y+first-last
        inflow+=p;outflow+=last
        assert x>=0 and y>=0 and outflow+x+y==inflow
        out.append(last);xs.append(x)
    return out,xs

def main():
    out=[]
    for row in csv.reader((HERE/"forcing.tsv").open(),delimiter="\t"):
        ident,*vals=row
        if ident=="storm":continue
        rain=list(map(int,vals))
        runs={r:(run(rain,r),run(rain,r,True)[0]) for r in RATES}
        for truth in RATES:
            (obs,xs),yt=runs[truth]
            cal=obs[:3]
            candidates=[r for r in RATES if runs[r][0][0][:3]==cal]
            perturbed=sum(yt[3:])-sum(obs[3:])
            before=sum(obs[3:])
            for mode,anchor in zip(MODES,(None,xs[2],xs[2]+(-1)**int(ident),2*xs[2],xs[2]+(-1)**int(ident)),strict=True):
                if anchor is None:
                    fits=candidates
                else:
                    e={r:abs(runs[r][0][1][2]-anchor) for r in candidates}
                    fits=[r for r in candidates if (e[r]<=1 if mode=="bounded_one" else e[r]==min(e.values()))]
                normal=sorted(sum(runs[r][0][0][3:]) for r in fits)
                changed=sorted(sum(runs[r][1][3:]) for r in fits)
                delta=sorted(sum(runs[r][1][3:])-sum(runs[r][0][0][3:]) for r in fits)
                assert normal[0]==normal[-1]==before
                out.append(dict(storm=ident,truth=list(map(str,truth)),mode=mode,
                              exact_candidate_set=[list(map(str,z)) for z in fits],anchor=None if anchor is None else str(anchor),
                              truthful=truth in fits, ordinary_total=str(before),intervened_total_range=list(map(str,(changed[0],changed[-1]))),
                              change_true=str(perturbed),change_interval=list(map(str,(delta[0],delta[-1]))),
                              covers_change=delta[0]<=perturbed<=delta[-1]))
    print(json.dumps(out,sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main()
