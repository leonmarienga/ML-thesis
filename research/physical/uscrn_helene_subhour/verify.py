"""Recompute end-labelled aggregates from normalized published precipitation."""
import csv,json
from datetime import datetime,timedelta
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
here=Path(__file__).resolve().parent
prefix=list(map(int,(here/'positive_prefix.txt').read_text().strip().split(',')))
# The exact browser extraction observed the remaining 106 values as zeros.
assert len(prefix)==182 and prefix[-1]>0 and all(x>=0 for x in prefix)
values=prefix+[0]*106
start=datetime(2024,9,27)
utc_keys=[(start+timedelta(minutes=5*(i+1))).strftime('%Y%m%d%H%M') for i in range(len(values))]
assert len(set(utc_keys))==288 and utc_keys[-1]=='202409280000'
with (here.parent/'uscrn_helene_vintages/yearly_extract.csv').open() as f:
    hourly={r['ending_utc']:int(Decimal(r['yearly_mm'])*10) for r in csv.DictReader(f)}
agg={utc_keys[i+11]:sum(values[i:i+12]) for i in range(0,288,12)}
assert agg==hourly and len(agg)==24
aligned_15=[sum(values[i:i+3]) for i in range(0,288,3)]
peak=max(values)
peak_hour=list(agg.values()).index(max(agg.values()))
p15=max(aligned_15)
uniform_peak=Fraction(max(agg.values()),4)
assert peak==45 and p15==119 and sum(values)==1422
assert sum(v>0 for v in values)==161
out=dict(matched_hours=len(agg),day_mm=142.2,peak_5min_mm=peak/10,
         peak_5min_end_utc=utc_keys[values.index(peak)],aligned_15min_peak_mm=p15/10,
         aligned_15min_peak_end_utc=utc_keys[3*aligned_15.index(p15)+2],
         peak_hour_5min_tenths_mm=values[12*peak_hour:12*(peak_hour+1)],
         uniform_15min_peak_mm=float(uniform_peak/10))
print(json.dumps(out,indent=2))
