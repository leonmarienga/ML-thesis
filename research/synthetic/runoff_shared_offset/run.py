"""Exact runoff bounds with a constant-offset observation model."""
from fractions import Fraction as F
from itertools import combinations, product
import csv
import sys
from scipy.optimize import linprog

RATES = tuple(map(F, ('0.6', '0.2')))
WORLDS = dict(nominal=('0','0'),compatible=('2.4','1.8'),beyond=('5.4','4.8'),
              changing=('1.5','4.5'),shifted_rates=('2.4','1.8'))
METHODS = ('independent_tight','independent_wide','shared_bounded','difference_only')


def flow(rates, i):
    return tuple(r*(1-r)**i for r in rates)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def target(rates):
    return tuple(sum(f) for f in zip(*(flow(rates,i) for i in range(2,6))))


def bounds(rows,obj):
    values=[]
    for ((a,b),c),((d,e),f) in combinations(rows,2):
        det=a*e-b*d
        if det:
            p=((c*e-b*f)/det,(a*f-c*d)/det)
            if all(dot(k,p)<=v for k,v in rows):
                values.append(dot(p,obj))
    return (min(values),max(values)) if values else None


def interval(row,value,radius):
    return [(row,value+radius),(tuple(-a for a in row),-value+radius)]


def check_lp(base,obs,coef,obj,method,exact):
    common=method in METHODS[2:]
    augmented=[((*r,0),b) for r,b in base] if common else base[:]
    for r,v in zip(coef,obs):
        if common:
            r=(*r,1)
        augmented.extend(interval(r,v,F(7,2) if method=='independent_wide' else F(1,2)))
    lim=[(None,None),(None,None)]
    if common:
        lim.append((-3,3) if method=='shared_bounded' else (None,None))
        obj=(*obj,0)
    for i,sgn in enumerate((1,-1)):
        fit=linprog([float(sgn*c) for c in obj],A_ub=[[float(x) for x in r] for r,_ in augmented],
                    b_ub=[float(v) for _,v in augmented],bounds=lim,method='highs')
        if exact is None:
            assert fit.status==2,(method,fit)
        else:
            assert fit.success and abs(sgn*fit.fun-float(exact[i]))<1e-8,(method,fit,exact)


def main():
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(('world','volume','fast_fraction','obs0','obs1','method','truth',
                  'lo','hi','covered','decision','wrong'))
    coef=[flow(RATES,i) for i in (0,1)]
    change=tuple(b-a for a,b in zip(*coef))
    obj=target(RATES)
    for (label,errors),v,w in product(WORLDS.items(),range(24,85,12),map(F,('0','1/4','1/2','3/4','1'))):
        truth_rates=tuple(map(F,('0.7','0.15'))) if label=='shifted_rates' else RATES
        initial=(v*w,v*(1-w))
        truth=dot(initial,target(truth_rates))
        obs=[dot(flow(truth_rates,i),initial)+F(err) for i,err in enumerate(errors)]
        base=[((-F(1),0),0),((0,-F(1)),0),((F(1),F(1)),F(6,5)*v),
              ((-F(1),-F(1)),-F(4,5)*v)]
        narrow=base+[r for c,o in zip(coef,obs) for r in interval(c,o,F(1,2))]
        wide=base+[r for c,o in zip(coef,obs) for r in interval(c,o,F(7,2))]
        diff=interval(change,obs[1]-obs[0],F(1))
        results={}
        for method,rows in zip(METHODS,(narrow,wide,wide+diff,base+diff)):
            x=bounds(rows,obj)
            check_lp(base,obs,coef,obj,method,x)
            results[method]=x
            decision='empty' if x is None else 'high' if x[0]>=18 else 'low' if x[1]<18 else 'uncertain'
            wrong=(decision=='high' and truth<18) or (decision=='low' and truth>=18)
            covered=x is not None and x[0]<=truth<=x[1]
            out.writerow((label,v,w,*obs,method,truth,*(x or ('','')),int(covered),decision,int(wrong)))
        shared=results['shared_bounded']
        if shared:
            for m in ('independent_wide','difference_only'):
                lo,hi=results[m]
                assert lo<=shared[0]<=shared[1]<=hi
        tight=results['independent_tight']
        if tight:
            assert shared is not None and shared[0]<=tight[0]<=tight[1]<=shared[1]


if __name__=='__main__':
    main()
