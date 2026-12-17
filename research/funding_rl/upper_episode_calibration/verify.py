import csv, sys
from fractions import Fraction as F
from pathlib import Path
from statistics import median

with open(sys.argv[1]) as source:
    obs={int(r['disasterNumber']):(int(r['fyDeclared']),r['event_group'],F(r['target']),F(r['amount_usd']))
         for r in csv.DictReader(source) if r['variant']=='nested_metadata'}
assert len(obs)==376
stored=list(csv.DictReader(Path(__file__).with_name('RESULTS.csv').open()))
assert len(stored)==24
for r in stored:
    got=[]
    for year in range(2020,2025):
        if r['years'] not in ('pooled',str(year)): continue
        held=[v for v in obs.values() if v[0]==year]
        forbid={v[1] for v in held}
        prior=[v for v in obs.values() if v[0]<year and v[1] not in forbid]
        groups={v[1] for v in prior}
        def norm(x): return 1 if r['scale']=='dollar' else x+1_000_000
        def excess(v): return (v[2]-v[3])/norm(v[3])
        values=sorted(excess(v) for v in prior)
        if r['unit']=='episode':
            values=sorted(max(excess(v) for v in prior if v[1]==g) for g in groups)
        cap=next((v for i,v in enumerate(values,1) if F(i,len(values)+1)>=F(9,10)),None)
        assert cap is not None
        for _,g,y,p in held:
            upper=max(0,p+norm(p)*cap)
            got.append(((year,g),y,upper,p,len(groups)))
    gp={g for g,*x in got}; missed={g for g,y,u,*x in got if y>u}
    tail=[x for x in got if x[1]>=50_000_000]
    expected={'n':len(got),'covered':sum(y<=u for _,y,u,_,_ in got),'episode_years':len(gp),
       'all_covered':len(gp-missed),'tails':len(tail),'tails_covered':sum(y<=u for _,y,u,_,_ in tail),
       'min_cal_episodes':min(n for *_,n in got),'infinite':0}
    assert all(int(r[k])==v for k,v in expected.items())
    assert abs(F(r['median_upper_usd'])-median(x[2] for x in got))<=F(1,200)
    assert abs(F(r['median_signed_margin_usd'])-median(x[2]-x[3] for x in got))<=F(1,200)
print('Exact rational check matched all 24 summary rows.')
