import csv
import math
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name('PAIRS.csv').open()))
print('scope,pair,rule,predicted_cfs,relative_error,absolute_log_error')
for scope, admissions in [('strict', {'strict'}), ('exploratory', {'strict', 'mixed_vintage_only'})]:
    sub = [r for r in rows if r['admission'] in admissions]
    pairs = {e: {r['pair'] for r in sub if r['episode']==e} for e in ('Floyd','Florence')}
    assert pairs['Floyd'] == pairs['Florence'] and len(sub) == 2*len(pairs['Floyd'])
    for r in sub:
        u,d,x,y = (int(r[k]) for k in ('up_area_mi2','down_area_mi2','up_cfs','down_cfs'))
        assert 0 < u < d and min(x,y)>0
        if r['episode'] != 'Florence': continue
        for name, exponent in [('no_scaling',0), ('sqrt_area',0.5), ('linear_area',1)]:
            p = x*(d/u)**exponent
            print(f"{scope},{r['pair']},{name},{p:.6f},{p/y-1:.8f},{abs(math.log(p/y)):.8f}")
