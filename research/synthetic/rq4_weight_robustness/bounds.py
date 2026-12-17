import csv, itertools, sys
from collections import defaultdict
from pathlib import Path

P=Path(__file__).resolve().parent
rows=list(csv.DictReader((P/'cases.csv').open()))
N=48
CAPS=(1,1.5,2,3,4,48)
METRICS=('overall','high_vulnerability','least_served')

def partitions(regs, fixed):
    g=defaultdict(list)
    for i,r in enumerate(regs): g[r if fixed else 'all'].append(i)
    return list(g.values())

def extreme(d,groups,c,high=False):
    w=[0.]*N
    assert 1<=c<=48
    for g in groups:
        left=len(g)/N
        for i in sorted(g,key=lambda i:d[i],reverse=high):
            w[i]=min(c/N,max(0,left)); left-=w[i]
        assert abs(left)<1e-12
    return sum(x*y for x,y in zip(w,d))

def tie(d,g):
    if extreme(d,g,48)>1e-12:return 'none'
    if extreme(d,g,1)<=1e-12:return '1.00000000'
    lo,hi=1.,48.
    for _ in range(50):
        mid=(lo+hi)/2
        if extreme(d,g,mid)<=0:hi=mid
        else:lo=mid
    return f'{hi:.8f}'

def contrasts():
    for s,m in itertools.product(('0','0.25'),METRICS):
        groups=defaultdict(dict)
        for r in rows:
            if r['shock_fraction']!=s:continue
            k=(r['phase'],r['family'],r['case'],r['regime'])
            assert r['policy'] not in groups[k]
            groups[k][r['policy']]=float(r[m])
        assert len(groups)==N and all(len(g)==3 for g in groups.values())
        ps=sorted(next(iter(groups.values())),key=lambda p:-sum(g[p] for g in groups.values()))
        for fixed in (False,True):
            yield s,m,ps[:2],[g[ps[0]]-g[ps[1]] for g in groups.values()],partitions([k[-1] for k in groups],fixed),fixed

if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['shock','metric','winner_uniform','runner_up_uniform','fixed_regime_mass','cap_factor','min_gap_pp','max_gap_pp','break_even_factor'])
    for s,m,ps,d,g,fixed in contrasts():
        for c in CAPS:
            w.writerow([s,m,*ps,int(fixed),c,f'{100*extreme(d,g,c):.8f}',f'{100*extreme(d,g,c,True):.8f}',tie(d,g)])
