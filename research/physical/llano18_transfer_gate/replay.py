import csv, json, math, sys, hashlib
from pathlib import Path
from datetime import datetime
from collections import Counter

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
spec=json.loads((base/'spec.json').read_text())
w=spec['window']
def unix(t):
    d=datetime.fromisoformat(t.replace('Z','+00:00'))
    assert d.utcoffset().total_seconds()==0
    return int(d.timestamp())
lo,hi=unix(w['fetch_start']),unix(w['fetch_end_inclusive'])
start,end=unix(w['start']),unix(w['end_exclusive'])
grid=list(range(start,end,900)); assert len(grid)==spec['candidate_slots']
assert (hi-lo)//900+1==spec['expected_grid_slots_per_site']
audit={}; series=[]
for st in spec['stations']:
    role=st['role']
    paths=[base/f'{role}{n}.csv' for n in (1,2)]
    pages=[list(csv.DictReader(p.open(newline=''))) for p in paths]
    meta=json.loads((base/'pages.json').read_text())[role]
    assert [len(p) for p in pages]==[m['count'] for m in meta]
    for p,m in zip(pages,meta):
        assert (unix(p[0]['time']),unix(p[-1]['time']))==(unix(m['first']),unix(m['last']))
    rows=pages[0]+pages[1]
    assert all(a['time']<b['time'] for a,b in zip(rows,rows[1:]))
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    excluded=Counter(); eligible={}; seen=set(); ids=set(); xy=set()
    for r in rows:
        assert (r['monitoring_location_id'],r['parameter_code'],r['statistic_id'],r['unit_of_measure'])==('USGS-'+st['id'],'00060','00011','ft^3/s')
        t=unix(r['time']); assert lo<=t<=hi and t not in seen and r['time_series_id']
        seen.add(t); ids.add(r['time_series_id']); xy.add((r['x'],r['y']))
        if t%900: excluded['off_grid']+=1
        elif r['approval_status']!='Approved' or r['qualifier']: excluded['not_approved_unqualified']+=1
        elif not r['value'] or not math.isfinite(float(r['value'])) or float(r['value'])<0: excluded['invalid_value']+=1
        else: eligible[t]=float(r['value'])
    assert len(ids)==1 and len(xy)==1
    audit[st['role']]={'page_sha256':hashes,'count':len(rows),'series':next(iter(ids)),'eligible':len(eligible),'exclusions':dict(excluded),'missing_times':sum(t not in seen for t in range(lo,hi+1,900)),'coordinates':list(next(iter(xy))),'last_modified':sorted({r['last_modified'] for r in rows})}
    series.append(eligible)
u,v=series; cases=[(d,h) for d in spec['delays_h'] for h in spec['leads_h']]
def ok(t,d,h):
    a=t-3600*d
    return a in u and (a-3600*h) in u and a in v and (a-3600*h) in v and (t+3600*h) in v
panels={f'{d}/{h}':{t for t in grid if ok(t,d,h)} for d,h in cases}
common=set.intersection(*panels.values())
days=[sum(t in common for t in grid[i:i+96]) for i in range(0,len(grid),96)]
miss=longest=0
for t in grid:
    miss=0 if t in common else miss+1
    longest=max(longest,miss)
gate=len(common)>=spec['minimum_total'] and min(days)>=spec['minimum_per_day'] and longest/4<=spec['max_gap_hours']
out={'sources':audit,'preintersection':{k:len(v) for k,v in panels.items()},'common':len(common),'by_day':days,'max_gap_hours':longest/4,'pass':gate}
if gate:
    ratio=spec['stations'][1]['area_mi2']/spec['stations'][0]['area_mi2']
    for d,h in cases:
        errors=[[] for _ in range(5)]
        for t in sorted(common):
            a=t-d*3600; back=a-h*3600; y=v[t+h*3600]; anchor=v[a]; delta=u[a]-u[back]
            for i,p in enumerate([anchor,2*anchor-v[back],anchor+delta,anchor+math.sqrt(ratio)*delta,anchor+ratio*delta]):
                errors[i].append((t,max(p,0)-y))
        out.setdefault('scores',{})[f'{d}/{h}']=[{'mae':math.fsum(abs(e) for _,e in es)/len(es),'rmse':math.sqrt(math.fsum(e*e for _,e in es)/len(es)),'bias':math.fsum(e for _,e in es)/len(es),'drop_day_mae':[math.fsum(abs(e) for t,e in es if (t-start)//86400!=day)/sum((t-start)//86400!=day for t,_ in es) for day in range(len(days))]} for es in errors]
print(json.dumps(out,indent=2))
