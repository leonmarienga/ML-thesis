import csv, math, datetime as dt, hashlib, json
from pathlib import Path
from collections import Counter
from statistics import fmean

def date(day):
    return dt.datetime(1995,6,day,tzinfo=dt.timezone.utc)

start, end = date(1), date(9)
step = dt.timedelta(minutes=15)
grid = {start+i*step for i in range(769)}
def read(s, series):
    p=Path(s+'.csv')
    data={}; audit=Counter(); seen=set()
    with p.open(newline='') as f:
        for row in csv.DictReader(f):
            t=dt.datetime.fromisoformat(row['time'])
            if t not in grid or t.utcoffset()!=dt.timedelta(0) or t in seen:
                raise ValueError(f'Out-of-grid or duplicate timestamp {s} {t}')
            seen.add(t)
            if (row['monitoring_location_id'], row['time_series_id'], row['parameter_code'],
                row['statistic_id'],row['unit_of_measure']) != ('USGS-'+s,series,'00060','00011','ft^3/s'):
                raise ValueError(f'Series mismatch: {s} {t}')
            audit[(row['approval_status'],row['qualifier'],row['last_modified'])]+=1
            if row['approval_status']!='Approved' or row['qualifier']:
                continue
            v=float(row['value'])
            if math.isfinite(v) and v>=0:
                data[t]=v
    return data, {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                  'series':series,'rows':len(seen),'missing_grid':len(grid-seen),
                  'eligible':len(data),'metadata':[[*k,n] for k,n in sorted(audit.items())]}

u, au=read('07327447','62008099f3fa47b188a5dcee680eec48')
d, ad=read('07327550','eac24d1ab2a14d7aaf97ca0e8c5fcb9b')
roster=[date(2)+i*step for i in range(576)]
names=['persistence','local_trend','upstream_1','upstream_sqrt_area','upstream_full_area']
ratio=232/62.3
summary=[]
with open('predictions.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['delay_hours','lead_hours','decision_time_utc','anchor_time_utc','target_time_utc','observed',*names])
    for delay in (0,1,3):
        for lead in (1,3,6):
            errors=[[] for _ in names]
            h=dt.timedelta(hours=lead)
            for t in roster:
                s=t-dt.timedelta(hours=delay)
                target=t+h
                if not (s in d and s-h in d and target in d and s in u and s-h in u):
                    continue
                a=d[s]; up=u[s]-u[s-h]; truth=d[target]
                pp=[a, max(0,a+(a-d[s-h])), *(max(0,a+up*k) for k in (1,math.sqrt(ratio),ratio))]
                w.writerow([delay,lead,t.isoformat(),s.isoformat(),target.isoformat(),truth,*pp])
                for e,p in zip(errors,pp): e.append(p-truth)
            for name,e in zip(names,errors):
                summary.append([delay,lead,len(e),name,fmean(map(abs,e)),
                                math.sqrt(fmean(x*x for x in e)),fmean(e),max(map(abs,e))])
with open('metrics.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['delay_hours','lead_hours','n','model','mae_cfs','rmse_cfs','bias_cfs','max_abs_cfs'])
    w.writerows(summary)
Path('audit.json').write_text(json.dumps({'07327447':au,'07327550':ad},indent=2)+'\n')
for j in range(0,len(summary),5):
    x=summary[j:j+5]
    print(x[0][:3], ' MAEs:', [round(y[4],3) for y in x])
