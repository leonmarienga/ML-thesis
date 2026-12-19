"""Independent SQL join on compressed published source pages."""
import csv, gzip, json, math, sqlite3
from pathlib import Path

b=Path(__file__).parent
spec=json.loads((b/'spec.json').read_text())
ref=json.loads((b/'result.json').read_text())
db=sqlite3.connect(':memory:')
db.execute('create table q(site text,t int,v real,primary key(site,t))')
for site in ('up','down'):
    for n in (1,2):
        with gzip.open(b/f'{site}{n}.csv.gz','rt',newline='') as f:
            for r in csv.DictReader(f):
                t=db.execute('select unixepoch(?)',(r['time'],)).fetchone()[0]
                if t%900 or r['approval_status']!='Approved' or r['qualifier'] or not r['value']:
                    continue
                val=float(r['value'])
                if math.isfinite(val) and val>=0:
                    db.execute('insert into q values(?,?,?)',(site,t,val))
start=db.execute('select unixepoch(?)',(spec['window']['start'],)).fetchone()[0]
n=spec['candidate_slots']
db.execute('create table g(i int,t int)')
db.executemany('insert into g values(?,?)',[(i,start+900*i) for i in range(n)])
maps={}
for d in spec['delays_h']:
    for h in spec['leads_h']:
        a,before,v=-3600*d,-3600*(d+h),3600*h
        maps[d,h]={r[0]:r[1:] for r in db.execute("""
          select g.i, da.v, db.v, ua.v, ub.v, y.v from g
          join q da on da.site='down' and da.t=g.t+?
          join q db on db.site='down' and db.t=g.t+?
          join q ua on ua.site='up' and ua.t=g.t+?
          join q ub on ub.site='up' and ub.t=g.t+?
          join q y on y.site='down' and y.t=g.t+?
        """,(a,before,a,before,v))}
assert {f'{d}/{h}':len(m) for (d,h),m in maps.items()}==ref['preintersection']
indices=sorted(set.intersection(*(set(m) for m in maps.values())))
assert len(indices)==ref['common']
assert [sum(i//96==d for i in indices) for d in range(n//96)]==ref['by_day']
edges=[-1,*indices,n]
assert max(y-x-1 for x,y in zip(edges,edges[1:]))/4==ref['max_gap_hours']
assert ref['pass']
ratio=4197/3247
count=0
for (d,h),m in maps.items():
    for kind in range(5):
        errs=[]
        for i in indices:
            da,db0,ua,ub,y=m[i]
            shift=[0,da-db0,ua-ub,(ua-ub)*ratio**.5,(ua-ub)*ratio][kind]
            errs.append(max(0,da+shift)-y)
        mae=lambda vals: sum(map(abs,vals))/len(vals)
        vals=[mae(errs),(sum(e*e for e in errs)/len(errs))**.5,sum(errs)/len(errs)]
        target=ref['scores'][f'{d}/{h}'][kind]
        for a,c in zip(vals,[target['mae'],target['rmse'],target['bias']]):
            assert math.isclose(a,c,rel_tol=1e-12,abs_tol=1e-9)
            count+=1
        for day,expected in enumerate(target['drop_day_mae']):
            assert math.isclose(mae([e for i,e in zip(indices,errs) if i//96!=day]),expected,abs_tol=1e-9)
            count+=1
print(f'SQL independently matches coverage and {count} numeric metrics.')
