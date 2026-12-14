from fractions import Fraction as F
import json

acre_m2=43560*F('0.3048')**2
ref=23500*acre_m2
legacy=F('93.6')*10**6
rate=F('0.03641')
imperial=rate/12*23500*43560/3600*F('0.3048')**3
si=lambda a: rate*F('0.0254')*a/3600
assert si(ref)==imperial
numbers={'export_area_km2':ref/10**6,'area_shift_pct_relative_older':100*(ref/legacy-1),
         'export_implied_peak_m3_s':si(ref),'older_area_counterfactual_peak_m3_s':si(legacy)}
print(json.dumps({k:round(float(v),9) for k,v in numbers.items()},indent=2,sort_keys=True))
