"""Compute quarter-hour support and day-boundary sensitivity, no imputation."""
from datetime import datetime, timedelta, timezone
from decimal import Decimal as D
from pathlib import Path
import json

pieces = Path(__file__).with_name('series.txt').read_text().splitlines()
start = datetime(1992,6,5,tzinfo=timezone.utc)
times = [start+timedelta(minutes=15*i) for i in range(289)]
out = {}
for k in range(0,len(pieces),2):
    station = pieces[k]
    values = []
    missing, checks = ([],(597167,96556999)) if station=='07327447' else ([114,115],(1534810,254940500))
    for item in pieces[k+1].split():
        v,_,n=item.partition('*')
        values.extend([D(v)]*int(n or 1))
    assert (sum(values)*10,sum((i+1)*v for i,v in enumerate(values))*10)==checks
    rows=dict(zip((t for i,t in enumerate(times) if i not in missing),values,strict=True))
    peak=max(rows,key=rows.get)
    windows={}
    for hour in (0,5,6):
        for day in (5,6,7):
            lower=start+timedelta(days=day-5,hours=hour)
            w=[v for t,v in rows.items() if lower<=t<lower+timedelta(days=1)]
            windows[f'June{day:02d}_UTCstart{hour:02d}']={'samples':len(w),
                'complete_mean_cfs':round(float(sum(w)/96),6) if len(w)==96 else None}
    out[station]={'n':len(rows),'missing_expected_utc':[times[i].isoformat() for i in missing],
        'window_max_utc':peak.isoformat(),'window_max_cfs':float(rows[peak]),'windows':windows}
print(json.dumps(out,indent=2,sort_keys=True))
