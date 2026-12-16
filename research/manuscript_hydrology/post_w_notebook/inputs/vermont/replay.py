from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
x=json.loads(Path('source_extract.json').read_text())
rows=x['table1']
assert len(rows)==len({r[0] for r in rows})==6
absolute=sorted(rows,key=lambda r:-r[2])
specific=sorted(rows,key=lambda r:-r[2]/F(r[1]))
orders=[[r[0] for r in seq] for seq in (absolute,specific)]
inversions=sum(orders[1].index(a)>orders[1].index(b) for a,b in combinations(orders[0],2))
classes={symbol:dict(yes=[],no=[],ambiguous=[]) for symbol in ('<=1','<1')}
for station,area,flow,lo,hi in rows:
    lo,hi=F(lo),F(hi)
    classes['<=1']['yes' if hi<=1 else 'no' if lo>1 else 'ambiguous'].append(station)
    classes['<1']['yes' if hi<1 or (hi==1 and station in x['aep_upper_open']) else 'no' if lo>=1 else 'ambiguous'].append(station)
site=x['moretown_upstream']
out=dict(gages=sum(x['shared_gages'].values()),sites=x['shared_sites']['irene_higher']+x['shared_sites']['july_2023_higher'],
         inferred_july_upstream_ft=str(float(F(site['irene_peak_water_surface_ft'])-F(site['irene_minus_july_ft']))),
         absolute_order=orders[0],specific_order=orders[1],pair_order_changes=inversions,aep_classes=classes)
print(json.dumps(out,sort_keys=True))
