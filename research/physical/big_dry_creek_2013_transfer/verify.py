import csv, sqlite3, json, sys
from pathlib import Path
from datetime import datetime
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
j=json.loads((base/'result.json').read_text())
con=sqlite3.connect(':memory:')
con.execute("create table a(s text,t integer,primary key(s,t))")
for s in ('up','down'):
    with (base/(s+'.csv')).open(newline='') as f:
        for r in csv.DictReader(f):
            if r['approval_status']=='Approved' and not r['qualifier']:
                t=int(datetime.fromisoformat(r['time']).timestamp())
                if t%900==0: con.execute("insert into a values(?,?)",(s,t))
con.execute("create table req(s text,off integer,primary key(s,off))")
need=set()
for h in (1,3,6):
    for d in (0,1,3):
        need.update([('up',-d),('down',-d),('up',-d-h),('down',-d-h),('down',h)])
con.executemany("insert into req values(?,?)",sorted(need))
con.execute("create table grid(i integer,t integer)")
start=int(datetime.fromisoformat('2013-09-09T06:00:00+00:00').timestamp())
con.executemany("insert into grid values(?,?)",[(i,start+i*900) for i in range(960)])
got={x[0] for x in con.execute("select i from grid where not exists(select 1 from req where not exists(select 1 from a where a.s=req.s and a.t=grid.t+req.off*3600))")}
assert len(got)==j['common']==754
assert [sum(i//96==d for i in got) for d in range(10)]==j['by_day']
points=sorted({-1,960}|got)
assert max(b-a-1 for a,b in zip(points,points[1:]))/4==j['max_gap_hours']==10.25
assert j['pass'] is False and 'scores' not in j
print('SQL coverage agrees; no scores.')
