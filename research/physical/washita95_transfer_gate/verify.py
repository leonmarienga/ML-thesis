"""Independent index-based verification of complete-input archival replay."""
import csv, itertools, math
from pathlib import Path
def rows(name):
    return list(csv.DictReader(Path(name).open(newline='')))
u,d=[[float(r['value']) for r in rows(s+'.csv')] for s in ['07327447','07327550']]
p=rows('predictions.csv')
m=rows('metrics.csv')
assert len(u)==len(d)==769 and len(p)==5184 and len(m)==45
names='persistence local_trend upstream_1 upstream_sqrt_area upstream_full_area'.split()
for g, (delay,lead) in enumerate(itertools.product((0,1,3),(1,3,6))):
    errors=[[] for _ in names]
    for t,r in enumerate(p[576*g:576*(g+1)],96):
        assert (int(r['delay_hours']),int(r['lead_hours']))==(delay,lead)
        s=t-4*delay
        y=d[t+4*lead]
        assert y==float(r['observed'])
        local=d[s]-d[s-4*lead]
        inc=u[s]-u[s-4*lead]
        q=[d[s],d[s]+local,d[s]+inc,d[s]+inc*math.sqrt(232/62.3),d[s]+inc*(232/62.3)]
        for i,z in enumerate(q):
            value=max(0,z)
            assert abs(value-float(r[names[i]]))<1e-10
            errors[i].append(value-y)
    for i,e in enumerate(errors):
        r=m[5*g+i]
        assert (int(r['delay_hours']), int(r['lead_hours']), int(r['n']),r['model']) == (delay,lead,576,names[i])
        for k,x in zip(('mae_cfs','rmse_cfs','bias_cfs','max_abs_cfs'),(
          math.fsum(map(abs,e))/576,math.sqrt(math.fsum(z*z for z in e)/576),
          math.fsum(e)/576,max(map(abs,e)))):
            assert abs(x-float(r[k]))<1e-10
print('Verified 25,920 predictions and 180 metrics from the source CSVs.')
